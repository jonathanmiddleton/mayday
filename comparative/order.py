"""Recover the cell-to-string links in the two public Excel workbooks.

This is a read-only check for the two specified BIFF8 files, not a general
Excel converter. Use Python 3.10+ and xlrd 2.x. No network access.
"""
import argparse
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from struct import unpack_from

import xlrd
from xlrd.compdoc import CompDoc

from archive_check import map_issues, pages
from worksheet import HERE, INDEX, contents, digest, local, output, read_tsv, workbook


def frames(stream):
    """Give record offsets relative to the beginning of the Workbook stream."""
    pos = 0
    while pos < len(stream):
        kind, length = unpack_from("<HH", stream, pos)
        body = stream[pos + 4:pos + 4 + length]
        assert len(body) == length
        yield pos, kind, body
        pos += 4 + length
    assert pos == len(stream)


def parse_sst(blocks):
    """One SST, then any Continue blocks. No rich text or phonetic data here."""
    current = 0
    at = 8
    uses, count = unpack_from("<II", blocks[0])
    result = []
    for _ in range(count):
        if at == len(blocks[current]):
            current += 1
            at = 0
        size, flags = unpack_from("<HB", blocks[current], at)
        at += 3
        characters = []
        while size:
            if at == len(blocks[current]):
                current += 1
                flags = blocks[current][0]
                at = 1
            assert flags in (0, 1)
            step = flags + 1
            available = (len(blocks[current]) - at) // step
            take = min(size, available)
            assert take > 0
            content = blocks[current][at:at + take * step]
            characters.append(content.decode("utf-16le" if flags else "latin-1"))
            at += take * step
            size -= take
        result.append("".join(characters))
    assert current + 1 == len(blocks) and at == len(blocks[current])
    assert len(set(result)) == count
    return result, uses


def read_file(cache, filename):
    r, = (r for r in read_tsv(INDEX.parent / "workbooks.tsv") if r["source"].endswith("/" + filename))
    raw = local(cache, r["source"]).read_bytes()
    if digest(raw) != r["sha256"]:
        raise ValueError(f"Unexpected bytes in {filename}")
    return raw


def verify(raw):
    # The same compound-file reader finds the stream. Parse the BIFF
    # records below independently of the library's worksheet decoder.
    stream = CompDoc(raw).get_named_stream("Workbook")
    records = list(frames(stream))
    beginning, = (j for j, (_, k, _) in enumerate(records) if k == 0xFC)
    blocks = [records[beginning][2]]
    for _, k, record in records[beginning + 1:]:
        if k != 0x3C:
            break
        blocks.append(record)
    strings, uses = parse_sst(blocks)
    # Locate each sheet by the offsets in BoundSheet8.
    starts = [unpack_from("<I", rec)[0] for _, k, rec in records if k == 0x85]
    book = xlrd.open_workbook(file_contents=raw, formatting_info=True, on_demand=True)
    assert book.biff_version == 80 and len(starts) == book.nsheets
    links = {}
    settings = []
    active = None
    for pos, kind, rec in records:
        if pos in starts:
            assert kind == 0x809
            active = starts.index(pos)
        if kind == 0x90:  # Sort
            fields, len1, len2, len3, wide = unpack_from("<H4B", rec)
            assert not (fields or len2 or len3 or wide)
            key = rec[6:6 + len1].decode("latin-1")
            settings.append((book.sheet_names()[active], pos, key, rec[6 + len1:].hex()))
        if kind == 0xFD:  # LabelSst
            assert active is not None and len(rec) == 10
            row, col, xf, idx = unpack_from("<HHHI", rec)
            sheet = book.sheet_by_index(active)
            assert sheet.cell_type(row, col) == xlrd.XL_CELL_TEXT
            assert sheet.cell_value(row, col) == strings[idx]
            assert sheet.cell_xf_index(row, col) == xf
            address = (active, row + 1, col)
            assert address not in links
            links[address] = (idx, xf, pos)
    all_text = {(s, r + 1, c) for s, sheet in enumerate(book.sheets())
                for r in range(sheet.nrows) for c, kind in enumerate(sheet.row_types(r))
                if kind == xlrd.XL_CELL_TEXT}
    assert set(links) == all_text and len(links) == uses
    assert {v[0] for v in links.values()} == set(range(len(strings)))
    print("SST offset", records[beginning][0], "blocks", len(blocks), "distinct", len(strings),
          "references", uses, "sort", settings)
    return book, strings, links


def quote_links(cache):
    book, strings, links = verify(read_file(cache, "Scriptures.xls"))
    assert book.sheet_names() == ["Books", "Quotes"]
    assert {v[0] for (s, _, _), v in links.items() if s == 0} == set(range(86)) | {87}
    assert strings[87] == "Jeremiah"
    assert {v[0] for (s, n, _), v in links.items() if s == 1 and n == 1} == set(range(106, 110))
    assert links[1, 30, 0][0] == links[1, 31, 0][0] == 142
    assert strings[150] == "Acts"
    original = map_issues(pages(), "before")
    evidence = {int(r["row"]): r for r in read_tsv(HERE / "ink.tsv")}
    matches = {int(r["row"]): r for r in read_tsv(HERE / "worksheet.tsv")}
    out = []
    for r in workbook(cache):
        n = r.number
        idx, xf, offset = links[1, n, 0]
        w = evidence[n]
        ids = {item.split(".")[0] for item in w["register"].split(",")}
        assert r.style == w["style"] == matches[n]["style"]
        out.append(dict(sst=idx, row=n, style=r.style, xf=xf, stream_offset=offset,
                        targets=w["targets"], discussions=matches[n]["discussion_entries"],
                        before=",".join(map(str, sorted(original[n]))) or "-", register=",".join(sorted(ids))))
    out.sort(key=lambda d: (d["sst"], d["row"]))
    assert [r["sst"] for r in out if r["style"] == "blue"] == [142, 147, 148, 149, 151, 152, 153, 154, 155, 156]
    # Is the display in ascending order even within a book?
    sh = book.sheet_by_index(1)
    for col in range(2, 5):
        cells = []
        for x, y in combinations(out, 2):
            m, n = x["row"], y["row"]
            if sh.row_values(m - 1)[2:col] != sh.row_values(n - 1)[2:col]:
                continue
            a, b = sh.cell_value(m - 1, col), sh.cell_value(n - 1, col)
            if isinstance(a, float) and isinstance(b, float) and a != b:
                cells.append((m, n, a - b))
        print("Numeric column", "CDE"[col - 2], len(cells),
              "reversals in stored order", sum(delta > 0 for m, n, delta in cells),
              "in display", sum((m - n) * delta < 0 for m, n, delta in cells))
    return out


