"""Estimate where the star lies on the May 1992 map.

Run from the repository root with Python 3, NumPy, SciPy and pyproj.
The two Natural Earth 1:10m zip files are read in memory. To run offline
pass --land and --ice with paths to ne_10m_land.zip and
ne_10m_glaciated_areas.zip. Tested with versions 5.1.1 and 4.1.0.
An optional independent check uses --inventory 06_rgi50_Iceland.shp
from GLIMS, Glaciers, Iceland Region, 2017, CC BY 4.0.
https://purl.stanford.edu/vw279vy3622
https://creativecommons.org/licenses/by/4.0/
Only point-in-polygon comparisons are made with those GLIMS data.
"""

import argparse
from io import BytesIO
from pathlib import Path
from struct import unpack_from
from urllib.request import urlopen
from zipfile import ZipFile

import numpy as np
from pyproj import Transformer
from scipy.optimize import least_squares
from scipy.spatial import cKDTree

SOURCE = "https://naturalearth.s3.amazonaws.com/10m_physical/"
# Source of the manual readings, 1029 x 1600, x right, y down.
# http://www.maydaymystery.org/mayday/offsite/92-may1.gif
# Crop the 288 x 200 area starting at (150,141) and enlarge it to 927 px
# wide. All values below are in this enlarged crop. Only the 138 coast
# estimates enter the fit. The marked sites serve as independent checks.
SCALE = 927 / 288
STAR = np.array([606, 421])
CHECKS = [
    # Printed point x y, reference longitude and latitude in degrees.
    ("Reykjavík", 251, 455, -21.94, 64.147),
    ("Þingvellir", 318, 438, -21.1167, 64.25),
    ("Hekla", 407, 475, -19.6667, 63.9833),
    ("Mývatn", 606, 192, -17.0, 65.60),
]
COAST = np.array([
    ( 72, 198), ( 81, 189), ( 99, 193), ( 88, 181), (115, 173), (119, 165),
    (130, 165), (120, 141), (158, 152), (128, 119), (145, 110), (174, 131),
    (168, 107), (195, 119), (215, 163), (208, 135), (217, 126), (235, 130),
    (231,  99), (203,  90), (214,  83), (193,  58), (178,  70), (191,  54),
    (220,  50), (247,  71), (242,  95), (259, 109), (251, 119), (251, 136),
    (268, 148), (291, 144), (302, 181), (306, 224), (317, 281), (331, 279),
    (332, 217), (353, 218), (366, 190), (373, 184), (365, 118), (395, 114),
    (394, 134), (412, 154), (430, 154), (423, 142), (437, 112), (450, 113),
    (469, 156), (482, 146), (487, 188), (493, 172), (519, 187), (516, 156),
    (521, 136), (534, 128), (569, 117), (596, 148), (617, 113), (620,  61),
    (641,  77), (645, 116), (664,  71), (691,  77), (694,  63), (715,  60),
    (730,  44), (748,  58), (737,  81), (751,  92), (747, 122), (775,  84),
    (788,  94), (772, 137), (759, 153), (778, 175), (818, 190), (844, 217),
    (853, 230), (851, 251), (837, 257), (849, 272), (858, 288), (851, 311),
    (833, 304), (802, 328), (824, 349), (800, 355), (799, 380), (774, 396),
    (748, 425), (713, 427), (690, 447), (677, 466), (638, 494), (588, 484),
    (562, 505), (546, 533), (527, 555), (494, 567), (456, 571), (425, 552),
    (387, 548), (340, 503), (310, 486), (294, 480), (290, 494), (186, 493),
    (189, 467), (218, 472), (245, 461), (253, 455), (263, 441), (279, 424),
    (254, 410), (260, 392), (282, 384), (285, 370), (237, 376), (222, 359),
    (228, 344), (180, 329), (123, 338), ( 96, 312), (107, 311), (156, 308),
    (199, 300), (205, 289), (260, 296), (278, 262), (254, 267), (229, 262),
    (270, 240), (241, 211), (171, 219), (126, 190), (118, 213), ( 91, 211),
], dtype=float)
ISN = Transformer.from_crs(4326, 3057, always_xy=True)


def read_shp(label, path):
    data = path.read_bytes() if path else urlopen(SOURCE + label + ".zip", timeout=60).read()
    with ZipFile(BytesIO(data)) as archive:
        print(label, archive.read(label + ".VERSION.txt").decode().strip())
        return archive.read(label + ".shp")


