"""Locate the July cuts, compare the printed spectra and check dates.
Run at repo root with requests, beautifulsoup4, lxml, PyMuPDF, opencv-python and numpy.
The journal copy is a local-only research aid. Measurements, not images, are saved.
"""
import csv
import datetime as dt
from math import hypot, atan2, degrees
from pathlib import Path

import cv2 as cv
import numpy as np
import pymupdf
import requests
from collect import get

PAPER = 'https://users.physics.unc.edu/~sheila/skytel.pdf'
MAIL = 'offsite/letters072000/letter8/page.jpg'
# Manually measured corners of the two inserts, clockwise from the top left.
TITLE = [[588, 55], [972, 51], [973, 216], [591, 225]]
GRAPH = [[316, 370], [588, 379], [597, 1018], [303, 1028]]
# Magazine coordinates in points from the upper left. Heads followed by shoes.
PEOPLE = [[221, 585], [269, 596], [316, 589], [210, 722], [262, 717], [319, 717]]


def load_paper():
    filename = Path('.research/ext/julySpec.pdf')
    if not filename.is_file():
        r = requests.get(PAPER, timeout=45)
        r.raise_for_status()
        filename.parent.mkdir(exist_ok=True, parents=True)
        filename.write_bytes(r.content)
    return pymupdf.open(filename)


def features(im):
    k, d = cv.SIFT_create(contrastThreshold=.015).detectAndCompute(im, None)
    return np.array([q.pt for q in k]), d


def pairs(x, y):
    neighbors = cv.BFMatcher().knnMatch(x, y, k=2)
    return {(i.queryIdx, i.trainIdx) for i, j in neighbors if i.distance < .74 * j.distance}


def project(points, matrix):
    return np.array(points) @ matrix[:, :2].T + matrix[:, 2]


def compare_pictures(doc):
    q, d = features(cv.imread(str(get(MAIL)), cv.IMREAD_GRAYSCALE))
    rows, cuts = [], []
    tests = [(125, (50, 402, 562, 736)), (129, (400, 36, 563, 399)), (127, (30, 30, 577, 725))]
    for number, rect in tests:
        page = doc[number - 125]
        pix = page.get_pixmap(matrix=pymupdf.Matrix(2, 2), colorspace=pymupdf.csGRAY, clip=rect)
        a, b = features(np.frombuffer(pix.samples, dtype='uint8').reshape(pix.height, pix.width))
        a = a / 2 + np.array(rect[:2])
        ij = sorted(pairs(b, d) & {(j, i) for i, j in pairs(d, b)})
        j, k = np.array(ij).T
        cv.setRNGSeed(19)
        t, _ = cv.estimateAffinePartial2D(a[j], q[k], ransacReprojThreshold=3)
        err = np.linalg.norm(project(a[j], t) - q[k], axis=1)
        ok = err < 3
        matched = int(ok.sum())
        scale = hypot(*t[:, 0])
        rows.append([number, len(j), matched, round(np.median(err[ok]), 3),
                     round(scale, 5), round(degrees(atan2(t[1, 0], t[0, 0])), 3),
                     round(t[0, 2], 3), round(t[1, 2], 3), cv.__version__, pymupdf.VersionBind])
        if number == 127:
            assert matched < 40
            continue
        assert matched > 100 and 1.7 < scale < 1.9
        if number == 125:
            cap = next(b for b in page.get_text('blocks') if 'All the spectra' in b[4])
            x, y, x1, y1 = cap[:4]
            dims = [[x, y], [x1, y], [x1, y1], [x, y1]]
            for what, points, poly in [('caption', dims, TITLE), ('people', PEOPLE, GRAPH)]:
                for idx, (u, v) in enumerate(project(points, t), 1):
                    dist = cv.pointPolygonTest(np.array(poly, 'int32'), (float(u), float(v)), True)
                    cuts.append([what, idx, *points[idx-1], round(u, 1), round(v, 1), round(dist, 1)])
    write('algol-pairs', 'page pairs within_3px median_px scale_px_per_pt angle_deg x0 y0 opencv pymupdf', rows)
    write('algol-cuts', 'target index source_x_pt source_y_pt scan_x scan_y margin_px', cuts)


def trace(page, paths):
    # Vector line segments in Kannappan's eight-page PDF, sorted left to right.
    segments = [(tuple(item[1]), tuple(item[-1])) for j in paths
                for item in page[j]['items'] if item[0] == 'l']
    a = np.array(segments).reshape(-1, 2)
    a = a[np.argsort(a[:, 0])]
    x, indices = np.unique(a[:, 0], return_index=True)
    assert len(x) > 450
    return np.interp(np.linspace(x[0], x[-1], 501), x, a[indices, 1])


def compare_curves(doc):
    # The G2 trace is broken around the labels on the graph.
    labels = [('Algol', 27), ('Vega', 46), ('Beta Cassiopeiae', 42),
              ('Alpha Aquarii', 31), ('Alpha Cassiopeiae', 38), ('Aldebaran', 23)]
    v = trace(doc[4].get_drawings(), range(181, 185))
    table, spectra = [], doc[2].get_drawings()
    for name, j in labels:
        w = trace(spectra, [31, 32, 34, 35, 36, 37] if j == 31 else range(j, j + 4))
        table.append([name, round(np.corrcoef(v, w)[0, 1], 6),
                      round(np.corrcoef(np.diff(v), np.diff(w))[0, 1], 6)])
    assert max(table, key=lambda r: r[2])[0] == 'Algol'
    write('algol-spectra', 'comparison shape_r first_differences_r', table)


def calendar():
    ref = dt.datetime(2000, 1, 1, 12)
    # Nominal linear times only. No light-time correction. Dates far from midnight.
    start = dt.date(2000, 1, 1)
    pairs = [start + dt.timedelta(days=k) for k in range(363)]  # both dates within 2000
    for epoch, period in [(2452253.567, 2.867321), (2457360.307, 2.867351)]:
        nearest = round((2451545 - epoch) / period)
        mins = [ref + dt.timedelta(days=(epoch - 2451545 + k * period), hours=-5)
                for k in range(nearest-1, nearest+131)]
        print('July local (UTC−05)', *[t for t in mins if t.month == 7 and 10 <= t.day <= 15])
        days = {t.date() for t in mins}
        n = sum(date in days and date + dt.timedelta(days=3) in days for date in pairs)
        print('Dates three days apart', n, '/', len(pairs),
              'long-run fraction', round((1 - (3-period))/period, 4))


def write(stem, header, rows):
    with Path('evidence', stem+'.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


if __name__ == '__main__':
    with load_paper() as article:
        compare_pictures(article)
        compare_curves(article)
    calendar()
