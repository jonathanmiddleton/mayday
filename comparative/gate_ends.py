"""Inspect the address reversal on the two diagonals. See gate-ends-plan.md.

    python3 -B comparative/gate_ends.py /path/to/TSK.zip > /tmp/gate-ends.tsv

Inputs as in gatechecks.py. CrossWire TSK 1.4 is public domain, OpenBible.info
is CC BY 4.0. No downloads. Only ordinary directed references are used.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
import csv
from itertools import combinations, product
from pathlib import Path
import sys

from gatechecks import LIST, measure
from treasury import BOOK, HINTS, INDEX, KEYS, OB, ROOT, load

CODES = [BOOK[k] for k in KEYS]
NUMBERS = [tuple(map(int, k.split(".")[1:])) for k in KEYS]
PROMPTS = {INDEX[k] for k in HINTS}
POOL = LIST | PROMPTS
assert len(PROMPTS) == 2 and len(POOL) == 65


def reversed_addresses(a, b, equal=False):
    return ((equal or NUMBERS[a][0] != NUMBERS[a][1])
            and NUMBERS[a][::-1] == NUMBERS[b])


def feeder_counts(links, incoming, choices):
    """Unordered pairs in different books which can lead to a pair of addresses.
    Both directions of assignment are allowed. Do not store all candidate pairs.
    """
    follow = defaultdict(set)
    for a, b in choices:
        follow[a].add(b)
        follow[b].add(a)
    result = Counter()
    for i, row in enumerate(links):
        nexts = set()
        for a in row & follow.keys():
            nexts.update(follow[a])
        candidates = set()
        for b in nexts:
            candidates.update(incoming[b])
        for j in candidates:
            if j > i and CODES[i] != CODES[j]:
                result["all"] += 1
                if i in LIST or j in LIST:
                    result["one-or-both"] += 1
                    if i in LIST and j in LIST:
                        result["both"] += 1
    return tuple(result[k] for k in ("all", "one-or-both", "both"))


def base(links, emit):
    incoming = defaultdict(set)
    for i, row in enumerate(links):
        for v in row & POOL:
            incoming[v].add(i)
    for name, dests in (("sheet-hint", product(sorted(LIST), sorted(PROMPTS))),
                        ("sheet-sheet", combinations(sorted(LIST), 2))):
        dests = list(dests)
        for style in ("all-books", "different-books"):
            choices = [(a, b) for a, b in dests if style == "all-books" or CODES[a] != CODES[b]]
            for mode in ("any", "reverse", "include-equal"):
                keep = [(a, b) for a, b in choices if mode == "any" or
                        reversed_addresses(a, b, equal=mode == "include-equal")]
                values = feeder_counts(links, incoming, keep)
                emit("baseline", "-", name, style, mode, len(keep), *values)
                if mode != "any":
                    for a, b in keep:
                        emit("address", "-", name, style, mode, "-", "-", "-", "-", KEYS[a], KEYS[b])


def options(links, i, j, step):
    """For each valid pair of diagonals there must still be two other books
    available in the right column. Check by selecting the actual verses.
    """
    disallow = {CODES[i], CODES[j]}
    south = links[i] & links[j + step]
    north = links[i + step] & links[j]
    right = {CODES[v] for v in links[i + step] & links[j + step]} - disallow
    for x, y in product(sorted(south), sorted(north)):
        used = {CODES[x], CODES[y]}
        if len(used) == 2 and not used & disallow and len(right - used) >= 2:
            yield x, y


def matches(links, x, y):
    # Only the final two verses must be in different books from each other.
    # A final book may repeat a book previously used in the comparison.
    index = defaultdict(list)
    for u in sorted(links[x]):
        a, b = NUMBERS[u]
        if a != b:
            index[b, a].append(u)
    for v in sorted(links[y]):
        for u in index.get(NUMBERS[v], ()):
            if CODES[u] != CODES[v]:
                yield u, v


def tallies(links, emit):
    for step, label in ((1, "forward"), (-1, "backward")):
        table, pairs = measure(links, step, keep_all=True)
        assert len(pairs) == table["all", 2][-1]
        kinds = ["any", "reverse", "sheet-one-or-both", "sheet-or-hint-both", "sheet-hint"]
        counts = Counter()
        for i, j in sorted(pairs):
            found = {"any"}
            diagonals = list(options(links, i, j, step))
            assert diagonals
            for x, y in diagonals:
                for u, v in matches(links, x, y):
                    found.add("reverse")
                    if {u, v} & LIST:
                        found.add("sheet-one-or-both")
                    if {u, v} <= POOL:
                        found.add("sheet-or-hint-both")
                        if {u, v} & LIST and {u, v} & PROMPTS:
                            found.add("sheet-hint")
                            emit("case", label, "starts", "different-books", "sheet-hint",
                                 "-", "-", "-", "-", *(KEYS[k] for k in (i, j, x, y, u, v)))
            for kind in found:
                counts[kind, "all"] += 1
                if i in LIST or j in LIST:
                    counts[kind, "one-or-both"] += 1
                    if i in LIST and j in LIST:
                        counts[kind, "both"] += 1
        for k in kinds:
            emit("count", label, "starts", "different-books", k, "-",
                 *(counts[k, f] for f in ("all", "one-or-both", "both")))


def addresses():
    """Strip out rows needing editorial decisions before rechecking the numbers."""
    with (ROOT / "gestalt-list.tsv").open() as fh:
        short = {INDEX[row["reference"]] for row in csv.DictReader(fh, delimiter="\t")
                 if not row["resolution"]}
    assert len(short) == 53 and short <= LIST
    for sheet in (LIST, short):
        for a, b in ((sheet, sheet), (sheet, PROMPTS)):
            pairs = [(x, y) for x, y in product(sorted(a), sorted(b))
                     if (a != b or x < y) and CODES[x] != CODES[y]]
            reverse = [(KEYS[x], KEYS[y]) for x, y in pairs if reversed_addresses(x, y)]
            print(len(a), "by", len(b), "different books", len(pairs),
                  "reversed", reverse, file=sys.stderr)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("tsk", type=Path)
    parser.add_argument("--within-book", action="store_true")
    parser.add_argument("--same-chapter", action="store_true",
                   help="sensitivity check retaining links within a chapter")
    args = parser.parse_args()
    addresses()
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(("edition mode task direction group final_books filter final_pairs "
                  "all one_or_both_listed both_listed a b diag1 diag2 final1 final2").split())
    for label, path in (("TSK", args.tsk), ("OpenBible", OB)):
        for single in (True, False):
            refs = load(path, label == "TSK", single=single, within=args.within_book,
                           same_chapter=args.same_chapter)
            links = [{INDEX[v] for v in refs[k]} for k in KEYS]
            del refs
            mode = "single" if single else "expand"

            def emit(*fields):
                assert 9 <= len(fields) <= 15
                out.writerow([label, mode, *fields] + ["-"] * (15 - len(fields)))

            base(links, emit)
            tallies(links, emit)
            sys.stdout.flush()


if __name__ == "__main__":
    main()
