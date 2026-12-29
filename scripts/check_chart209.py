"""Recover the date on the April 2004 fragment from the surviving chord directions.

Run with Python 3, NumPy, SciPy, Pillow and pyswisseph. Supply --image PATH
to use a local copy of the unscaled 600 x 696 chart. The default reads the
research cache or downloads that public image only. No planet files needed.
Use --write to recreate the compact tables in evidence/chart209.
For --independent, install skyfield and skyfield-data to compare JPL DE421.

The readings concern a printed astronomical configuration. They make no
assumption that astrology predicts events. See prior/mail-middle-notes.md.
"""
import argparse
import csv
import datetime as dt
import io
import math
import urllib.request
from pathlib import Path

import numpy as np
import swisseph as swe
from PIL import Image
from scipy.optimize import least_squares, linear_sum_assignment
from scipy.spatial import cKDTree


ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / 'evidence' / 'chart209'
LOCAL = ROOT / '.research' / 'offsite' / 'delivery04162004' / 'page1.jpg'
URL = 'http://www.maydaymystery.org/mayday/offsite/delivery04162004/page1.jpg'
# Horizontal jumps measured by following the concentric circles across tears.
# First row of each group, and measured displacement to the right in pixels.
BREAKS = np.array([0, 61, 66, 111, 158, 162, 469, 604, 622, 639, 651])
SHIFTS = np.array([-44.9, -32.5, -27.9, -22.5, -5.7, 0., -81., 5.35, 10.95, 16.25, 22.])
SURVEY = 'N M A B T V E S C D K J U'.split()
PLANETS = ('Sun', 'Moon', 'Mercury', 'Venus', 'Mars', 'Jupiter', 'Saturn',
           'Uranus', 'Neptune', 'Pluto')
BODIES = np.array([i for i in range(10) if i != 1])
# The hypothesis tested here fixes the start of Taurus on the horizontal axis.
ZERO = 30.
FLAGS = swe.FLG_MOSEPH | swe.FLG_SPEED


def wrap(a):
    return (a + 180.) % 360. - 180.


def scan(image=None):
    if image is None:
        if LOCAL.is_file():
            image = LOCAL
        else:
            with urllib.request.urlopen(URL, timeout=30) as response:
                image = io.BytesIO(response.read())
    with Image.open(image) as im:
        if im.size != (600, 696):
            raise ValueError('Expected the original 600 x 696 scan')
        return 1. - np.array(im.convert('L'), dtype=float) / 255.


def offset(y):
    return SHIFTS[np.searchsorted(BREAKS, y, side='right') - 1]


def line_clicks():
    # Names group strokes converging on a common angle. Only the image
    # and two hand-identified points per stroke supply each bearing.
    with (TABLES / 'lines.tsv').open() as src:
        for row in csv.DictReader(src, delimiter='\t'):
            xy = np.array([[int(row['x' + i]), int(row['y' + i])] for i in '12'], float)
            xy[:, 0] -= offset(xy[:, 1])
            yield row['start'] + row['end'], xy, row['use']


def normal(segment):
    dx, dy = segment[1] - segment[0]
    return np.array([-dy, dx]) / math.hypot(dx, dy)


def polar_geometry(ink, node):
    # Fit the common horizontal axis on the longest intact group of rows.
    # Use its intersection geometry with the node on the inner circle.
    # The angular calibration uses no planet positions.
    y, x = np.nonzero(ink > .22)
    q = (x >= 82) & (x < 427) & (y >= 447) & (y <= 459)
    slope, intercept = np.polyfit(x[q], y[q], 1, w=ink[y[q], x[q]])
    axis = np.arctan(slope)
    # The node ray is 30 degrees above the left end of the axis.
    x0, y0 = node
    radius = (intercept + slope*x0 - y0) * np.cos(axis) / np.sin(np.radians(ZERO))
    cx = x0 + radius * np.cos(axis + np.radians(ZERO))
    cy = slope*cx + intercept
    return np.array([cx, cy, radius, np.degrees(axis)])


def point_cloud(ink):
    y, x = np.nonzero(ink > .14)
    # Drop the uncertain rows right on the boundaries between bands.
    keep = np.min(abs(y[:, None] - BREAKS[None, :]), axis=1) > 2
    x, y = x[keep], y[keep]
    return np.column_stack((x-offset(y), y)), ink[y, x]


