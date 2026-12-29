"""Compare Jessica's 63 entries with the discussion pages and two Bibles.

Python 3.10+, xlrd 2.x. This reads cached documents as data. It does not need
Excel. See worksheet.md for the sources and worksheet-plan.md for the rules.
"""
import argparse
from collections import Counter
import csv
from dataclasses import dataclass
import hashlib
import html
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
import zipfile

from returns import HERE, INDEX
from score import read_tsv


def words(s):
    return " ".join(re.findall("[a-z0-9]+", s.lower()))


def text(raw):
    try:
        page = raw.decode("utf-8")
    except UnicodeError:
        page = raw.decode("cp1252", errors="replace")
    # These early HTML files contain malformed tags and some missing end tags.
    page = re.sub(r"<!--.*?-->|<(script|style)\b.*?</\1\s*>", " ", page, flags=re.I | re.S)
    return html.unescape(re.sub(r"</?[a-zA-Z!][^>]*>", " ", page))


def contents(raw):
    return " " + words(text(raw)) + " "


def bible(edition, folder):
    name = "eng-" + edition
    path = folder / (name + "-vpl.zip")
    with zipfile.ZipFile(path) as z:
        rows = z.read(name + "_vpl.txt").decode("utf-8-sig").splitlines()
    # Remove verse identifiers, keeping text in order. Permit matches spanning
    # adjacent verses within a book. Include all books in each file.
    books = {}
    for line in rows:
        tag, num, *tail = line.split(maxsplit=2)
        line_text = tail[0] if tail else ""
        books.setdefault(tag, []).append(line_text)
    assert len(books) == {"asv": 66, "kjv": 80}[edition]
    return " | ".join(" " + words(" ".join(parts)) + " " for parts in books.values())


def sources():
    return {int(row["entry"]): row["discussion"] for row in read_tsv(INDEX)
            if row["entry"].isdigit() and 1 <= int(row["entry"]) <= 62}


def local(folder, url):
    return folder / unquote(urlsplit(url).path).removeprefix("/mayday/")


def digest(b):
    return hashlib.sha256(b).hexdigest()


@dataclass(frozen=True)
class Row:
    number: int
    style: str
    sentence: str

    @property
    def size(self):
        return len(self.sentence.split())


def workbook(cache):
    import xlrd

    for name in ("Scriptures.xls", "Jessica_MayDay.xls"):
        item, = (r for r in read_tsv(INDEX.parent / "workbooks.tsv")
                 if r["source"].endswith("/" + name))
        raw = local(cache, item["source"]).read_bytes()
        if digest(raw) != item["sha256"]:
            raise ValueError("Workbook differs from recorded version: " + name)
        xls = xlrd.open_workbook(file_contents=raw, formatting_info=True)
        if name.startswith("Jessica"):
            numbers = [int(n) for n in xls.sheet_by_index(0).col_values(2, 2)]
            print("First workbook, dates in 1990", sorted({n for n in numbers if 900000 <= n <= 901231}))
            continue
        quotes = xls.sheet_by_name("Quotes")
        assert not quotes.rich_text_runlist_map
        assert quotes.nrows == 64
        assert xls.sheet_by_name("Books").row_values(46)[:2] == [45, "Ecclesiasticus"]
        out = []
        for i in range(1, quotes.nrows):
            font = xls.font_list[xls.xf_list[quotes.cell_xf_index(i, 0)].font_index]
            color = xls.colour_map.get(font.colour_index)
            assert color in ((0, 0, 255), (0, 0, 0), None)
            assert not (color == (0, 0, 255) and font.bold)
            style = "blue" if color == (0, 0, 255) else "bold" if font.bold else "plain"
            value = words(quotes.cell_value(i, 0))
            assert value
            out.append(Row(i + 1, style, " " + value + " "))
    return out


def compute(cache, books):
    rows = workbook(cache)
    discussions = {i: contents(local(cache, url).read_bytes()) for i, url in sources().items()}
    assert len(discussions) == 62
    kjv, asv = [bible(edition, books) for edition in ("kjv", "asv")]
    matches = []
    for r in rows:
        phrase = r.sentence
        pages = tuple(i for i, page in discussions.items() if phrase in page)
        matches.append((r, pages, phrase in kjv, phrase in asv))
    return matches


def count(data):
    print("n, discussion, KJV, ASV, either Bible, discussion but neither Bible")
    for minsize in (1, 7):
        for style in ("all", "blue", "bold", "plain", "distinct"):
            group = [(r, p, k, a) for r, p, k, a in data if r.size >= minsize
                     and (style in ("all", "distinct") or style == r.style)]
            if style == "distinct":
                group = list({t[0].sentence: t for t in group}.values())
            print(minsize, style, len(group), *[sum(z) for z in zip(*(
                (bool(p), k, a, k or a, bool(p) and not (k or a)) for _, p, k, a in group))])
    counts = Counter(r.sentence for r, *_ in data)
    for s, n in counts.items():
        if n > 1:
            print("Same normalized text in", [r.number for r, *_ in data if r.sentence == s])


def lines(data):
    yield ("row", "style", "tokens", "kjv", "asv", "discussion_entries")
    for r, pages, k, a in data:
        yield (r.number, r.style, r.size, int(k), int(a), ",".join(map(str, pages)) or "-")


def fingerprints(cache, books):
    yield ("document", "sha256", "source")
    for i, url in sources().items():
        yield (i, digest(local(cache, url).read_bytes()), url)
    for ed in ("eng-kjv", "eng-asv"):
        url = f"https://ebible.org/Scriptures/{ed}_vpl.zip"
        yield (ed, digest((books / f"{ed}-vpl.zip").read_bytes()), url)


def output(file, table):
    with file.open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows(table)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=INDEX.resolve().parents[1] / ".research")
    parser.add_argument("--books", type=Path, help="default CACHE/ext")
    parser.add_argument("--write", type=Path, help="output folder for the two tables")
    args = parser.parse_args()
    books = args.books or args.cache / "ext"
    data = compute(args.cache, books)
    count(data)
    for name, table in (("worksheet.tsv", lines(data)), ("worksheet-sources.tsv", fingerprints(args.cache, books))):
        if args.write:
            output(args.write / name, table)
        else:
            with (HERE / name).open(encoding="utf-8", newline="") as f:
                if list(csv.reader(f, delimiter="\t")) != [list(map(str, r)) for r in table]:
                    raise ValueError("Different input or result: " + name)
            print(name, "verified")
