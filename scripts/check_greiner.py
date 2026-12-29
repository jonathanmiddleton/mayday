"""Recover the printed numbers of equations behind the 1997 light cone.

No source images are written. Inputs are a local copy of Greiner (1990,
first English edition, printed p.129) and Hance's original GIF.
Requires numpy, opencv-python-headless, PyMuPDF, Pillow.
"""
import argparse
import csv
from hashlib import sha256
from math import cosh, sinh, exp, isclose
from pathlib import Path

import cv2 as cv
import numpy as np
import pymupdf
from PIL import Image

# Boxes chosen for legibility after looking at both sources. Coordinates
# are left/top inclusive and right/bottom exclusive on the book image
# normalized to width 791. This is a check of a proposed identification.
pieces = {
    "6.10b inverse tanh": (123, 146, 306, 181),
    "6.11 start of line 1": (134, 206, 240, 243),
    "6.11 start of line 2": (128, 245, 238, 285),
    "6.11 end of line 2": (270, 246, 394, 289),
    "6.12 first exponential": (134, 344, 193, 362),
    "6.12 cubic term": (313, 365, 445, 400),
    "6.12 odd powers": (286, 403, 443, 443),
    "6.13 exponential and spinors": (91, 516, 253, 553),
    "6.13 first two columns": (206, 557, 309, 623),
    "6.14 first spinor": (158, 669, 273, 730),
    "6.14 second spinor": (296, 663, 465, 736),
    "6.14 third spinor": (207, 736, 260, 795),
    "6.14 fourth spinor (left portion)": (296, 736, 400, 800),
}


def prepare(pdf, gif):
    for path in (pdf, gif):
        print(sha256(path.read_bytes()).hexdigest(), path)
    with pymupdf.open(pdf) as doc:
        p = doc[141]
        z = 791 * 3 / p.rect.width
        b = p.get_pixmap(matrix=pymupdf.Matrix(z, z), colorspace=pymupdf.csGRAY)
        book = 255 - np.frombuffer(b.samples, np.uint8).reshape(b.height, b.width)
    ad = np.array(Image.open(gif).convert('L'))
    assert ad.shape == (1606, 1060)
    # The GIF uses only eight gray values. Ignore the two darkest
    # (mostly foreground ink) and the two lightest (mostly paper).
    ink = np.clip(192.0 - ad, 0, 130).astype(np.float32)
    ink[ad <= 16] = 0
    return book.astype(np.float32), cv.GaussianBlur(ink, (3, 3), .6)


def locate(ink, template):
    # Same window and scale trials for both orientations.
    x0, y0, x1, y1 = 240, 440, 840, 1330
    zone = ink[y0:y1, x0:x1]
    candidates = []
    for pct in range(90, 111):
        t = cv.resize(template, None, fx=pct/300, fy=pct/300, interpolation=cv.INTER_AREA)
        corr = cv.matchTemplate(zone, t, cv.TM_CCOEFF_NORMED)
        _, peak, _, (x, y) = cv.minMaxLoc(corr)
        candidates.append((peak, x+x0, y+y0, pct))
    peak, x, y, pct = max(candidates)
    return round(peak, 5), x, y, pct


def compare(book, ink):
    with Path('evidence/greiner.tsv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['book_piece', 'x0', 'y0', 'x1', 'y1', 'best_r', 'ad_left',
                    'ad_top', 'scale_pct', 'mirror_best_r', 'mirror_left', 'mirror_top',
                    'mirror_scale_pct'])
        for label, (x, y, x1, y1) in pieces.items():
            piece = book[3*y:3*y1, 3*x:3*x1]
            best = locate(ink, piece)
            mirror = locate(ink, np.fliplr(piece))
            print(label, best, mirror[0])
            w.writerow([label, x, y, x1, y1, *best, *mirror])


def check_physics():
    identity = np.eye(4)
    reverse = np.fliplr(identity)
    for rapidity in (0, .8, -1.2, 2, 7):
        t = rapidity / 2
        boost = cosh(t)*identity - sinh(t)*reverse
        inverse = cosh(t)*identity + sinh(t)*reverse
        assert np.allclose(boost @ inverse, identity)
        got = np.linalg.eigvalsh(boost)
        expected = sorted([exp(-t), exp(t)]*2)
        assert np.allclose(got, expected)
        assert isclose(float(np.linalg.det(boost)), 1, abs_tol=1e-10)
        print('rapidity', rapidity, 'eigenvalues', got)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--book', type=Path, default=Path('.research/ext/greiner.pdf'))
    parser.add_argument('--ad', type=Path, default=Path('.research/offsite/97-may1.gif'))
    parser.add_argument('--physics-only', action='store_true')
    args = parser.parse_args()
    check_physics()
    if not args.physics_only:
        compare(*prepare(args.book, args.ad))
