"""Reproduce the comparisons specified in parting-plan.md, Python 3.10+.

Use printed dates, not catalogue identifiers, for the places being compared.
No network or extra packages. Use --details FILE for all exact base triples.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from datetime import date
from itertools import combinations, product
from math import comb
from pathlib import Path
from typing import NamedTuple

from cards import HANDS
from returns import ledger

PRE = 115
Y72, Y89, Y92, Y03, Y08 = tuple(date(year, 5, 1) for year in (1972, 1989, 1992, 2003, 2008))
JUNE, AUG = date(2004, 6, 16), date(2004, 8, 4)
OPTIONS = tuple(sorted((Y72, Y89, Y92, Y03, Y08, JUNE, AUG)))
# Direct observations from the images, including the selected 2022 example.
III = {81, 87, 115}


def collect(dates, rows, may=True, cutoff=PRE, earlier=True):
    printed, inverse = defaultdict(set), defaultdict(set)
    for r in rows:
        if "/" in r["iso"]:
            continue
        day = date.fromisoformat(r["iso"])
        i = int(r["entry"])
        if i >= cutoff or (earlier and day >= dates[i]):
            continue
        if may and (day.month, day.day) != (5,1):
            continue
        printed[i].add(day)
        inverse[day].add(i)
    return printed, inverse


def witnesses(trio, inverse):
    return tuple(inverse.get(a,set()) & inverse.get(b,set()) for a,b in combinations(trio,2))


def distinct(sets):
    """All ways to assign a different citing notice to each pair of cited days."""
    if all(sets):
        for witness in product(*map(sorted,sets)):
            if len(set(witness)) == 3:
                yield witness


class Result(NamedTuple):
    triple: tuple
    evidence: tuple
    common: tuple
    hands: int
    repeated_level: bool


def matches(triple, printed, inverse):
    choices = witnesses(triple, inverse)
    exact = all(len(s) == 1 for s in choices)
    for docs in distinct(choices):
        shared = set.intersection(*(printed[i] for i in docs)) - set(triple)
        marked = Y92 in triple and all(
            i in III for i,pair in zip(docs, combinations(triple,2)) if Y92 in pair)
        yield exact, Result(triple, docs, tuple(sorted(shared)), len(set(docs) & HANDS), marked)


def tally(which, printed, inverse):
    candidates = sorted(d for d, v in inverse.items() if len(v) >= 2)
    exact, relaxed = [], defaultdict(list)
    for triple in combinations(candidates, 3):
        for one, result in matches(triple, printed, inverse):
            if one:
                exact.append(result)
            relaxed[triple].append(result)
    print(which, "references", sum(map(len,printed.values())), "dates", len(inverse),
          "eligible", len(candidates), "triples", comb(len(candidates), 3))
    assert len({r.triple for r in exact}) == len(exact)
    for name, groups in [("exact", [[r] for r in exact]), ("relaxed", list(relaxed.values()))]:
        def count(test):
            return sum(any(test(r) for r in group) for group in groups)

        print(name, "triples", len(groups), "assignments", sum(map(len,groups)),
              "common", count(lambda r:r.common), "one", count(lambda r:len(r.common)==1),
              "1989", count(lambda r:Y89 in r.common),
              "1989 alone", count(lambda r:r.common == (Y89,)),
              ">=2 hands", count(lambda r:r.hands>=2),
              "two III", count(lambda r:r.repeated_level),
              "both", count(lambda r:r.hands>=2 and r.repeated_level),
              "all w 89", count(lambda r:r.hands>=2 and r.repeated_level and Y89 in r.common))
        if name=="relaxed":
            unions=[{d for r in group for d in r.common} for group in groups]
            print("Unique over all assignments",sum(len(s)==1 for s in unions))
    return exact


def fmt(triple):
    return ",".join(str(d) for d in triple) or "-"


def fields(row):
    return (fmt(row.triple), fmt(row.evidence), fmt(row.common),
            str(row.hands), str(int(row.repeated_level)))


def write(path, rows):
    with path.open("w",encoding="utf-8") as out:
        print("dates", "notices_for_ab_ac_bc", "other_shared_dates", "hands",
              "two_iii_on_1992", sep="\t", file=out)
        for row in rows:
            print(*fields(row), sep="\t", file=out)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--details", type=Path)
    args = parser.parse_args()
    dates, ledger_rows = ledger()
    base = collect(dates,ledger_rows)
    exact = tally("Base", *base)
    if args.details:
        write(args.details,exact)
    print("Base, common date frequencies", [(k.isoformat(),v)
          for k,v in Counter(d for r in exact for d in r.common).most_common()])
    for r in exact:
        if r.hands >= 2 or r.repeated_level:
            print("Checks", *fields(r))
    for name, opts in [
        ("including contemporary or future",dict(earlier=False)),
        ("include May 2022 and later",dict(cutoff=130)),
        ("all days",dict(may=False)),
        ("all days, all notices",dict(may=False,cutoff=130)),
        ("all days, all notices, any direction",dict(may=False,cutoff=130,earlier=False)),
    ]:
        tally(name,*collect(dates,ledger_rows,**opts))
    for cutoff in [PRE, 130]:
        tables=collect(dates,ledger_rows,may=False,cutoff=cutoff)
        print("Alternative places, cutoff",cutoff)
        for triple in combinations(OPTIONS,3):
            out=list(matches(triple,*tables))
            if out or (Y72 in triple and Y92 in triple):
                print(fmt(triple),"exact" if out and out[0][0] else "other",
                      "assignments",len(out),"common 1989",sum(Y89 in r.common for _,r in out))
                if out and out[0][0]:
                    w=out[0][1]
                    print(fmt(w.evidence),fmt(dates[i] for i in w.evidence),fmt(w.common))


if __name__ == "__main__":
    main()
