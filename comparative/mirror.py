"""Follow-up to triangle.py and choir.py. See choir-count.md.

   python3 -B comparative/mirror.py --out /tmp/mirror.tsv

Examine every later cast for every pair of unequal steps in 1..6. Keep even
the failures, including those without a printed date or with a different order.
Order means position in the cast transcription, checked against the originals
for the two proposed instances. A matching turn can be counted either way
in the broader test. Count interchangeability of date assignments only,
conditional on the geometry and on the transcribed lists.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations, permutations, product

from returns import ledger, links
from math import factorial
from pathlib import Path

from actors import CAST, FIELDS, get_cast, labels
from choir import DATES, TARGETS, names_at, output
from triangle import AT, GRID, matching


def reflected(start, end):
    """Exchange the vertical and horizontal distances, keep signs."""
    dr, dc = end[0] - start[0], end[1] - start[1]
    return (start[0] + (abs(dc) if dr > 0 else -abs(dc)),
            start[1] + (abs(dr) if dc > 0 else -abs(dr)))


def pos(p):
    return ','.join(map(str, p))


def join(seq):
    return ' '.join(map(str, seq)) or '-'


def catalogue(rows, out):
    names = names_at(True)
    active = labels(rows)
    later = {n: rows[n]['action'].split(" | ") for n in active if n > 71}
    assert len(later) == 58
    for a, b in combinations(range(1, 7), 2):
        turns = matching(set(names), (a, b))
        for points, middle in sorted(turns.items(), key=lambda pair: sorted(pair[0])):
            for p, q in permutations(sorted(points - {middle})):
                r = reflected(p, q)
                slots = [t for t in TARGETS if r in DATES[t]]
                for x, y, z in product(*(sorted(names[v]) for v in (p, middle, q))):
                    trio = {x, y, z}
                    if len(trio) != 3:
                        continue
                    works = [t for t in TARGETS if {x, z} <= active[t]]
                    hits = [s for s in slots if s in works]
                    with_corner = [s for s in hits if y in active[s]]
                    for n, seq in later.items():
                        if not trio <= active[n]:
                            continue
                        order = tuple(seq.index(k) for k in (x, y, z))
                        in_order = order[0] < order[1] < order[2]
                        out.append([a,b,n,x,y,z,pos(p),pos(middle),pos(q),pos(r),
                                    int(r in GRID),int(in_order),join(slots),join(works),
                                    join(hits),join(with_corner)])
                        for s in slots:
                            if works:
                                yield (a,b), n, (p, middle, q), in_order, s, works


def lower_bar(lines, rows):
    """Ignore the dates first. Compare any two notices using the same step sizes
    in cast order, then ask which ones can also supply *different* target dates.
    """
    checks = defaultdict(set)
    for u, v in combinations((r for r in lines if r[11]), 2):
        if u[:2] != v[:2] or u[2] == v[2]:
            continue
        pair = tuple(u[:2] + sorted((u[2], v[2])))
        p, q = ([tuple(map(int, s.split(','))) for s in row[6:9]] for row in (u,v))
        shift = q[0][0] - p[0][0]
        mirror = all((x+shift, 8-y) == t for (x,y), t in zip(p,q))
        for mode in ['same legs', 'mirror']:
            if mode == 'mirror' and not mirror:
                continue
            checks[mode, 'any'].add(pair)
            for what, k in [('dates',12), ('matched',14)]:
                if any(x != y and '-' not in (x,y)
                       for x, y in product(u[k].split(), v[k].split())):
                    checks[mode, what].add(pair)
    for k, pairs in sorted(checks.items()):
        print(k, len(pairs), sorted(pairs) if len(pairs) < 6 else '')
    for trio in [('Asylum Choir', 'Bradwardine', 'Midget Tag Team'),
                 ('Jenny Geddes', 'Ireton', 'Chemnitz')]:
        for fields in [FIELDS[:1], FIELDS]:
            group = labels(rows, fields)
            print(trio, fields, [n for n in group if set(trio) <= group[n]])
        for p, m, q in product(*(AT[name] for name in trio)):
            print(trio[0], p, m, q, 'legs', (m[0]-p[0], m[1]-p[1]),
                  (q[0]-m[0], q[1]-m[1]))


def inclusion(rows):
    """Wider meaning of 'together', with labels at the same grid coordinates."""
    cross = defaultdict(set)
    for source, target in links(ledger()[1]):
        cross[source].add(target)
    for dates in ((40,71), (69,71), (25,69), (35,71), (59,71)):
        print('Both dates', dates, [n for n in sorted(cross) if set(dates) <= cross[n]])
    for fields in [FIELDS[:1], FIELDS]:
        group = labels(rows, fields)
        tri = matching(set(names_at(True)))
        for triple in combinations(sorted(AT), 3):
            if any(frozenset(t) in tri for t in product(*(AT[k] for k in triple))):
                print(fields == FIELDS, triple, [n for n in group if set(triple) <= group[n]])
    # A sensitivity check. Place the 1945 retrospective at its actual place
    # on the 2004 page. No alteration to the cast or the previous study.
    revised = {n:r.copy() for n,r in rows.items()}
    row = revised[74]
    assert 'Bradwardine' not in row['action'] and 'Bradwardine' in row['citation_or_picture']
    row['action'] = row['action'].replace(' | Ridley', ' | Bradwardine | Ridley')
    extra = []
    list(catalogue(revised, extra))
    print('Counting the retrospective conversation in December 2004')
    for r in extra:
        if r[2] == 74 and r[11]:
            print(*r)
    lower_bar(extra, revised)


def pair_counts(chances, ordered):
    """For a pair of mirror routes, store all sets of one or two date assignments.

    An assignment gives the date to put in a group of cells as a unit.
    Mirror rule allows any vertical translation and either vertical direction,
    reflecting across column 4. Notice numbers have to differ.
    """
    by_shape = defaultdict(list)
    for shape, n, path, ok, slot, works in chances:
        if ok or not ordered:
            by_shape[shape].append((n, path, slot, works))
    trials, possible = set(), set()
    for shape, options in by_shape.items():
        for (n, p, slot, targets), (m, q, other, peers) in combinations(options, 2):
            if n == m:
                continue
            shift = q[0][0] - p[0][0]
            if any((x+shift, 8-y) != t for (x, y), t in zip(p, q)):
                continue
            for i, j in product(targets, peers):
                if (i == j) != (slot == other):
                    continue
                tests = tuple(sorted({(TARGETS.index(slot), i), (TARGETS.index(other), j)}))
                trials.add((shape, tests))
                possible.add((shape, tuple(sorted((n, m)))))
    print("Require order", ordered, "eligible mirror pairs", sorted(possible))
    actual = {(shape, tests) for shape, tests in trials
              if all(TARGETS[u] == date for u, date in tests)}
    print("Observed", sorted(actual))
    # Reduce possible routes to the distinct minimal placement conditions.
    for test in [True, False]:
        terms = {terms for shape, terms in trials if not test or shape == (3, 4)}
        count = sum(any(all(vals[k] == v for k, v in term) for term in terms)
                    for vals in permutations(TARGETS))
        print("3 x 4" if test else "Any shape", len(terms), "date conditions",
              count, "of", factorial(len(TARGETS)))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--cast', type=Path, default=CAST)
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    lines = []
    rows = get_cast(args.cast)
    chances = list(catalogue(rows, lines))
    for a, b in combinations(range(1, 7), 2):
        group = [r for r in lines if r[:2] == [a, b]]
        # Unique count of later notices. A notice may have several routes.
        counts = Counter()
        for n in sorted(set(r[2] for r in group)):
            for key, need in [('any', False), ('ordered', True)]:
                here = [r for r in group if r[2] == n and (not need or r[11])]
                for i, col in enumerate((None, 12, 14, 15)):
                    if any(col is None or r[col] != '-' for r in here):
                        counts[key,i] += 1
        print(a,b,*(counts[key,i] for key in ('any','ordered') for i in range(4)))
    for r in lines:
        if r[14] != '-':
            print(*r)
    lower_bar(lines, rows)
    for require in (True, False):
        pair_counts(chances, require)
    inclusion(rows)
    if args.out:
        output(args.out, ('short','long','notice','first','turn','last','from','via',
                         'to','other','on_grid','in_order','slots','could_match',
                         'both_ends','all_three'), lines)


if __name__ == '__main__':
    main()
