"""Small graph checks for the June 2025 illustration. No non-standard packages.

Use --write to create evidence/petersen.tsv, --check to verify it.
Colors are ordinary labels. The ten vertex names refer to the two printed cycles.
"""
import argparse
from collections import Counter
from itertools import permutations, product
from math import factorial
from pathlib import Path

from check_graph import (pentagon, pentagram, petersen, spokes, matchings,
                         remaining_cycles, count_colors, undirected)

REPORT = Path(__file__).resolve().parents[1] / "evidence" / "petersen.tsv"


def signature(colors):
    """Ignore names of colors by naming each at its first appearance."""
    used = {}
    return tuple(used.setdefault(c, len(used) + 1) for c in colors)


def proper(edges, limit):
    """One representative per color renaming. Edges come in the order supplied."""
    incident = {node: set() for e in edges for node in e}
    row = []

    def step(i, largest):
        if i == len(edges):
            yield tuple(row)
            return
        a, b = edges[i]
        for c in range(1, min(limit, largest + 1) + 1):
            if c in incident[a] or c in incident[b]:
                continue
            row.append(c)
            incident[a].add(c)
            incident[b].add(c)
            yield from step(i+1, max(c, largest))
            row.pop()
            incident[a].remove(c)
            incident[b].remove(c)
    yield from step(0, 0)


def isomorphisms(src, dst):
    """Build all adjacency-preserving permutations by extending one point at a time."""
    def graph(edges):
        return {v:{w for e in edges if v in e for w in e if w != v}
                for v in sorted(set(sum(edges, ())))}
    left, right = graph(src), graph(dst)
    partial = {}

    def extend():
        if len(partial) == len(left):
            yield partial.copy()
            return
        a = max((v for v in left if v not in partial),
                key=lambda v: len(left[v].intersection(partial)))
        for b in right:
            if b in partial.values() or len(left[a]) != len(right[b]):
                continue
            if all((u in left[a]) == (partial[u] in right[b]) for u in partial):
                partial[a] = b
                yield from extend()
                del partial[a]
    yield from extend()


def edge_perms(edges, autos):
    pos = {frozenset(pair): i for i, pair in enumerate(edges)}
    return [tuple(pos[frozenset((m[v], m[w]))] for v, w in edges) for m in autos]


def orbits(colors, perms):
    todo = set(colors)
    sizes = Counter()
    reps = []
    while todo:
        candidate = min(todo)
        orbit = {signature(candidate[i] for i in p) for p in perms}
        assert orbit <= todo
        reps.append((candidate, len(orbit)))
        sizes[len(orbit)] += 1
        todo.difference_update(orbit)
    assert sum(k*v for k,v in sizes.items()) == len(colors)
    return sorted(reps), sizes


def class_tests():
    """Verify the manual's controls. Vary only the five edges between the cycles."""
    types = []
    class2 = 0
    for perm in permutations('12345'):
        cross = [('B'+str(i),'R'+j) for i,j in enumerate(perm,1)]
        edges = pentagon + pentagram + cross
        assert len(undirected(edges)) == 15
        # In a cubic graph, a color in any proper three-coloring is a perfect
        # matching. The other two colors alternate on each complementary cycle.
        three = any(all(m % 2 == 0 for m in remaining_cycles(edges, pick))
                    for pick in matchings(edges))
        for spec in types:
            if next(isomorphisms(edges, spec[0]), None):
                assert spec[1] == three
                spec[2] += 1
                break
        else:
            assert (count_colors(edges, 3)[0] > 0) == three
            types.append([edges, three, 1, ''.join(perm)])
        if not three:
            class2 += 1
            assert next(isomorphisms(edges, petersen), None)
    assert class2 == 10
    assert sorted(s[2] for s in types) == [10, 10, 50, 50]
    return [(s[3], 1 if s[1] else 2, s[2]) for s in types]


