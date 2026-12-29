"""Checks for organizer.md, audience.md and collage.md. Python 3.10+.

No downloads or writes. Plain mode lists the June sample. Supply --cache for
JPEG metadata. With --cover add OpenCV, NumPy and Pillow. For --scan also
install PyMuPDF and put the anonymous submission in offsite/ under CACHE.
The optional --mural file is the Denver Public Art photo, not the submission.
"""
import argparse
from datetime import date
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from returns import INDEX
from score import read_tsv


def dates(rows):
    june = [(r["entry"], r["date"]) for r in rows.values()
            if r["status"] == "main" and r["part"] == "1" and r["date"][5:7] == "06"]
    for n, d in june:
        print(n, d, date.fromisoformat(d).strftime("%a"))
    print(len(june), "June notices. Days", [d[-2:] for _, d in june])
    after = [r for r in rows.values() if r["date"] > "2019-05-30"]
    print(len(after), "sheets after the submitted collage,",
          sum(r["status"] == "main" for r in after), "in main notices")


def jpeg_dates(rows, folder):
    for k, r in rows.items():
        if r["entry"] not in ("122", "125"):
            continue
        path = folder / unquote(urlsplit(r["link"]).path).removeprefix("/mayday/")
        stamps = set(re.findall(rb"20\d\d-\d\d-\d\dT\d\d:\d\d:\d\d", path.read_bytes()))
        print(k, [s.decode() for s in sorted(stamps)])


def photograph(cache, row, file):
    from cards import gray
    import cv2 as cv
    import numpy as np
    frame = cv.imread(str(file), cv.IMREAD_GRAYSCALE)
    if frame is None or frame.shape != (1477, 1022):
        raise ValueError("Use the full Lenin_book_1902.jpg from Commons")
    ref = cv.resize(frame, (507, 732), interpolation=cv.INTER_AREA)
    page = gray(cache, row)[32:764, 57:564]
    for key, x, y, u, v in (("whole", 0, 0, 507, 732), ("title", 19, 15, 484, 251),
                             ("epigraph", 202, 302, 474, 422), ("price", 88, 458, 400, 550),
                             ("imprint", 55, 630, 432, 719)):
        a = page[y:v, x:u].ravel()
        b = ref[y:v, x:u].ravel()
        print(key, round(float(np.corrcoef(a, b)[0, 1]), 4))


def compare(cache, rows, mural, scan):
    from cards import gray
    import cv2 as cv
    import numpy as np
    cv.setNumThreads(2)
    detector = cv.SIFT_create(nfeatures=4300, contrastThreshold=.025)
    matcher = cv.BFMatcher()

    def features(im):
        if max(im.shape) > 1600:
            ratio = 1600 / max(im.shape)
            im = cv.resize(im, None, fx=ratio, fy=ratio, interpolation=cv.INTER_AREA)
        keypoints, vectors = detector.detectAndCompute(im, None)
        return np.float32([k.pt for k in keypoints]), vectors

    def fit(a, b):
        x, p = a
        y, q = b
        if q is None or len(q) < 3:
            return 0, 0
        matches = [m for m, n in matcher.knnMatch(p, q, k=2) if m.distance < .73*n.distance]
        # Keep the closest proposal for each target, maintaining the test order.
        matches.sort(key=lambda m: m.distance)
        unique = list({m.trainIdx: m for m in reversed(matches)}.values())
        if len(unique) < 6:
            return 0, len(unique)
        u = np.float32([x[m.queryIdx] for m in unique])
        v = np.float32([y[m.trainIdx] for m in unique])
        h, mask = cv.findHomography(v, u, cv.RANSAC, 3., maxIters=3000, confidence=.999)
        return int(mask.sum()) if h is not None else 0, len(unique)

    path = cache / "offsite" / "mayday_random_submission_05302019.JPG"
    montage = cv.imread(str(path), cv.IMREAD_GRAYSCALE)
    if montage is None or montage.shape != (515, 858):
        raise ValueError(f"Need original 858 x 515 collage at {path}")
    parts = [features(im) for im in (montage[:229, :242], montage[:229, 242:], montage[229:])]
    print("SIFT keypoints in sphere, text and mural", [len(a) for a, _ in parts])
    if mural:
        photo = cv.imread(str(mural), cv.IMREAD_GRAYSCALE)
        if photo is None:
            raise ValueError(f"Missing photo {mural}")
        print("Denver mural inliers and pairs", fit(parts[2], features(photo)))

    scores = [[], [], []]
    for label, row in rows.items():
        if not scan and label not in ("38.1", "85.1"):
            continue
        target = features(gray(cache, row))
        for part, results in zip(parts, scores):
            hits, n = fit(part, target)
            results.append((hits, label, n))
    for name, results in zip(("sphere", "text", "mural"), scores):
        print(name, len(results), "sheets, best fits (inliers, sheet, pairs)",
              sorted(results, reverse=True)[:5])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path)
    p.add_argument("--cover", type=Path)
    p.add_argument("--scan", action="store_true")
    p.add_argument("--mural", type=Path)
    args = p.parse_args()
    if (args.cover or args.scan or args.mural) and not args.cache:
        p.error("Supply --cache for the images.")
    rows = {r["entry"]+"."+r["part"]: r for r in read_tsv(INDEX)}
    dates(rows)
    if args.cache:
        jpeg_dates(rows, args.cache)
    if args.cover:
        photograph(args.cache, rows["122.2"], args.cover)
    if args.scan or args.mural:
        compare(args.cache, rows, args.mural, args.scan)
