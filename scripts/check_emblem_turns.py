"""Independent sensitivity check. OpenCV with findTransformECCWithMask.

The three comparisons of four placements in the output motivated this wider search.
Try all box pairs, once as printed and once with the earlier box reflected.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
import math
from pathlib import Path

import cv2 as cv
import numpy as np

from check_emblems import (DATA, INVENTORY, cases, direct, distinct_pairs, drawings,
                           measured, score)
from measure_emblems import LOW, ROOT, faces, load

M = np.uint8(LOW) * 255
MASK = np.full((71, 118), 255, np.uint8)
FRAMES = {}


def init(frames):
    global FRAMES
    FRAMES = {k: cv.GaussianBlur(q, (0, 0), 1.5) for k, q in frames.items()}


def corr(a, b, mask):
    a, b = a[mask], b[mask]
    a -= a.mean()
    b -= b.mean()
    return np.dot(a, b) / max(.001, math.sqrt(np.dot(a, a) * np.dot(b, b)))


def align(u, v):
    best = (-2., -2.)
    for angle in (0, -10, 10, -20, 20):
        h = cv.getRotationMatrix2D((58, 35), angle, 1).astype("float32")
        try:
            _, r = cv.findTransformECCWithMask(
                u, v, M, MASK, h, cv.MOTION_AFFINE, (3, 30, 1.e-5), 1)
        except cv.error:  # Failed to converge
            continue
        if not .6 < np.linalg.det(r[:, :2]) < 1.6:
            continue
        if abs(r[0, 1]) > .57 or abs(r[1, 0]) > .57 or r[0, 0] < .65 or r[1, 1] < .65:
            continue
        if max(abs(r @ (58, 35, 1) - (58, 35))) > 9:
            continue
        q = cv.warpAffine(v, r, (118, 71), flags=cv.INTER_LINEAR + cv.WARP_INVERSE_MAP,
                          borderMode=cv.BORDER_REPLICATE)
        rim = corr(u, q, LOW)
        if rim > best[0]:
            best = (rim, corr(u, q, faces.CORE))
    return best


def turn(pair):
    a, b = pair
    u, v = FRAMES[a], FRAMES[b]
    return tuple(sorted(pair)), align(u, v), align(u, cv.flip(v, 1))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--cache", type=Path, default=ROOT / ".research")
    p.add_argument("--examples", action="store_true")
    args = p.parse_args()
    examples = [("S2.25b", k) for k in ("99.1d", "100.1", "113.2")]
    frames = load(args.cache, {a for trial in examples for a in trial} if args.examples else None)
    init(frames)
    for example in examples:
        print(example, turn(example)[1])
    if args.examples:
        return
    pairs = [(b, a) for a, b in combinations(frames, 2)]
    with ProcessPoolExecutor(args.workers, initializer=init, initargs=(frames,)) as pool:
        tests = list(pool.map(turn, pairs, chunksize=15))
    print("Tests in each direction", len(tests))
    ref = measured(DATA / "emblem-matches.tsv")
    for mirror in (False, True):
        m = {key: min(inverted if mirror else upright) for key, upright, inverted in tests}
        ok = direct(m)
        print("Reflected", mirror, "hits", sum(ok(*k) for k in m), "max", max(m.values()))
        diff = [(a, b) for a, b in m if ok(a, b) and "?" not in (
            INVENTORY[a]["hairs"], INVENTORY[b]["hairs"])
            and INVENTORY[a]["hairs"] != INVENTORY[b]["hairs"]]
        print("Mismatches in hair count", diff)
        print("Alternates", sum(ok(k, k[:-1]) for k in INVENTORY if k.endswith("H")))
        print("Late", score(cases(drawings(), ok), 70))
        print("Multi", distinct_pairs(drawings(False, False, True), ok))
        if not mirror:
            print("New matches to the black head",
                  [k for k in m if ok(*k) and "S2.25b" in k and ref.get(k, 0) < .90])


if __name__ == "__main__":
    main()
