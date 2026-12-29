"""Read the saved comparison in tracks.tsv. Standard library only.
Additional descriptive controls for two-phrases.md, chosen after inspection.
"""
from collections import Counter
from itertools import combinations
from statistics import median

from returns import direction, HERE, ledger
from score import read_tsv


def sites(name):
    counts = Counter()
    for row in read_tsv(HERE / (name + ".inputs.tsv")):
        i = int(row["sheet"].split(".")[0])
        counts[i] += max(0, int(row["words"]) - 2)
    return counts


def run():
    dates, _ = ledger()
    trials = set(combinations(dates, 2))
    rows = read_tsv(HERE / "tracks.tsv")
    linked = {(int(q["candidate"]), int(q["entry"])) for q in read_tsv(HERE / "references.tsv")
              if q["role"] in ("A", "C", "K") and direction(q) == "earlier"}
    print(len(trials), "pairs,", len(linked), "earlier-date links")
    for cap in ("2", "127"):
        current = [r for r in rows if r["n"] == "3" and r["cap"] == cap]
        def hits(section):
            return {(int(q["earlier"]), int(q["later"])) for q in current
                    if q[section + "_read_1"] != "-"}
        a, b = hits("first"), hits("second")
        for desc, pairs in (("both", a & b), ("either", a | b)):
            print(cap, desc, len(pairs), "dated", len(pairs & linked))
            if cap == "2":
                print(sorted(pairs & linked))
        if cap != "2":
            continue
        for name in ("tone", "reread"):
            n = sites(name)
            assert set(n) == set(dates)
            sizes = {(i, j): n[i] * n[j] for i, j in trials}
            key = (116, 119)
            subset = {p for p in trials if sizes[p] >= sizes[key]}
            print(name, "triple starts", n[116], n[119], "product", sizes[key])
            print("medians all/hit", median(sizes.values()), median(sizes[p] for p in a & b))
            print("at least as many opportunities", len(subset), "both", len(subset & a & b))
            for limit in (0, 10000, 100000):
                sub = {p for p in trials if sizes[p] >= limit}
                print(">=", limit, "all", len(sub), "dated", len(sub & linked),
                      "both", len(sub & a & b), "both dated", len(sub & a & b & linked))


if __name__ == "__main__":
    run()
