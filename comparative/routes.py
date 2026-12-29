"""Check the dated pointers in routes-plan.md, using Python 3.10+ and local TSVs.

No randomness in the counts or exact comparisons. Swaps are a separate
descriptive sensitivity analysis conditioned on the observed graph.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations
from math import prod
from random import Random

from returns import ledger, links


def masks(ids, edges):
    graph = dict.fromkeys(ids, 0)
    for i, j in edges:
        assert i > j
        graph[i] |= 1 << j
    return graph


def ids(bits):
    while bits:
        low = bits & -bits
        yield low.bit_length() - 1
        bits ^= low


def common(graph, vertices):
    """Intersection of the sets each vertex cites. Empty input returns zero."""
    stream = iter(vertices)
    value = graph.get(next(stream, 0), 0)
    for j in stream:
        value &= graph[j]
        if not value:
            break
    return value


def events(graph):
    return {i: common(graph, ids(v)) for i, v in graph.items() if v.bit_count() >= 2}


def summary(name, graph):
    ends = events(graph)
    ready = [i for i in ends if all(graph[j] for j in ids(graph[i]))]
    dense = [i for i in ready if min(graph[j].bit_count() for j in ids(graph[i])) >= 4]
    h = {i: tuple(ids(z)) for i, z in ends.items() if z}
    print(name, "edges", sum(v.bit_count() for v in graph.values()), ">=2", len(ends),
          ">=4", sum(graph[i].bit_count() >= 4 for i in ends), "ready", len(ready),
          "dense", len(dense), "converge", h)
    if name == "all":
        for i in ready:
            t = list(ids(graph[i]))
            counts = Counter(j for n in t for j in ids(graph[n]))
            print(" ", i, t, "outcounts", [graph[n].bit_count() for n in t],
                  "most frequent", counts.most_common(4))


def sum_of_products(weights, k):
    """Sum of products over k distinct unordered choices."""
    nums = [1] + [0] * k
    for w in weights:
        for p in range(k, 0, -1):
            nums[p] += nums[p - 1] * w
    return nums[-1]


def pools(graph, start):
    options = [i for i in graph if i < start]
    weights = Counter(j for i in options for j in ids(graph[i]))
    return options, weights


def show(title, any_end, fixed, total):
    if total:
        print(title, "any", any_end, "May90", fixed, "of", total,
              f"({100 * any_end / total:.5f}%, {100 * fixed / total:.5f}%)")
    else:
        print(title, "no possibilities")


def exact(graph, start):
    old, weights = pools(graph, start)
    positive = [i for i in old if graph[i]]
    degrees = {i: v.bit_count() for i, v in graph.items()}
    actual = tuple(ids(graph[start]))
    size = len(actual)
    pattern = sorted(degrees[i] for i in actual)
    all_ready = sum_of_products([1] * len(positive), size)
    counts = {"all": [0, 0, sum_of_products([1] * len(old), size)],
              "ready": [0, 0, all_ready],
              "prior-weight": [0, 0, sum_of_products(weights.values(), size)],
              "degrees": [0, 0, 0]}
    print("start", start, "targets", actual, "prior counts", [weights[i] for i in actual])
    assert all(pattern)  # Only the three named cases use this comparison.
    for group in combinations(positive, size):
        matched = sorted(degrees[i] for i in group) == pattern
        counts["degrees"][2] += int(matched)
        end = common(graph, group)
        if not end:
            continue
        fixed = (end >> 29) & 1
        w = prod(weights[i] for i in group)
        for title, weight in (("all", 1), ("ready", 1), ("prior-weight", w),
                              ("degrees", int(matched))):
            counts[title][0] += weight
            counts[title][1] += weight * fixed
    for name, values in counts.items():
        show("  " + name, *values)


def shared(graph):
    """Hold fixed the single target in common between the 4-way and 2-way sets.

    Its identity floats. Each choice of four has four ways to choose the shared
    target. The remaining choice must be outside those four. If 75 cites 74,
    use the observed row of 74 as for all other historical target pages.
    """
    assert (graph[74] & graph[75]).bit_count() == 1
    olds, early = pools(graph, 74)
    later, late = pools(graph, 75)
    # Fix the one shared and one unshared choice in the second row,
    # then sum over unordered 3-sets completing the first row.
    denom = sum(early[i] * late[i] * late[j] * sum_of_products(
        [early[k] for k in olds if k != i and k != j], 3)
        for i in olds if early[i] for j in later if j != i and late[j])
    paired = weighted = downstream = own = 0
    pool = [i for i in olds if graph[i]]
    active = [i for i in later if graph[i]]
    nt = sum_of_products([1] * len(olds), 4) * 4 * (len(later) - 4)
    nr = sum_of_products([1] * len(pool), 4) * 4 * (len(active) - 4)
    any_pair = fixed = both = any_dense = fixed_dense = ndense = 0
    degree = {i: v.bit_count() for i, v in graph.items()}
    prev = sorted(degree[j] for j in ids(graph[74]))
    after = sorted(degree[j] for j in ids(graph[75]))
    for group in combinations(pool, 4):
        chosen = common(graph, group)
        good = sorted(degree[j] for j in group) == prev
        if not chosen and not good:
            continue
        wg = prod(early[i] for i in group) * sum(late[i] for i in group)
        for j in active:
            if j in group:
                continue
            intersection = chosen & graph[j]
            # The union covers 5 different targets. A common endpoint
            # for all five works for any one of the four shared slots.
            any_pair += 4 * bool(intersection)
            fixed += 4 * ((intersection >> 29) & 1)
            if intersection:
                paired += wg * late[j]
                weighted += wg * late[j] * ((intersection >> 29) & 1)
                if j == 74:
                    downstream += 4
                    own += 4 * ((intersection >> 29) & 1)
            for i in group:
                both += int(bool(chosen and graph[i] & graph[j]))
                if good and sorted((degree[i], degree[j])) == after:
                    ndense += 1
                    any_dense += int(bool(intersection))
                    fixed_dense += (intersection >> 29) & 1
    print("4 + 2 with one shared target, both succeed allowing different ends", both)
    show("  same end, all", any_pair, fixed, nt)
    show("  same end, ready", any_pair, fixed, nr)
    show("  same end, degrees", any_dense, fixed_dense, ndense)
    show("  same end, prior-weight", paired, weighted, denom)
    show("  same end, ready without 74", any_pair - downstream, fixed - own,
         nr - 4 * sum_of_products([1] * len(pool), 4))



def fixed(graph, tight):
    """Edges which no legal graph with these margins can lose.

    Split each row by the eligible outdegree class of its target. Arrows go
    from rows to eligible empty columns and from occupied columns back to
    their rows. Reversing an alternating cycle exchanges 1s with 0s. Any
    feasible difference of two matrices decomposes into such cycles.
    """
    adj = defaultdict(set)

    def row(i, j):
        return (i, graph[j].bit_count() if tight else 0)

    for i, v in graph.items():
        for j in graph:
            if j >= i:
                continue
            if v & (1 << j):
                adj[j].add(row(i, j))
            else:
                adj[row(i, j)].add(j)

    def path(a, b):
        todo, seen = [a], {a}
        while todo:
            x = todo.pop()
            if b in adj[x]:
                return True
            new = adj[x] - seen
            todo.extend(new)
            seen.update(new)
        return False

    return {(i, j) for i, bits in graph.items() for j in ids(bits)
            if not path(row(i, j), j)}


def switches(original, seed, tight, n, burn, step):
    """Each proposal is reversible. Rejections advance time.

    Pool on a fixed property of each receiving slot. In the tight case the
    number of outgoing links from the destination must match exactly. Choose
    a random slot, then a slot (possibly itself) from its pool.
    """
    g = original.copy()
    slot = [(i, j) for i, bits in g.items() for j in ids(bits)]
    count = len(slot)
    sizes = {i: b.bit_count() for i, b in g.items()}
    key = [sizes[j] if tight else 0 for _, j in slot]
    pools_ = defaultdict(list)
    for p, k in enumerate(key):
        pools_[k].append(p)
    rng = Random(seed)
    seen = Counter()
    vertices = tuple(g)
    pairs = list(zip(vertices, vertices[1:]))
    ready = [i for i in g if sizes[i] >= 2]
    active = set()
    accepted = 0
    attempts = burn + n * step
    for t in range(1, attempts + 1):
        a = rng.randrange(count)
        b = rng.choice(pools_[key[a]])
        i, j = slot[a]
        k, l = slot[b]
        if (i != k and j != l and i > l and k > j
                and not g[i] & (1 << l) and not g[k] & (1 << j)):
            change = (1 << j) | (1 << l)
            g[i] ^= change
            g[k] ^= change
            slot[a], slot[b] = (i, l), (k, j)
            accepted += 1
            active.add(a)
            active.add(b)
        if t <= burn or (t - burn) % step:
            continue
        ends = {}
        for i in ready:
            outcome = common(g, ids(g[i]))
            if outcome:
                ends[i] = outcome
        nearby = [(a, b) for a, b in pairs if ends.get(a, 0) & ends.get(b, 0)]
        seen["total"] += len(ends)
        seen["at_least_two"] += len(ends) >= 2
        seen["wide"] += any(sizes[i] >= 4 for i in ends)
        seen["neighbors"] += bool(nearby)
        seen["wide_neighbors"] += any(max(sizes[i], sizes[j]) >= 4 for i, j in nearby)
        seen["at_74_75"] += (74, 75) in nearby
    assert {i: b.bit_count() for i, b in g.items()} == sizes
    assert Counter(j for _, j in slot) == Counter(j for z in original.values() for j in ids(z))
    assert all(i > j and g[i] & (1 << j) for i, j in slot)
    assert len(set(slot)) == count
    if tight:
        for i in original:
            assert sorted(sizes[j] for j in ids(original[i])) == sorted(
                sizes[j] for j in ids(g[i]))
    seen["attempts"] = attempts
    seen["accepted"] = accepted
    seen["never_moved"] = count - len(active)
    seen["retained_at_end"] = sum((g[i] & original[i]).bit_count() for i in g)
    return seen


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--draws", default=2500, type=int)
    p.add_argument("--burn", default=38000, type=int)
    p.add_argument("--step", default=380, type=int)
    p.add_argument("--no-exact", action="store_true")
    args = p.parse_args()
    dates, raw = ledger()
    edges = links(raw)
    assert len(edges) == 380
    g = masks(dates, edges)
    for name, relation in (("all", edges), ("index", links(raw, bases=("index",))),
                           ("without labels", links(raw, "AC")),
                           ("with events", links(raw, "ACKE")),
                           ("possible 46", edges | {(46, 25)})):
        summary(name, masks(dates, relation))
    for i in (74, 75):
        print(i, {j: list(ids(g[j])) for j in ids(g[i])})
    for a, b in ((56, 69), (29, 102), (39, 40), (39, 59), (40, 59), (25, 54)):
        both = (1 << a) | (1 << b)
        print("joint", a, b, [i for i, v in g.items() if v & both == both])
    if not args.no_exact:
        for i in (74, 75, 109):
            exact(g, i)
        shared(g)
    if args.draws <= 0:
        return
    fields = ("total", "at_least_two", "wide", "neighbors", "wide_neighbors",
              "at_74_75", "attempts", "accepted", "never_moved", "retained_at_end")
    print("draws", args.draws, "burn", args.burn, "stride", args.step)
    print("tight seed", *fields)
    for tight in (False, True):
        forced = fixed(g, tight)
        print("structurally fixed", len(forced), "including",
              sorted((i, j) for i, j in forced if i in (39, 40, 48, 59, 71, 74, 75, 109)))
        for seed in (83, 1427, 8717, 26021):
            rows = switches(g, seed, tight, args.draws, args.burn, args.step)
            print(int(tight), seed, *(rows[k] for k in fields), flush=True)


if __name__ == "__main__":
    main()
