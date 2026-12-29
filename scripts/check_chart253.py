"""Measure the diagonal on the May 2006 chart, independently of its two labels.

Python 3 with numpy, Pillow, geographiclib and ppigrf 2.2 (IGRF-14). Pass
--image PATH to use the original 2000 by 2603 scan. The default tries the
local research copy, then the public image. Optionally add --wmm to compare
the contemporaneous NOAA World Magnetic Model via pygeomag 1.1. It reads
only the WMM.COF data file in NOAA's 2005 archive. An already downloaded
archive can be supplied by path after --wmm.

No fit uses the printed range or bearing. The final compatibility test
takes each candidate unit in turn and asks if a segment of that length
could start and stop in the two squares. Results describe a historical
printout only. See prior/mail-middle-notes.md for sources and limitations.
"""
import argparse
import datetime
import io
import math
import tempfile
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
import ppigrf
from geographiclib.geodesic import Geodesic
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / '.research' / 'offsite' / 'letter05042006' / 'page.jpg'
PUBLIC = 'http://www.maydaymystery.org/mayday/offsite/letter05042006/page.jpg'
NOAA = 'https://www.ngdc.noaa.gov/geomag/WMM/data/WMM2005/WMM_Oct2005.zip'
DATE = datetime.datetime(2005, 12, 26, 11)
NM = 1852.
ELLIPSOID = Geodesic.WGS84
A = np.array([774., 910.])
B = np.array([279., 1686.])
OTHER = np.array([406., 1003.])
# The outer borders of the letter markers are about 42 pixels across.
HALF_SIDE = 21.


def download(url):
    with urllib.request.urlopen(url, timeout=40) as response:
        return io.BytesIO(response.read())


def image(path):
    if path is None:
        if LOCAL.exists():
            path = LOCAL
        else:
            try:
                path = download(PUBLIC)
            except OSError:
                path = download(PUBLIC.replace('www.', ''))
    with Image.open(path) as scan:
        if scan.size != (2000, 2603):
            raise ValueError(f'Expected 2000 by 2603 pixels. Got {scan.size}')
        return np.asarray(scan.convert('L'))


def trace(gray, start, end, coeff, *, horizontal=False, diagonal=False):
    """Fit the center of the ink to a straight line, excluding crossings.

    For a vertical or diagonal line, use y for the independent variable.
    For a horizontal line, transpose the image first. Initial coefficients
    merely identify the stroke within the original print.
    """
    if horizontal:
        gray = gray.T
    t = np.arange(start, end)
    for width in (13, 9, 6, 6):
        pred = np.polyval(coeff, t)
        pixels = np.rint(pred[:, None]).astype(int) + np.arange(-width, width + 1)
        dark = gray[t[:, None], pixels] < (80 if diagonal else 135)
        size = dark.sum(axis=1)
        center = (pixels * dark).sum(axis=1) / np.maximum(1, size)
        keep = (size >= (4 if diagonal else 2)) & (size < 10)
        keep &= abs(center - pred) < .65 * width
        if np.count_nonzero(keep) < 3:
            raise ValueError('Too few ink samples for this line')
        coeff = np.polyfit(t[keep], center[keep], 1)
    keep &= abs(center - np.polyval(coeff, t)) < 1.5
    if np.count_nonzero(keep) < len(t) // 3:
        raise ValueError('Line fit rejected over two thirds of samples')
    final = np.polyfit(t[keep], center[keep], 1)
    error = np.std(center[keep] - np.polyval(final, t[keep]))
    print(f'  slope {final[0]: .6f}  intercept {final[1]:8.2f}  '
          f'n {keep.sum():4d}  residual {error:.2f} px')
    return final


def mercator(lat):
    """Ellipsoidal isometric latitude, expressed in radians."""
    e = math.sqrt(ELLIPSOID.f * (2 - ELLIPSOID.f))
    r = math.radians(lat)
    return math.asinh(math.tan(r)) - e * math.atanh(e * math.sin(r))


def latitude(target):
    x = math.atan(math.sinh(target))
    for _ in range(5):
        x += (target - mercator(math.degrees(x))) * math.cos(x)
    return math.degrees(x)


def calibration(gray):
    print('Graticule in order 46° N, 45° N, 125° W, 124° W')
    north = trace(gray, 155, 1884, [.009, 910.], horizontal=True)
    south = trace(gray, 155, 1884, [.009, 2206.], horizontal=True)
    west = trace(gray, 148, 2347, [-.006, 575.])
    east = trace(gray, 148, 2347, [-.006, 1486.])

    def convert(pixel):
        x, y = pixel
        left, right = np.polyval(west, y), np.polyval(east, y)
        upper, lower = np.polyval(north, x), np.polyval(south, x)
        q = (y - upper) / (lower - upper)
        return latitude(mercator(46.) * (1 - q) + mercator(45.) * q), (
            -125 + (x - left) / (right - left))

    return convert


def margins(pixel):
    """An independent calibration from labeled ticks in the four margins.

    Read 125°15′ W and 123°45′ W on both edges and the two parallels
    near the measured segment, 46°00′ N and 45°30′ N. Small
    extrapolations cover the parts of the stroke beyond these ticks.
    """
    x, y = pixel
    u = (x - 125.) / (1925. - 125.)
    v = (y - 120.) / (2375. - 120.)
    left = 346 * (1 - v) + 331 * v
    right = 1709 * (1 - v) + 1696 * v
    upper = 910 * (1 - u) + 926 * u
    lower = 1565 * (1 - u) + 1581 * u
    q = (y - upper) / (lower - upper)
    return latitude(mercator(46.) * (1 - q) + mercator(45.5) * q), (
        -125.25 + 1.5 * (x - left) / (right - left))


