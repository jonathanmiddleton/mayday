"""Check the roster of 58 and compare permutations of its labels. Python 3.10+."""
from collections import Counter
from itertools import product
from math import comb, factorial
from fractions import Fraction

from returns import HERE, ledger, read_tsv


def records():
    _, dates = ledger()
    pointers = [p for p in dates if p["entry"] == "58" and p["locator"].startswith("Roster ")]
    rows = read_tsv(HERE / "roster.tsv")
    lines = list(range(1, 19))
    if [int(r["line"]) for r in rows] != lines:
        raise ValueError("Expected the eighteen rows in order")
    seen = {}
    runs = []
    previous = ""
    for k, r, p in zip(lines, rows, pointers, strict=True):
        sheet = p["candidate"] + (".2" if p["candidate"] == "41" else ".1")
        if (r["sheet"] != sheet or r["source"] != p["candidate_source"]
                or r["printed"] != p["printed"] or not r["locator"]
                or p["locator"].split(".")[0] != f"Roster {k}, {r['label']}"):
            raise ValueError(f"Check line {k} against references.tsv")
        visible = [int(x) for x in r["seen_lines"].split() if x != "-"]
        if visible != sorted(set(visible) & set(lines)):
            raise ValueError(f"Check name list on line {k}")
        seen[k] = set(visible)
        if not runs or p["iso"] < previous:
            runs.append([])
        runs[-1].append(k)
        previous = p["iso"]
    return seen, runs, sorted(lines, key=lambda i: pointers[i-1]["iso"])


def distribution(seen, group):
    """Count permutations by matches to the printed names on a fixed set of pages.

    Count ways to select k matching pairs with no reused name or page. Each
    selection leaves (n-k)! ways to pair the rest, counting permutations with
    j matches C(j,k) times. Subtract the known larger counts in reverse order.
    """
    n = len(group)
    states = Counter({0: 1})
    for page in group:
        nxt = states.copy()
        options = [1 << j for j, name in enumerate(group) if name in seen[page]]
        for mask, count in states.items():
            for bit in options:
                if not (mask & bit):
                    nxt[mask | bit] += count
        states = nxt
    choices = Counter()
    for mask, count in states.items():
        choices[mask.bit_count()] += count
    ways = {}
    for k in range(n, -1, -1):
        ways[k] = choices[k] * factorial(n-k) - sum(
            comb(j, k) * ways[j] for j in range(k+1, n+1))
    assert all(w >= 0 for w in ways.values()) and sum(ways.values()) == factorial(n)
    mean = sum(len(seen[k].intersection(group)) for k in group)
    assert n * sum(k * v for k, v in ways.items()) == mean * factorial(n)
    return ways


def combine(a, b):
    out = Counter()
    for (i, u), (j, v) in product(a.items(), b.items()):
        out[i+j] += u*v
    return out


def show(title, seen, groups):
    observed = sum(k in seen[k] for g in groups for k in g)
    counts = {0: 1}
    for g in groups:
        counts = combine(counts, distribution(seen, g))
    n = sum(counts.values())
    mean = Fraction(sum(k*v for k, v in counts.items()), n)
    at_least = sum(v for k, v in counts.items() if k >= observed)
    print(title, "observed", observed, "expected", round(float(mean), 4),
          "maximum", max(k for k in counts if counts[k]), "at least observed",
          f"{at_least}/{n} ({at_least/n:.5f})")


def study(seen, runs, chronological):
    print("Column numbers and row numbers both use the order in 58.")
    print("   123456789012345678")
    for k, names in seen.items():
        print(f"{k:2d}", "".join(("X" if k == j else "+") if j in names else
                                  ("o" if k == j else ".") for j in seen))
    print("Matches", [k for k in seen if k in seen[k]], "runs", runs)
    for title, omit in (("All", set()), ("No clipped copy or variant", {4, 5}),
                        ("Only pages naming someone", {k for k in seen if not seen[k]})):
        groups = [[k for k in g if k not in omit] for g in runs]
        indices = [k for g in groups for k in g]
        show(title, seen, [indices])
        show(title + ", within runs", seen, [g for g in groups if g])
    # Nearby dates have a more similar pool of names. Keep these groups
    # together as a sensitivity check on the unrestricted comparison.
    print("In chronological order", chronological)
    for size in (9, 6, 3, 2):
        groups = [chronological[k:k+size] for k in range(0, len(chronological), size)]
        show(f"Consecutive blocks of {size} after sorting dates", seen, groups)
    print("Circular offsets, first value is the actual list")
    print([sum((k-1+d) % len(seen)+1 in seen[k] for k in seen) for d in range(len(seen))])


if __name__ == "__main__":
    study(*records())
