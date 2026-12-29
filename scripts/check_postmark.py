"""Test W209 without fitting a center, radius or intersections.

Run from the repository root with the dependencies of check_chart209.py.
The image and the tagged strokes are the same. The second search uses the
angles of the strokes alone. --write rebuilds evidence/chart209/slopes.tsv
and controls.tsv. The printed time for each candidate is an interpolation
of a measured angle, never a time read from the paper.
"""
import argparse
from collections import Counter
from datetime import date, timedelta
import math
from pathlib import Path
from scipy.optimize import brentq

import numpy as np
import swisseph as swe

import check_chart209 as chart


def invert_sums(sums):
    # A line between two points on the wheel gives the sum of their
    # polar angles, modulo 360. Unwrap each equation relative to any
    # propagation of these sums from the node, then solve them together.
    seed = {'N': 0.}
    unknowns = chart.SURVEY[1:]
    while len(seed) <= len(unknowns):
        old = len(seed)
        for (a, b), total in sums.items():
            if (a in seed) != (b in seed):
                source, dest = (a, b) if a in seed else (b, a)
                seed[dest] = (total-seed[source]) % 360
        if len(seed) == old:
            raise ValueError('Disconnected strokes')
    equations = []
    values = []
    for (a, b), total in sums.items():
        equations.append([int(k == a or k == b) for k in unknowns])
        estimate = seed[a] + seed[b]
        values.append(estimate + chart.wrap(total-estimate))
    fit, _, rank, _ = np.linalg.lstsq(equations, values, rcond=None)
    assert rank == len(unknowns)
    angles = dict(zip(unknowns, fit % 360), N=0.)
    errors = {a+b: chart.wrap(angles[a]+angles[b]-s)/2.
              for (a, b), s in sums.items()}
    return angles, errors


def read_slopes(image):
    # Use the same line selections and horizontal scan shifts, but ignore
    # circle positions. Round the ends of the horizontal on intact rows
    # to (82,451) and (427,454), a tilt of about half a degree downward.
    tilt = math.degrees(math.atan2(3., 345.))
    lines = chart.bearings(chart.scan(image), list(chart.line_clicks()))
    rows = []
    sums = {}
    for edge, (_, unit_normal) in lines.items():
        phi = np.degrees(np.arctan2(-unit_normal[0], unit_normal[1]))
        s = (2*(90.+chart.ZERO+tilt-phi)) % 360.
        rows.append([edge, f'{phi:.5f}', f'{s:.5f}'])
        sums[edge] = s
    angles, errors = invert_sums(sums)
    for row in rows:
        row.append(f'{errors[row[0]]:.5f}')
    print('Angles from 16 slopes', {k:round(float(a), 3) for k,a in angles.items()})
    print(f'Maximum error in a slope {max(map(abs, errors.values())):.3f} degrees')
    return rows, angles

def direct_passages(target, start, stop):
    # Conventional ecliptic longitudes. A visible node at zero helps
    # after the lunar passes are ranked, not during their generation.
    def f(t):
        return chart.wrap(chart.sky(t, swe.MOON)-target)
    t = start
    a = f(t)
    while t < stop:
        u = min(t+7, stop)
        b = f(u)
        assert 9 < chart.wrap(b-a)/(u-t) < 18
        if a <= 0. < b:
            yield brentq(f, t, u)
        t = u
        a = b


def competition(angles, mode):
    lo, hi = [swe.julday(y, 1, 1, 0.) for y in (1800, 2250)]
    marked = np.array([angles[k] for k in chart.SURVEY[2:]])
    bands = (.5, 1., 2.)
    ranked = {err:[] for err in bands}
    tally = {err:[] for err in bands}
    times = direct_passages(angles['M'], lo, hi) if mode == 'tropical' else (
        chart.passages(angles['M'], swe.TRUE_NODE, lo, hi))
    for t in times:
        node = chart.sky(t, swe.TRUE_NODE)
        bodies = np.array([chart.sky(t, int(i)) for i in chart.BODIES])
        if mode == 'relative':
            bodies -= node
        for err in bands:
            found = chart.match(marked, bodies, err)
            tally[err].append(len(found))
            if mode == 'tropical' and abs(chart.wrap(node)) > err:
                continue
            ranked[err].append((len(found), -sum(d*d for _,_,d in found), t))
    for err in bands:
        hits = sorted(ranked[err], reverse=True)
        n, _, t = hits[0]
        name = chart.calendar(t).isoformat()
        dist = Counter(x[0] for x in hits)
        if mode == 'relative' and err == 1.:
            assert (name.startswith('2004-01-30') and n == 7 and hits[1][0] <= 4)
        yield [mode, f'{err:.1f}', len(tally[err]), max(tally[err]), len(hits),
               name, n, hits[1][0], *[dist[k] for k in range(10)]]


def calendar():
    sent = date(2004,4,16)
    cents = (5+5+5)*3+4*8
    implied = sent-timedelta(days=cents)
    assert implied == date(2004,1,30)
    # Western Easter in the 2004 column on p.882 of the Episcopal BCP.
    easter = date(2004,4,11)
    assert sent == easter+timedelta(days=5)
    assert date(2004,4,6) == easter-timedelta(days=5)
    print(f'Coin card, Easter and letter: {easter-timedelta(days=5)}, {easter}, {sent}')
    print(f'{sent} less {cents} days: {implied}. First three single-piece rates: 37, 60, 83.')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--image', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    rows, angles = read_slopes(args.image)
    controls = []
    for mode in ('relative','tropical'):
        for record in competition(angles, mode):
            controls.append(record)
            print(*record[:8])
    calendar()
    if args.write:
        chart.write_tsv('slopes.tsv', 'stroke bearing_deg endpoint_sum_deg residual_deg', rows)
        chart.write_tsv('controls.tsv',
                        'frame tolerance_deg passages max_any node_matches best_ut best second '+
                        ' '.join('n'+str(i) for i in range(10)), controls)


if __name__ == '__main__':
    main()
