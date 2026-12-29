"""Compare two public scans of a production still using the street and equipment.

Run from the project root with numpy, OpenCV, requests and beautifulsoup4.
No image output. To use a local copy pass --print-file PATH.
"""
import argparse
import csv
import math
from pathlib import Path
import cv2 as cv
import numpy as np
import requests
from collect import get

photo = ("https://www.cinematheque.fr/storage/file_manager_files/nos/"
         "objets-des-collections/tournage-de-the-crimson-kimono-samuel-fuller-1959.jpg")


def measure(f):
    a = cv.imread(str(get("offsite/10-dec8.jpg")), cv.IMREAD_GRAYSCALE)
    if not f.exists():
        f.parent.mkdir(exist_ok=True, parents=True)
        response = requests.get(photo, timeout=45)
        response.raise_for_status()
        f.write_bytes(response.content)
    b = cv.imread(str(f), cv.IMREAD_GRAYSCALE)
    assert a.shape == (851, 1140) and b.shape == (2390, 1887)
    cv.setNumThreads(1)
    cv.setRNGSeed(34)

    # Isolate the added white arrow. Pixel coordinates count from top left.
    _, labels, stats, _ = cv.connectedComponentsWithStats((a[487:604, 995:1110] > 240).astype("uint8"))
    pts = np.argwhere(labels == 1+np.argmax(stats[1:, -1]))
    tip = (pts[-1][::-1] + [995, 487]).astype(float)
    print("tip", tip)

    # Compare street, skyline, camera and dolly. The arrow and arm are left
    # out of both masks. No person recognition is needed for the check.
    ma, mb = np.zeros_like(a), np.zeros_like(b)
    ma[49:456, 638:1132] = mb[65:1193, 50:1826] = 255
    ma[456:543, 946:1001] = mb[1180:1402, 1153:1291] = 255
    ma[700:825, 982:1088] = mb[1902:2300, 1197:1450] = 255
    ma[530:691, 641:717] = mb[1450:1680, 106:494] = 255
    sift = cv.SIFT_create(contrastThreshold=.021)
    k1, d1 = sift.detectAndCompute(a, ma)
    k2, d2 = sift.detectAndCompute(b, mb)
    pairs = cv.BFMatcher().knnMatch(d1, d2, k=2)
    queries = np.array([tip, tip+[0., 10.]])[:, None]
    with Path("evidence/camera.csv").open("w", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(["fit", "match_ratio", "matches", "inliers", "median_inlier_error_ad_px",
                    "p95_inlier_error_ad_px", "tip_x_print", "tip_y_print",
                    "below_x_print", "below_y_print"])
        for ratio in [.69, .75, .80]:
            matches = [m for m,n in pairs if m.distance < n.distance*ratio]
            p = np.array([k1[m.queryIdx].pt for m in matches], np.float64)
            q = np.array([k2[m.trainIdx].pt for m in matches], np.float64)
            for mode in ("affine", "perspective"):
                if mode == "affine":
                    h, mask = cv.estimateAffine2D(q, p, ransacReprojThreshold=2.9)
                    h = np.vstack([h, [0, 0, 1]])
                else:
                    h, mask = cv.findHomography(q, p, cv.RANSAC, 2.9)
                predicted = cv.perspectiveTransform(q[:, None], h)[:, 0]
                errors = np.linalg.norm(predicted - p, axis=1)[mask.ravel() == 1]
                xy = cv.perspectiveTransform(queries, np.linalg.inv(h))[:, 0]
                assert len(errors) > 200
                assert np.linalg.norm(xy[0] - [1570, 1444]) < 15
                row = [mode, ratio, len(matches), len(errors),
                       *np.percentile(errors, [50, 95]).round(2), *xy.ravel().round(1)]
                print(*row)
                w.writerow(row)


def azimuth(start, end):
    # Initial great-circle bearing, degrees east of north, spherical Earth.
    t, l, u, m = map(math.radians, start + end)
    east = math.sin(m-l) * math.cos(u)
    north = math.cos(t)*math.sin(u) - math.sin(t)*math.cos(u)*math.cos(m-l)
    return math.degrees(math.atan2(east, north))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--print-file", type=Path, default=Path(".research/ext/fuller1959.jpg"))
    measure(parser.parse_args().print_file)
    # Map data © OpenStreetMap contributors. Node versions and links in camera.md.
    second = (34.0492958, -118.2417460)
    first = (34.0511384, -118.2418891)
    for end in (first, (34.0536, -118.2430)):
        print("bearing", round(azimuth(second, end), 1))
