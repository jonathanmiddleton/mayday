"""Follow gates-plan.md. Python 3.10+, standard library. From repository root:

    python3 -B comparative/gates.py /path/to/TSK.zip > /tmp/gates.tsv

Digital inputs, reading conventions and licenses in treasury-methods.md.
CrossWire TSK 1.4, public domain. OpenBible.info, CC BY 4.0.
"""
import argparse
import csv
import sys
from itertools import combinations, product
from pathlib import Path

from treasury import BOOK, CH, INDEX, KEYS, OB, PAIRS, SHEET, load

HERE = Path(__file__).resolve().parent
PRELUDE, KEY, ANGEL = TRIPLE = ("John.2.5", "Rev.3.7", "Ps.34.7")
ORIENTED = PAIRS + [(b, a) for a, b in PAIRS]
STEPS = ((1, 1), (0, 1), (-1, 1), (1, -1), (0, -1), (-1, -1))
with (HERE / "order.tsv").open(encoding="utf-8") as fh:
    BLUE = {k for r in csv.DictReader(fh, delimiter="\t")
            if r["style"] == "blue" for k in r["targets"].split(",")}
assert len(BLUE) == 10 and BLUE <= SHEET


def one_step(k, step):
    i = INDEX[k] + step
    return KEYS[i] if 0 <= i < len(KEYS) and CH[k] == CH[KEYS[i]] else None


def oriented_hits(dest, da, db):
    """Yield an ordered pair once with all possible (different) destinations."""
    for a, b in ORIENTED:
        together = dest.get(one_step(a, da), set())
        first = together & dest[b]
        if first:
            second = together & dest.get(one_step(b, db), set())
            hits = {(x, y) for x, y in product(first, second) if x != y}
            if hits:
                yield a, b, hits


def compare(dest, emit):
    fields = ("different-books", "listed-X", "either-listed", "four-books",
              "same-book", "allow-same-book")
    total = {name: set() for name in fields}
    for da, db in STEPS:
        found = {name: set() for name in fields}
        for a, b, combos in oriented_hits(dest, da, db):
            for x, y in sorted(combos, key=lambda p: tuple(map(INDEX.get, p))):
                found["allow-same-book"].add((a, b))
                if BOOK[x] == BOOK[y]:
                    found["same-book"].add((a, b))
                    continue
                found["different-books"].add((a, b))
                if len({BOOK[w] for w in (a, b, x, y)}) == 4:
                    found["four-books"].add((a, b))
                if x in SHEET or y in SHEET:
                    found["either-listed"].add((a, b))
                if x in SHEET:
                    found["listed-X"].add((a, b))
                    emit("case", da, db, "listed-X", 1, 1, a, b, x, y)
                elif (da, db) == (1, 1):
                    emit("case", da, db, "other-X", 1, 1, a, b, x, y)
        for name in fields:
            emit("step", da, db, name, len(found[name]), len(ORIENTED))
            total[name].update(found[name])
    for name in fields:
        emit("union", "*", "*", name, len(total[name]), len(ORIENTED))


def runs(dest, emit):
    """Find exact-spaced starts. Print the two endpoints even for the triple."""
    specs = [((0, KEY), (0, ANGEL)), ((0, ANGEL), (1, KEY))]
    specs.extend(combinations(enumerate(TRIPLE), 2))
    specs.append(tuple(enumerate(TRIPLE)))
    for spec in specs:
        width = spec[-1][0] - spec[0][0]
        starts = 0
        selected = []
        for i in range(len(KEYS) - width):
            if CH[KEYS[i]] != CH[KEYS[i + width]]:
                continue
            starts += 1
            if all(v in dest[KEYS[i + j - spec[0][0]]] for j, v in spec):
                selected.append((KEYS[i], KEYS[i + width]))
        label = " ".join(t[1] for t in spec)
        emit("runs", 0, width, label, len(selected), starts)
        for a, b in selected:
            emit("run", 0, width, label, 1, 1, a, b)
    double = {k for k, d in dest.items() if {KEY, ANGEL} <= d}
    adjacent = [(a, b) for a, b in zip(KEYS, KEYS[1:]) if CH[a] == CH[b]]
    extra = [(a, b) for a, b in adjacent if a not in double and b not in double
             and {KEY, ANGEL} <= dest[a] | dest[b]]
    emit("runs", 0, 1, "new adjacent either order", len(extra), len(adjacent))
    for a, b in extra:
        emit("run", 0, 1, "new adjacent either order", 1, 1, a, b)


def blue(dest, emit):
    links = [(k, v) for k in sorted(SHEET, key=INDEX.get)
             for v in sorted(dest[k] & SHEET, key=INDEX.get)]
    around = [(a, b) for a, b in links if a in BLUE or b in BLUE]
    emit("list", "-", "-", "links touching blue", len(around), len(links))
    for a, b in links:
        emit("edge", "-", "-", "blue" if (a, b) in around else "other", 1, 1, a, b)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tsk", type=Path)
    parser.add_argument("--within-book", action="store_true",
                        help="omit target ranges crossing book boundaries when expanding")
    parser.add_argument("--same-chapter", action="store_true",
                   help="sensitivity check retaining links within a chapter")
    args = parser.parse_args()
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow("edition mode task stepA stepB measure count of A B X Y".split())
    for edition, file in (("TSK", args.tsk), ("OpenBible", OB)):
        for single in (False, True):
            refs = load(file, edition == "TSK", single=single, within=args.within_book,
                           same_chapter=args.same_chapter)
            mode = "single" if single else "expand"

            def emit(kind, da, db, what, hits, n, a="-", b="-", x="-", y="-"):
                out.writerow([edition, mode, kind, da, db, what, hits, n, a, b, x, y])

            compare(refs, emit)
            runs(refs, emit)
            blue(refs, emit)


if __name__ == "__main__":
    main()
