"""Repeat the tests in chapters/emblem-study.md using only the public tables.

Python 3.10+, standard library. Optional --matches accepts a sensitivity run.
Never infer a direct match from a match to an intermediate picture.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
from itertools import combinations, product
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "evidence"


def rows(file):
    with file.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def pair(a, b):
    return (a, b) if a < b else (b, a)


def number(mark):
    q = mark.split(".")[0]
    return int(q) if q.isdigit() else q


INVENTORY = {row["mark"]: row for row in rows(DATA / "emblems.tsv")}
CAL = {int(r["entry"]): r for r in rows(DATA / "calendar.tsv") if r["status"] == "main"}
ORDER = list(CAL)
POS = {v: i for i, v in enumerate(ORDER)}
LINKS = {(int(r["entry"]), int(r["candidate"])) for r in
         rows(ROOT / "comparative" / "references.tsv")
         if r["role"] in {"A", "C", "K"} and r["basis"] in {"index", "occasion", "variant"}
         and int(r["entry"]) > int(r["candidate"])}
assert len(LINKS) == 380 and len(CAL) == 127 and len(INVENTORY) == 186


def drawings(embedded=False, paper=True, supplements=False):
    """By notice. H is an alternative view. 25 has only that view."""
    tags = defaultdict(list)
    for k, r in INVENTORY.items():
        i = number(k)
        if i not in CAL and not supplements:
            continue
        if (r["use"] == "free" or k == "25.1H" or
                (embedded and r["use"] in ("clip", "label")) or
                (r["use"] == "paper" and paper and (i != 83 or embedded))):
            tags[i].append(k)
    return dict(tags)


def hairs(d):
    return {i: {int(INVENTORY[k]["hairs"]) for k in ks if INVENTORY[k]["hairs"] != "?"}
            for i, ks in d.items()}


def measured(path, low=False):
    m = {}
    for r in rows(path):
        k = pair(r["later"], r["earlier"])
        assert k not in m and all(a in INVENTORY for a in k)
        fields = ("sides", "inside_from_sides") if low else ("rim", "inside")
        m[k] = min(float(r[f]) for f in fields)
    return m


def direct(m, limit=.90):
    # The published score table is sparse from .84 upward in either fit.
    assert limit >= .84
    return lambda a, b: m.get(pair(a, b), -1.) >= limit


def cases(d, test):
    """All ordered, comparable pairs. Record 1 for any match, 0 for none."""
    keep = [i for i in ORDER if d.get(i)]
    return {(i, j): int(any(test(a, b) for a, b in product(d[i], d[j])))
            for j, i in combinations(keep, 2)}


def score(y, start=1, stop=130, omit=(), radius=4, same_season=False):
    """An equal weight for each link with at least one usable alternative."""
    available = sorted((i, j) for i, j in LINKS & y.keys() if start <= i < stop and i not in omit)
    hit = [(i, j) for i, j in available if y[i, j]]
    comparisons = []
    for i, j in available:
        lo = max(0, POS[j] - radius)
        hi = min(POS[i], POS[j] + radius + 1)
        others = [y[i, k] for k in ORDER[lo:hi]
                  if (i, k) in y and (i, k) not in LINKS
                  and (not same_season or season(k) == season(j))]
        if others:
            comparisons.append((y[i, j], mean(others)))
    return (f"{len(hit)}/{len(available)}   paired {sum(q for q, _ in comparisons)}/"
            f"{len(comparisons)} vs {sum(x for _, x in comparisons):.2f}", hit)


def season(i):
    r = CAL[i]
    m = int(r["source_date"][5:7])
    if r["spring_window"] == "1":
        return "spring"
    return {6: "June", 12: "December"}.get(m, "other")


def distinct_pairs(d, test):
    """Two unlike pictures on each side. One match per picture across packets."""
    multi = {i: a for i, a in d.items() if len(a) >= 2}
    hits = []
    for j, i in combinations(multi, 2):
        links = [(a, b) for a, b in product(multi[j], multi[i]) if test(a, b)]
        for (a, b), (c, e) in combinations(links, 2):
            if a != c and b != e and not test(a, c) and not test(b, e):
                hits.append((j, i, a, b, c, e))
                break
    return len(multi), hits


def two_issues(d, test):
    """A later packet uses two different faces from a pair of consecutive main issues.

    Use a single view of each drawing and accept either order in the packet.
    Count a main-issue pair once for each later packet that passes.
    """
    dates = {k: INVENTORY[ks[0]]["date"] for k, ks in d.items()}
    trials = 0
    hits = []
    for k, drawing in d.items():
        if len(drawing) < 2:
            continue
        for i, j in zip(ORDER, ORDER[1:]):
            if i not in d or j not in d or dates[j] >= dates[k]:
                continue
            trials += 1
            for a, b, c, e in product(d[i], d[j], drawing, drawing):
                if (c != e and test(a, c) and test(b, e)
                        and not test(a, b) and not test(c, e)):
                    hits.append((k, i, j, a, c, b, e))
                    break
    return trials, hits


def separation(y, start=70):
    """Distance in main entries, including those which lack a usable drawing."""
    later = [(i, j, v) for (i, j), v in y.items() if j >= start]
    for radius in (1, 3, 8, len(ORDER)):
        values = [v for i, j, v in later if POS[i] - POS[j] <= radius]
        print("within", radius, sum(values), "of", len(values))
    print("over 8", [(i, j) for i, j, v in later if v and POS[i] - POS[j] > 8])


def neighboring_issues(y, start=70):
    """Move either endpoint one issue before or after. Include shorter and older cases."""
    for later, earlier in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)]:
        shifts = {}
        for i, j in sorted(LINKS):
            a, b = POS[i] + later, POS[j] + earlier
            if i >= start and 0 <= b < a < len(ORDER):
                pair_at_offset = (ORDER[a], ORDER[b])
                if pair_at_offset in y:
                    shifts[i, j] = pair_at_offset
        print("offset", later, earlier, len(shifts), "comparable",
              [(original, shifted) for original, shifted in shifts.items() if y[shifted]])


def summary(m, low):
    print("\nFIT", "sides and chin" if low else "full rim")
    pos = [(k, k[:-1]) for k in INVENTORY if k.endswith("H") and k[:-1] in INVENTORY]
    for t in [.85, .90, .95]:
        test = direct(m, t)
        print("cut", t, "recaptured", sum(test(*a) for a in pos), "of", len(pos))
        if t == .90:
            print("missed", [k for k, b in pos if not test(k, b)])
        diffs = [(a, b) for (a, b), v in m.items() if v >= t
                 and "?" not in (INVENTORY[a]["hairs"], INVENTORY[b]["hairs"])
                 and INVENTORY[a]["hairs"] != INVENTORY[b]["hairs"]]
        print("unlike counts", len(diffs), diffs[:10])
        for embedded in [False, True]:
            d = drawings(embedded=embedded)
            y = cases(d, test)
            late, links = score(y, 70)
            print("with embedded" if embedded else "free", score(y)[0], "late", late, links)
            n, two = distinct_pairs(drawings(embedded, paper=False, supplements=True), test)
            print(n, "multi", two)
            if not embedded:
                print("consecutive sources", two_issues(drawings(False, False, True), test))
            if t == .90 and not embedded and not low:
                print("late without 109", score(y, 70, omit=(109,))[0])
                print("late, single scan", score(cases(drawings(paper=False), test), 70)[0])
                print("early", score(y, stop=70)[0])
                print("adjacent", adjacent(y))
                separation(y)
                neighboring_issues(y)
                for w in [2, 8]:
                    print("radius", w, score(y, radius=w)[0], score(y, start=70, radius=w)[0])
                print("other 2016 matches", [(i, j) for (i, j), v in y.items()
                       if 99 in (i, j) and v])
                print("adjacency matches since 70", sorted((i,j) for (i,j),v in y.items()
                      if v and i >= 70 and POS[i]-POS[j]==1))


def adjacent(y):
    def part(lo, hi):
        a = [q for (i, j), q in y.items() if lo <= j < i < hi and POS[i] - POS[j] == 1]
        return f"{sum(a)}/{len(a)}"
    return part(3, 11), part(11, 52), part(52, 70), part(70, 130)


def numeric():
    d = drawings(paper=False)
    h = hairs(d)
    unique = {i: next(iter(v)) for i, v in h.items() if len(v) == 1}
    print("boxes", Counter(r["use"] for r in INVENTORY.values()))
    print("eligible", len(d), len([i for i in d if h[i]]), len(unique))
    print("no box", [i for i in ORDER if i not in d], "multiple", {i: v for i, v in h.items() if len(v) > 1})
    print("between the runs of fives", Counter(unique[i] for i in unique if 52 <= i < 99))
    print("including embedded fives", [i for i, v in hairs(drawings(True)).items()
                                        if 51 <= i <= 101 and 5 in v])
    for kind, source in [("hair", h), ("unambiguous", {i: {q} for i, q in unique.items()})]:
        y = cases(source, lambda a, b: a == b)
        print(kind, "adjacent", adjacent(y))
        for k in (1, 70):
            for w in [2, 4, 8]:
                print(kind, k, w, score(y, k, radius=w)[0])
            print("season-matched", score(y, k, radius=8, same_season=True)[0])
        print("early", score(y, stop=70)[0])
    pages = Counter(int(r["entry"]) for r in rows(DATA / "sources.tsv") if r["status"] == "main")
    names = {int(r["entry"]): {x for f in ["action", "citation_or_picture"] for x in r[f].split(" | ") if x}
             for r in rows(DATA / "cast.tsv") if r["status"] == "main"}
    counts = Counter(i for i, _ in LINKS)
    four = {"Cromwell", "Calvin", "Gustavus Adolphus", "Luther"}
    for lo, hi in ((11, 52), (52, 70), (70, 130)):
        pool = [i for i in unique if lo <= i < hi]
        print("run", lo, hi, len(pool), Counter(unique[i] for i in pool))
        for caption, f in (("pages", lambda i: pages[i]), ("dates", lambda i: counts[i]),
                           ("Four", lambda i: len(names[i] & four))):
            right = [i for i in pool if unique[i] == f(i)]
            expected = sum(mean(f(i) == unique[j] for j in pool) for i in pool)
            print(caption, len(right), right, "vs", round(expected, 2))
        if lo == 70:
            for label in ("spring", "June", "December", "other"):
                print(label, Counter(unique[i] for i in pool if season(i) == label))
            for who in sorted(four):
                q = [unique[i] for i in pool if who in names[i]]
                print(who, len(q), Counter(q))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matches", type=Path, default=DATA / "emblem-matches.tsv")
    args = parser.parse_args()
    numeric()
    for low in (False, True):
        summary(measured(args.matches, low), low)
