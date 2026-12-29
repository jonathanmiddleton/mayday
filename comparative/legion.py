"""Check two verbal routes into Matthew in legion.md. Python 3.10+.

    python3 -B comparative/legion.py grcsbl_vpl.zip grcbyz_vpl.zip \
        eng-kjv_vpl.zip eng-asv_vpl.zip engDRA_vpl.zip engwebp_vpl.zip latVUC_vpl.zip

Last five are optional in that order. All seven use eBible.org/Scriptures/.
Add --research .research for the separate check on archive text extraction.
"""
import argparse
import csv
from pathlib import Path
import re
import unicodedata
from urllib.parse import unquote

from rings import BYZ
from whence import read, GRC, LAT

EDITIONS = [
    ("grcsbl", GRC), ("grcbyz", BYZ),
    ("eng-kjv", "ada5db37d5fd3e6010d8c85fe60a4c88d52b19e2b0e67c082e5e31842df8ac17"),
    ("eng-asv", "8e6cf021ebc18e10865fbd53a908950ea3992f9e63060d835dd65b35a20389ca"),
    ("engDRA", "4607ce6022fcbfa0b7c30b3e855fe72fade92eefb34c8cf35a199c36ed558cb3"),
    ("engwebp", "5f81ef341eb4e8306a33b4a56a56b6439000d7174aceedac5729a9f433ebb868"),
    ("latVUC", LAT),
]


def matches(book, needle, *, exact=False):
    if exact:
        return [k for k, v in book.items() if f" {needle} " in " " + " ".join(v) + " "]
    test = set(needle.split())
    return [k for k, v in book.items() if test.issubset(v)]


def biblical(paths):
    nt = set()
    for path, (name, digest) in zip(paths, EDITIONS):
        book = read(path, name, digest)
        if name.startswith("grc"):
            nt = {k.split()[0] for k in book}
            for phrase in ["προ καιρου", "ελεησον ημασ υιε δαυιδ"]:
                print("sequence", phrase, *matches(book, phrase, exact=True))
            from itertools import combinations
            overlap = set()
            for left, right in combinations("ελεησον ημασ υιε δαυιδ".split(), 2):
                pair = matches(book, left + " " + right)
                overlap.update(pair)
                print(left, right, *pair)
            print("any two words", len(overlap))
            for phrase in ["υιε", "ημασ", "υιε ημασ", "υιε με", "υιοσ ημασ"]:
                where = matches(book, phrase)
                print("same verse", phrase, len(where), *where if len(where) < 40 else [])
        else:
            assert nt.issubset(k.split()[0] for k in book)
            phrase = "ante tempus" if name == "latVUC" else "before the time"
            where = matches(book, phrase, exact=True)
            print(phrase, "NT", *(k for k in where if k.split()[0] in nt))
            print("outside NT", *(k for k in where if k.split()[0] not in nt))


def sheets(root):
    """Approximate text check only. Requires the OCR cache and PyMuPDF for PDFs."""
    import pymupdf

    index = Path(__file__).resolve().parents[1] / "evidence" / "sources.tsv"
    with index.open(encoding="utf8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    hits = {}
    empty = []
    for row in rows:
        here = row["entry"] + "." + row["part"]
        relative = unquote(row["link"].split("/mayday/")[1].split("#")[0])
        if relative.endswith(".pdf"):
            with pymupdf.open(root / relative) as doc:
                raw = doc[int(row["part"]) - 1].get_text()
        else:
            ocr = (root / "ocr" / relative).with_suffix(".txt")
            raw = ocr.read_text(errors="replace") if ocr.exists() else ""
        line = re.sub(r"\s+", " ", unicodedata.normalize("NFKC", raw))
        line = re.sub(r"(?<=[a-z])-\s*(?=[a-z])", "", line)
        if not line.strip():
            empty.append(here)
        hits[here] = {word for word in ("pig", "hireling", "devil", "doom")
                      if re.search(rf"\b{word}{'s?' if word != 'doom' else ''}\b", line, re.I)}
    print(len(hits), "pages,", len(empty), "empty", *empty)
    for test in ("pig", "hireling", "devil", "doom", "pig hireling", "pig hireling devil",
                 "pig hireling doom", "pig hireling devil doom"):
        pages = [k for k, v in hits.items() if set(test.split()) <= v]
        print(test, len(pages), *pages)


def date_check():
    from itertools import combinations
    from returns import ledger, links
    from routes import ids, masks

    dates, refs = ledger()
    for rule, edges in [
        ("ledger", links(refs)),
        ("exact only", links(refs, bases=("index",))),
    ]:
        graph = masks(dates, edges)
        total = complete = 0
        for source, targets in graph.items():
            if targets.bit_count() >= 3:
                paths = [(i, j, k) for i in ids(targets) for j in ids(graph[i] & targets)
                         for k in ids(graph[j] & targets)]
                total += 1
                complete += bool(paths)
                if source in (61, 121):
                    print(rule, source, list(ids(targets)), "chains", paths)
        print(rule, "notices with three or more earlier dates", total, "of which chains", complete)
        exact_three = 0
        found = []
        for a, b in combinations(graph, 2):
            shared = graph[a] & graph[b]
            if shared.bit_count() != 3:
                continue
            exact_three += 1
            oldest, middle, latest = ids(shared)
            if (latest, middle) in edges and (middle, oldest) in edges:
                found.append((a, b, (latest, middle, oldest)))
        print(rule, "pairs sharing three", exact_three, "of which", len(found), found)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("editions", nargs="+", type=Path)
    parser.add_argument("--research", type=Path)
    args = parser.parse_args()
    if not 2 <= len(args.editions) <= 7:
        parser.error("Use the two Greek editions followed optionally by the other five in order.")
    date_check()
    biblical(args.editions)
    if args.research:
        sheets(args.research)
