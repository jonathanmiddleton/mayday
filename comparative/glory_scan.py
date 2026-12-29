"""Compare the two occurrences of dpal and the strip alongside Geneva, 1996.

Python 3.10+, PyMuPDF, NumPy and OpenCV. No network or file writes. See
glory.md for the scan, measured positions, exploratory choices and limits.
Pixel coordinates in the first embedded JPEG, half-open boxes from top left.
"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path

import cv2
import numpy as np
import pymupdf

FILE = "f791c382c0818177472344ce28e8da42119bb9c3b409a09e5bde33b59d15733f"
IM = "7487750d85ef9ea1ab4a831bdcdceecf603843b40c46806d15663a57040d7e03"
X0, Y0 = 2560, 4640
ROWS = (4967, 5110, 5257, 5399, 5541, 5689, 5833, 5979, 6123, 6276, 6416, 6559)
# Anchors by eye. Left x and approximate y center of each occurrence of
# dkon mchog. First in v19, then v27, heading, v31. Word spacing varies.
WORDS = ((3676, 7110), (5266, 5110), (4675, 7442), (5535, 7598))
SPLIT = ((-60, 170), (115, 350))
DPAL = ((3195, 6920), (3582, 6051))


def read(pdf):
    data = pdf.read_bytes()
    if sha256(data).hexdigest() != FILE:
        raise ValueError("Use 1996-05-01_page24.pdf from the scan list.")
    with pymupdf.open(stream=data, filetype="pdf") as doc:
        data = doc.extract_image(doc[0].get_images()[0][0])["image"]
    if sha256(data).hexdigest() != IM:
        raise ValueError("Different embedded image")
    return cv2.imdecode(np.frombuffer(data, dtype=np.uint8), cv2.IMREAD_GRAYSCALE)


def ink(img, threshold=130, sigma=5):
    dots = (img[Y0:9220, X0:6110] < threshold).astype(np.float32)
    return cv2.GaussianBlur(dots, (0, 0), sigma)


def crop(z, x, y, width, height):
    a, b = x - X0, y - Y0
    return z[b:b + height, a:a + width]


def best(area, pattern):
    r = cv2.matchTemplate(area, pattern, cv2.TM_CCOEFF_NORMED)
    return cv2.minMaxLoc(r)[1::2]


def dpal(img):
    # Independent runs, once for each template direction. Greedily exclude
    # any overlapping placement after selecting a maximum, including self.
    for sigma in (3, 4, 5, 6, 7):
        z = ink(img, sigma=sigma)
        for x, y in DPAL:
            w, h = 165, 90
            r = cv2.matchTemplate(crop(z, 3160, 4800, 2890, 4300),
                                  crop(z, x, y, w, h), cv2.TM_CCOEFF_NORMED)
            places = []
            for _ in range(4):
                val, (a, b) = cv2.minMaxLoc(r)[1::2]
                places.append((round(val, 3), a + 3160, b + 4800))
                r[max(0, b - h + 1):b + h, max(0, a - w + 1):a + w] = -2
            print("dpal", sigma, (x, y), "after self", *places[1:])


def strips(z, x0=5440, height=100, sources=WORDS):
    # First try the opening portion, then the closing portion, in each
    # of the same four comparison words. Both search windows have room for
    # the strip to slide, allowing nearby blank space and letter spacing.
    out = {}
    for y in ROWS:
        strip = crop(z, x0, y - height // 2, 5603 - x0, height)
        parts = []
        for left, right in SPLIT:
            matches = []
            for x, t in sources:
                area = crop(z, x + left, t - 60, right - left, 120)
                value, (a, b) = best(area, strip)
                matches.append((value, x0 - left - a, 60 - height // 2 - b))
            parts.append(matches)
        out[y] = parts
    return out


def ranks(out, component, item=None):
    def value(y):
        block = out[y][component]
        if item is not None:
            return block[item][0]
        return np.mean([p[0] for p in block])
    return sorted((y for y in ROWS if y != 5110), key=value, reverse=True)


def show(z):
    print("y     start end   first four r   last four r")
    out = strips(z)
    for y, parts in out.items():
        scores = np.array([[m[0] for m in p] for p in parts])
        print(y, *[f"{r:.3f}" for r in list(scores.mean(axis=1)) + list(scores.flat)])
    for j in (0, 1):
        win = ranks(out, j)[0]
        print("best except self", win, "implied start x", [m[1] for m in out[win][j]])
        print("individual winners", [ranks(out, j, i)[0] for i in range(len(WORDS))])
    # Same two windows shifted to other sequences of ink. These overlap.
    other = [(4675 + shift, y) for shift in (0, 50, 100, 125, 175, 223)
             for y in (4967, 5110, 5257, 5399, 5979, 6123, 6709)]
    alt = strips(z, sources=other)
    print("other starts", len(other), Counter(
        tuple(ranks(alt, j, i)[0] for j in (0, 1)) for i in range(len(other))))


def vary(img):
    # Exploratory sensitivity grid. No independence between these runs.
    wins = Counter()
    main = Counter()
    for threshold in (100, 115, 130, 145, 160):
        for sigma in (3, 4, 5, 6, 7):
            z = ink(img, threshold, sigma)
            for x in (5436, 5440, 5448, 5460, 5470, 5490):
                for height in (90, 100, 108):
                    out = strips(z, x, height)
                    pair = tuple(ranks(out, j)[0] for j in (0, 1))
                    wins[pair] += 1
                    if x == 5440 and height == 100:
                        main[pair] += 1
    print("fixed window", main)
    print("all settings", wins)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--vary", action="store_true")
    args = parser.parse_args()
    img = read(args.pdf)
    show(ink(img))
    dpal(img)
    if args.vary:
        vary(img)
