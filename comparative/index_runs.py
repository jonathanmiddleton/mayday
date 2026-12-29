"""Check the index orders, the 2000 roster alternatives and the later date lists.

Python 3.10+, no requests. For optional verification of the archival transcripts
put the raw linked index bodies in DIR/timestamp.html and add --html DIR.
"""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from html.parser import HTMLParser
from itertools import combinations, groupby, permutations
from math import comb
from pathlib import Path
from urllib.parse import urlsplit

from returns import HERE, INDEX, ledger, read_tsv


class Anchors(HTMLParser):
    """Dated discussion links in document order, including duplicate dates."""

    def __init__(self, names):
        super().__init__()
        self.names = names
        self.order = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            tail = urlsplit(dict(attrs).get("href") or "").path.split("/")[-1]
            if tail in self.names:
                self.order.append(self.names[tail])


def histories(cache=None):
    names = {r["discussion"].split("/")[-1]: int(r["entry"])
             for r in read_tsv(INDEX) if r["entry"].isdigit() and r["part"] == "1"}
    result = {}
    for r in read_tsv(HERE / "index-dates.tsv"):
        stamp = r["capture"]
        order = list(map(int, r["entries"].split()))
        assert len(set(order)) == len(order) and set(order) <= set(names.values())
        assert stamp + "id_/" in r["source"]
        if cache:
            b = (cache / (stamp + ".html")).read_bytes()
            if sha256(b).hexdigest() != r["sha256"]:
                raise ValueError(f"{stamp} body differs from the transcript source")
            parser = Anchors(names)
            parser.feed(b.decode("latin-1"))
            if parser.order != order:
                raise ValueError(f"{stamp} review the index order")
        result[stamp] = order
    return result


def series(data):
    """Earlier dated rows. Include the disputed 1988 item where printed."""
    d = defaultdict(list)
    for row in data:
        i = int(row["entry"])
        if row["candidate"].isdigit() and int(row["candidate"]) < i:
            d[i, int(row["part"])].append(int(row["candidate"]))
    return d


def take(rows, counts):
    result = []
    pool = list(rows)
    for n in counts:
        assert 1 <= n <= len(pool)
        result.append(pool.pop(n - 1))
        pool = pool[n - 1:] + pool[:n - 1]
    return tuple(result)


def possible(size, budget, shorten):
    """All positive counts with total absolute difference 'budget' from fours."""
    if size == 0:
        if not budget:
            yield ()
        return
    low = max(1, 4 - budget) if shorten else 4
    for n in range(low, 5 + budget):
        for rest in possible(size - 1, budget - abs(4 - n), shorten):
            yield (n,) + rest


def labels(group):
    rows = read_tsv(HERE / "roster.tsv")
    lookup = {int(r["sheet"].split(".")[0]): set(map(int, r["seen_lines"].split()))
              if r["seen_lines"] != "-" else set() for r in rows}
    return [i for i, page in enumerate(group, 1) if i in lookup[page]]


def check_2000(snap, dates, table):
    # The rows for 4/27/88 and 12/1/92 each cover two physical marks.
    left = table[:9]
    right = table[9:12] + [left[1]] + table[12:16] + [left[5]]
    triangle = table[16:18]
    roster = table[18:]
    assert triangle == [36, 44] and len(roster) == 18
    early, late = [snap[t] for t in ("20000308021225", "20000410175736")]
    for order in (early, late):
        assert len(order) == 48
        observed = [order.index(i) + 1 for i in right + left[::-1]]
        print("Right down, left up", observed, "matching",
              sum(x == y for x, y in zip(observed, [*range(1, 34, 4), *range(48, 7, -5)])))
    assert observed == [*range(1, 34, 4), *range(48, 7, -5)]
    unused = [i for i in late if i not in left + right]
    assert len(unused) == 32
    assert set(triangle).issubset(unused)
    assert len(set(table)) == 36
    counts = (4,) * 10 + (7, 4, 4, 4, 5, 4, 4, 4)
    assert take(unused, counts) == tuple(roster)
    assert len(labels(roster)) == 9
    print("Roster ranks", [late.index(i) + 1 for i in roster])
    print("Taking fourths unaltered", take(unused, (4,) * 18))
    mays = {i for i in late if i in dates and dates[i].month == 5}
    mays |= {20, 56}  # announced May Day, published in April
    assert len(mays) == 15
    print("Spring in margins, center triangles, roster, absent",
          *(sorted(mays.intersection(a)) for a in (left + right, triangle, roster)),
          sorted(mays - set(table)))
    print("Minimum extra counts, or total absolute change if shortening permitted")
    print("shorten budget cases avoid33 alsoAvoidTriangle 8+May 5run May11-15 maxMay")
    for shorten in (False, True):
        for change in range(5):
            c = Counter()
            for tail in possible(8, change, shorten):
                if tail[0] == 4:
                    continue   # would choose the second 12/5/90
                v = take(unused, (4,) * 10 + tail)
                c["tested"] += 1
                if 33 in v:
                    continue
                c["unique"] += 1
                if set(triangle).intersection(v):
                    continue
                c["ok"] += 1
                spring = [i in mays for i in v]
                run = max(sum(g) for hit, g in groupby(spring) if hit)
                c["many"] += sum(spring) >= 8
                c["five"] += run >= 5
                c["11"] += all(spring[10:15])
                c["peak"] = max(c["peak"], sum(spring))
                if not shorten and sum(spring) >= 8:
                    print("  8+", tail, v[10:], "visible labels", labels(v))
                if shorten and change == 2 and sum(spring) == 9:
                    print("  all nine", tail, v[10:])
            print(shorten, change, *(c[k] for k in ("tested", "unique", "ok", "many", "five", "11", "peak")))


