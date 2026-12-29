"""Recheck the four backgrounds of Winter Tour 2023. Sources and limits in maps.md.

Run without arguments for the placement test (Python 3.10+, standard library).
--measure DIR compares the images saved in DIR, requiring Pillow, OpenCV and
NumPy. --nad27 GRID tests a different datum with pyproj. --urls prints the file
names and public URLs. Only --plot FILE writes a file. No network access.
"""
import argparse
import csv
from hashlib import sha256
from math import asin, asinh, atan, cos, degrees, radians, sin, sinh, sqrt, tan
from pathlib import Path

BASE = "http://www.maydaymystery.org/mayday/offsite/mayday12022023/"
USGS = "https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer/export"
TEXAS = (
    "https://imagery.geographic.texas.gov/server/rest/services/NAIP/NAIP22_NCCIR_60cm/"
    "ImageServer/exportImage?bbox=-96.7882,32.8400,-96.7812,32.8476&bboxSR=4326&"
    "imageSR=4326&size=1092,1405&format=jpg&bandIds=0,1,2&adjustAspectRatio=false&f=image"
)
# Requested Web Mercator extent and image dimensions. USGS adjusts to square pixels.
BOX = {
    "az": (-12409340, 3943852, -12372271, 3968537, 1450, 966),
    "dc": (-8579950, 4703639, -8574161, 4708931, 1100, 1006),
    "sf": (-13629291, 4545296, -13621164, 4553606, 1100, 1125),
    "tx": (-10774413, 3874086, -10773634, 3875093, 1092, 1412),
}
# One scale and rotation, plus translation, notice pixels -> reference pixels.
FIT = {
    "az": (1.19732 + .00169j, 156.92373 + 46.86644j),
    "dc": (.81000 - .00110j, 267.46239 + 19.33897j),
    "sf": (.73066 + .00329j, 312.81563 + 136.93866j),
    "tx": (1.02585 - .01614j, 137.77863 + 113.29959j),
    "aerial": (1.02154 + .00260j, 147.88167 + 107.23457j),
}
FRAME = {1: (53, 18, 731, 758), 2: (30, 11, 778, 865),
         3: (43, 15, 755, 856), 5: (1, 0, 692, 898)}
# Short fingerprints identify changed exports. A change need not invalidate the location.
DIGESTS = {
    "001": "bfac75e0ef999322", "002": "e33b359a360e7f3f",
    "003": "90eec7c8b2222c55", "005": "3c8fafb555064374",
    "az": "7198e9acc60afc73", "dc": "a11fcb2ab512c81b", "sf": "db9928187556a62c",
    "tx": "3227a6c0b9ba1ec9", "aerial": "c1745c1175adda30",
}


def urls():
    for n in FRAME:
        print(f"{n:03}.jpg", BASE + f"{n:03}.jpg")
    for name, (x, y, X, Y, w, h) in BOX.items():
        print(name + ".jpg", USGS + f"?bbox={x},{y},{X},{Y}&bboxSR=3857&imageSR=3857"
              f"&size={w},{h}&format=jpg&f=image")
    print("aerial.jpg", TEXAS)


def grid(name):
    if name == "aerial":
        return -96.7882, 32.8476, .007/1092, .0076/1405
    x, y, X, Y, w, h = BOX[name]
    d = max((X-x)/w, (Y-y)/h)
    return (X+x-d*w)/2, (Y+y+d*h)/2, d, d


def place(name, lat, lon):
    x, y, dx, dy = grid(name)
    if name != "aerial":
        lon, lat = 6378137*radians(lon), 6378137*asinh(tan(radians(lat)))
    r = complex((lon-x)/dx-.5, (y-lat)/dy-.5)
    scale, shift = FIT[name]
    return (r-shift)/scale