def project(p, line):
    """Closest point to the center of a letter on the fitted diagonal."""
    x, y = p
    slope, intercept = line
    t = (slope * (x - intercept) + y) / (1 + slope ** 2)
    return np.array([slope * t + intercept, t])


def declination(a, b):
    lat, lon = np.array([a, np.mean([a, b], axis=0), b]).T
    east, north, _ = ppigrf.igrf(lon, lat, 0., DATE)
    return np.degrees(np.arctan2(east, north)).ravel()


def measure(convert, p, q):
    a, b = convert(p), convert(q)
    geo = ELLIPSOID.Inverse(*a, *b)
    true = geo['azi1'] % 360.
    # Constant-bearing direction on the ellipsoidal Mercator.
    rhumb = math.degrees(math.atan2(math.radians(b[1] - a[1]),
                                    mercator(b[0]) - mercator(a[0]))) % 360.
    return geo['s12'], true, rhumb


def report(name, convert, p, q):
    dist, true, rhumb = measure(convert, p, q)
    d = declination(convert(p), convert(q))
    print(f'{name:28s} {dist / NM:6.2f} {true:7.2f} {rhumb:7.2f} '
          f'{d[0]:6.2f} {d[1]:6.2f} {true - d[0]:7.2f} {rhumb - d[1]:7.2f}')
    return dist, true - d[0], rhumb - d[1]


def clip(line, center):
    """First and last intersection of the stroke with one label square."""
    m, b = line
    x, y = center
    lower_x, upper_x = sorted(((x - HALF_SIDE - b) / m, (x + HALF_SIDE - b) / m))
    lower = max(lower_x, y - HALF_SIDE)
    upper = min(upper_x, y + HALF_SIDE)
    if lower >= upper:
        raise ValueError('Stroke misses a marker')
    return np.array([m * lower + b, lower]), np.array([m * upper + b, upper])


def units(convert, line, p, q):
    start, near = clip(line, A)
    far, stop = clip(line, B)
    lo = measure(convert, near, far)[0]
    hi = measure(convert, start, stop)[0]
    print(f'Whole marker squares permit {lo / NM:.2f} to {hi / NM:.2f} NM')
    for label, scale in [('nautical miles', NM), ('statute miles', 1609.344),
                         ('kilometers', 1000.)]:
        d = 42.29 * scale
        print(f'  42.29 {label} = {d / NM:.2f} NM. Inside bounds? {lo <= d <= hi}')
    # Where would endpoints consistent with 42.29 NM fall, given the
    # observed midpoint? This is an inverse check, not a second prediction.
    mid = (p + q) / 2
    along = (q - p) / np.linalg.norm(q - p)
    low, high = 0., np.linalg.norm(q - p)
    for _ in range(32):
        half = (low + high) / 2
        u, v = mid - along * half, mid + along * half
        if measure(convert, u, v)[0] < 42.29 * NM:
            low = half
        else:
            high = half
    print('  Centered 42.29 NM segment intersects symbols at',
          u.round(1), v.round(1))
    print('  Largest coordinate offset from each symbol center in pixels',
          np.max(abs(u - A)).round(1), np.max(abs(v - B)).round(1))


def wmm(source, a, b):
    from pygeomag import GeoMag
    # No executable content in the ZIP is used.
    with zipfile.ZipFile(download(NOAA) if source == NOAA else source) as archive:
        data = archive.read('WMM/WMM.COF')
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'WMM.COF'
        path.write_bytes(data)
        model = GeoMag(coefficients_file=str(path.resolve()))
        year = 2005 + (DATE - datetime.datetime(2005, 1, 1)).total_seconds() / 31536000
        values = [model.calculate(*pt, 0., year).d for pt in (a, np.mean([a, b], axis=0), b)]
    print('NOAA WMM-2005 variation in degrees east', np.round(values, 3))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--image', type=Path)
    parser.add_argument('--wmm', nargs='?', const=NOAA, metavar='WMM_ZIP')
    args = parser.parse_args()
    gray = image(args.image)
    convert = calibration(gray)
    print('Diagonal through the right-hand A and B markers')
    line = trace(gray, 936, 1664, [-.655, 1380.], diagonal=True)
    p, q = project(A, line), project(B, line)
    print('Nearest points on stroke to symbol centers', p.round(1), q.round(1))
    print('IGRF-14 variation in degrees east at start, midpoint and end',
          declination(convert(p), convert(q)).round(3))
    print(f'{"Measurement":28s}     NM  True°  Rhumb°  D(A)  D(mid) Mag(A) Mag(mid)')
    report('Stroke', convert, p, q)
    report('Stroke, marginal rulers', margins, p, q)
    report('Centers only', convert, A, B)
    report('Left A to B, centers', convert, OTHER, B)
    report('B to right A, stroke', convert, q, p)
    units(convert, line, p, q)
    if args.wmm:
        wmm(args.wmm, convert(p), convert(q))


if __name__ == '__main__':
    main()
