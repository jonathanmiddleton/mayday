"""Test the colors under the June 2025 graph. Requires only Python.

Rows in evidence/joins.tsv use R B G K (red, blue, green, black).
Numbers in B1 or R1 identify endpoints in the printed blue or red circuit.
The first five columns of edge colors give the five joins between circuits.
Run with --check to verify the stored table, --write to rebuild it.
"""
from collections import Counter
from itertools import combinations, permutations, product
import argparse
from pathlib import Path

from check_petersen import proper, pentagon, pentagram, spokes
from check_graph import seen, undirected

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'evidence' / 'joins.tsv'
COLORS = 'RBGK'
EDGES = spokes + pentagon + pentagram
NAMES = 'RBRB'
LEVELS = 'BBRR'
PREVIOUS = 'RRBB'
BLUE_FIVE = (0, 3, 8, 9)
RED_FIVE = (1, 2, 11, 12)


def named(edges):
    """Expand partitions to actual color names. Each graph here needs four."""
    for row in proper(edges, 4):
        assert set(row) == {1, 2, 3, 4}
        for labels in permutations(COLORS):
            yield ''.join(labels[j-1] for j in row)


def independent():
    """Build solutions afresh. Given a fifth join, only two small rings remain."""
    def rings(labels, joins):
        for x in product(COLORS, repeat=5):
            if all(len({x[i-1], x[i], joins[n-1]}) == 3
                   for i, n in enumerate(labels)):
                yield ''.join(x)
    answers = []
    for last in COLORS:
        joins = NAMES+last
        b = list(rings((1,2,3,4,5), joins))
        r = list(rings((1,3,5,2,4), joins))
        starts = Counter(x.count('K') for x in b)
        ends = Counter(x.count('K') for x in r)
        black = min(starts) + min(ends) + (last == 'K')
        print(joins, 'B', dict(sorted(starts.items())), 'R',
              dict(sorted(ends.items())), 'minimum K', black)
        answers.extend(joins+u+v for u,v in product(b, r))
    return sorted(answers)


def valid(row):
    return len(row) == len(EDGES) and set(row) == set(COLORS) and all(
        len({color for e, color in zip(EDGES, row) if vertex in e}) == 3
        for vertex in set(sum(EDGES, ())))


def components(row):
    """Maximal red/blue components, with edge indices starting at 0."""
    remaining = {i for i, color in enumerate(row) if color in 'RB'}
    while remaining:
        group = {min(remaining)}
        while True:
            vertices = set().union(*(EDGES[i] for i in group))
            nxt = {i for i in remaining if vertices.intersection(EDGES[i])}
            if group == nxt:
                break
            group = nxt
        yield tuple(sorted(group))
        remaining.difference_update(group)


def switch(row, group):
    """An interchange on one entire red and blue component."""
    assert group in list(components(row))
    ans = ''.join({'R':'B','B':'R'}[c] if i in group else c
                  for i,c in enumerate(row))
    assert valid(ans)
    return ans


def paths(row):
    """Which numbered joins 1–4 would change together? Fifth is unspecified."""
    return {''.join(str(i+1) for i in group if i < 4): group
            for group in components(row) if group[0] < 4}