def iceland_rings(shp):
    """Read just the Iceland-area rings in these WGS84 polygon files."""
    i = 100
    while i < len(shp):
        _, size = unpack_from(">ii", shp, i)
        start = i + 8
        i += 8 + 2 * size
        kind, = unpack_from("<i", shp, start)
        if kind == 0:
            continue
        if kind != 5:
            raise ValueError("Expected a polygon shapefile")
        west, south, east, north, n, count = unpack_from("<4dii", shp, start + 4)
        if west < -13 and east > -25 and south < 67 and north > 63:
            ends = [*unpack_from("<" + "i" * n, shp, start + 44), count]
            raw = np.frombuffer(shp, "<f8", count=count*2,
                                offset=start+44+n*4).reshape(count, 2)
            for a, b in zip(ends, ends[1:]):
                x, y = raw[a]
                if -25 < x < -13 and 63 < y < 67:
                    yield raw[a:b]


def project(lonlat):
    """ISN93 in km with y increasing southward, origin shifted near Iceland's center."""
    return (np.array(ISN.transform(*np.asarray(lonlat).T)).T - 500000) * [.001, -.001]


def lonlat(xy):
    return ISN.transform(*(xy * [1000, -1000] + 500000), direction="INVERSE")


def matrix(p):
    xx, yy, xy, yx = p[2:]
    return np.array([[xx, xy], [yx, yy]])


def to_map(positions, p):
    return (positions - p[:2]) @ np.linalg.inv(matrix(p))


def fit(mainland):
    # Resample to less than 400 m spacing. A newspaper pixel spans ~2 km.
    samples = []
    for a, b in zip(mainland, mainland[1:]):
        n = max(1, int(np.linalg.norm(a-b) / .4) + 1)
        samples.extend(np.linspace(a, b, n, endpoint=False))
    tree = cKDTree(samples)
    scale = np.ptp(COAST, axis=0) / np.ptp(mainland, axis=0)
    offset = COAST.min(axis=0) - mainland.min(axis=0) * scale
    guess = np.r_[offset, scale, 0., 0.]

    def residual(p):
        inverse = to_map(COAST, p)
        _, idx = tree.query(inverse)
        return (inverse - tree.data[idx]).ravel()

    # Match each observed point to the closest point in the coast sample.
    # Limit the influence of simplified inlets and hand-drawn capes.
    result = least_squares(residual, guess, loss="soft_l1", f_scale=6)
    if not result.success:
        raise RuntimeError(result.message)
    errors = np.linalg.norm(result.fun.reshape(-1, 2), axis=1)
    print("Coast points", len(errors), "median km", round(np.median(errors), 2),
          "RMS km", round(np.sqrt(np.mean(errors**2)), 2))
    return result.x


def ice_boundary(rings, point):
    crossings = 0
    nearest = np.inf
    for ring in rings:
        points = project(ring) - point
        a, b = points[:-1], points[1:]
        d = b - a
        t = np.sum(-a*d, axis=1) / np.maximum(np.sum(d*d, axis=1), 1e-20)
        closest = a + np.clip(t, 0, 1)[:, None] * d
        nearest = min(nearest, np.linalg.norm(closest, axis=1).min())
        # Count intersections of the ice boundary with a ray east from the star.
        through = (a[:, 1] > 0) != (b[:, 1] > 0)
        hit = a[through, 0] - d[through, 0] * a[through, 1] / d[through, 1]
        crossings += np.count_nonzero(hit > 0)
    return bool(crossings % 2), nearest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--land", type=Path)
    parser.add_argument("--ice", type=Path)
    parser.add_argument("--inventory", type=Path)
    args = parser.parse_args()
    land = read_shp("ne_10m_land", args.land)
    ice = read_shp("ne_10m_glaciated_areas", args.ice)
    p = fit(project(max(iceland_rings(land), key=len)))
    print("Crop pixel offsets and transform", p.round(4))
    star = to_map(STAR, p)
    x, y = lonlat(star)
    print("Star in GIF", (STAR / SCALE + [150, 141]).round(2))
    print(f"Estimated center {y:.3f} N, {-x:.3f} W")
    for name, u, v, lon, lat in CHECKS:
        expected = project([lon, lat]) @ matrix(p) + p[:2]
        print(f"{name:12} error {np.linalg.norm(expected-[u, v])/SCALE:.1f} GIF px")
    # Reference coordinates from the notice of May 2007, the Smithsonian
    # Global Volcanism Program 373010, and GeoNames feature 2628524.
    for name, lon, lat in [("Þingvellir", -21.1167, 64.25),
                           ("Grímsvötn", -17.316, 64.416),
                           ("Lómagnúpur", -17.52412, 63.99018)]:
        print(f"{name:12} distance {np.linalg.norm(project([lon, lat])-star):.1f} km")
    inside, distance = ice_boundary(iceland_rings(ice), star)
    print(f"Inside Natural Earth ice polygon? {inside}. Nearest edge {distance:.1f} km")
    if args.inventory:
        # The inventory splits neighboring glaciers. Edges between them
        # are internal, so do not infer distance to bare land here.
        inside, _ = ice_boundary(iceland_rings(args.inventory.read_bytes()), star)
        print("Inside GLIMS ice polygon?", inside)


if __name__ == "__main__":
    main()
