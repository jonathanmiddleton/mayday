"""Recount the border digits in December 2009. Python 3.10+ and Pillow.

Two JPEGs, same lettering at different resolutions. Input order as below.
An optional local font check runs hb-shape (HarfBuzz) on digits, no rendering.
No network required. See border.md for the test and limitations.
"""
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
from statistics import median
from subprocess import check_output

from parting import FRAME

# First variable holding a segment is the axis of progression within the line.
# The second gives parallel transects through a distinct stroke on each glyph.
# All ranges are half-open, zero-based pixels, clockwise from the top side.
CROPS = (
    ("7325aa1607d29984b226f3c6c0a543b5cee68226b4f2e35554874c9050ad90b8",
     (659.5, 189), ((87, 752, 145, 150), (162, 343, 753, 757),
                    (90, 747, 348, 350), (162, 343, 83, 86))),
    ("3ca6f2043fb7762ddcec03d03cf3ff290b5509a138417812a86214f5d48e758b",
     (916.5, 261), ((775, 1696, 295, 300), (315, 568, 1698, 1703),
                    (778, 1691, 575, 578), (315, 568, 769, 773))),
)


def midpoints(row, threshold):
    result = []
    start = None
    for i, v in enumerate(row + [255]):
        if v < threshold:
            if start is None:
                start = i
        elif start is not None:
            result.append((start+i-1)/2)
            start = None
    return result


def fit(points):
    x0, y0 = (len(points)-1)/2, sum(points)/len(points)
    pitch = (sum((i-x0)*(v-y0) for i,v in enumerate(points)) /
             sum((i-x0)**2 for i in range(len(points))))
    error = max(abs(y0+(i-x0)*pitch-v) for i,v in enumerate(points))
    return pitch, error


def image(path, spec):
    from PIL import Image
    digest, dims, regions = spec
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("Expected the original JPEG for " + path.name)
    with Image.open(path) as im:
        gray = im.convert("L")
    pixels = gray.load()
    lines = []
    for n,(start,stop,u,v) in enumerate(regions):
        lines.append([[pixels[k,j] if n % 2 else pixels[j,k]
                       for j in range(start,stop)] for k in range(u,v)])
    print(path.name, "frame spans", *dims)
    for threshold in (96, 112, 128, 144, 160):
        sets = [sorted({len(midpoints(row, threshold)) for row in side}) for side in lines]
        print("Threshold", threshold, "detected counts by side", sets)
    pitches = []
    gaps = []
    for n, side in enumerate(lines):
        tracks = [midpoints(row, 128) for row in side]
        assert all(len(x) == FRAME[n] for x in tracks)
        centers = [median(x) for x in zip(*tracks)]
        pitch, error = fit(centers)
        pitches.append(pitch)
        # Allow one full-width final digit on top. All preceding ones are
        # narrower in the example from Arial, whose repeated pair kerns.
        length = pitch * (len(centers) + (152/987 if n == 0 else 0))
        gaps.append(dims[n%2] - length)
        print(f"Digit {n+1} n={len(centers)} pitch={pitch:.5f} max error={error:.3f}"
              f" remaining width={gaps[-1]:.3f}")
    low = max(0, max(a-b for a,b in zip(gaps,pitches)))
    high = min(gaps)
    print("1/3 ratio", pitches[0]/pitches[2], "Arial", 987/1139)
    print(f"Combined end clearance compatible with filling to capacity: ({low:.3f}, {high:.3f}]")
    print("Fixed total clearance vs capacity, in pixels for this image")
    for spare in [0, 2, 4, 6, 8, 12]:
        estimates = [int((dims[i%2] - spare) / p - (152/987 if i == 0 else 0))
                     for i,p in enumerate(pitches)]
        print(spare, estimates, sum(estimates))


def shape(path):
    print(path.name, sha256(path.read_bytes()).hexdigest())
    for args in ([], ['--features=-kern']):
        cmd = ['hb-shape', str(path), '111222333444', '--output-format=json', *args]
        print(" ".join(cmd), [g["ax"] for g in json.loads(check_output(cmd))])


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('clipping', type=Path)
    parser.add_argument('newspaper', type=Path)
    parser.add_argument('--font', type=Path)
    args = parser.parse_args()
    for path, spec in zip((args.clipping, args.newspaper), CROPS):
        image(path, spec)
    if args.font:
        shape(args.font)