def tables():
    print('Check separate circuits against full enumeration')
    all_rows = list(named(EDGES))
    assert len(set(all_rows)) == len(all_rows) == 49920
    counts = Counter(r.count('K') for r in all_rows)
    assert min(counts) == 2
    assert counts[2] == 1800  # 300 partitions times six names for R, B and G.
    best_pairs = Counter(tuple(i for i,c in enumerate(row) if c=='K')
                         for row in all_rows if row.count('K') == 2)
    assert len(best_pairs)==75 and set(best_pairs.values())=={24}
    assert set(best_pairs)=={(i,j) for i,j in combinations(range(15),2)
                             if set(EDGES[i]).isdisjoint(EDGES[j])}

    rows = sorted(r for r in all_rows if r.startswith(NAMES))
    assert rows == independent() and all(map(valid, rows))
    assert Counter(r.count('K') for r in rows) == {2:1, 3:31, 4:79, 5:9}
    assert Counter(r[4] for r in rows) == dict(R=28,B=28,G=32,K=32)
    best = next(r for r in rows if r.count('K') == 2)
    assert best == 'RBRBG' 'GKG' 'RB' 'GBRGK'
    print('Minimum black with printed names', best)
    assert paths(best) == {'14':BLUE_FIVE,'23':RED_FIVE}
    assert switch(best, BLUE_FIVE).startswith(LEVELS)
    assert switch(best, RED_FIVE).startswith(PREVIOUS)
    twice = switch(switch(best, BLUE_FIVE), RED_FIVE)
    assert twice == switch(switch(best, RED_FIVE), BLUE_FIVE)
    assert twice.startswith('BRBR')

    # Any pair in the legend. Also check valid switches in every proper solution.
    pairs = Counter()
    both = Counter()
    for row in rows:
        for group in components(row):
            assert switch(switch(row, group), group)==row
        groups = paths(row)
        for s, group in groups.items():
            if len(s)==2:
                pairs[s] += 1
            if s in ('14','23'):
                assert group == {'14':BLUE_FIVE, '23':RED_FIVE}[s]
        if all(len(s)==2 for s in groups):
            both[tuple(sorted(groups))] += 1
    assert pairs == {'13':52, '14':16, '23':16, '24':52}
    assert both == {('13','24'):32, ('14','23'):8}
    print('One red/blue chain changing exactly these named joins', sorted(pairs.items()))
    print('Two simultaneous pairs', sorted(both.items()))
    pair_rows = [r for r in rows if set(paths(r))=={'14','23'}]
    assert Counter(r[4] for r in pair_rows)=={'G':4,'K':4}
    assert Counter(r.count('K') for r in pair_rows)=={2:1, 3:3, 4:3, 5:1}
    assert {r for r in pair_rows} == {'RBRB'+j+b+'RB'+z[0]+'BR'+z[1:]
                                      for j,b,z in product('GK',('GKG','KGK'),('GGK','KKG'))}
    assert sum(max(Counter(r).values())-min(Counter(r).values())<=1 for r in pair_rows)==6
    # A same-ink pair interchanged on a single chain has two new ink colors,
    # not the same two individual colors exchanged between the two names.
    print('Short list', sorted(pair_rows))

    # Ignore a printed entry. Move the list to the visible 2–5. Drop a disputed line.
    for missing in range(4):
        relax = [row for row in all_rows if all(row[i]==c for i,c in enumerate(NAMES)
                                                if i!=missing)]
        mini = [r for r in relax if r.count('K')==2]
        assert len(relax)==704 and len(mini)==28 and {r[4] for r in mini}==set(COLORS)
    shifted = [r for r in all_rows if r[1:5]==NAMES]
    assert len(shifted)==120
    assert [r[0] for r in shifted if r.count('K')==2]==['G']
    assert undirected(EDGES[1:]) == undirected(seen)
    short = list(named(EDGES[1:]))
    assert len(short)==52992
    for pat, size, solutions in [('BRB',752,5),('RBRB',132,7)]:
        sub = [r for r in short if r.startswith(pat)]
        minimum = min(r.count('K') for r in sub)
        assert (len(sub),sum(r.count('K')==minimum for r in sub)) == (size,solutions)
        print('No central edge, visible fixed joins from 2', pat, size,
              'minimum K', minimum, 'solutions', solutions)

    # All 16 ways the 4 names might have two ink colors, including constant ones.
    signatures = Counter()
    for t in product('RB', repeat=4):
        prefix = ''.join(t)
        choices = [r for r in all_rows if r.startswith(prefix)]
        opt = [r for r in choices if r.count('K')==2]
        signatures[len(opt)] += 1
        print(prefix, len(choices), 'optimal', len(opt))
        if len(opt)==1:
            assert prefix in (NAMES, LEVELS, PREVIOUS,'BRBR')
            assert opt[0][4]=='G' and [i for i,t in enumerate(opt[0]) if t=='K']==[6,14]
    assert signatures=={1:4, 4:2, 10:8, 108:2}
    # Using four distinct inks ignores the name colors.
    distinct = [r for r in all_rows if r.startswith(COLORS)]
    assert Counter(r[4] for r in distinct)==dict.fromkeys(COLORS,48)
    return rows


def report(rows):
    header = ['black','fifth','swap_1_4','swap_2_3', *['-'.join(e) for e in EDGES]]
    lines = ['\t'.join(header)]
    for row in sorted(rows, key=lambda r:(r.count('K'),r)):
        groups = paths(row)
        first = (row.count('K'), row[4], int('14' in groups), int('23' in groups))
        lines.append('\t'.join(map(str, (*first, *row))))
    return '\n'.join(lines)+'\n'


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument('--write', action='store_true')
    mode.add_argument('--check', action='store_true')
    a = p.parse_args()
    text = report(tables())
    if a.write:
        REPORT.write_text(text, encoding='utf8')
    if a.check and REPORT.read_text(encoding='utf8') != text:
        raise SystemExit('See evidence/joins.tsv')
