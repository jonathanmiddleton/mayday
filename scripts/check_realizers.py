"""Check both seven-point readings against every unlabelled order of size seven.

Run from the repo root using Python 3.10 or later. No downloads needed.
Source transcriptions and interpretation limits in chapters/order.md.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import factorial

from check_hasse import closure, d, dec, march, may, orders, past, redundant


def all_relations(seq):
    return frozenset(combinations(seq, 2))


def pairs(sequences, required):
    """The common comparisons of the two sequences must be exactly required."""
    rows = {s: all_relations(s) for s in sequences}
    return [(a, b) for a, b in combinations(sequences, 2)
            if rows[a] & rows[b] == required]


def normalized(n, relations):
    """A label invariant of the whole order and its number of automorphisms.

    A relabelling must preserve the numbers of predecessors and successors.
    Group by the two counts, try every ordering within each group and keep
    the alphabetically first adjacency matrix in edge list notation.
    """
    incoming = Counter(v for _, v in relations)
    outgoing = Counter(u for u, _ in relations)
    bins = defaultdict(list)
    for i in range(n):
        bins[incoming[i], outgoing[i]].append(i)
    groups = [bins[k] for k in sorted(bins)]
    if not relations:
        return (), factorial(n)
    candidates = Counter()
    for pieces in product(*(permutations(g) for g in groups)):
        by = {v: i for i, v in enumerate(v for s in pieces for v in s)}
        candidates[tuple(sorted((by[u], by[v]) for u, v in relations))] += 1
    best = min(candidates)
    return best, candidates[best]


def grow(n, generation):
    """Delete a maximal point of any (n+1)-order to see why this covers all.

    Its set of predecessors is closed downward in the remaining n-order.
    Conversely every such subset gives one possible new maximal point.
    """
    result = {}
    for relation in generation:
        for mask in range(1 << n):
            if any((mask >> v) & 1 and not (mask >> u) & 1 for u, v in relation):
                continue
            added = tuple((u, n) for u in range(n) if (mask >> u) & 1)
            key, ways = normalized(n + 1, relation + added)
            result[key] = ways
    return result


def middle():
    """A missing predecessor and the two event diagrams."""
    pos = past - {'11'}
    rel = closure(march)
    def valid(piece):
        return all(i in piece for i, j in rel if j in piece)
    assert not valid(pos)
    single_fixes = [pos ^ {v} for v in set(orders(march)[0]) if valid(pos ^ {v})]
    assert single_fixes == [past]
    assert rel == closure(may)
    for year, edges in ((1993, march), (2015, dec)):
        ext = orders(edges)
        real = pairs(ext, closure(edges))
        assert len(real) == 1
        fmt = {x: k for k, x in d.items()} if year == 2015 else {}
        print(year, len(ext), 'orders;', len(real), 'pair')
        for seq in real[0]:
            print('   ', ' '.join(fmt.get(x, x) for x in seq))


def census():
    gen = {(): 1}
    # Unlabelled A000112 and labelled A001035 provide checks on the counts.
    labelled = (1, 3, 19, 219, 4231, 130023, 6129859)
    for n, count in enumerate((1, 2, 5, 16, 63, 318, 2045)):
        gen = grow(n, gen)
        assert len(gen) == count
        assert sum(factorial(n + 1) // w for w in gen.values()) == labelled[n]

    bins = Counter()
    totals = Counter()
    for key, sym in gen.items():
        if len(key) != 16:
            continue
        rel = set(key)
        verts = frozenset(range(7))
        nmin = len(verts - {v for _, v in key})
        nmax = len(verts - {u for u, _ in key})
        covers = len(rel - redundant(rel))
        # An isolated point would leave only six, hence at most 15 comparisons.
        assert len(set(sum(key, ()))) == 7
        exts = orders(key)
        unique = int(len(pairs(exts, rel)) == 1)
        # Also show the corresponding result when orders on named points
        # are equally weighted, for sensitivity to the counting convention.
        for w, title in ((1, 'shapes'), (factorial(7) // sym, 'labelled')):
            for k in ('all', f'{covers} covers', f'{nmin} minima and {nmax} maxima',
                      f'{len(exts)} sequences',
                      f'{covers} covers, {nmin} minima and {nmax} maxima'):
                bins[title, k] += w * unique
                totals[title, k] += w
    for key in ('all', '7 covers', '8 covers', '11 sequences', '9 sequences',
                '7 covers, 1 minima and 2 maxima', '8 covers, 1 minima and 1 maxima'):
        print(key, *(f'{bins[t, key]}/{totals[t, key]} {t}'
                     for t in ('shapes', 'labelled')))


if __name__ == '__main__':
    middle()
    census()