def coord(name, pixel):
    x, y, dx, dy = grid(name)
    scale, shift = FIT[name]
    r = scale*pixel + shift
    lon, lat = x+(r.real+.5)*dx, y-(r.imag+.5)*dy
    if name == "aerial":
        return lat, lon
    return degrees(atan(sinh(lat/6378137))), degrees(lon/6378137)


def metres(a, b):
    phi, lam = map(radians, a)
    psi, mu = map(radians, b)
    h = sin((psi-phi)/2)**2 + cos(phi)*cos(psi)*sin((mu-lam)/2)**2
    return 2*6371008.8*asin(sqrt(h))


def check(nad27=None):
    path = Path(__file__).resolve().parent.parent / "evidence" / "2000-points.csv"
    with path.open(encoding="utf-8") as fp:
        points = list(csv.DictReader(fp))
    if nad27:
        from pyproj import Transformer, datadir
        datadir.append_data_dir(str(nad27.resolve().parent))
        tr = Transformer.from_pipeline(f"+proj=hgridshift +grids={nad27.name}")
        print("Only the SF and SMU rows of 58 changed. Approximate NAD83 as WGS84.")
        for row in points:
            if row["cluster"] in ("sf", "smu"):
                row["east"], row["north"] = tr.transform(float(row["east"]), float(row["north"]))
    for group, label, lat, lon in [
        ("la", "119.1 first", 34.0536, -118.2430),
        ("la", "light", 33+42/60+31/3600, -118-15/60-6.1/3600),
        ("sa", "27 Flacius", -33-55/60, 18+22/60),
        ("sf", "27 Melanchthon", 37+45/60, -122-27/60),
        ("smu", "27 Owsley", 32+47/60, -96-48/60),
    ]:
        print(label, group, "metres to 58", *[
            round(metres((lat, lon), (float(r["north"]), float(r["east"]))))
            for r in points if r["cluster"] == group])
    for n, name in zip((1, 2, 3, 5, 5), FIT):
        left, top, right, bottom = FRAME[n]
        center = complex((left+right)/2, (top+bottom)/2)
        lat, lon = coord(name, center)
        assert abs(place(name, lat, lon)-center) < .0001
        print(f"120.{n} {name}   center {lat:.5f}, {lon:.5f}")
        test = []
        if n == 1:
            test += [("Children", 33+27/60+52/3600, -111-12/60-28/3600),
                     ("Bradwardine", 33.4344, -111.3719),
                     ("read as 8", 33.4344, -111.8719),
                     ("Needle GNIS", 33.4331056, -111.3704066),
                     ("98 as printed", 33.38310667, -111.3704075),
                     ("118.5 assume W", 33+22/60+49/3600, -111-21/60-36/3600)]
        if n == 2:
            test += [("Eccles", 38.89302, -77.04579),
                     ("129.2", 38+55/60+17/3600, -77-4/60-1/3600)]
        if n == 3:
            test += [("101 Market", 37.793, -122.39552),
                     ("400 Sansome", 37.79430, -122.40090),
                     ("27 Melanchthon", 37+45/60, -122-27/60)]
        if n in (3, 5):
            for row in points:
                if row["cluster"] == ("sf" if n == 3 else "smu"):
                    test.append(("58 row "+row["row"], float(row["north"]), float(row["east"])))
        if n == 5:
            test += [("127.7 Bridwell", 32.8403, -96.785732),
                     ("27 Owsley", 32+47/60, -96-48/60)]
            plus = coord(name, 351.5+290.5j)
            print("    plus at", *[round(v, 6) for v in plus],
                  "metres to row 5", round(metres(plus, test[4][1:]), 1))
        for label, lat, lon in test:
            p = place(name, lat, lon)
            inside = left <= p.real <= right and top <= p.imag <= bottom
            print(f"    {label:16} {p.real:7.1f} {p.imag:7.1f}   {'in' if inside else 'out'}")


