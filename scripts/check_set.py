"""Measure the dark squares using the round fittings as registration points.
Run from the repository root with numpy and opencv-python. No image files needed.
The two sources and conventions are described in chapters/set.md.
"""
import csv
from pathlib import Path
import numpy as np
import cv2

# Local pixel coordinates from the upper left of each uncropped JPEG.
# Number round plates clockwise from a visible one on the right in each image.
# The numbers need not denote the same physical objects in the two views.
SOURCE = {
    'mail': (
        {0: (534, 282), 2: (308, 370), 3: (232, 292), 4: (256, 207),
         5: (335, 156), 7: (512, 197)},
        [(500, 338), (360, 382), (246, 325), (237, 233), (300, 166),
         (487, 170), (538, 242)]),
    'screen': (
        {0: (281, 35), 1: (260, 122), 2: (181.5, 168), 3: (102, 145.5), 4: (65, 77.5)},
        [(277, 91), (214.5, 158), (128, 162), (71, 107), (69, 28)])
}


def measure(tags, plates, squares):
    a = np.array(tags) * np.pi / 4
    xy = np.stack([np.cos(a), np.sin(a)], axis=1)
    h, _ = cv2.findHomography(xy, plates, 0)
    rect = cv2.perspectiveTransform(squares[None], np.linalg.inv(h))[0]
    radius = np.linalg.norm(rect, axis=1)
    phase = (np.arctan2(rect[:, 1], rect[:, 0]) * 4 / np.pi) % 8
    return radius, phase


def experiment():
    rng = np.random.default_rng(1469)
    with Path('evidence/set.csv').open('w', newline='') as output:
        out = csv.writer(output, lineterminator='\n')
        out.writerow(['view', 'part', 'x', 'y', 'sector', 'fraction', 'relative_radius'])
        for name, (markers, windows) in SOURCE.items():
            tags = list(markers)
            plates = np.array(list(markers.values()), float)
            squares = np.array(windows, float)
            radius, phase = measure(tags, plates, squares)
            frac = phase % 1
            print(name, 'mean phase %.4f, range %.4f–%.4f, mean radius %.4f' %
                  (frac.mean(), frac.min(), frac.max(), radius.mean()))
            for i, (x, y) in markers.items():
                out.writerow([name, 'round', x, y, i, '', ''])
            for (x, y), r, p in zip(windows, radius, phase):
                out.writerow([name, 'square', x, y, int(p), round(p % 1, 4), round(r, 4)])
            # Sensitivity to hand placement. This is not a sampling model for film sets.
            tests = []
            for _ in range(2000):
                a = plates + rng.uniform(-1, 1, plates.shape)
                b = squares + rng.uniform(-1, 1, squares.shape)
                _, p = measure(tags, a, b)
                tests.append((p % 1).mean())
            print('Mean phase range after perturbation %.4f–%.4f' % (min(tests), max(tests)))


if __name__ == '__main__':
    experiment()
