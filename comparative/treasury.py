"""Reproduce treasury.tsv. Run with Python 3.9+ and the specified CrossWire TSK.zip.

    python3 comparative/treasury.py /path/to/TSK.zip > results.tsv

The OpenBible comparison uses the repository's unmodified dated archive.
OpenBible.info, CC BY 4.0. See treasury-plan.md and servant.md for the design.
"""
import argparse
import csv
import gzip
import hashlib
import io
import re
import struct
import sys
import zipfile
import zlib
from collections import Counter
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "evidence"
TSK_SHA = "6784c7099465995a8e66f02ead82b0bca66603c1bdeaf8332949774b7bfd4293"
OB_SHA = "3885875828b7211fe31c3f7a08fe310a4b866e21a1a534c492b37c4882e72358"
OB = ROOT / "sources/cross-references-2026-12-28.zip"
with gzip.open(ROOT / "sources/gestalt-senses.tsv.gz", "rt") as infile:
    KEYS = [r["reference"] for r in csv.DictReader(infile, delimiter="\t")]
with (ROOT / "gestalt-list.tsv").open() as infile:
    SHEET = set(r["reference"] for r in csv.DictReader(infile, delimiter="\t"))
INDEX = {ref: i for i, ref in enumerate(KEYS)}
CH = {ref: ref.rsplit(".", 1)[0] for ref in KEYS}
BOOK = {ref: ref.split(".")[0] for ref in KEYS}
NAMES = dict(zip("""
    Ge Ex Le Nu De Jos Jud Ru 1Sa 2Sa 1Ki 2Ki 1Ch 2Ch Ezr Ne Es Job Ps Pr Ec So
    Isa Jer La Eze Da Ho Joe Am Ob Jon Mic Na Hab Zep Hag Zec Mal
    Mt Mr Lu Joh Ac Ro 1Co 2Co Ga Eph Php Col 1Th 2Th 1Ti 2Ti Tit Phm Heb Jas
    1Pe 2Pe 1Jo 2Jo 3Jo Jude Re""".split(), dict.fromkeys(BOOK.values())))
PAIRS = [(a, b) for a, b in combinations(sorted(SHEET, key=INDEX.get), 2)
         if BOOK[a] != BOOK[b]]
assert len(KEYS) == len(INDEX) == 31102 and len(NAMES) == 66
assert len(SHEET) == 63 and len(PAIRS) == 1871
KINGS = ("1Kgs.19.18", "2Kgs.6.16")
HINTS = ("Matt.13.13", "Jer.5.21")
FISH = ("Ezek.37.3", "John.2.1", "John.21.11")


def treasury_tags(module, join=True):
    """Read verse notes, ignoring book and chapter headings and outline links."""
    for stem, lo, hi in (("ot", 0, INDEX["Matt.1.1"]),
                         ("nt", INDEX["Matt.1.1"], len(KEYS))):
        prefix = f"modules/comments/zcom/tsk/{stem}.bz"
        data = module.read(prefix + "z")
        blocks = []
        for start, size, n in struct.iter_unpack("<III", module.read(prefix + "s")):
            block = zlib.decompress(data[start:start + size])
            assert len(block) == n
            blocks.append(block)
        offsets = list(struct.iter_unpack("<IIH", module.read(prefix + "v")))
        row, book_number = 1, -1  # two introductory records at 0 and 1
        for source in KEYS[lo:hi]:
            _, chapter, verse = source.split(".")
            if verse == "1":
                row += 1
                if chapter == "1":
                    row += 1
                    book_number += 1
            row += 1
            b, pos, length = offsets[row]
            if length:
                assert b == book_number and pos + length <= len(blocks[b])
                note = blocks[b][pos:pos + length]
                # One caption may have several lines. A bare "65:1" continues
                # Isaiah after "Isa 6:8" at Job 38:35, for example.
                if join:
                    note = note.replace(b"</scripRef><br /><scripRef>", b"; ")
                for tag in re.findall(rb"<scripRef>(.*?)</scripRef>", note, re.S):
                    yield source, tag.decode("ascii")
        assert row + 1 == len(offsets) and book_number + 1 == len(blocks)