def bearings(ink, clicks):
    cloud, contrast = point_cloud(ink)
    pairs = {k: p for k, p, use in clicks if use == 'fit'}
    # Fit dark pixels near each hand-identified stroke. Stop at the two
    # outer clicks, except for a few pixels either side. Fit one line at
    # a time, using distance to the other lines to reduce double counting.
    dist = np.array([abs((cloud-p[0]) @ normal(p)) for p in pairs.values()])
    nearest = dist.argmin(axis=0)
    rays = {}
    for num, (name, segment) in enumerate(pairs.items()):
        start, end = segment
        v = end-start
        f = (cloud-start) @ v / (v @ v)
        q = (nearest == num) & (dist[num] < 2.75) & (f >= -.05) & (f <= 1.05)
        points = cloud[q]
        if len(points) < 24:
            raise ValueError(f'Insufficient samples on {name}')
        center = segment.mean(axis=0)
        n = normal(segment)
        for width in (2., 1.5, 1., .8, .7, .7, .7, .7):
            w = contrast[q] / (1. + (((points-center) @ n)/width)**2)
            center = np.average(points, weights=w, axis=0)
            delta = points-center
            n = np.linalg.eigh((delta*w[:, None]).T @ delta)[1][:, 0]
        if n[1] < 0.:
            n = -n
        rays[name] = (center, n)
    return rays


def intersection(rays, keys):
    basis = np.array([rays[k][1] for k in keys])
    offsets = np.array([rays[k][1] @ rays[k][0] for k in keys])
    return np.linalg.lstsq(basis, offsets, rcond=None)[0]


def read_angles(geometry, rays):
    cx, cy, radius, tilt = geometry
    positions = {}
    angles = {}
    for label in 'NMAB':
        xy = intersection(rays, [k for k in rays if label in k])
        positions[label] = xy
        x, y = xy
        angles[label] = wrap(ZERO + tilt + np.degrees(np.arctan2(y-cy, cx-x)))
    # The node lies at the boundary of Aries and defines the angular origin.
    angles['N'] = 0.
    inferred = {}
    for (u, v), (_, n) in rays.items():
        # With the left radius as zero, chord direction is 90 degrees minus
        # the average of the two angles, modulo 180 degrees.
        bearing = np.degrees(np.arctan2(-n[0], n[1]))
        endpoint = (2*(90.+ZERO+tilt-bearing)-angles[u]) % 360.
        inferred.setdefault(v, []).append(endpoint)
    for label in SURVEY[4:]:
        angles[label] = np.mean(inferred[label])
    return angles, positions, inferred


def sky(jd, body):
    return swe.calc_ut(jd, body, FLAGS)[0][0]


def calendar(jd):
    # Round display times to one second only.
    year, month, day, hour = swe.revjul(jd)
    return dt.datetime(year, month, day) + dt.timedelta(seconds=round(hour*3600))


def passages(target, node, start, end):
    # A seven-day interval is far shorter than the Moon's nodal period.
    # Unwrap at the desired angle. Use every upward crossing, with the
    # bound on successive differences as a numerical consistency check.
    from scipy.optimize import brentq

    def distance(jd):
        return wrap(sky(jd, swe.MOON)-sky(jd, node)-target)

    t0 = start
    a = distance(t0)
    while t0 < end:
        t1 = min(end, t0+7.)
        b = distance(t1)
        if not 9. < wrap(b-a)/(t1-t0) < 18.:
            raise ArithmeticError('Unexpected rate of nodal motion')
        if a <= 0. < b:
            yield brentq(distance, t0, t1)
        t0, a = t1, b


def assignment(angles, jd, node, tolerance):
    labels = SURVEY[2:]
    marked = np.array([angles[s] for s in labels])
    origin = sky(jd, node)
    planets = np.array([sky(jd, int(i)) for i in BODIES])
    return match(marked, planets-origin, tolerance)


