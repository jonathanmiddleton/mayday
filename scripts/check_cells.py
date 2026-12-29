"""Measure the March 2000 cells, then test geometry on the five-unit grid.
From repo root, with opencv-python, numpy and requests. Output goes to
evidence/triangle-cells.csv. Run with --grid-only to skip scan measurement.
"""
import argparse
import csv
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
from pathlib import Path

# Coordinates of lower left, lower right and apex on the 800 × 687 public scan.
CORNERS = ((23.6, 674.0), (790.3, 674.0), (409.8, 9.6))
# Transcribed from Cman's January 2013 note, bottom first.
READINGS = ((65, 30, 0), (40, 35, 20), (0, 45, 50), (5, 0, 90))


def centroid(cell):
    return tuple(Fraction(3 * x + 5, 3) for x in cell)


def measure():
    import cv2
    import numpy as np
    from collect import get

    path = get('offsite/letter031900/031900paper.jpg')
    img = cv2.imread(str(path))
    assert img.shape == (687, 800, 3)
    blue, green, red = cv2.split(img.astype(float))
    delta = red - np.maximum(green, blue)
    matrix = np.vstack((np.array(CORNERS).T, [1, 1, 1]))
    data = []
    for t in (26, 43, 55, 67):
        mask = cv2.morphologyEx((delta > t).astype('uint8'), cv2.MORPH_CLOSE,
                                np.ones((3, 3), 'uint8'))
        _, _, stats, centers = cv2.connectedComponentsWithStats(mask)
        blobs = sorted(((y, x, area) for (x, y), area in zip(centers[1:], stats[1:, 4])
                        if area > 90), reverse=True)
        assert len(blobs) == 4, blobs
        for i, (y, x, area) in enumerate(blobs):
            approx = np.linalg.solve(matrix, [x, y, 1]) * 100
            mins = tuple(5 * round((z - 5 / 3) / 5) for z in approx)
            assert mins == READINGS[i], (t, approx, mins, READINGS[i])
            assert max(abs(z - float(w)) for z, w in zip(approx, centroid(mins))) < 1
            data.append((t, i + 1, area, round(x, 2), round(y, 2),
                         *(round(z, 3) for z in approx), *mins))
    with Path('evidence/triangle-cells.csv').open('w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow('threshold cell red_area x y A B C low_A low_B low_C'.split())
        out.writerows(data)
    print('All four red thresholds reproduce all twelve readings.')


def analyze():
    cells = [(a, b, 95 - a - b) for a in range(0, 100, 5) for b in range(0, 100 - a, 5)]
    assert len(cells) == 210 and all(row in cells for row in READINGS)
    assert all(sum(m) == 95 and sum(x+5 for x in m) == 110 and sum(centroid(m)) == 100
               for m in cells)
    centers = list(map(centroid, READINGS))
    gravity = tuple(sum(axis) / len(centers) for axis in zip(*centers))
    print('Overall centroid', *map(str, gravity))
    print('Offset in half steps', [(b - a) // 5 for a, b, _ in READINGS])
    # Test the precise integer-centroid question in #57. The 3D coordinates
    # of a point are its ternary shares. Keeping only two axes is equivalent.
    for label, points in [('minima', READINGS), ('centers', centers)]:
        matches = [s for s in combinations(points, 3)
                   if all(sum(col) % 3 == 0 for col in zip(*s))]
        print(label, 'triples with integer means', len(matches))
        assert not matches

    edge = [[v for v in cells if v.count(0) == 1 and v[i] == 0] for i in range(3)]
    inside = [v for v in cells if 0 not in v]
    assert [len(g) for g in edge] == [18]*3 and len(inside) == 153
    print('Four distinct cells', comb(len(cells), 4))
    counts = Counter()
    reconstructions = []
    for r, l, b, d in product(*edge, inside):
        group = (b, d, r, l)
        a1, b1, c1 = map(sum, zip(*group))
        any_balance = len({a1, b1, c1}) < 3
        balance = a1 == b1
        align = l[1] - l[0] == d[1] - d[0]
        touches = r[2] in (45, 50)
        heights = sorted(x[2] for x in group) == [0, 20, 50, 90]
        counts['one per edge plus one inside'] += 1
        counts['any median'] += any_balance
        counts['vertical median'] += balance
        counts['left and interior line up vertically'] += align
        counts['right touches a'] += touches
        counts['all three vertical checks'] += balance and align and touches
        counts['the observed four heights'] += heights
        counts['... also vertically balanced'] += heights and balance
        if heights and balance and align and touches:
            reconstructions.append(group)
    print(*counts.items(), sep='\n')
    assert reconstructions == [READINGS]
    print('Add all observed heights and the three checks reproduce just this choice.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--grid-only', action='store_true')
    if not parser.parse_args().grid_only:
        measure()
    analyze()