def measure(folder):
    import cv2 as cv
    import numpy as np
    from PIL import Image

    cv.setNumThreads(1)
    sift = cv.SIFT_create(contrastThreshold=.027)

    def file(name):
        p = folder / (name+".jpg")
        if not sha256(p.read_bytes()).hexdigest().startswith(DIGESTS[name]):
            print("Changed input", p)
        return p

    def page(n):
        z = np.asarray(Image.open(file(f"{n:03}")).convert("RGB"))
        gray = cv.cvtColor(z, cv.COLOR_RGB2GRAY)
        valid = ((gray > 134) & (gray < 254) & (np.ptp(z, axis=2) < 58)).astype("uint8")*255
        # Approximate blocks, determined before matching. Gray text may leak.
        x, y, X, Y = {1: (268, 0, 482, 158), 2: (256, 400, 545, 582),
                      3: (120, 426, 680, 871), 5: (286, 690, 600, 899)}[n]
        valid[y:Y, x:X] = 0
        mask = cv.erode(valid, np.ones((5, 5), np.uint8))
        a = np.clip((gray.astype(float)-150)*2.5, 0, 255).astype(np.uint8)
        # Fill text gaps for descriptors only. No added pixels enter the correlation.
        a = cv.inpaint(a, 255-valid, 4, cv.INPAINT_TELEA)
        return gray, mask, *sift.detectAndCompute(a, mask)

    notices = {n: page(n) for n in FRAME}
    for name in FIT:
        r = cv.imread(str(file(name)), cv.IMREAD_GRAYSCALE)
        b, fb = sift.detectAndCompute(r, None)
        for n, (gray, mask, a, fa) in notices.items():
            pairs = cv.BFMatcher().knnMatch(fa, fb, k=2)
            passed = sorted((m for m, k in pairs if m.distance < .8*k.distance),
                            key=lambda m: m.distance)
            left, right, pts = set(), set(), []
            for m in passed:
                p, q = a[m.queryIdx].pt, b[m.trainIdx].pt
                u, v = tuple(map(round, p)), tuple(map(round, q))
                if u not in left and v not in right:
                    left.add(u)
                    right.add(v)
                    pts.append((p, q))
            if len(pts) < 3:
                print(n, name, "few pairs", len(pts))
                continue
            x, y = np.array(pts).transpose(1, 0, 2)
            mat, support = cv.estimateAffinePartial2D(
                x.copy(), y.copy(), ransacReprojThreshold=5, maxIters=5000, confidence=.998)
            if mat is None:
                print(n, name, "no fit")
                continue
            ok = support.ravel().astype(bool)
            err = np.linalg.norm(x[ok] @ mat[:, :2].T + mat[:, 2] - y[ok], axis=1)
            w = cv.warpAffine(r, mat, gray.shape[::-1], flags=cv.WARP_INVERSE_MAP+cv.INTER_LINEAR)
            use = (mask > 0) & (w > 0)
            corr = np.corrcoef(w[use], gray[use])[0, 1] if np.any(use) else float("nan")
            print(n, name, f"{ok.sum()}/{len(pts)}", f"median {np.median(err):.2f}",
                  f"r {corr:.3f}", *np.round(mat.ravel(), 5))