def match(marked, predicted, tolerance):
    # A match must use different points and different bodies. Clipping
    # prevents an entirely absent body from distorting the count.
    d = wrap(predicted[:, None]-marked[None, :])
    score = np.where(abs(d) <= tolerance, d**2, (len(BODIES)+1) * tolerance**2)
    i, j = linear_sum_assignment(score)
    values = d[i, j]
    good = abs(values) <= tolerance
    return [(SURVEY[2+q], int(BODIES[p]), err)
            for p, q, err, ok in zip(i, j, values, good) if ok]


def hunt(angles, node, first=1800, stop=2250):
    begin = swe.julday(first, 1, 1, 0.)
    end = swe.julday(stop, 1, 1, 0.)
    rows = []
    for t in passages(angles['M'], node, begin, end):
        found = assignment(angles, t, node, 1.)
        ss = sum(float(r)**2 for _, _, r in found)
        rows.append((len(found), ss, t, found))
    return sorted(rows, key=lambda q: (-q[0], q[1]))


def report_hunt(rows):
    print(f'{len(rows):,} lunar passages')
    for n, ss, jd, found in rows[:4]:
        bodies = ' '.join(f'{key}-{PLANETS[i]}' for key, i, _ in found)
        print(f'{calendar(jd)} UT   {n} matches, RMS {math.sqrt(ss/n):.3f}°   {bodies}')


def axis_values(day, hour, lat, lon):
    # Swiss Ephemeris returns ascendant and MC separately from house cusps.
    # Do not infer the house system from this experiment.
    jd = day+hour/24
    origin = sky(jd, swe.TRUE_NODE)
    _, axes = swe.houses(jd, lat, lon, b'E')
    asc = (axes[0]-origin) % 360
    mc = (axes[1]-origin) % 360
    return {
        'A': asc, 'T': mc, 'K': 180.-origin,
        'D': (asc + sky(jd, swe.MOON) - sky(jd, swe.SUN)) % 360,
    }


def model(day, hour, lat, lon, matched):
    jd = day+hour/24
    node = sky(jd, swe.TRUE_NODE)
    values = {k: (sky(jd, i)-node) % 360 for k, i, _ in matched}
    values.update(axis_values(day, hour, lat, lon))
    values.update(N=0., M=(sky(jd, swe.MOON)-node) % 360, O=180.)
    return values


def coordinates(g, angles):
    cx, cy, r, tilt = g
    raw = {}
    for key, lon in angles.items():
        a = np.radians(lon-ZERO-tilt)
        raw[key] = np.array([cx-r*np.cos(a), cy+r*np.sin(a)])
    return raw


def probes(rays, clicks):
    # The two clicks delimit a search window on each stroke, including
    # broken and dashed lines. Project both onto the measured ink axis.
    projected = {}
    for key, points, role in clicks:
        if role == 'fit':
            center, n = rays[key]
            projected[key] = points - ((points-center)@n)[:, None]*n
    return projected


def residual(geometry, obs, angles):
    pos = coordinates(geometry, angles)
    return np.concatenate([(points-pos[i]) @ normal([pos[i], pos[j]])
                           for (i, j), points in obs.items()])


def root_mean_square(errors):
    return np.sqrt(np.mean(np.square(errors)))


def timing(day, first_hour, geometry, obs, matches, fixed):
    def error(x):
        h, lat, lon = (x[0], 0., 0.) if fixed else x
        return residual(geometry, obs, model(day, h, lat, lon, matches))
    start = [first_hour] if fixed else [first_hour, .1, .1]
    # Finite differences at a one-second scale avoid losing a time step
    # to the precision of the absolute Julian date.
    fit = least_squares(error, start, diff_step=1.e-5, x_scale='jac')
    return fit.x, root_mean_square(fit.fun)


def ink_distances(ink, geometry, angles, clicks):
    # Count agreement on the image, including two lines omitted from fitting.
    y, x = np.nonzero(ink > .38)
    tree = cKDTree(np.column_stack((x, y)))
    points = coordinates(geometry, angles)
    for label, _, role in clicks:
        p, q = (points[u] for u in label)
        # Stay 18 pixels away from the rim and exclude jumps and scan edges.
        line = np.linspace(p, q, int(np.linalg.norm(p-q)))[18:-18]
        line[:, 0] += offset(np.rint(line[:, 1]))
        x, y = line.T
        keep = (x > 2) & (x < 597) & (y > 39) & (y < 680)
        keep &= np.min(abs(y[:, None]-BREAKS[None, :]), axis=1) > 3.
        gaps = tree.query(line[keep])[0]
        yield label, role, len(gaps), np.median(gaps), np.mean(gaps < 1.5)