def name_links(cache):
    book, _, links = verify(read_file(cache, "Jessica_MayDay.xls"))
    sh = book.sheet_by_index(0)
    assert sh.cell_value(0, 0) == "Person" and sh.cell_value(0, 2) == "Page date"
    occur = defaultdict(list)
    for n in range(3, sh.nrows + 1):
        number = sh.cell_value(n - 1, 2)
        assert sh.cell_type(n - 1, 2) == xlrd.XL_CELL_NUMBER and number == int(number)
        date = int(number)
        date += 19000000 if date < 1000000 else 0
        assert 19830000 < date < 20010000
        idx, _, _ = links[0, n, 0]
        occur[idx].append((n, date))
    print("First workbook", len(occur), "distinct strings in person column",
          sum(len(v) > 1 for v in occur.values()), "repeated",
          sum(len({d for _, d in v}) > 1 for v in occur.values()), "on multiple dates")
    return [dict(sst=idx, row=pairs[0][0], date=pairs[0][1], count=len(pairs),
                 dates=",".join(map(str, sorted({d for _, d in pairs}))))
            for idx, pairs in sorted(occur.items())]


def totals(pairs, reverse=False):
    """Three counts for a list ordered by string index or by visible row."""
    values = [p[1] for p in pairs]
    ahead = [(x, y) for x, y in combinations(pairs, 2) if (x[1] < y[1] if reverse else x[1] > y[1])]
    ties = sum(a == b for a, b in combinations(values, 2))
    all_pairs = len(values) * (len(values) - 1) // 2
    return all_pairs - ties - len(ahead), len(ahead), ties, ahead


def compare(label, seq, reverse=False):
    a, b, c, inversions = totals(seq, reverse)
    d, e, f, _ = totals(sorted(seq), reverse)
    assert c == f
    print(label, "n", len(seq), "stored", a, b, c, "displayed", d, e, f)
    if inversions:
        print("Largest reversal by distance in source sequence",
              max(inversions, key=lambda z: abs(z[0][1] - z[1][1])))


def analyze(quote, people):
    shared = {r["sst"] for r in quote if r["style"] != "blue"}
    for k in ("discussions", "before", "register"):
        blue = k == "register"
        for pick in (min, max):
            seq = [(r["row"], pick(int(v.lstrip("W")) for v in r[k].split(","))) for r in quote
                   if r[k] != "-" and ((r["sst"] not in shared) if blue else (r["style"] != "blue"))]
            compare(f"{k} {pick.__name__}", seq, blue)
    compare("names", [(r["row"], r["date"]) for r in people])
    compare("names, single date", [(r["row"], r["date"]) for r in people if "," not in r["dates"]])


def within(quote, cache, replays):
    """Supplementary check using the first occurrence on each earliest matching page."""
    earlier = {}
    for r in pages():
        if r["phase"] == "before":
            raw = (replays / r["file"]).read_bytes()
            if digest(raw) != r["sha256"]:
                raise ValueError("Unexpected copy: " + r["file"])
            earlier[int(r["entry"])] = contents(raw)
    phrases = {r.number: r.sentence for r in workbook(cache)}
    seq = []
    counts = Counter()
    for r in quote:
        if r["style"] == "blue" or r["before"] == "-":
            continue
        i = min(map(int, r["before"].split(",")))
        pos = earlier[i].index(phrases[r["row"]])
        seq.append((r["row"], (i, pos)))
        counts[i] += 1
    part = [(x, y) for x, y in combinations(seq, 2) if x[1][0] == y[1][0]]
    bad = [(x[0], y[0]) for x, y in part if x[1] > y[1]]
    print("Within", [i for i, k in counts.items() if k > 1],
          len(part) - len(bad), "of", len(part), "reversed rows", bad)
    for filtered in (seq, [x for x in seq if x[0] != 60]):
        print("Full sequence", len(filtered), totals(filtered)[:3], "displayed", totals(sorted(filtered))[:3])


def tabulate(rows):
    yield tuple(rows[0])
    for row in rows:
        yield tuple(row.values())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=INDEX.resolve().parents[1] / ".research")
    parser.add_argument("--write", type=Path, help="folder in which to save both result tables")
    parser.add_argument("--replays", type=Path, help="optional archive folder as for archive_check.py")
    args = parser.parse_args()
    quotes = quote_links(args.cache)
    people = name_links(args.cache)
    analyze(quotes, people)
    if args.replays:
        within(quotes, args.cache, args.replays)
    for name, result in (("order.tsv", quotes), ("name-order.tsv", people)):
        if args.write:
            output(args.write / name, tabulate(result))
        else:
            expected = [{k: str(v) for k, v in r.items()} for r in result]
            assert list(read_tsv(HERE / name)) == expected, name
            print(name, "verified")