def marked_ranges(source, tag, report, repair=True):
    """A semicolon continues the last book, a comma the last chapter.

    A bare number at the start under a new caption belongs to the source chapter.
    Resolve punctuation only where neither endpoint needs guessing.
    """
    book, chapter, _ = source.split(".")
    if repair:
        old = tag
        tag = tag.replace("*title Joh 10:22", "*title; Joh 10:22")
        tag = re.sub(r", +(?=(?:\d?[a-zA-Z]+ )?\d+:)", "; ", tag)
        tag = re.sub(r", +(?=\d)", ",", tag).replace(",;", ";").rstrip(",")
        tag = tag.replace(": ", ":").replace(":,", ":").replace(",-", "-")
        if tag != old:
            report("punctuation", source, old, tag)
    for term in tag.split(";"):
        term = term.strip()
        if term.startswith("*"):
            continue
        match = re.fullmatch(r"(?:(\d?[A-Za-z]+) )?(?:(\d+):)?(.+)", term)
        short, number, rest = match.groups()
        if short:
            book = NAMES[short]
            assert number is not None
        chapter = number or chapter
        for piece in rest.split(","):
            hit = re.fullmatch(r"(\d+)(?:- *(?:(\d?[A-Za-z]+) )?(?:(\d+):)?(\d+))?", piece)
            if not hit:
                report("syntax", source, term, piece)
                continue
            first, end_book, end_chapter, last = hit.groups()
            a = f"{book}.{chapter}.{first}"
            b = f"{NAMES.get(end_book, book)}.{end_chapter or chapter}.{last or first}"
            yield a, b


def load(path, treasury, log=False, repair=True, join=True, single=False, within=False,
         *, same_chapter=False):
    """Return direct verse destinations as sets. Default drops same-chapter links."""
    counts = Counter()
    destinations = {k: set() for k in KEYS}

    def report(issue, *fields):
        counts[issue] += 1
        if log:
            print(issue, *fields, sep="\t", file=sys.stderr)

    def add(source, start, end):
        counts["ranges"] += 1
        if source not in INDEX or start not in INDEX or end not in INDEX:
            report("unknown", source, start, end)
        elif INDEX[end] < INDEX[start]:
            report("reversed", source, start, end)
        else:
            if single and start != end:
                return
            if BOOK[start] != BOOK[end]:
                report("cross-book", source, start, end)
                if within:
                    return
            for i in range(INDEX[start], INDEX[end] + 1):
                if same_chapter or CH[source] != CH[KEYS[i]]:
                    destinations[source].add(KEYS[i])

    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    if sha != (TSK_SHA if treasury else OB_SHA):
        raise ValueError(f"Wrong edition or incomplete file: {path}, SHA-256 {sha}")
    with zipfile.ZipFile(path) as archive:
        if treasury:
            for source, tag in treasury_tags(archive, join):
                counts["lists"] += 1
                for a, b in marked_ranges(source, tag, report, repair):
                    add(source, a, b)
        else:
            lines = io.TextIOWrapper(archive.open("cross_references.txt"), encoding="utf8")
            next(lines)
            for line in lines:
                source, target, _ = line.rstrip("\r\n").split("\t")
                a, _, b = target.partition("-")
                add(source, a, b or a)
    counts["sources"] = sum(bool(d) for d in destinations.values())
    counts["edges"] = sum(map(len, destinations.values()))
    print(path.name, dict(counts), file=sys.stderr)
    return destinations


def span(v, lo, hi):
    """Endpoints are offsets in verses relative to v, clipped to its chapter."""
    center = INDEX[v]
    return tuple(KEYS[i] for i in range(max(0, center + lo), min(len(KEYS), center + hi + 1))
                 if CH[KEYS[i]] == CH[v])


def distance(v, width):
    part = {k for k in SHEET if CH[k] == CH[v]}
    d, _, nearest = min((abs(INDEX[k] - INDEX[u]), INDEX[k], k)
                        for k in part for u in span(v, 0, width - 1))
    return f"{v} ({nearest} d={d})"


