"""Compare the positions in axes.tsv. Python 3.10+, no downloads.

L Luther, O Oliver Cromwell, C Calvin, G Gustavus Adolphus. In a spatial reading
start at top (cross, offset) or top left (corners, ring), and go clockwise.
The bank letters used at the end of the script are a different alphabet.
"""
import csv
from collections import Counter
from itertools import groupby

from score import HERE, read_tsv


def from_luther(order):
    start = order.index("L")
    return order[start:] + order[:start]


def summarize(label, sample):
    earlier = [r for r in sample if r["date"] < "2008-05-01"]
    print(label, len(sample), "of which", len(earlier), "earlier")
    for tag, transform in (("fixed", lambda s: s), ("rotate", from_luther),
                           ("allow both directions",
                            lambda s: min(from_luther(s), from_luther(s[::-1])))):
        orders = [transform(r["order"]) for r in sample]
        equal = [r["sheet"] for r in earlier if transform(r["order"]) == transform("LOCG")]
        print(tag, dict(sorted(Counter(orders).items())), "earlier matches", *equal)


def main():
    rows = read_tsv(HERE / "axes.tsv")
    obs = {f"{r['entry']}.{r['part']}": r for r in read_tsv(HERE / "observations.tsv")}
    if [r["sheet"] for r in rows] != [k for k, r in obs.items() if "F" in r["codes"]]:
        raise ValueError("Read the original set of sheets with the F mark")
    for row in rows:
        ref = obs[row["sheet"]]
        if (row["date"] != ref["date"] or row["source"] != ref["source"]
                or sorted(row["order"]) != list("CGLO")):
            raise ValueError(row)
    # Independent transcription and codebook in evidence/four.csv. The compass
    # can start at Cromwell (at upper left) or Luther (after that clockwise).
    with (HERE.parent / "evidence/four.csv").open(encoding="utf-8", newline="") as f:
        peer = {f"{r['entry']}.{r['page']}": r["order"] for r in csv.DictReader(f)}
    for row in rows:
        expected = from_luther(row["order"]) if row["layout"] == "ring" else row["order"]
        if expected != peer.get(row["sheet"]):
            print("Recheck against four.csv", row["sheet"], expected, peer.get(row["sheet"]))
    print("Outside F in four.csv", sorted(peer.keys() - {r["sheet"] for r in rows}))
    print("All", len(rows), "sheets", dict(Counter(r["layout"] for r in rows)))
    cross = [r for r in rows if r["layout"] == "cross"]
    summarize("Cross", cross)
    summarize("Cross and offset", [r for r in rows if r["layout"] in {"cross", "offset"}])
    spatial = [r for r in rows if r["layout"] in {"cross", "corners", "offset", "ring"}]
    summarize("All spatial", spatial)
    print("Successive matches by order in crosses")
    for order, group in groupby(cross, key=lambda r: r["order"]):
        print(order, *(r["sheet"] for r in group))
    print("All sheets with Hotel mark",
          sum("H" in r["codes"] for r in obs.values()), "in",
          len({r["entry"] for r in obs.values() if "H" in r["codes"]}), "notices")
    print("Bank letters now. All twelve districts, clockwise, no lexical filter.")
    print("Gap  L-start  E-start + return  A-start")
    for bank in "ABCDEFGHIJKL":
        print(f" {bank}   LEA{bank}     EA{bank}LE             A{bank}LE")


if __name__ == "__main__":
    main()