def draw(destination):
    """Plot measured frame boundaries and projected groups, without basemaps."""
    with (Path(__file__).resolve().parent.parent / "evidence" / "2000-points.csv").open() as f:
        points = list(csv.DictReader(f))

    def coords(name, cluster):
        return [place(name, float(row["north"]), float(row["east"]))
                for row in points if row["cluster"] == cluster]

    sf, tx = coords("sf", "sf"), coords("aerial", "smu")
    ink, dark, faded, teal, wine = "#193145", "#415466", "#d9e5ec", "#00796b", "#a83135"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 635" '
           'role="img" aria-labelledby="title desc" width="1080" height="635">',
           '<title id="title">Which May 2000 coordinates fit the December 2023 frames?</title>',
           '<desc id="desc">Only San Francisco row four and Dallas rows one and five '
           'lie within the later maps. Dallas row five is near the red plus, off its stem.</desc>',
           '<rect width="1080" height="635" fill="#fcfbf6"/>',
           '<g font-family="Helvetica, Arial, sans-serif">']

    def label(x, y, text, size=17, color=ink, weight=400, anchor="start"):
        out.append(f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-size="{size}" '
                   f'fill="{color}" font-weight="{weight}">{text}</text>')

    def rect(x, y, w, h, fill, stroke="none", pen=1):
        out.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" '
                   f'fill="{fill}" stroke="{stroke}" stroke-width="{pen}"/>')

    def dot(x, y, ix, inside, r=6):
        color = teal if inside else dark
        fill = color if inside else "#fcfbf6"
        out.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{fill}" '
                   f'stroke="{color}" stroke-width="2.4"/>')
        label(x+12, y+(8 if ix == 2 else -1 if ix == 1 else 5), str(ix), 16, color, 700)

    def plus(x, y, scale):
        rect(x-50*scale, y-12.5*scale, 100*scale, 25*scale, wine)
        rect(x-12.5*scale, y-50*scale, 25*scale, 100*scale, wine)

    def panel(origin, scale, sheet, group):
        l, t, r, b = FRAME[sheet]
        x0, y0 = origin
        rect(x0+l*scale, y0+t*scale, (r-l)*scale, (b-t)*scale, "#e0f0eb", teal, 1.75)
        if sheet == 3:
            rect(x0+128*scale, y0+421*scale, 541*scale, 402*scale, "#c2d7d2")
        else:
            plus(x0+351.5*scale, y0+290.5*scale, scale)
        for i, p in enumerate(group, 1):
            dot(x0+p.real*scale, y0+p.imag*scale, i, l <= p.real <= r and t <= p.imag <= b,
                3 if sheet == 5 and i in (1, 2, 5) else 6)

    label(36, 44, "Which May 2000 points fit the December 2023 maps?", 28, ink, 700)
    label(36, 78, "Numbers follow the five printed rows in each group. The colored rectangles show the aerial views.", 18)
    rect(36, 99, 1008, 1, faded)
    label(36, 137, "San Francisco", 22, ink, 700)
    label(36, 162, "Gustavus, top group   /   120.3", 16, dark)
    panel((262, 194), .292, 3, sf)
    label(36, 482, "Only 4 falls inside. A painting covers it.", 16)
    label(36, 508, "Darker area shows the painting.", 16, dark)
    rect(503, 120, 1, 441, faded)
    label(533, 137, "Dallas", 22, ink, 700)
    label(533, 162, "Gustavus, lower group   /   120.5", 16, dark)
    panel((558, 199), .19, 5, tx)
    label(792, 204, "Near Dallas Hall", 17, ink, 700)
    rect(790, 222, 220, 198, "#e0f0eb", teal, 1.25)
    plus(898, 327, 1.55)
    p = tx[-1]-(351.5+290.5j)
    dot(898+1.55*p.real, 327+1.55*p.imag, 5, True)
    label(792, 448, "5 projects beside the stem.", 16)
    label(792, 474, "1 is near the left edge.", 16)
    label(792, 500, "2 falls below the frame.", 16)
    rect(36, 583, 1008, 1, faded)
    label(36, 614, "North is up. Scales differ. Outlined circles fall outside the later views. Inset uses the Texas 2022 fit.", 16, dark)
    out.append("</g></svg>")
    destination.write_text("\n".join(out)+"\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--urls", action="store_true")
    parser.add_argument("--measure", type=Path)
    parser.add_argument("--nad27", type=Path, help="apply the NOAA CONUS grid to SF and Dallas")
    parser.add_argument("--plot", type=Path)
    args = parser.parse_args()
    if args.urls:
        urls()
    elif args.measure:
        measure(args.measure)
    elif args.plot:
        draw(args.plot)
    else:
        check(args.nad27)