def count(dest, dataset, output):
    def emit(test, source, targets, population, n, details=""):
        output.writerow((dataset, test, source, targets, population, n, details or "-"))

    chapters = {k: set(map(CH.get, d)) for k, d in dest.items()}
    for width in (1, 3):
        r = width // 2
        for mode, table in (("chapters", chapters), ("exact", dest)):
            aims = FISH if mode == "exact" else tuple(map(CH.get, FISH))
            groups = [*combinations(aims, 2), aims]
            matches = {tuple(g): [] for g in groups}
            for v in KEYS:
                pool = set().union(*(table[u] for u in span(v, -r, r)))
                for group in groups:
                    if pool.issuperset(group):
                        matches[group].append(v)
            for g, found in matches.items():
                emit("fish-" + mode, f"center {width}", " + ".join(g), len(KEYS),
                     len(found), " ".join(found))

    for size in (1, 2, 3):
        s = f"forward {size}"
        pools = {v: set().union(*(dest[u] for u in span(v, 0, size-1))) for v in SHEET}
        groups = {v: set(map(CH.get, d)) for v, d in pools.items()}
        both = {(a, b): groups[a] & groups[b] for a, b in PAIRS}
        common = both[KINGS]
        ordered = dict.fromkeys(CH.values())
        emit("kings-common", s, "chapters", 1, len(common),
             " ".join(k for k in ordered if k in common))
        hist = Counter(map(len, both.values()))
        emit("all-pairs", s, f"shared chapters >= {len(common)}", len(PAIRS),
             sum(n for k, n in hist.items() if k >= len(common)),
             " ".join(f"{k}:{n}" for k, n in sorted(hist.items())))
        near = {"Rom.11.7", "Rom.11.8"}
        for kind, hits in (
            ("Rom.11", [p for p in PAIRS if "Rom.11" in both[p]]),
            ("each to 7 or 8", [(a, b) for a, b in PAIRS if near & pools[a] and near & pools[b]]),
            ("same 7 or 8", [(a, b) for a, b in PAIRS if near & pools[a] & pools[b]]),
        ):
            emit("all-pairs", s, kind, len(PAIRS), len(hits),
                 " ".join("+".join(p) for p in hits))
        for a in KINGS:
            emit("kings-path", s, a, 1, len(groups[a]),
                 " ".join(sorted((v for v in pools[a] if CH[v] == "Rom.11"), key=INDEX.get)))

    listed = set(map(CH.get, SHEET))
    for width in (1, 2):
        starts = [k for k in KEYS if len(span(k, 0, width-1)) == width]
        on_sheet = [k for k in starts if CH[k] in listed]
        for r in (0, 1):
            areas = [set(span(v, -r, r)) for v in HINTS]
            hits = []
            for v in starts:
                pool = set().union(*(dest[u] for u in span(v, 0, width - 1)))
                if all(area & pool for area in areas):
                    hits.append(v)
            local = [v for v in hits if CH[v] in listed]
            emit("hints-all", f"start {width}", f"radius {r}", len(starts),
                 len(hits), " ".join(hits))
            emit("hints-sheet", f"start {width}", f"radius {r}", len(on_sheet),
                 len(local), ", ".join(distance(v, width) for v in local))

    # Added after the planned tests. Ask how often choosing any triple
    # *from this entry* would isolate it, then repeat at the same degree.
    center = "Luke.5.5"
    incoming = {c: set() for c in set(CH.values())}
    for source, ends in chapters.items():
        for c in ends:
            incoming[c].add(source)
    for n in (2, 3):
        hist = Counter(len(set.intersection(*(incoming[k] for k in t)))
                       for t in combinations(sorted(chapters[center]), n))
        emit("post-hoc", center, f"unique subsets of {n}", sum(hist.values()),
             hist[1], " ".join(f"{k}:{v}" for k, v in sorted(hist.items())))
    size = len(chapters[center])
    hist = Counter()
    for ends in chapters.values():
        if len(ends) == size:
            singles = sum(1 for t in combinations(sorted(ends), 3)
                          if len(set.intersection(*(incoming[k] for k in t))) == 1)
            hist[singles] += 1
    observed = sum(1 for t in combinations(sorted(chapters[center]), 3)
                   if len(set.intersection(*(incoming[k] for k in t))) == 1)
    emit("post-hoc", f"{size} chapters", f"sources with >= {observed} unique triples",
         sum(hist.values()), sum(n for k, n in hist.items() if k >= observed),
         " ".join(f"{k}:{v}" for k, v in sorted(hist.items())))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("module", type=Path)
    parser.add_argument("--log", action="store_true", help="Show exceptions on stderr")
    parser.add_argument("--split-lines", action="store_true", help="Ignore carryover on line breaks")
    parser.add_argument("--literal", action="store_true", help="Omit punctuation normalizations")
    parser.add_argument("--within-book", action="store_true", help="Drop ranges crossing book boundaries")
    args = parser.parse_args()
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(("source", "test", "window", "targets", "eligible", "count", "references_or_notes"))
    for path, label in [(args.module, "CrossWire"), (OB, "OpenBible")]:
        d = load(path, label == "CrossWire", args.log, not args.literal, not args.split_lines,
                 within=args.within_book)
        if label == "CrossWire":
            assert d["Luke.5.5"] & d["Rom.11.15"] == {
                f"Ezek.37.{n}" for n in (4, 5, 6, 7, 11, 12)}
            assert {"Rev.3.7", "Acts.26.18"} <= d["2Kgs.6.17"]
            assert {"Matt.13.14", "Matt.13.15"} <= d["Rom.11.7"]
            assert "Jer.5.21" in d["Rom.11.8"]
        count(d, label, out)
        del d


if __name__ == "__main__":
    main()
