"""Two independent counts for the three-coordinate problem cited in December 1999.

All variables are finite sets of points in a 3 x 3 x 3 box, allowing at most
one copy of a residue type for these counts. Double each support to obtain
locally maximal point lists. Standard Python only. Run from repository root.
"""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import csv

POINTS = list(product(range(3), repeat=3))
BROWN = [1, 27, 351, 2592, 11178, 27864, 39744, 30456, 10044, 162]
LEW = [1, 27, 351, 2808, 14742, 50544, 107406, 126360, 63180, 2106]


def third(a, b):
    return tuple((-x-y) % 3 for x,y in zip(a,b))


def direct():
    """Choose distinct points in increasing order. Keep smaller legal additions
    too, for the local maximality test. A smaller point can be legal without
    being an option for the next recursive step.
    """
    count, limited, saturated, repeated = (Counter() for _ in range(4))
    index = {p:i for i,p in enumerate(POINTS)}
    completes = [[index[third(a,b)] for b in POINTS] for a in POINTS]

    def visit(chosen, legal):
        k = len(chosen)
        cells = {i // 3 for i in chosen}
        n_values = len({i % 3 for i in chosen})
        count[k] += 1
        if len(cells) == k or n_values <= 2:
            limited[k] += 1
        if not legal:
            saturated[k] += 1
        if k == 9:
            repeated[k - len(cells)] += 1
        for i in legal:
            if chosen and i < chosen[-1]:
                continue
            visit(chosen + [i], legal - {i} - {completes[i][j] for j in chosen})

    visit([], set(range(27)))
    return count, limited, saturated, repeated


def planes():
    """Independently assemble three horizontal sheets. In a single sheet,
    require the horizontal, vertical and both wrapped diagonal directions
    to contain no full line. Across all three sheets reject a third point
    if in each coordinate the values are all equal or all different.
    """
    positions = list(product(range(3), repeat=2))
    lines = {sum(1 << (3*x+y) for x,y in positions if (a*x+b*y) % 3 == c)
             for (a,b) in [(0,1), (1,0), (1,1), (1,-1)] for c in range(3)}
    assert len(lines) == 12
    sheets = {s:[i for i in range(9) if s & (1 << i)] for s in range(512)
              if not any((s & line) == line for line in lines)}
    assert len(sheets) == 172
    # For every pair of positions list forbidden positions in the third sheet.
    blocked = {}
    for i,j in product(range(9), repeat=2):
        blocked[i,j] = sum(1 << q for q in range(9)
                           if all(len(set(coords)) != 2
                                  for coords in zip(positions[i],positions[j],positions[q])))
        assert blocked[i,j].bit_count() == 1
    count, limited = Counter(),Counter()
    for a,b in product(sheets, repeat=2):
        bad = 0
        for i,j in product(sheets[a],sheets[b]):
            bad |= blocked[i,j]
        n = len(sheets[a]) + len(sheets[b])
        for c, row in sheets.items():
            if bad & c:
                continue
            k = n + len(row)
            count[k] += 1
            # A doubled column and three occupied heights cannot coexist
            # under the extra restriction.
            if not (a and b and c) or not ((a&b) | (a&c) | (b&c)):
                limited[k] += 1
    return count, limited


def fill(codes):
    pts = [tuple(map(int, code)) for code in codes.split()]
    forced = {third(a,b) for a,b in combinations(pts,2)}
    assert not forced.intersection(pts)
    assert set(pts).union(forced) == set(POINTS)


def dimensions():
    """Read rows and columns as printed in 1991 and 1992. Keep the nine
    non-star cells. Use * for the asterisk, S for the solid five-point star.
    """
    table = ['S*!#', '#S!*', '*!S#', 'SSSS']
    points = [(i,j) for i in range(1,4) for j in range(1,5) if i != j]
    feasible = []
    for triple in combinations(range(9),3):
        sums = [sum(t) for t in zip(*(points[k] for k in triple))]
        if all(s % 3 == 0 for s in sums):
            feasible.append((triple,tuple(s // 3 for s in sums)))

    def centers(labels):
        return sorted(center for triple,center in feasible
                      if sum(labels[k] for k in triple) % 3 == 0)

    labels = ['*#!'.index(table[i-1][j-1]) for i,j in points]
    actual = centers(labels)
    assert actual == [(1,3),(2,3),(2,3)]
    ways = list(product(list(permutations(range(3))), repeat=3))
    scores = [centers(sum(rows,())) for rows in ways]
    assert scores.count(actual) == 36 and len(ways) == 216
    assert all(s for s in scores)
    print('Ignoring stars gives centers',actual,'also seen in 36/216 tables.')


def main():
    a, b, saturated, repeated = direct()
    other, other_limited = planes()
    assert a == other and b == other_limited
    assert set(a) == set(range(10)) and list(map(a.get,range(10))) == LEW
    assert list(map(b.get,range(10))) == BROWN
    assert saturated == {8:44226, 9:2106}
    assert repeated == {0:162, 3:1944}
    fill('001 002 012 101 112 122 211 221')
    fill('000 010 021 100 110 121 201 211 222')
    # Swap x with z in the latter set to exhibit a maximum that does
    # involve repeated planar positions as well as three different heights.
    fill('000 010 120 001 011 121 102 112 222')
    dimensions()
    with Path('evidence/centroid.csv').open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(['types','MathPages','extra_rule','direct','three_planes',
                    'excluded_by_extra_rule','locally_maximal','Lew_plus_empty_set'])
        for k,num in enumerate(LEW):
            w.writerow([k,BROWN[k],b[k],a[k],other[k],a[k]-b[k],saturated[k],num])
    print('Two counts agree:',sum(a.values()),'supports,',a[9],'of size 9.')
    print('Extra rule gives',sum(b.values()),'supports,',b[9],'of size 9.')
    print('Locally maximal by size:',dict(sorted(saturated.items())))


if __name__ == '__main__':
    main()
