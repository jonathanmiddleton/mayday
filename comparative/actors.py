"""Compare labels in the working cast on the same pairs as score.py (Python 3.10+)."""

import argparse
import hashlib
from collections import Counter
from itertools import groupby
from pathlib import Path

from score import HERE, block, load, pairs, read_tsv, summary

CAST = HERE.parent / "evidence" / "cast.tsv"
SHA = "231f406c10d7576e196814f45bf29171b402f4500621140886a0500d8d6b1e5c"
FIELDS = ("action", "citation_or_picture", "opposition")
TRIO = {"Chemnitz", "Ireton", "Jenny Geddes"}


def get_cast(path):
    """Preserve the other reader's exact label boundaries, including collectives."""
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        print("Cast changed. For the figures reported, supply --cast from d3a3a8e.")
    rows = {int(r["entry"]): r for r in read_tsv(path) if r["status"] == "main"}
    if list(rows) != [i for i in range(1, 130) if i not in (17, 33)]:
        raise ValueError("Use the 127 main entries in the study snapshot")
    return rows


def labels(rows, fields=FIELDS[:1]):
    return {i: {s.strip() for f in fields for s in r[f].split(" | ") if s.strip()}
            for i, r in rows.items()}


def runs(sets, name):
    """Maximal runs in catalogue order. A run spanning a gap in years stays one run."""
    return [list(group) for seen, group in groupby(sets, key=lambda i: name in sets[i]) if seen]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cast", type=Path, default=CAST)
    args = parser.parse_args()
    dates, marks = load(HERE / "observations.tsv", HERE.parent / "evidence/sources.tsv")
    rows = get_cast(args.cast)
    if any(rows[i]["date"] != day.isoformat() for i, day in dates.items()):
        raise ValueError("Check the cast dates")
    a = labels(rows)
    cases = [p for p in pairs(dates) if isinstance(p.scores(marks), tuple)]
    print("Entry A B  action scores     shared with A / shared with B")
    for p in cases:
        i, u, v = p.target, p.annual, p.previous
        val = p.scores(a)
        value = " ".join(f"{str(x):>6}" for x in val) if isinstance(val, tuple) else val
        shared = [" + ".join(sorted(a[i] & a[z])) or "—" for z in (u, v)]
        print(f"{i:3} {u:3} {v:3} {value:15} {' / '.join(shared)}")
    freq = Counter(s for group in a.values() for s in group)
    frequent = {s for s, n in freq.items() if n >= 20}
    print("Action labels", len(freq), "in ≥20 notices", sorted(frequent))
    print("Scope               block         n   A  B  =      mean A   mean B   A minus B")
    for name, dataset, drop, skip in (
        ("Action", a, (), set()),
        ("Omit 40 and 50", a, (), {40, 50}),
        ("Drop Ridley", a, {"Ridley"}, set()),
        ("Drop frequent", a, frequent, set()),
        ("All three columns", labels(rows, FIELDS), (), set()),
    ):
        for group in ("interleaved", "forward", "all"):
            scores = [p.scores(dataset, drop) for p in cases
                      if (group == "all" or group == block(dates[p.target])) and p.target not in skip]
            print(f"{name:20}{group:13}{summary(scores)}")
    print("Ireton", runs(a, "Ireton"))
    print("All three", [i for i in a if TRIO <= a[i]])
    print("Other labels with any run of at least four, longest first")
    for length, name, rr in sorted(((max(map(len, runs(a, s))), s, runs(a, s))
                                    for s in freq if s != "Ireton"), reverse=True):
        if length >= 4:
            print(name, [g for g in rr if len(g) >= 4])
    print("Entries with Ridley but no Latimer or vice versa",
          [i for i in a if ("Latimer" in a[i]) != ("Ridley" in a[i])])


if __name__ == "__main__":
    main()
