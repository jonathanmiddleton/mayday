"""Print verse and chapter controls for pit.md. Python 3.10+, no network.

Pass the eight eBible.org ZIPs named in pit.md in any order. Filenames on disk
can vary. Each archive should hold one *_vpl.txt member. Full editions differ
in book coverage. This script looks for co-occurrence, not a dependence.
"""
import collections
import csv
import hashlib
import re
import sys
import unicodedata
import zipfile
from pathlib import Path

from rings import GRC, BYZ

VERSIONS = {
    "deu1912": "076e9866b93308f96066b4fe92c1d72f223a383a3837e1a37c2e349e6090acc4",
    "grcbrent": "b50d31784d50fbd19c8da475054dd4140da35152cf4c79a555265660a88f47ed",
    "grcsbl": GRC,
    "grcbyz": BYZ,
    "eng-asv": "8e6cf021ebc18e10865fbd53a908950ea3992f9e63060d835dd65b35a20389ca",
    "eng-kjv": "ada5db37d5fd3e6010d8c85fe60a4c88d52b19e2b0e67c082e5e31842df8ac17",
    "engwebp": "5f81ef341eb4e8306a33b4a56a56b6439000d7174aceedac5729a9f433ebb868",
    "engDRA": "4607ce6022fcbfa0b7c30b3e855fe72fade92eefb34c8cf35a199c36ed558cb3",
}

RULES = {
    "eng": dict(gold="gold", glass="glass", silver="silver", eagle="eagle", wisdom="wisdom",
                mole=r"moles?$", love="love", bird="(?:bird|fowl)", bowl="bowl"),
    "deu": dict(gold="gold", glass="glas", silver="silber", eagle="adler", wisdom="weisheit",
                mole="maulw", love="lieb", bird="v[öo]gel", bowl="sch[üu]ssel"),
    "grc": dict(gold="χρυσ", glass="υαλ", silver="αργυρ", eagle="αετ", wisdom="σοφι",
                mirror="εσοπτρ", trace="ανεξιχνιαστ"),
}
QUERIES = [
    ("verse", "glass"), ("verse", "glass gold"), ("verse", "mirror"), ("verse", "trace"),
    ("verse", "mole"), ("verse", "mole gold silver"), ("verse", "eagle"),
    ("chapter", "eagle gold silver"), ("chapter", "eagle gold silver wisdom"),
    ("chapter", "eagle gold silver wisdom glass"), ("chapter", "eagle gold silver wisdom love"),
    ("chapter", "eagle mole"), ("chapter", "bird gold silver wisdom"),
    ("chapter", "gold silver wisdom"), ("chapter", "gold silver bowl"),
]


def read(path):
    with zipfile.ZipFile(path) as archive:
        member, = [k for k in archive.namelist() if k.endswith("_vpl.txt")]
        version = member.removesuffix("_vpl.txt")
        if hashlib.sha256(path.read_bytes()).hexdigest() != VERSIONS[version]:
            print("Edition changed. Check", version, file=sys.stderr)
        data = archive.read(member).decode("utf-8-sig")
    family = version[:3]
    if family == "grc":
        data = "".join(c for c in unicodedata.normalize("NFD", data)
                       if unicodedata.category(c) != "Mn")
    verses = {}
    patterns = {k: re.compile(r"\b" + v.replace("$", r"\b"))
                for k, v in RULES[family].items()}
    for line in data.splitlines():
        name, num, *fragment = line.split(maxsplit=2)
        passage = fragment[0].casefold() if fragment else ""
        loc = f"{name} {num}"
        if loc in verses:
            raise ValueError(loc)
        verses[loc] = {k for k, pattern in patterns.items() if pattern.search(passage)}
    return version, verses


def compare(version, rows, out):
    family = version[:3]
    chapters = collections.defaultdict(set)
    for v, features in rows.items():
        chapters[v.split(":")[0]].update(features)
    n = len({v.split()[0] for v in rows})
    for unit, test in QUERIES:
        features = set(test.split())
        if not features.issubset(RULES[family]):
            continue
        group = chapters if unit == "chapter" else rows
        hits = [k for k, values in group.items() if features <= values]
        label = " | ".join(hits) if len(hits) <= 35 else "over 35"
        out.writerow([version, n, unit, len(group), test, len(hits), label or "-"])


if __name__ == "__main__":
    sources = dict(read(Path(path)) for path in sys.argv[1:])
    if sources.keys() != VERSIONS.keys():
        raise SystemExit("Use the eight archives listed in pit.md")
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["edition", "books", "unit", "total", "test", "hits", "locations"])
    for edition in VERSIONS:
        compare(edition, sources[edition], writer)
