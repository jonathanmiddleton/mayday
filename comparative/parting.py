"""Compare the final three sheets of May 2022 to the archive, after scoring.

Python 3.10+. The default run needs only the standard library and repository
files. Sight readings, locations of pictures and letter contents are inputs.
No network access. The optional catalogues are title indexes only.
"""
from argparse import ArgumentParser
from collections import defaultdict
from datetime import date
from hashlib import sha256
from html import unescape
from itertools import combinations
from pathlib import Path
import re

from longitude import ROWS
from returns import ledger, links

FRAME = (49, 11, 42, 11)
GLOBE = {1, 62}.union(*ROWS)


def references():
    dates, rows = ledger()
    edges = links(rows)

    def parents(target):
        return {i for i, j in edges if j == target}

    # Each target is identified in parting.md. #115.12 shows several images.
    # Include all of their matching index numbers. Do not add a 1972 entry.
    base = parents(40) & parents(25)
    print("40 & 25", sorted(base))
    for item in (69, 72, 73, 84):
        s = parents(item)
        print(item, sorted(s), "also both", sorted(base & s))
    literal = {int(r["entry"]) for r in rows if r["iso"] == "1972-05-01"}
    print("1972 date, including uses after 2022", sorted(literal), "also both", sorted(base & literal))
    print("Pairwise matches for dated references alone")
    for i, j in combinations((40, 25, 69), 2):
        print(i, j, sorted(parents(i) & parents(j)))
    print("All references per hit (in ledger order)")
    for i in sorted(base & (parents(69) | parents(72) | parents(73) | parents(84) | literal)):
        print(i, [(r["part"], r["printed"], r["candidate"]) for r in rows
                  if int(r["entry"]) == i])
    ordered = tuple(int(r["candidate"]) for r in rows if r["entry"] == "87")
    assert ordered == (25, 69, 40)
    assert ordered[-1:] + ordered[:-1] == (40, 25, 69)
    assert len(edges) == 380
    print("All three ordered cyclically from last date", ordered[-1:] + ordered[:-1])
    print("Ages apart on 1 May", dates[40].year - dates[25].year,
          dates[69].year - dates[40].year, dates[69].year - dates[25].year)
    print("Index day span of the two clippings", (dates[73] - dates[72]).days)
    print("Index time to next ad in days from Boston postmark and Hance label",
          [(dates[87]-date(2009,m,d)).days for m, d in ((9, 9), (10, 2))])
    print("Oct 2 to reader dates", [(date(2009,m,d)-date(2009,10,2)).days
                                    for m,d in [(10,5),(10,13),(12,3)]])
    print("Neighbor intervals of 49 days",
          [(i, j) for i, j in zip(dates, list(dates)[1:])
           if (dates[j] - dates[i]).days == 49])
    print("Intervals between any two, from ANY two full edges or one")
    pairs = list(combinations(dates, 2))
    for gap in sorted(set(FRAME) | {sum(z) for z in combinations(FRAME, 2)}):
        print(gap, sum((dates[j] - dates[i]).days == gap for i, j in pairs),
              "of", len(pairs))
    assert GLOBE == set(range(1, 63))
    print("Perimeter", sum(FRAME), "sum of digit values",
          sum(i*k for i,k in enumerate(FRAME, 1)), "globe labels", len(GLOBE))


def catalogue(soh, harp):
    def key(text):
        return ' '.join(re.findall(r'[a-z0-9]+',
                                   unescape(re.sub(r'<[^>]*>', '', text)).casefold()))

    a, b = defaultdict(list), defaultdict(list)
    for path in (soh, harp):
        print(path.name, sha256(path.read_bytes()).hexdigest())
    for line in soh.read_text(encoding="utf-8").splitlines():
        if line.startswith('<tr><td>'):
            cells = re.findall(r'<td[^>]*>(.*?)</td>', line)
            assert len(cells) == 5
            a[key(cells[-1])].append(int(re.match(r'[0-9]+', cells[0])[0]))
    for line in harp.read_text(encoding="utf-8").splitlines():
        if line.startswith('<a id="p'):
            m = re.search(r'>(\d+)[tb]? (.*)</a>', line)
            b[key(m[2])].append(int(m[1]))
    assert '' not in a.keys() | b.keys()
    for book in (a, b):
        print("entries", sum(map(len,book.values())), "unique", len(book))
        print("hand", sorted(k for k in book if "hand" in k.split()))
        for p in [62, 113]:
            print(p, [k for k,v in book.items() if p in v])
    both = a.keys() & b.keys()
    pairs = sorted((i,j,k) for k in both for i in a[k] for j in b[k])
    print("Shared titles", len(both), "page pairs", len(pairs))
    totals = {sum(c) for n in range(1,5) for c in combinations(FRAME,n)}
    print("Edge subsets", sorted(totals))
    for x,y in [({sum(FRAME)}, {len(GLOBE)}), (totals, GLOBE)]:
        print("Same order", [r for r in pairs if r[0] in x and r[1] in y])
        print("Reversed", [r for r in pairs if r[0] in y and r[1] in x])


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--titles", nargs=2, type=Path, metavar=("SOUTHERN", "SACRED"))
    args = parser.parse_args()
    references()
    if args.titles:
        catalogue(*args.titles)
