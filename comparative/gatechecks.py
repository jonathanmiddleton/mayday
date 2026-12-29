"""How many similar pairs outside the worksheet? See gates-control.md.

    python3 -B comparative/gatechecks.py /path/to/TSK.zip > /tmp/gatechecks.tsv

CrossWire TSK 1.4, public domain. OpenBible.info, CC BY 4.0.
Requires Python 3.10+. A shared reference means the identical verse.
"""
import argparse
from collections import Counter, defaultdict
import csv
from itertools import combinations, product
from pathlib import Path
import sys

from treasury import BOOK, CH, INDEX, KEYS, OB, SHEET, load

FLAG = {b: 1 << n for n, b in enumerate(dict.fromkeys(BOOK.values()))}
BIT = [FLAG[BOOK[key]] for key in KEYS]
SPLIT = INDEX["Matt.1.1"]
LIST = {INDEX[k] for k in SHEET}
FIXED = {INDEX["2Kgs.6.16"], INDEX["Acts.12.10"]}
GROUPS = ("all", "OT-NT", "sheet-one-or-both", "sheet-both", *map(KEYS.__getitem__, sorted(FIXED)))


def categories(i, j):
    yield "all"
    if (i < SPLIT) != (j < SPLIT):
        yield "OT-NT"
    if i in LIST or j in LIST:
        yield "sheet-one-or-both"
        if i in LIST and j in LIST:
            yield "sheet-both"
    if i in FIXED:
        yield KEYS[i]
    if j in FIXED:
        yield KEYS[j]


def limits(col, d, e):
    """Maximal numbers of different books available to the right-hand pair
    with no diagonal, at least one, or both. d and e denote the books in
    the two diagonal intersections. The source books have been removed.

    For both diagonals we need a choice of two different books, one from d
    and one from e. Each alone consumes a place in its union with col. Both
    together consume two places in the union of all three sets. These are
    exactly the constraints on distinct representatives for col (possibly
    repeated), d and e. The independent small-deck check uses direct choices.
    """
    n = col.bit_count()
    if not (d or e):
        return n, 0, 0
    any_d = min(n, (col | d | e).bit_count() - 1)
    if not d or not e or (d | e).bit_count() < 2:
        return n, any_d, 0
    both = min(n, (col | d).bit_count() - 1, (col | e).bit_count() - 1,
               (col | d | e).bit_count() - 2)
    return n, any_d, both


def test_limits():
    for col in range(16):
        for d in range(16):
            for e in range(16):
                options = lambda mask: [1 << i for i in range(4) if mask & (1 << i)]
                one = max(((col & ~x).bit_count() for x in options(d | e)), default=0)
                two = max(((col & ~(x | y)).bit_count()
                           for x in options(d) for y in options(e) if x != y), default=0)
                assert limits(col, d, e) == (col.bit_count(), one, two)


def count_pairs(starts):
    """Denominators. Group equal starts by book and worksheet status.
    Fixed starting points are kept separate for their two subtotals.
    """
    classes = defaultdict(list)
    for i in starts:
        classes[BIT[i], i in LIST, i if i in FIXED else -1].append(i)
    denominators = Counter()
    for left, right in combinations(classes.values(), 2):
        if BIT[left[0]] != BIT[right[0]]:
            for group in categories(left[0], right[0]):
                denominators[group] += len(left) * len(right)
    return denominators