def pair_count(first_four, expected):
    """Once join colors are fixed, the two rings can be completed separately."""
    def count(labels, joins):
        return sum(all(len({colors[i-1], colors[i], joins[j-1]}) == 3
                       for i, j in enumerate(labels))
                   for colors in product(range(1, 5), repeat=5))
    totals = []
    for fifth in range(1, 5):
        joins = first_four + (fifth,)
        a = count((1,2,3,4,5), joins)
        b = count((1,3,5,2,4), joins)
        print(joins, a, "times", b, "=", a*b)
        totals.append(a*b)
    assert totals == expected


def run():
    edges = spokes + pentagon + pentagram
    assert undirected(edges) == undirected(petersen)
    assert not list(proper(edges, 3))
    colorings = set(proper(edges, 4))
    assert len(colorings) == 2080 and len(colorings)*factorial(4) == 49920
    unlinked = set(proper(edges[1:], 4))
    assert len(unlinked) == 2208 and len(unlinked)*factorial(4) == 52992
    print("Distinct after color renaming, with and without middle edge",
          len(colorings), len(unlinked))
    autos = list(isomorphisms(edges, edges))
    assert len(autos) == 120
    full = edge_perms(edges, autos)
    orbreps, sizes = orbits(colorings, full)
    assert sizes == {20:1, 40:2, 60:3, 120:15} and len(orbreps) == 21
    # Check by counting fixed points of all 120 symmetries (Burnside).
    fixed = Counter(sum(signature(c[i] for i in p) == c for c in colorings)
                    for p in full)
    assert sum(a*n for a,n in fixed.items()) == len(orbreps)*len(full)
    print("Fixed color partitions and number of symmetries", sorted(fixed.items()))
    assert all(sum(rep.count(k) for k in range(1,5)) == 15 for rep, _ in orbreps)
    print("All symmetries", len(orbreps), sorted(sizes.items()))
    print("Counts by size of color classes", sorted(Counter(
        tuple(sorted(Counter(c).values())) for c, _ in orbreps).items()))
    print("Color equalities on all five joins",
          sorted(Counter(tuple(sorted(Counter(c[:5]).values())) for c in colorings).items()))
    distinct = [c for c in colorings if c[:4] == (1,2,3,4)]
    alternating = [c for c in colorings if c[:4] == (1,2,1,2)]
    assert Counter(c[4] for c in distinct) == {k:48 for k in range(1,5)}
    assert Counter(c[4] for c in alternating) == {1:14, 2:14, 3:32}
    pair_count((1,2,3,4), [48]*4)
    pair_count((4,2,3,1), [48]*4)
    pair_count((1,2,1,2), [28, 28, 32, 32])
    print("Four distinct, by fifth", sorted(Counter(c[4] for c in distinct).items()))
    print("Two alternating, by fifth", sorted(Counter(c[4] for c in alternating).items()))
    # As a label check, fix four of the five spokes and repeat each
    # possible color at the remaining spoke. Do this for every missing position.
    for rem in range(5):
        fixed = [j for j in range(5) if j != rem]
        selected = [c for c in colorings if len({c[j] for j in fixed}) == 4]
        targets = [next(j+1 for j in fixed if c[j] == c[rem]) for c in selected]
        assert Counter(targets) == {j+1:48 for j in fixed}
        print("Repetition partners of", rem+1, sorted(Counter(targets).items()))
    print("All 120 inter-cycle matchings, representative/class/count", class_tests())
    out = ["\t".join(["size", "multiplicities"] + [a+'-'+b for a, b in edges])]
    for rep, size in orbreps:
        counts = ",".join(map(str, sorted(Counter(rep).values())))
        out.append("\t".join([str(size), counts, *map(str, rep)]))
    return "\n".join(out)+"\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--write", action="store_true")
    g.add_argument("--check", action="store_true")
    args = ap.parse_args()
    report = run()
    if args.write:
        REPORT.write_text(report, encoding="utf8")
    if args.check and report != REPORT.read_text(encoding="utf8"):
        raise SystemExit("Petersen table needs review")
