"""Reproduce cana.tsv. From repository root run

    python3 -B comparative/cana.py /path/to/TSK.zip > results.tsv

See cana-plan.md for the inputs, selection effects and planned tests.
OpenBible.info, CC BY 4.0. CrossWire TSK 1.4, public domain.
"""
import argparse
import csv
import sys
from itertools import combinations
from pathlib import Path

from treasury import BOOK, CH, INDEX, OB, SHEET, load, span

MARK, EZEK, GREEK, LUKE = FOUR = ("Mark.8.4", "Ezek.37.3", "Rev.4.1", "Luke.5.5")
TARGET = "John.2.5"
PLUS = SHEET | {EZEK}
assert set(FOUR) <= PLUS and len(PLUS) == 64


def triples(verses):
    return tuple(t for t in combinations(sorted(verses, key=INDEX.get), 3)
                 if len(set(map(BOOK.get, t))) == 3)


def calculate(source, mode, data, out):
    groups = (("worksheet", triples(SHEET)), ("add-Ezekiel", triples(PLUS)),
              ("Mark+Ezekiel+one", tuple((MARK, EZEK, k)
                 for k in sorted(SHEET, key=INDEX.get)
                 if BOOK[k] not in {BOOK[MARK], BOOK[EZEK]})))
    fixed = [(MARK, EZEK), *combinations(FOUR, 3), FOUR]
    for extent in range(3):
        # One offset per target. Retain the earliest occurrence in each list.
        offsets = {}
        for v in PLUS:
            by_target = {}
            for i, u in enumerate(span(v, 0, extent)):
                for t in data[u]:
                    by_target.setdefault(t, i)
            offsets[v] = by_target
        pools = {v: set(d) for v, d in offsets.items()}

        for distinct in ([False, True] if extent == 2 else [False]):
            test = "first 0,1,2" if distinct else "all"
            def common(starts):
                result = set.intersection(*(pools[v] for v in starts))
                if distinct:
                    return {t for t in result if {offsets[v][t] for v in starts} == {0, 1, 2}}
                return result

            def summarize(group, cases, single_case=False):
                any_hits, in_chapter, at_target = 0, 0, 0
                detail = []
                for starts in cases:
                    result = common(starts)
                    any_hits += bool(result)
                    in_chapter += any(CH[t] == CH[TARGET] for t in result)
                    at_target += TARGET in result
                    if single_case:
                        for t in sorted(result, key=INDEX.get):
                            marks = ",".join(str(offsets[k][t]) for k in starts)
                            detail.append(f"{t}({marks})")
                    elif group == "Mark+Ezekiel+one" and result:
                        detail.append(starts[-1] + ":" + ",".join(sorted(result, key=INDEX.get)))
                    elif TARGET in result:
                        detail.append("+".join(starts))
                out.writerow((source, mode, extent, test, group, len(cases),
                              any_hits, in_chapter, at_target, " ".join(detail) or "-"))

            for label, cases in groups:
                summarize(label, cases)
            for starts in fixed:
                if not distinct or len(starts) == 3:
                    summarize("+".join(starts), [starts], True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("module", type=Path)
    parser.add_argument("--stress", action="store_true",
                        help="Omit punctuation changes and treat line breaks as new entries")
    parser.add_argument("--within-book", action="store_true", help="Drop ranges crossing book boundaries")
    args = parser.parse_args()
    output = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    output.writerow(("source", "citation", "through_offset", "first_occurrence",
                     "group", "eligible", "any", "John.2", TARGET, "details"))
    for label, path in [("CrossWire", args.module), ("OpenBible", OB)]:
        for single in [False, True]:
            data = load(path, label == "CrossWire", repair=not args.stress,
                        join=not args.stress, single=single, within=args.within_book)
            calculate(label, "single" if single else "expanded", data, output)
            del data


if __name__ == "__main__":
    main()
