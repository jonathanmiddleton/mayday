"""Stress test the Mombasa hypothesis using the public UN/LOCODE 2025-1 CSVs.

python scripts/check_ports.py [path/to/unlocode2025.zip]
Use the production ZIP linked on https://unlocode.unece.org/publications
GeographicLib and pygeomag per check_course.py. Optional --art reads the PDF.
"""
from argparse import ArgumentParser
from collections import Counter
import csv
import io
from pathlib import Path
import re
from zipfile import ZipFile

from check_course import (Geodesic, W, MEAN, direct, inverse, rhumb, exchange, mombasa,
                          points, usno, repeat)

OUT = Path('evidence')
MORA = (18 + 55/60, 72 + 56/60)


def latlon(s):
    m = re.fullmatch(r'(\d{2})(\d{2})([NS]) (\d{3})(\d{2})([EW])', s.strip())
    if not m:
        return
    a, b, lat, c, d, lon = m.groups()
    if int(b) >= 60 or int(d) >= 60:
        return
    x, y = int(a) + int(b)/60, int(c) + int(d)/60
    if x > 90 or y > 180 or (x, y) == (0, 0):
        return
    return x if lat == 'N' else -x, y if lon == 'E' else -y


def loadports(path):
    seen, located, available = set(), set(), {}
    c = Counter()
    with ZipFile(path) as f:
        for part in range(1, 4):
            with f.open(f'release/csv/UNLOCODE CodeListPart{part}.csv') as source:
                rows = csv.reader(io.TextIOWrapper(source, encoding='utf-8-sig'))
                for r in rows:
                    c['rows'] += 1
                    if r[0] == 'X' or not r[2] or not r[6].startswith('1'):
                        continue
                    c['port rows'] += 1
                    code = r[1] + r[2]
                    seen.add(code)
                    p = latlon(r[10])
                    if p is None:
                        continue
                    located.add(code)
                    available[code, p] = r[3]
    print(c, len(seen), 'distinct port codes,', len(located), 'located,',
          len(available), 'code and coordinate pairs,',
          len({p for code, p in available}), 'distinct positions')
    for code in ['INBOM', 'INNSA', 'KEMBA']:
        print(code, 'included in table?', code in seen, 'located?', code in located)
    return available


def distances(ports):
    # Sort globally before examining either country or place name.
    rows = []
    bearings = []
    for label, origin in [*points.items(), ('Line from Mombasa', mombasa)]:
        endpoint = direct(W, origin, 51.157 if label == 'Line from Mombasa' else 54)
        closest = sorted((inverse(W, endpoint, p)[1], code, p) for code, p in ports)
        for rank, (gap, code, p) in enumerate(closest[:5], 1):
            az, dist = inverse(W, origin, p)
            rows.append([label, rank, code, round(gap, 4), round(az, 5), round(dist, 4)])
        print(label, rows[-5][2:])
        if label == 'Mombasa':
            print('Kilindini nearest:', [(k, ports[k, p], round(gap, 2))
                                            for gap, k, p in closest[:9]])
            for code, p in ports:
                az, dist = inverse(W, origin, p)
                if abs(az - 54) < 0.5:
                    bearings.append((abs(dist - 2399), code, round(dist, 3)))
    for tol in (0.5, 2399/100, 50):
        print('Bearing rounds to 54, miles within', tol,
              sorted(b for b in bearings if b[0] <= tol)[:10],
              'total', sum(1 for b in bearings if b[0] <= tol))
    with (OUT / 'port-check.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['start', 'rank', 'unlocode', 'gap_to_projected_nm',
                    'true_azimuth_to_port', 'from_start_nm'])
        w.writerows(rows)


