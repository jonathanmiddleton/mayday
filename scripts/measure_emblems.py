"""Measure similarities between the marked Mayday heads, using local files.

Full run: python3 scripts/measure_emblems.py --workers 4
For a quick check of specific examples use --examples. See chapters/emblem-study.md.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

import cv2 as cv
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from comparative import faces

DATA = ROOT / "evidence"
RIM = faces.RIM.copy()
# Fit the lower sides and chin only. The central rectangle is never fitted.
LOW = (faces.Y >= 14) & ((faces.X <= 24) | (faces.X >= 94) | (faces.Y >= 67))
CACHE = {}
FIELDS = ["later", "earlier", "rim", "inside", "sides", "inside_from_sides"]
cv.setNumThreads(1)


def patch(im, row, invert=False):
    x, y, w, h = (int(row[k]) for k in ("x", "y", "width", "height"))
    a = im[y:y + h, x:x + w]
    if a.shape != (h, w):
        raise ValueError(row["mark"])
    method = cv.INTER_AREA if w >= 118 else cv.INTER_LINEAR
    return cv.resize((255 - a if invert else a).astype("float32"), (118, 71),
                     interpolation=method)


def load(cache, keys=None):
    frames = {}
    for row in faces.table(DATA / "emblems.tsv"):
        mark = row["mark"]
        if keys is not None and mark not in keys:
            continue
        im = faces.read(cache, row["source"], row["page"],
                        row["use"] == "paper", row["sha256"])
        frames[mark] = patch(im, row, row["ink"] == "white")
    return frames


def press(cache):
    # Independently displayed issue pages, never part of the search population.
    result = {}
    for row in faces.table(DATA / "emblem-press.tsv"):
        path = cache / "ext" / "issues" / row["file"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(path.name)
        with Image.open(path) as im:
            result[row["mark"]] = patch(np.array(im.convert("RGB").convert("L")), row)
    return result


def measure(a, b, sigma=1.5):
    # Run the original test and refit with the entire top omitted.
    try:
        faces.RIM = RIM
        first = faces.compare(a, b, sigma)[2:]
        faces.RIM = LOW
        second = faces.compare(a, b, sigma)[2:]
    finally:
        faces.RIM = RIM
    return first + second


def start(frames):
    global CACHE
    CACHE = frames


def score(pair):
    a, b = pair
    return (a, b, *measure(CACHE[a], CACHE[b]))


def search(frames, workers, output, reverse, full):
    tags = list(frames)
    trials = [(a, b) if reverse else (b, a)
              for a, b in itertools.combinations(tags, 2)]
    kept = 0
    with output.open("w", newline="", encoding="utf-8") as dest, \
            ProcessPoolExecutor(workers, initializer=start, initargs=(frames,)) as pool:
        writer = csv.writer(dest, delimiter="\t", lineterminator="\n")
        writer.writerow(FIELDS)
        for a, b, r, c, s, t in pool.map(score, trials, chunksize=30):
            # Keep borderline pairs too. Display six decimals, never promote by rounding.
            if full or max(min(r, c), min(s, t)) >= .84 or a.rstrip("H") == b.rstrip("H"):
                writer.writerow([a, b, *(f"{v:.6f}" for v in (r, c, s, t))])
                kept += 1
    print(len(tags), "boxes,", len(trials), "pairs,", kept, "saved")


EXAMPLES = [
    ("5.1", "3.1"), ("7.1", "6.1"), ("9.1", "4.1"), ("10.1", "9.1"),
    ("79.1H", "82.1"), ("95.1", "93.1"), ("96.1", "93.1"), ("96.1", "95.1"),
    ("100.1", "99.1d"), ("113.2", "99.1d"), ("113.4", "99.1b"),
    ("S2.25a", "112.3"), ("S2.25b", "113.2"), ("S2.25b", "99.1d"),
    ("125.1", "124.1"), ("125.2b", "125.1"), ("125.9", "125.1"),
    ("128.6", "S2.3"), ("128.5", "S2.13"),
]


def examples(cache):
    frames = load(cache, set(itertools.chain.from_iterable(EXAMPLES)))
    print("Comparisons in both directions. Each value is the smaller correlation.")
    for a, b in EXAMPLES:
        vals = []
        for x, y in ((a, b), (b, a)):
            for sigma in (1., 1.5, 2.):
                r, c, s, t = measure(frames[x], frames[y], sigma)
                vals.append("%.3f/%.3f" % (min(r, c), min(s, t)))
        print(a, b, *vals)
    papers = press(cache)
    for a, b in (("95.1", "93.1"), ("96.1", "93.1"), ("96.1", "95.1"),
                 ("100.1", "99.1d"), ("113.2", "99.1d"), ("113.4", "99.1b")):
        print("Press", a, b, *(f"{s:.3f}" for s in measure(
            papers[a] if a in papers else frames[a], papers[b])))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, default=ROOT / ".research")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--out", type=Path)
    p.add_argument("--full", action="store_true")
    p.add_argument("--reverse", action="store_true")
    p.add_argument("--examples", action="store_true")
    a = p.parse_args()
    if a.examples:
        examples(a.cache)
    else:
        if not a.out and (a.full or a.reverse):
            p.error("Choose --out for a sensitivity run")
        search(load(a.cache), a.workers, a.out or DATA / "emblem-matches.tsv",
               a.reverse, a.full)


if __name__ == "__main__":
    main()
