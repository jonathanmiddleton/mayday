"""How often can earlier dates lead back to the April 1988 page?

From the repository root use python3 comparative/paths.py. The arrows here
represent earlier printed references, not the order drawn on the December
2015 page. Only main notices and the 380 links in returns.py enter the counts.
"""

from collections import Counter, defaultdict
from returns import ledger, links


def paths(sources, edges, length):
    """Follow exactly length distinct backward steps. A route is a tuple of IDs."""
    routes = [(s,) for s in sources]
    for _ in range(length):
        routes = [p + (j,) for p in routes for j in sorted(edges.get(p[-1], ()))]
    return routes


def main():
    dates, data = ledger()
    edges = defaultdict(set)
    for i, j in links(data):
        edges[i].add(j)
    assert sum(map(len, edges.values())) == 380
    assert edges[98] == {4, 25, 36, 71, 94, 96}
    print("The six matched first stops in the 2015 diagram and their references")
    for i in sorted(edges[98]):
        print(i, sorted(edges[i]))
    print("From entry 98")
    for h in range(1, 5):
        walk = paths([98], edges, h)
        freq = Counter(p[-1] for p in walk)
        print(h, "steps", len(walk), "paths", len(freq), "endpoints",
              "most common", sorted(freq.items(), key=lambda p: (-p[1], p[0]))[:5])
        if h <= 3:
            for p in walk:
                if p[-1] == 20:
                    print("  ", p)
    print("Numbers of distinct starting notices, not paths")
    print("range   steps   eligible   reach 20   via 29   reach 25   reach 29")
    for start in (21, 98):
        for h in range(1, 5):
            routes = paths([i for i in dates if i >= start], edges, h)

            def origins(end=()):
                return len({p[0] for p in routes if not end or p[-len(end):] == end})

            print(f"{start:3}–129 {h:5} {origins():10} {origins((20,)):10} "
                  f"{origins((29, 20)):8} {origins((25,)):10} {origins((29,)):10}")
            if start == 98 and h == 3:
                ends = {p[0] for p in routes if p[-1] == 20}
                print("  No route to 20", sorted({p[0] for p in routes} - ends))
                print("  No route of this length", sorted({i for i in dates if i >= start}
                                                            - {p[0] for p in routes}))


if __name__ == "__main__":
    main()