def angles(path):
    # The page uses a slightly nonsquare raster. Test the PDF scaling too.
    import pymupdf
    import numpy as np
    with pymupdf.open(path) as doc:
        page = doc[1]
        obj, _, w, h, *_ = page.get_images()[0]
        assert (obj, w, h) == (28, 1044, 1046)
        box, = page.get_image_rects(obj)
        rgb = np.frombuffer(doc.xref_stream(obj), np.uint8).reshape(h,w,3).astype(int)
    r, g, b = np.moveaxis(rgb, 2, 0)
    for t in (64, 80, 100, 120):
        y, x = np.nonzero((r - g > t) & (r - b > t))
        dst = []
        for sy, sx in ((1,1), (box.height/h,box.width/w)):
            _, vec = np.linalg.eigh(np.cov([sy*y, sx*x]))
            dy, dx = vec[:, -1]
            dst.append(float(np.degrees(np.arctan2(abs(dx), abs(dy)))))
        print(t, len(y), 'raster and PDF', *dst)
        assert all(abs(v - 51.157) < 0.005 for v in dst)


def church(path):
    """Compare the 2011 polygon with both printed coordinates.

    Input: https://api.openstreetmap.org/api/0.6/way/114008282/full
    Local coordinates in metres from geodesic distance and true azimuth.
    """
    from xml.etree import ElementTree
    from math import sin, cos, radians
    from shapely.geometry import Point, Polygon

    tree = ElementTree.parse(path)
    coords = {}
    for node in tree.findall('node'):
        coords[node.get('id')] = (float(node.get('lat')), float(node.get('lon')))
    way = tree.find("way[@id='114008282']")
    assert way.get('version') == '1'

    def local(p):
        d = W.Inverse(*repeat, *p)
        a = radians(d['azi1'])
        return (d['s12']*sin(a), d['s12']*cos(a))

    corners = [local(coords[nd.get('ref')]) for nd in way.findall('nd')]
    assert corners[0] == corners[-1] and len(corners) == 13
    building = Polygon(corners)
    assert building.is_valid and building.contains(Point(local(repeat)))
    gap = building.distance(Point(local(mombasa)))
    print('May decimal position to building (m)', round(gap, 3))
    assert round(gap, 1) == 1.6
    print('May decimal position to tide station (NM)',
          round(inverse(W, mombasa, (-4.0833, 39.65))[1], 4))


def stations():
    # Two shorelines, three published stations, fixed starting position.
    google_sphere = Geodesic(6378137, 0)
    for model, g in [('WGS84', W), ('mean sphere', MEAN), ('equatorial sphere', google_sphere)]:
        matches = []
        for name, p in [('Apollo Bandar', (18+55/60, 72+50/60)),
                        ('Mora', MORA), ('Trombay', (19+2/60, 72+57/60))]:
            az, d = inverse(g, mombasa, p)
            print(name, model, round(az, 4), round(d, 4))
            if round(az) == 54 and round(d) == 2399:
                matches.append(name)
        assert matches == {'WGS84': ['Mora'], 'mean sphere': [],
                           'equatorial sphere': ['Apollo Bandar']}[model]
    legacy = (-4.0833, 39.6500)
    bombay = (18.9167, 72.8333)
    for mode, calculation in [('WGS84', lambda x, y: inverse(W, x, y)),
                              ('mean sphere', lambda x, y: inverse(MEAN, x, y)),
                              ('rhumb', rhumb)]:
        a, b = calculation(legacy, bombay)
        print('Legacy tide stations', mode, round(a, 4), round(b, 4))
        assert (round(a), round(b)) != (54, 2399)


def comparison():
    for site, dest in [('Mora', MORA), ('BSE', exchange), ('February 1989', (19,72.8))]:
        print(site, 'rhumb', rhumb(mombasa, dest), 'WGS84', inverse(W, mombasa, dest))
    for az in [51.157, 54]:
        for name, start in [('Kilindini', mombasa), ('USNO', usno)]:
            for model in (W, MEAN):
                end = direct(model, start, az)
                print(name, az, 'sphere' if model is MEAN else 'WGS84',
                      end, 'gap to BSE in NM', inverse(model, end, exchange)[1])


if __name__ == '__main__':
    p = ArgumentParser()
    p.add_argument('ports', nargs='?', type=Path,
                   default=Path('.research/ext/coast/unlocode2025.zip'))
    p.add_argument('--art', type=Path)
    p.add_argument('--church', type=Path, help='OpenStreetMap full way XML, needs shapely')
    a = p.parse_args()
    if a.church:
        church(a.church)
    if a.art:
        angles(a.art)
    comparison()
    stations()
    distances(loadports(a.ports))