def write_tsv(path, fields, rows):
    with (TABLES / path).open('w', encoding='utf-8', newline='') as out:
        w = csv.writer(out, delimiter='\t', lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)


def independent(utc, names, values):
    """Repeat the angular calculation using DE421 and direct spherical geometry."""
    from skyfield.api import load, load_file
    from skyfield.framelib import ecliptic_frame
    from importlib.util import find_spec

    # Only DE421 is used from the optional data package. Skyfield's built-in
    # timescale supplies the 2004 dates.
    info = find_spec('skyfield_data')
    if info is None:
        raise RuntimeError('Install skyfield-data for the independent test')
    eph = load_file(str(Path(info.origin).parent / 'data' / 'de421.bsp'))
    instant = load.timescale(builtin=True).from_datetime(utc.replace(tzinfo=dt.timezone.utc))
    earth = eph['earth'].at(instant)
    frame = ecliptic_frame.rotation_at(instant)
    lunar = (eph['moon']-eph['earth']).at(instant)
    pole = np.cross(frame @ lunar.xyz.au, frame @ lunar.velocity.au_per_d)
    origin = np.degrees(np.arctan2(pole[0], -pole[1])) % 360.
    actual = {'N': 0.}
    for key, body in names.items():
        if body in PLANETS:
            name = body.lower()
            if PLANETS.index(body) >= 5:
                name += ' barycenter'
            apparent = earth.observe(eph[name]).apparent()
            lon = apparent.frame_latlon(ecliptic_frame)[1].degrees
            actual[key] = (lon-origin) % 360.
    # At 0,0 the local sidereal angle is Greenwich's. Project the equator
    # onto the ecliptic separately for the meridian and eastern horizon.
    epsilon_cos = frame[2] @ instant.M[2]
    theta = np.deg2rad(15.*instant.gast)
    c, s = np.cos(theta), np.sin(theta)
    actual['T'] = (np.degrees(np.arctan2(s, c*epsilon_cos))-origin) % 360.
    actual['A'] = (np.degrees(np.arctan2(c, -s*epsilon_cos))-origin) % 360.
    actual['D'] = (actual['A']+actual['M']-actual['S']) % 360.
    actual['K'] = 180.-origin
    diff = max(abs(wrap(actual[k]-values[k])) for k in SURVEY)
    print(f'JPL DE421 node {origin:.5f}°, largest modeled angle change {diff*60:.3f} arcminutes')
    if diff > .03:
        raise ValueError('Large disagreement between ephemerides')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--image', type=Path)
    parser.add_argument('--write', action='store_true', help='write result tables')
    parser.add_argument('--independent', action='store_true', help='cross-check with JPL DE421')
    args = parser.parse_args()
    ink = scan(args.image)
    clicks = list(line_clicks())
    rays = bearings(ink, clicks)
    node_xy = intersection(rays, [key for key in rays if 'N' in key])
    g = polar_geometry(ink, node_xy)
    angles, positions, inferred = read_angles(g, rays)
    print('Center, inner radius, tilt in degrees', tuple(np.round(g, 3).tolist()))
    print('Visible intersections', {k: tuple(np.round(v, 2).tolist()) for k, v in positions.items()})
    print('Angles', {k: round(float(v), 3) for k, v in angles.items()})
    print('Reader proposal from the April 16, 2004 discussion')
    june = swe.julday(2006, 6, 19, 0.)
    for text, node in [('true', swe.TRUE_NODE), ('mean', swe.MEAN_NODE)]:
        for crossing in passages(angles['M'], node, june, june+1.):
            found = assignment(angles, crossing, node, 1.)
            print(f'{text} node, {calendar(crossing)} UT, {len(found)} further matches')
    tables = []
    for text, node in [('true', swe.TRUE_NODE), ('mean', swe.MEAN_NODE)]:
        rows = hunt(angles, node)
        print(f'\n{text} node from 1800 through 2249')
        report_hunt(rows)
        for n, ss, jd, found in rows[:5]:
            tables.append([text, len(rows), calendar(jd).isoformat()+'Z', n,
                           f'{math.sqrt(ss/n):.4f}',
                           ' '.join(f'{k}={PLANETS[i]}' for k, i, _ in found)])
        if node == swe.TRUE_NODE:
            best = rows[0]
            runner_up = rows[1][0]

    count, _, crossing, matched = best
    date = calendar(crossing).date()
    day = swe.julday(date.year, date.month, date.day, 0.)
    first_hour = (crossing-day)*24.
    expected = {'S': 0, 'C': 2, 'V': 3, 'J': 5, 'B': 6, 'U': 7, 'E': 8}
    if {k: i for k, i, _ in matched} != expected or runner_up >= count:
        raise ValueError('The proposed astronomical identification failed')

    # Test the remaining angles independently of the seven-body ranking.
    obs = probes(rays, clicks)
    free, error1 = timing(day, first_hour, g, obs, matched, False)
    fixed, error2 = timing(day, first_hour, g, obs, matched, True)
    print(f'\nFree time and axes {calendar(day+free[0]/24)} UT, '
          f'signed latitude {free[1]:.3f}°, longitude {free[2]:.3f}°, RMS {error1:.3f} pixels')
    print(f'At latitude and longitude 0, {calendar(day+fixed[0]/24)} UT, '
          f'RMS {error2:.3f} pixels')
    print('Sensitivity to a 0.4 pixel displacement of the node estimate')
    for dy in (-.4, .4):
        shifted = polar_geometry(ink, node_xy + [0., dy])
        trial, _ = timing(day, first_hour, shifted, obs, matched, False)
        print(f'  dy {dy:+.1f}, free time {calendar(day+trial[0]/24)} UT, '
              f'longitude {trial[2]:+.3f}°')
    minute = round(fixed[0]*60.)
    h = minute/60.
    values = model(day, h, 0., 0., matched)
    test = day+h/24.
    ascent = next(passages(0., swe.TRUE_NODE, test-3., test))
    print(f'Previous ascending crossing {calendar(ascent)} UT, '
          f'{24.*(test-ascent):.2f} hours before the rounded chart')
    fit_error = root_mean_square(residual(g, obs, values))
    print(f'Rounded zero-coordinate test {minute//60}:{minute%60:02d} UT, '
          f'RMS {fit_error:.3f} pixels')
    names = {key: PLANETS[i] for key, i, _ in matched}
    names.update(N='Ascending node', M='Moon', A='Ascendant', T='Midheaven',
                 K='Libra point', D='Part of Fortune')
    if args.independent:
        independent(calendar(day+h/24), names, values)
    results = []
    for key in SURVEY:
        readings = ', '.join(f'{u:.3f}' for u in inferred.get(key, []))
        results.append([key, names[key], f'{angles[key]:.3f}', f'{values[key]:.3f}',
                        f'{wrap(angles[key]-values[key]):+.3f}', readings])
    print('Unfitted lower chords')
    scores = []
    for name, role, n, med, rate in ink_distances(ink, g, values, clicks):
        scores.append([name, role, n, f'{med:.3f}', f'{rate:.4f}'])
        if role == 'check':
            print(f'{name} median distance {med:.3f} px, {rate:.1%} within 1.5 px')
            if med > 1.:
                raise ValueError(f'Lower chord {name} misses the observed stroke')

    # Neither the postmark nor the denominations enter the sky search.
    postage = 5*3 + 5*3 + 5*3 + 4*8
    sent = dt.date(2004, 4, 16)
    print(f'{sent} minus {date} = {(sent-date).days} days, postage {postage} cents')
    if (sent-date).days != postage or fit_error > 1.:
        raise ValueError('Date or overlay did not reproduce')
    if args.write:
        write_tsv('passages.tsv', 'node crossings utc matches rms_deg assignment', tables)
        write_tsv('angles.tsv', 'point interpretation observed_deg modeled_deg observed_minus_model_deg individual_chord_estimates_deg', results)
        write_tsv('strokes.tsv', 'chord use samples median_distance_px fraction_under_1_5px', scores)


if __name__ == '__main__':
    main()
