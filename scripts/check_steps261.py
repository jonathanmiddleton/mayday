"""Measure the stepped square on page 3 of the February 2007 packet W261.

Python 3, NumPy, SciPy and Pillow. Pass --image PATH for an offline run.
The public image is 800 x 1036 pixels. Only measurements are printed.
See prior/mail-middle-notes.md for the earlier reader proposals.
"""
import argparse
from dataclasses import dataclass
import io
from pathlib import Path
import urllib.request

import numpy as np
from PIL import Image
from scipy.ndimage import find_objects, label
from scipy.optimize import least_squares


ROOT = Path(__file__).resolve().parents[1]
ITEM = 'offsite/delivery02062007/003.jpg'
LOCAL = ROOT / '.research' / ITEM
PUBLIC = 'http://www.maydaymystery.org/mayday/' + ITEM


def image(path):
    if path is None:
        path = LOCAL
        if not path.exists():
            for site in (PUBLIC, PUBLIC.replace('www.', '')):
                try:
                    with urllib.request.urlopen(site, timeout=35) as response:
                        path = io.BytesIO(response.read())
                    break
                except OSError:
                    if site != PUBLIC:
                        raise
    with Image.open(path) as scan:
        if scan.size != (800, 1036):
            raise ValueError(f'Expected 800 x 1036 pixels. Got {scan.size}')
        return np.asarray(scan.convert('L'))


@dataclass(frozen=True)
class Box:
    x: int
    y: int
    width: int
    height: int
    area: int

    @property
    def center(self):
        return (self.x + (self.width - 1) / 2, self.y + (self.height - 1) / 2)

    def radius(self, center):
        # Farthest horizontal and vertical distances from the white
        # square's center, averaged to reduce sensitivity to rotation.
        x, y = center
        dx = max(x - self.x, self.x + self.width - 1 - x)
        dy = max(y - self.y, self.y + self.height - 1 - y)
        return (dx + dy) / 2

    def horizontal_share(self, adjust=False):
        # The bounding box includes both arms at their joint. Estimate
        # their common thickness from the area for an optional correction.
        w, h = self.width, self.height
        t = self.area / (w + h) if adjust else 0
        return (w - t) / (w + h - 2 * t)


def boxes(mask):
    # Four-neighbor connectivity. Do not join strips touching diagonally.
    regions, _ = label(mask)
    sizes = np.bincount(regions.ravel())
    for number, (rows, cols) in enumerate(find_objects(regions), start=1):
        if sizes[number] < 100 or rows.start == 0 or cols.start == 0:
            continue
        if rows.stop == mask.shape[0] or cols.stop == mask.shape[1]:
            continue
        yield Box(cols.start, rows.start, cols.stop - cols.start,
                  rows.stop - rows.start, int(sizes[number]))


def measure(gray, threshold):
    pieces = list(boxes(gray >= threshold))
    core = max(pieces, key=lambda box: box.area)
    pieces.remove(core)
    pieces.sort(key=lambda box: box.radius(core.center), reverse=True)
    outer = max(boxes(gray < threshold), key=lambda box: box.area)
    return outer, core, pieces


def rms(diff):
    return np.sqrt(np.mean(np.square(diff)))


def split(n, steps):
    # Right edge, top edge, left edge, bottom edge.
    return 1 - np.abs(n % (2 * steps) - steps) / steps


def compare_counts(pieces):
    n = np.arange(1, len(pieces) + 1)
    for corrected in (False, True):
        fraction = np.array([box.horizontal_share(corrected) for box in pieces])
        scores = {k: rms(fraction - split(n, k)) for k in range(2, 22)}
        winner = min(scores, key=scores.get)
        gap = abs(fraction - split(n, winner))
        print('Adjusted' if corrected else 'Raw', 'width fraction')
        print(f'  Best 2..21 steps: {winner}. Largest error: {max(gap):.4f}')
        print('  RMS by steps  ' + '  '.join(f'{k} {scores[k]:.4f}' for k in range(5, 10)))


def compare_radii(outer, core, pieces):
    n = np.arange(1, len(pieces) + 1)
    radius = np.array([box.radius(core.center) for box in pieces])
    side = np.array([box.width + box.height for box in pieces]) / (2 * radius)
    print('Width + height divided by estimated side',
          f'min {min(side):.4f}, max {max(side):.4f}, RMS from 1 {rms(side - 1):.4f}')
    pred = np.polyfit(n, radius, 2)
    print('Quadratic coefficients for n², n and constant:', np.round(pred, 6))
    # Geometric fits minimize the same pixel error as polynomial fits.
    print('Radius RMS (px)                  All 21     Train 1-14, test 15-21')
    models = {}
    for count in (len(n), 14):
        a, b = n[:count], radius[:count]
        test = slice(count, None) if count < len(n) else slice(None)
        fits = {name: np.polyval(np.polyfit(a, b, order), n)
                for order, name in ((1, 'Linear'), (2, 'Quadratic'))}
        fit = least_squares(lambda p: p[0] * p[1] ** a - b, [370, 0.945])
        fits['Geometric'] = fit.x[0] * fit.x[1] ** n
        ratio = ((1 + np.sqrt(5)) / 2) ** (-n / 7)
        scale = np.dot(b, ratio[:count]) / np.dot(ratio[:count], ratio[:count])
        fits['Golden factor per 7'] = scale * ratio
        for name, values in fits.items():
            models.setdefault(name, []).append(rms((values - radius)[test]))
    for name, (whole, last) in models.items():
        print(f'  {name:28s} {whole:8.3f} {last:15.3f}')

    # A compact description chosen after looking at the data. The
    # free quadratic is the test of the trend independent of this form.
    lo, hi = core.width / 2, outer.width / 2
    print('Trial positions of quadratic minimum (in steps)')
    for k in (22, 23, 24, 25, 26):
        trial = lo + (hi - lo) * (1 - n / k) ** 2
        print(f'  {k}  RMS {rms(radius - trial):.3f} px')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--image', type=Path)
    args = parser.parse_args()
    gray = image(args.image)
    outer, core, pieces = measure(gray, 175)
    print('Outer', outer, '\nCore ', core)
    print(' n   left   top  width height   area   radius   fraction   adjusted')
    for n, part in enumerate(pieces, 1):
        print(f'{n:2d} {part.x:6d} {part.y:5d} {part.width:6d} {part.height:6d}'
              f' {part.area:6d} {part.radius(core.center):8.1f}'
              f' {part.horizontal_share():10.4f} {part.horizontal_share(True):10.4f}')
    if len(pieces) != 21:
        raise ValueError('Different number of components. Check source and image size.')
    compare_counts(pieces)
    compare_radii(outer, core, pieces)
    print('Sensitivity to minimum white level')
    for level in (150, 160, 170, 175, 180, 185, 190, 195, 200):
        _, _, bands = measure(gray, level)
        msg = f'  {level}  {len(bands):2d} components'
        if len(bands) == 21:
            fractions = np.array([piece.horizontal_share() for piece in bands])
            msg += f'  raw width RMS {rms(fractions - split(np.arange(1, 22), 7)):.4f}'
        print(msg)


if __name__ == '__main__':
    main()
