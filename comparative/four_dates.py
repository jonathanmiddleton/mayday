"""Context for four dates on the August 2020 sheet. No new link coding."""
from returns import MAIN, ledger, links


def compare(dates, rows, bases):
    directed = links(rows, bases=bases)
    earlier = {i: {b for a, b in directed if i == a} for i in dates}
    print("Ledger categories:", bases)
    for j in (58, 59, 64):
        print("Cite", j, [i for i in dates if j in earlier[i]])
    for targets in ({58, 59}, {54, 58, 59}, {54, 58, 59, 64}):
        print("Cite all of", sorted(targets), [i for i in dates if targets <= earlier[i]])
    print("Common to 58 & 59:", sorted(earlier[58] & earlier[59]))
    print("Notices with four earlier targets and links within each group")
    for i, targets in earlier.items():
        if len(targets) == 4:
            inside = sorted((a, b) for a, b in directed if a in targets and b in targets)
            print(i, sorted(targets), len(inside), inside)


if __name__ == "__main__":
    dates, rows = ledger()
    for bases in (MAIN, ("index",)):
        compare(dates, rows, bases)
