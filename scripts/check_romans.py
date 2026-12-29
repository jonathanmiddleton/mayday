"""Locate the setting of the upper-left Bible page on the May 1996 notice.

Run with numpy, opencv-python, pymupdf, Pillow and requests. Reuse local files
via --ad and --book or download the two public originals into .research/.
Pixel rectangles are zero-based, measured from the left and top, end exclusive.
See prior/middle-notes.md for the original fit to two regions. This tests its
predictions on three separate passages against the other pages of Romans and
First Corinthians. No scans or transformed images are written to the repository.
"""
from argparse import ArgumentParser
import csv
from pathlib import Path
import cv2 as cv
import numpy as np
from PIL import Image
import pymupdf
import requests

from collect import get

URL = 'https://upload.wikimedia.org/wikipedia/commons/c/c6/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D1%8F_1900.pdf'
AREAS = {
    '4.17': (104, 684, 264, 747),
    '4.23-24': (289, 288, 421, 374),
    '5.1': (298, 493, 490, 524),
}
MATRIX = np.array([[1.762, .001, 39.8], [.002, 1.9786, 6.6]])
SHIFT = 20


def pdf_path():
    dest = Path('.research/ext/synodal-1900.pdf')
    if not dest.exists():
        response = requests.get(URL, timeout=120)
        response.raise_for_status()
        if not response.content.startswith(b'%PDF-'):
            raise ValueError('Expected a PDF')
        dest.parent.mkdir(exist_ok=True, parents=True)
        dest.write_bytes(response.content)
    return dest


def load_ink(notice):
    image = Image.open(notice).convert('RGBA')
    grey = Image.alpha_composite(Image.new('RGBA', image.size, 'white'), image).convert('L')
    assert grey.size == (1031, 1510)
    return 255 - np.asarray(grey, dtype='f')


def tibetan(ink):
    """Check two reported matches in both directions, with three smoothing scales."""
    left, top = 790, 783
    for (word, w, h, a, b) in [('dkon mchog', 60, 18, (934, 1210), (888, 801)),
                                ('mdzad do', 33, 18, (815, 802), (845, 1066))]:
        for (x, y), (xx, yy) in [(a, b), (b, a)]:
            ranks = []
            for sigma in (.4, .6, .8):
                plane = cv.GaussianBlur(ink, (0, 0), sigma)
                query = plane[y:y+h, x:x+w]
                score = cv.matchTemplate(plane[top:1256, left:1030], query, cv.TM_CCOEFF_NORMED)
                candidates = []
                for _ in range(4):
                    _, value, _, (u, v) = cv.minMaxLoc(score)
                    if abs(u + left - x) > 5 or abs(v + top - y) > 4:
                        candidates.append((value, u + left, v + top))
                    score[max(0, v-4):v+5, max(0, u-5):u+6] = -1
                rank, r = next((j, value) for j, (value, u, v) in enumerate(candidates, 1)
                               if abs(u - xx) <= 1 and abs(v - yy) <= 1)
                ranks.append((rank, round(r, 4)))
            print(word, (x, y), 'to', (xx, yy), 'rank and r at 0.4, 0.6, 0.8', ranks)


def measurements(ink, pdf):
    with pymupdf.open(pdf) as book:
        # Bookmarks identify Romans as pp. 1500–1516 and 1 Corinthians as 1517–1533.
        assert len(book) == 1666
        for page in range(1500, 1534):
            src = book[page - 1]
            scale = 1030 / src.rect.width
            pic = src.get_pixmap(matrix=pymupdf.Matrix(scale, scale), colorspace=pymupdf.csGRAY)
            p = 255 - np.frombuffer(pic.samples, np.uint8).reshape(pic.height, pic.width).astype('f')
            p = cv.GaussianBlur(p, (0, 0), .6)
            for name, (x, y, x1, y1) in AREAS.items():
                gy, gx = np.mgrid[y - SHIFT:y1 + SHIFT, x - SHIFT:x1 + SHIFT]
                points = np.stack((gx, gy, np.ones_like(gx)), axis=2) @ MATRIX.T
                window = cv.remap(p, points.astype('f'), None, cv.INTER_LINEAR)
                scores = cv.matchTemplate(window, ink[y:y1, x:x1], cv.TM_CCOEFF_NORMED)
                _, best, _, xy = cv.minMaxLoc(scores)
                yield (name, page, float(scores[SHIFT, SHIFT]), best, xy[0] - SHIFT, xy[1] - SHIFT)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--ad', type=Path)
    parser.add_argument('--book', type=Path)
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    ink = load_ink(args.ad or get('offsite/96-may1.gif'))
    tibetan(ink)
    rows = list(measurements(ink, args.book or pdf_path()))
    if args.out:
        with args.out.open('w', newline='', encoding='utf8') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerow(['Romans', 'PDF_page', 'fixed_r', 'best_shift_r', 'dx', 'dy'])
            for ref, page, score, best, dx, dy in rows:
                writer.writerow([ref, page, f'{score:.5f}', f'{best:.5f}', dx, dy])
    for name in AREAS:
        target, = [r for r in rows if r[0] == name and r[1] == 1504]
        other = [r for r in rows if r[0] == name and r[1] != 1504]
        fixed = max(other, key=lambda r: r[2])
        moved = max(other, key=lambda r: r[3])
        print(name, '1504', round(target[2], 4), 'best offset', target[4:],
              'controls fixed', round(fixed[2], 4), fixed[1],
              'shifted', round(moved[3], 4), moved[1], moved[4:])
        if target[2] <= moved[3]:
            raise SystemExit('Competing page matches at least as well.')


if __name__ == '__main__':
    main()
