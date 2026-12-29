"""Locate dictionary type in the 2021 notices, then check the two Greek words.

Usage and interpretation in blow.md. Inputs in blow-inputs.tsv. Python 3.10+.
With --download only the missing sources are fetched, into the given directory.
"""
import argparse
import csv
import hashlib
from pathlib import Path
import re
import unicodedata
import urllib.request
from xml.etree import ElementTree

import cv2
import numpy as np

MANIFEST = Path(__file__).with_name("blow-inputs.tsv")
# Half-open coordinates on the referenced 1889 printing, from top left.
BOXES = {
    727: {"Aesch. Ag. 1343": (1348, 3586, 1592, 3624)},
    728: {"Aesch. Ag. 1122": (870, 618, 1123, 657),
          "Aesch. Ag. 1372": (196, 811, 453, 851),
          "Aesch. Ag. 1344": (285, 892, 550, 931)},
}


def get_files(folder, download, archive):
    with MANIFEST.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            name, url = row["file"], row["source"]
            path = folder / name
            if archive and row["kind"] == "notice":
                path = archive / "offsite" / name
            if download and not path.exists():
                print("Getting", url)
                with urllib.request.urlopen(url, timeout=90) as response:
                    blob = response.read()
                if hashlib.sha256(blob).hexdigest() != row["sha256"]:
                    raise ValueError(f"{name} differs from archived input")
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(blob)
            raw = path.read_bytes()
            if hashlib.sha256(raw).hexdigest() != row["sha256"]:
                raise ValueError(f"{name} differs from archived input")
            yield row, raw


def greek(raw):
    readings = {}
    for line in ElementTree.fromstring(raw).findall(".//{*}l"):
        seq = unicodedata.normalize("NFD", "".join(line.itertext()).lower())
        s = "".join(c for c in seq if not unicodedata.combining(c))
        for word in re.findall(r"[α-ω]+", s):
            if "καιρ" in word:
                readings.setdefault(word, []).append(line.get("n"))
    print(readings)
    assert readings["καιριως"] == ["1344", "1372"]


def descriptors(im, sheet, factor):
    height, width = im.shape
    if sheet:
        # The covered middle never contributes a feature. Keep the full width.
        bands = [(0, 102), (1468 if sheet == 1 else 1454, height)]
        scale = factor
    else:
        bands = [(0, round(height * .108)), (round(height * .891), height)]
        scale = factor * 1085 / width
    pieces = []
    for first, last in bands:
        mode = cv2.INTER_AREA if scale < 1 else cv2.INTER_LANCZOS4
        band = cv2.resize(im[first:last], None, fx=scale, fy=scale, interpolation=mode)
        pts, desc = cv2.SIFT_create(contrastThreshold=.03).detectAndCompute(band, None)
        xy = (np.array([p.pt for p in pts]) + .5) / scale - .5 + [0, first]
        pieces.append((xy, desc))
    return [np.concatenate(a) for a in zip(*pieces)]


def fit(source, target):
    (x, d), (y, e) = source, target
    matcher = cv2.BFMatcher(cv2.NORM_L2)
    first = matcher.knnMatch(e, d, 2)
    second = matcher.knnMatch(d, e, 1)
    hits = [(v.queryIdx, v.trainIdx) for v, u in first
            if v.distance < .77 * u.distance and second[v.trainIdx][0].trainIdx == v.queryIdx]
    p = y[[i for i, j in hits]]
    q = x[[j for i, j in hits]]
    if len(hits) < 3:
        return (len(hits), 0, 0, "-"), None
    cv2.setRNGSeed(42)
    mat, _ = cv2.estimateAffine2D(q, p, ransacReprojThreshold=3, maxIters=15000,
                                  confidence=.999, refineIters=10)
    if mat is None:
        return (len(hits), 0, 0, "-"), None
    err = np.linalg.norm(p - (q @ mat[:, :2].T + mat[:, 2]), axis=1)
    ok = err <= 3
    top = ok & (p[:, 1] < 110)
    return (len(hits), int(top.sum()), int((ok & ~top).sum()),
            round(float(np.median(err[ok])), 2) if ok.any() else "-"), mat


def project(page, mat):
    for key, (x, y, u, v) in BOXES[page].items():
        corners = np.array([[x, y], [x, v], [u, y], [u, v]]) @ mat[:, :2].T + mat[:, 2]
        bounds = np.r_[np.floor(corners.min(axis=0)), np.ceil(corners.max(axis=0))].astype(int)
        print("projected", key, *bounds)


def main(args):
    cv2.setNumThreads(1)
    print("OpenCV", cv2.__version__, "NumPy", np.__version__, "factor", args.scale)
    targets = {}
    output = []
    for entry, raw in get_files(args.folder, args.download, args.archive):
        if entry["kind"] == "Perseus":
            greek(raw)
            continue
        image = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_GRAYSCALE)
        if entry["kind"] == "notice":
            number = int(entry["page"].split(".")[-1])
            assert image.shape == (1553, 1200)
            targets[number] = descriptors(image, number, args.scale)
            continue
        page = int(entry["page"])
        source = descriptors(image, 0, args.scale)
        for sheet, target in sorted(targets.items()):
            score, mat = fit(source, target)
            expected = page == 726 + sheet
            row = (entry["file"], page, sheet, int(expected), *score)
            output.append(row)
            if entry["kind"] == "1889" and expected:
                print("1889", page, score, "\n", mat)
                if mat is not None:
                    project(page, mat)
    for proper in (True, False):
        rows = [r for r in output if r[3] == proper]
        counts = [r[5] + r[6] for r in rows]
        print("matching page" if proper else "different page", len(rows),
              "total in range", min(counts), max(counts),
              "fewer of the two bands", min(min(r[5:7]) for r in rows), max(min(r[5:7]) for r in rows))
    if args.out:
        with args.out.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
            writer.writerow(("file", "page", "sheet", "expected", "pairs", "top", "bottom", "median_px"))
            writer.writerows(output)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("folder", type=Path)
    p.add_argument("--download", action="store_true")
    p.add_argument("--archive", type=Path, help="optional .research archive for the two notice sheets")
    p.add_argument("--scale", type=float, default=1.6)
    p.add_argument("--out", type=Path)
    main(p.parse_args())