def progressions(ranks):
    """Maximal equally spaced sets, positive step, no skipping or wrapping."""
    s = set(ranks)
    for a, b in combinations(sorted(s), 2):
        d = b - a
        if a - d in s:
            continue
        run = [a, b]
        while run[-1] + d in s:
            run.append(run[-1] + d)
        yield tuple(run)


def expected(n, k, width):
    starts = sum(n - (width - 1) * d for d in range(1, (n - 1) // (width - 1) + 1))
    return starts * comb(k, width) / comb(n, width)


def later(snap, dates, sheets):
    # Extra comparisons. One supplement, one shorter four-person assignment.
    tests = {k: v for k, v in sheets.items() if k[0] > 58 and len(v) >= 6}
    assert len(tests) == 17
    tests[125, 8] = sheets[125, 8]
    jobs = [(dates[i].strftime("%Y%m%d"), f"{i}.{p}", ids) for (i, p), ids in tests.items()]
    jobs.append(("20221203", "S2.18", [9, 11, 21, 30, 37, 46]))
    for when, label, ids in sorted(jobs):
        t = max(s for s in snap if s[:8] < when)
        rows = snap[t]
        if not set(ids) <= set(rows):
            raise ValueError(f"Unavailable source for {label} in {t}")
        ranks = [rows.index(i) + 1 for i in ids]
        paths = list(progressions(ranks))
        longest = max(map(len, paths))
        alt = [rows.index(33 if i == 32 else i) + 1 for i in ids]
        second = max(map(len, progressions(alt)))
        # All earlier captures which have every target, allowing either Dec 5.
        for s, order in snap.items():
            if s > t or not set(ids) <= set(order):
                continue
            for dup in (32, 33):
                seq = [order.index(dup if i == 32 else i) + 1 for i in ids]
                assert max(map(len, progressions(seq))) <= longest
        assert max(map(len, progressions(ids))) <= 4
        yield label, t, len(rows), ranks, longest, second


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--html", type=Path)
    snap = histories(p.parse_args().html)
    dates, data = ledger()
    d = series(data)
    assert all(len(set(v)) == len(v) for v in d.values())
    check_2000(snap, dates, d[58, 1])
    margins = set(d[58, 1][:16])
    print("Sheets citing both eighth positions",
          [k for k, v in d.items() if {38, 52} <= set(v)])
    print("Three or more retentions from the two margins")
    for k, v in d.items():
        if k[0] > 58 and len(margins.intersection(v)) >= 3:
            print(k, len(v), [i for i in v if i in margins])
    assert set(d[61, 1][:5]) <= margins and set(d[62, 1]) <= margins
    print("Later sets, longest runs under each choice of 12/5/90")
    for label, stamp, n, ranks, first, second in later(snap, dates, d):
        print(label, stamp, n, ranks, first, second)
        if label == "76.1":
            for k in (13, 17):
                print("  runs of 4+", k, [r for r in progressions(ranks[:k]) if len(r) >= 4],
                      "expected groups of four", round(expected(n, k, 4), 3))
    # Printed order, skipping Milton at position 6, who has no level assigned.
    a = (3, 4, 2, 1)
    b = (4, 3, 1, 2)
    assert tuple(a.index(i) + 1 for i in range(1, 5)) == b
    all_blocks = list(permutations(range(1, 5)))
    print("Inverse to first legend", b, "choices of second block", len(all_blocks))
    for i, annotations in {
        82: (2, 1, 3, 2, 3, 1, 3, 2),  # Left list, without the separate footer use.
        100: (2, 1, 3, 2, 1, 3, 3, 1),
        101: (2, 3, 2, 3, 2, 4, 3, 1),
        116: (2, 4, 1, 4, 3, 1, 3, 2),  # Sheets 1, 2 and 7 together.
        121: a + b,
    }.items():
        assert len([r for r in data if int(r["entry"]) == i and r["candidate"].isdigit()
                    and int(r["candidate"]) < i]) == len(annotations)
        print("Levels, each twice?", i, Counter(annotations) == Counter((1, 2, 3, 4) * 2))
    shared = set(d[121, 1]) & set(d[123, 4])
    assert shared == {13, 111}
    print("Shared by 121.1 and 123.4, changing level", sorted(shared))


if __name__ == "__main__":
    main()
