"""Test Juls's reading of the London pair. Run from the root with NumPy and OpenCV.

All images are scans from the Hance archive. Angles are measured on the
scan clockwise from image up. No photographs or crops leave the cache.
"""
from itertools import product
from pathlib import Path
import csv
import cv2 as cv
import numpy as np
from collect import get

# Hand-picked hub and approximate radius in original image pixels.
SINGLES = [
    ('near', '07/photo3', 242.3, 239.35, 21.0),
    ('far',  '08/photo1', 115.45, 419.65, 15.3),
]
DELTA = 0.6


def read(name):
    key = 'offsite/letters032100/letter' + name + '.jpg'
    return cv.imread(str(get(key)), cv.IMREAD_GRAYSCALE)


def angle(image, x, y, r, start=40, stop=88, inner=.26, outer=.83):
    degrees = np.arange(start, stop, .2)
    theta = np.deg2rad(degrees[:, None])
    along = r * np.linspace(inner, outer, 46)
    px = (x + np.sin(theta) * along).astype(np.float32)
    py = (y - np.cos(theta) * along).astype(np.float32)
    values = cv.remap(image.astype(np.float32), px, py, cv.INTER_LINEAR)
    return round(degrees[values.mean(axis=1).argmin()].item(), 1)


def report(name, image, x, y, radius):
    offsets = (-DELTA, 0, DELTA)
    minutes = [angle(image, x+i, y+j, radius) for i, j in product(offsets, repeat=2)]
    outer = angle(image, x, y, radius, inner=.42, outer=.86)
    hour = angle(image, x, y, radius, 97, 150, .19, .44)
    return [name, round(x, 2), round(y, 2), round(radius, 2),
            minutes[4], round(minutes[4]/6, 2), min(minutes), max(minutes),
            outer, hour]


def fit(single, pair):
    detector = cv.SIFT_create(contrastThreshold=.012)
    ka, da = detector.detectAndCompute(single, None)
    kb, db = detector.detectAndCompute(pair, None)
    pairs = cv.BFMatcher().knnMatch(da, db, k=2)
    matches = [m for m, n in pairs if m.distance < .72*n.distance]
    source = np.float32([ka[m.queryIdx].pt for m in matches])
    target = np.float32([kb[m.trainIdx].pt for m in matches])
    matrix, mask = cv.estimateAffine2D(source, target, ransacReprojThreshold=2)
    return int(mask.sum()), matrix


def main():
    cv.setRNGSeed(97)
    pair = read('07/photo1')
    rows = []
    for label, filename, x, y, r in SINGLES:
        single = read(filename)
        rows.append(report(label, single, x, y, r) + ['', ''])
        # Exclude the lower street from the feature matching.
        single[round(y+150):] = 190
        _, matrix = fit(single, pair)
        u, v = matrix @ np.array([x, y, 1])
        halves = []
        for right in [False, True]:
            sheet = pair.copy()
            if right:
                sheet[:, :475] = 255
            else:
                sheet[:, 480:] = 255
            count, _ = fit(single, sheet)
            halves.append(count)
        assert halves[label == 'far'] > 5 * halves[label != 'far']
        rows.append(report('paired ' + label, pair, u, v, r * matrix[0, 0]) + halves)
    with Path('evidence/clocks.csv').open('w', newline='') as stream:
        out = csv.writer(stream, lineterminator='\n')
        out.writerow(['view', 'hub_x_px', 'hub_y_px', 'radius_px',
                      'minute_deg', 'minutes_past', 'min_deg', 'max_deg',
                      'outer_minute_deg', 'hour_deg', 'left_inliers', 'right_inliers'])
        out.writerows(rows)
    for row in rows:
        print(*row)
    print('Near minus far, in minutes',
          *(round((rows[i][4]-rows[i+2][4])/6, 2) for i in [0, 1]))


if __name__ == '__main__':
    main()
