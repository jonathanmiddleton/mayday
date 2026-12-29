"""Fit the red triangle on the July 2000 enclosure and test California Street.
At repo root, Python with shapely, pyshp, numpy, opencv-python, requests,
beautifulsoup4 and lxml. Inputs include two OSM extracts in evidence/ and the
second datum treatment from check_california.py. All images stay local.
"""
from collections import defaultdict
import csv
import json
from pathlib import Path
import cv2
import numpy as np
import requests
import shapefile
from shapely.geometry import LineString, Polygon, Point
from shapely.ops import nearest_points, unary_union
from collect import get

URL = "https://www2.census.gov/geo/tiger/TIGER2024/ROADS/tl_2024_06075_roads.zip"
SCAN = "offsite/letters072000/letter3/page.jpg"
OUT = Path('evidence')


def tables(name):
    with (OUT / name).open() as f:
        return list(csv.DictReader(f))


def write(name, header, rows):
    with (OUT / name).open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def streets():
    cache = Path('.research/maps/july/06075.zip')
    if not cache.is_file():
        r = requests.get(URL, timeout=60)
        r.raise_for_status()
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_bytes(r.content)
    features = defaultdict(list)
    with shapefile.Reader(str(cache)) as reader:
        for s in reader.iterShapeRecords():
            if s.record.FULLNAME:
                features[s.record.FULLNAME].append(LineString(s.shape.points))
    return {name: unary_union(v) for name, v in features.items()}


def intersection(roads, a, b):
    u, v = nearest_points(roads[a], roads[b])
    # A road name or National Atlas classification can change at a junction.
    assert u.distance(v) < .00012, (a, b, u, v)
    return (u.x+v.x)/2, (u.y+v.y)/2


def calibrate(roads):
    rows = tables('street-ties.csv')
    names = [(r['east_west'], r['north_south']) for r in rows]
    coords = np.array([intersection(roads, *z) for z in names])
    x = np.c_[coords, np.ones(len(rows))]
    y = np.array([[float(r['scan_x']), float(r['scan_y'])] for r in rows])

    def fit(drop):
        keep = [k for k in range(len(rows)) if k not in drop]
        return np.linalg.lstsq(x[keep], y[keep], rcond=None)[0]

    b = fit([])
    errors = []
    for i, pair in enumerate(names):
        v = x[i] @ fit([i]) - y[i]
        errors.append([*pair, *coords[i], *(np.round(v, 3)), round(float(np.linalg.norm(v)), 3)])
    write('street-errors.csv', 'east_west north_south longitude latitude dx dy omitted_error_px', errors)
    print('Leave one out, median and max px', np.median([r[-1] for r in errors]), max(r[-1] for r in errors))
    omit = {
        'all': lambda a, h: False,
        'except_California': lambda a, h: a == 'California St',
        'except_four_east': lambda a, h: h in ['Battery St', 'Front St', 'Davis St', 'Drumm St'],
        'except_central': lambda a, h: a in ['California St', 'Pine St', 'Bush St', 'Sutter St'],
        'except_north': lambda a, h: a in ['Jackson St', 'Vallejo St', 'Broadway', 'Clay St', 'Pacific Ave']
    }
    fits = {name: fit([j for j, p in enumerate(names) if test(*p)]) for name, test in omit.items()}
    return b, fits


def strokes():
    im = cv2.imread(str(get(SCAN)))
    assert im.shape == (1124, 1500, 3)
    b, g, r = im.astype(float).transpose(2, 0, 1)
    red = (r >= 115) & (r > 1.8*g) & (r > 1.24*b) & (g < 123)
    y, x = np.where(red)

    def edge(m, k, u, v):
        # Start inside a manually marked corridor. The regression uses the
        # median ordinate of red pixels in each column with sufficient ink.
        columns, medians, widths = [], [], []
        for i in range(u, v):
            z = y[(x == i) & (abs(y-m*i-k) < 10)]
            if len(z) >= 4:
                columns.append(i)
                medians.append(np.median(z))
                widths.append(z.max() - z.min() + 1)
        slope, intercept = np.polyfit(columns, medians, 1)
        half = np.median(widths) / (2*np.hypot(1, slope))
        return slope, intercept, half, len(columns)

    top = edge(-.54, 540, 168, 600)
    low = edge(-.77, 690, 225, 588)
    base = edge(1., 304, 165, 204)

    def meet(p, q):
        i = (q[1] - p[1]) / (p[0] - q[0])
        return i, p[0]*i + p[1]

    return [top, low, base], Polygon([meet(top, base), meet(base, low), meet(low, top)]), red


def project(b, pt):
    return np.r_[pt, 1.] @ b


def evaluate():
    roads = streets()
    b, fits = calibrate(roads)
    edges, tri, red = strokes()
    slope, intercept, half, count = edges[0]

    def distance(z):
        return (z[1]-slope*z[0]-intercept)/np.hypot(1, slope)

    print('Top edge, slope, intercept, half width, columns', slope, intercept, half, count)
    print('Fitted corners', np.round(np.array(tri.exterior.coords)[:-1], 1))
    stations = {f"May_2000_{r['row']}": (float(r['east']), float(r['north']))
                for r in tables('2000-points.csv') if r['cluster'] == 'sf'}
    stations['Fourth_Mission'] = intersection(roads, '4th St', 'Mission St')
    stations['Front_California'] = intersection(roads, 'Front St', 'California St')
    for r in tables('california.csv'):
        if r['site'] == 'May 2002':
            stations['May_2002_'+r['assumption']] = float(r['result east']), float(r['result north'])
    osm = json.loads((OUT/'sf-streets.json').read_text())['aqua']
    stations['May_2003_Tadich'] = next(r['pts'][0][::-1] for r in osm if r['id'] == 1454042337)
    rows = []
    for name, point in stations.items():
        for test, matrix in fits.items():
            xy = project(matrix, point)
            # Only report the signed distance within the edge’s horizontal span.
            in_span = tri.bounds[0] <= xy[0] <= tri.bounds[2]
            x, y = np.rint(xy).astype(int)
            ink = bool(red[y, x]) if 0 <= x < red.shape[1] and 0 <= y < red.shape[0] else ''
            rows.append([name, test, *point, *np.round(xy, 2), tri.contains(Point(xy)),
                         round(distance(xy), 3) if in_span else '', ink])
            if test == 'all':
                print(name, [str(z) for z in rows[-1][4:]])
    write('ferry-points.csv', 'site fit longitude latitude x y inside_triangle top_distance_px red_pixel', rows)
    blocks = json.loads((OUT/'california-blocks.json').read_text())['buildings']
    results = []
    for r in blocks:
        points = [project(b, p) for p in r['polygon']]
        d = [distance(p) for p in points]
        hit = min(d) <= half and max(d) >= -half
        results.append([r['numbers'], round(min(d), 2), round(max(d), 2), bool(hit), r['source']])
    write('ferry-blocks.csv', 'California_Street min_px max_px meets_band source', results)
    print('Buildings meeting the band', sum(r[3] for r in results), 'of', len(results))
    return b, edges, tri, stations, blocks


if __name__ == '__main__':
    evaluate()