def measure(links, step, starts=None, *, keep_all=False):
    if starts is None:
        starts = [i for i in range(len(KEYS)) if 0 <= i + step < len(KEYS)
                  and CH[KEYS[i]] == CH[KEYS[i + step]]]
    totals = count_pairs(starts)
    hits = Counter()
    strongest = set()
    # Index the second verse of every pair by each exact outgoing reference.
    # Only starts with a common second-verse destination can contribute.
    by_ref = defaultdict(list)
    for i in starts:
        mask = BIT[i]
        common = {}
        for v in links[i + step]:
            term = BIT[v]
            if term == mask:
                continue
            for j in by_ref[v]:
                if BIT[j] != mask:
                    common[j] = common.get(j, 0) | term
            by_ref[v].append(i)
        for j, col in common.items():
            forbidden = mask | BIT[j]
            d = e = 0
            for x in links[i] & links[j + step]:
                d |= BIT[x]
            for y in links[i + step] & links[j]:
                e |= BIT[y]
            lim = limits(col, d & ~forbidden, e & ~forbidden)
            for group in categories(i, j):
                hits[group, lim] += 1
            if lim[2] >= 2 and (keep_all or i in FIXED or j in FIXED):
                strongest.add(tuple(sorted((i, j))))
    table = {}
    for group in GROUPS:
        for need in (1, 2):
            counts = tuple(sum(n for (g, limit), n in hits.items()
                               if g == group and limit[k] >= need) for k in range(3))
            assert totals[group] >= counts[0] >= counts[1] >= counts[2]
            table[group, need] = (totals[group], *counts)
    return table, strongest


def direct(links, step, table):
    """Independent enumeration of all worksheet pairs and each fixed row.

    Intersect verse sets directly. Try assignments by looping over books,
    without the inverted index or bit operations used for the large count.
    """
    starts = [i for i in range(len(KEYS)) if 0 <= i + step < len(KEYS)
              and CH[KEYS[i]] == CH[KEYS[i + step]]]
    names = [BOOK[k] for k in KEYS]

    def test(a, b):
        pool = product(a, b)
        return any(x != y for x, y in pool)

    def check(group, pairs):
        n = 0
        counts = {1: [0, 0, 0], 2: [0, 0, 0]}
        for a, b in pairs:
            if names[a] == names[b]:
                continue
            n += 1
            used = {names[a], names[b]}

            def shared(x, y):
                return {names[v] for v in links[x].intersection(links[y])} - used

            right = shared(a + step, b + step)
            if not right:
                continue
            first, second = shared(a, b + step), shared(b, a + step)
            for k in (1, 2):
                if len(right) < k:
                    continue
                counts[k][0] += 1
                options = [set(s) for s in combinations(right, k)]
                counts[k][1] += any((first | second) - q for q in options)
                counts[k][2] += any(test(first - q, second - q) for q in options)
        for k in (1, 2):
            assert (n, *counts[k]) == table[group, k], (group, step, k, n, counts, table[group, k])

    check("sheet-both", combinations([i for i in starts if i in LIST], 2))
    for i in FIXED:
        assert i in starts
        check(KEYS[i], ((i, j) for j in starts))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tsk", type=Path)
    parser.add_argument("--within-book", action="store_true",
                        help="omit cross-book target ranges in the two expanded comparisons")
    parser.add_argument("--verify", action="store_true",
                        help="recheck the worksheet and fixed starts by direct enumeration")
    parser.add_argument("--same-chapter", action="store_true",
                   help="sensitivity check retaining links within a chapter")
    args = parser.parse_args()
    test_limits()
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow("edition mode direction starts right_books pairs no_requirement any_diagonal both_diagonals left right".split())
    fixed = {}
    for edition, path in (("TSK", args.tsk), ("OpenBible", OB)):
        for single in (True, False):
            dest = load(path, edition == "TSK", single=single, within=args.within_book,
                           same_chapter=args.same_chapter)
            links = [{INDEX[v] for v in dest[k]} for k in KEYS]
            del dest
            mode = "single" if single else "expand"
            for step, label in ((1, "forward"), (-1, "backward")):
                table, strongest = measure(links, step)
                if args.verify:
                    direct(links, step, table)
                for (group, n), result in table.items():
                    out.writerow([edition, mode, label, group, n, *result, "-", "-"])
                if single:
                    fixed[edition, label] = strongest
            sys.stdout.flush()
    for direction in ("forward", "backward"):
        for i, j in sorted(fixed["TSK", direction] & fixed["OpenBible", direction]):
            out.writerow(["intersection", "single", direction, "fixed", 2, "-", "-", "-", "-", KEYS[i], KEYS[j]])


if __name__ == "__main__":
    main()
