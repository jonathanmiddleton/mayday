"""Date-link controls for trustee.md. Run with Python 3.10+ in this repository.

Use only the 127 main notices and the existing human readings of their dates.
The sets below are transcriptions from trustee.md, not an OCR search.
Neither the cases nor the comparisons were specified ahead of the study.
"""
from collections import Counter, defaultdict
from itertools import combinations

from returns import ledger, links


BRASHER = {14, 15, 23, 40, 43, 52, 59, 124, 127}
SLICE = {15, 25, 29, 60}
DEPARTURE = {59, 124}  # cleared Hampton Roads


def main():
    dates, rows = ledger()
    q = links(rows)
    earlier = {i: {j for x, j in q if x == i} for i in dates}
    follows = dict(zip(dates, list(dates)[1:]))
    for i in sorted(BRASHER):
        print(i, "earlier", sorted(earlier[i]), "other coin reports", sorted(earlier[i] & BRASHER))
    print("Headings are targets, not copied sentences")
    for key, threshold in ((SLICE, 3), (SLICE - {29}, 2), ({15}, 1), ({68}, 1),
                           ({15, 43}, 2), (BRASHER, 2)):
        print("At least", threshold, "of", sorted(key))
        for i, group in earlier.items():
            shared = group & key
            if len(shared) >= threshold:
                after = follows.get(i)
                print(" ", i, sorted(shared), "of", len(group), "next", after,
                      "*" if after in BRASHER else "-")
    origin = {i for i, after in follows.items() if after in DEPARTURE}
    print("Preceding reports", sorted(origin), "shared targets",
          sorted(set.intersection(*(earlier[i] for i in origin))))
    # All three-element subsets of distinct earlier dates linked by one notice.
    # Count how many subsets isolate the very same pair of preceding reports.
    triples = defaultdict(set)
    for i, group in earlier.items():
        for trio in combinations(sorted(group), 3):
            triples[trio].add(i)
    print("Triples", len(triples), "by number of citing reports",
          sorted(Counter(map(len, triples.values())).items()))
    print("Identical pair", [t for t, v in triples.items() if v == origin])
    print("Any 2+ coin reports immediately after",
          sorted(Counter(tuple(sorted(v)) for v in triples.values()
                         if len({follows.get(i) for i in v} & BRASHER) >= 2).items()))
    seen = {i: set() for i in dates}
    for row in rows:
        seen[int(row["entry"])].add(row["iso"])
    for key in ({"1972-05-01", "2008-05-01"},
                {"1972-05-01", "2008-05-01", "2002-12-04"}):
        print("All dates", sorted(key), [i for i, v in seen.items() if key <= v])


if __name__ == "__main__":
    main()
