"""Run the descriptive counts in hollow-plan.md. Python 3.10+, no network.

Only earlier edges between main notices. The optional assignment of
9/7/89 to September 27 is a sensitivity check, not a change in the ledger.
"""
import argparse
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
from pathlib import Path
import re

from cards import HANDS
from returns import ledger, links, MAIN

# These are separate image readings listed and linked in hollow.md.
KURTZ_ON_HAND = {71, 87}
LEVEL = {61:"two stars", 64:"III", 71:"III", 74:"II", 75:"axiom 2", 76:"-",
         81:"-", 85:"-", 109:"III", 121:"III"}


@dataclass(frozen=True, order=True)
class Ref:
    src: int
    dest: int
    sheet: int
    ink: str
    link: str

    @property
    def pair(self):
        return self.src, self.dest

    @property
    def year(self):
        return re.search(r"(?<![0-9])([0-9]{2}|[0-9]{4})$", self.ink)[1]


def inventory(rows, bases=MAIN, guess=False):
    graph = links(rows, bases=bases)
    refs = set()
    for r in rows:
        i, part = int(r["entry"]), int(r["part"])
        if guess and i == 98 and r["printed"] == "9/7/89":
            j = 26
        elif r["role"] in "ACK" and r["basis"] in bases and (i, int(r["candidate"])) in graph:
            j = int(r["candidate"])
        else:
            continue
        assert i > j
        refs.add(Ref(i,j,part,r["printed"],r["source"]))
    assert set(r.pair for r in refs) == graph | ({(98,26)} if guess else set())
    return sorted(refs)


def triple(paths):
    return {(a.src,a.dest,b.dest) for a,b in paths}


def stats(refs, detail=False):
    by_entry = defaultdict(list)
    for a in refs:
        by_entry[a.src].append(a)
    paths = [(a,b) for a in refs for b in by_entry[a.dest]]
    pairs = triple(paths)
    print("Cross references", len(refs), "notice pairs", len({a.pair for a in refs}),
          "two-step row pairs", len(paths), "two-step routes", len(pairs))
    for which,p in [("all",pairs), ("from 98",[r for r in pairs if r[0]==98])]:
        hands = [r for r in p if r[1] in HANDS]
        through = [r for r in hands if r[2]==59]
        print(which, len(p), "terminals", len({r[2] for r in p}),
              "through a hand",len(hands), "to 59",sum(r[2]==59 for r in p),
              "both",len(through), sorted(through))
    if detail:
        print("Via 98 → 26", sorted(r for r in pairs if r[:2]==(98,26)))
        print("Paths via the first-step dates on 98",
              sorted(Counter(r[1] for r in pairs if r[0]==98).items()))
        print("Hands", sorted(HANDS), "also mentioning Kurtz", sorted(KURTZ_ON_HAND))
        print("Outgoing from hand and destination year")
        for i in sorted(HANDS):
            print(i, [a.ink for a in by_entry[i]])
        print("9/20/00 markers", [(r.src,r.ink,LEVEL[r.src]) for r in refs if r.dest==59])
    full = [a for a in refs if len(a.year)==4]
    eligible = [(a,b) for a,b in paths if len(a.year)==4]
    print("Four-digit first references", len(full), len({a.pair for a in full}),
          "with another step",len({a for a,b in eligible}),len({a.pair for a,b in eligible}),
          "row pairs and routes", len(eligible), len(triple(eligible)))
    for k,name in enumerate(("first","middle","last")):
        hits = [(a,b) for a,b in eligible if a.year[k:k+2]==b.year[-2:]]
        # A unique next destination can still be printed on more than one sheet.
        targets = defaultdict(set)
        for a,b in hits:
            targets[a.pair].add(b.dest)
        print(name,"row pairs",len(hits),"routes",len(triple(hits)),
              "first marks",len({a for a,b in hits}),"first links",len(targets),
              "one target", sum(len(t)==1 for t in targets.values()),
              "first destinations",len({j for i,j in targets}),
              "last destinations",Counter(b.dest for a,b in hits).most_common())
        if k==1:
            print("Via hands",sorted(r for r in triple(hits) if r[1] in HANDS))
            print("Second dates printed with a two-digit year",
                  sorted(triple([(a,b) for a,b in hits if len(b.year)==2])))
            if detail:
                for i in sorted({a.dest for a in full}):
                    x=[a for a in full if a.dest==i]
                    s=[b.ink for b in by_entry[i] if b.year[-2:]==x[0].year[1:3]]
                    if s: print("From", [a.src for a in x],"via", i,x[0].year,"second",s)
    return eligible


def table(out, eligible):
    with out.open("w", encoding="utf8", newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(("from","via","to","first_sheet","first_date","next_sheet","next_date",
                    "first_two","middle_two","last_two","via_hand","source","next_source"))
        for a,b in eligible:
            w.writerow((a.src,a.dest,b.dest,a.sheet,a.ink,b.sheet,b.ink,
                        *(int(b.year[-2:]==a.year[k:k+2]) for k in range(3)),
                        int(a.dest in HANDS),a.link,b.link))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    dates, rows=ledger()
    main_refs = inventory(rows)
    assert len(dates)==127 and {a.src for a in main_refs if a.dest==59}==LEVEL.keys()
    print("Four-digit years in ledger including other roles",
          sum(bool(re.search(r"[0-9]{4}$",r["printed"])) for r in rows))
    eligible=stats(main_refs, True)
    if args.out:
        table(args.out,eligible)
    print("Require exact index match")
    stats(inventory(rows, ("index",)))
    print("Grant 9/7/89 → 9/27/89")
    stats(inventory(rows,guess=True), True)


if __name__=="__main__":
    main()
