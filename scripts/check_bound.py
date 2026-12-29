"""Match the independent library scans to the 26 candidate archive clippings.

Run from the project root with PyMuPDF, Pillow, numpy and OpenCV. No network
calls. Store the original (not OCR) PDFs from the cited collection under
.research/ext/scans and the comparison images at .research/offsite.
Use --write to replace the measurements for the current software versions.
"""
import argparse
import csv
import hashlib
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

import cv2 as cv
import numpy as np
from PIL import Image
import pymupdf

HOME = Path('.research')
LIB = HOME / 'ext' / 'scans'
OUTPUT = Path('evidence/bound-matches.tsv')


def read(path):
    with Path(path).open(encoding='utf8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def tag(rec):
    return rec['entry'] + '.' + rec['part']


def cached(url):
    return HOME / unquote(url.split('/mayday/')[1])


def render(page, width=1250):
    factor = width / page.rect.width
    pix = page.get_pixmap(matrix=pymupdf.Matrix(factor, factor),
                          colorspace=pymupdf.csGRAY, alpha=False)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)


def features(image, limit):
    sift = cv.SIFT_create(nfeatures=limit, contrastThreshold=.045)
    kp, descriptors = sift.detectAndCompute(image, None)
    return np.float32([k.pt for k in kp]), descriptors


def catalogue(pages):
    """One index for all templates, in numeric order. Do not use dates as a feature."""
    wanted = {tag(r) for r in pages}
    matcher = cv.FlannBasedMatcher(dict(algorithm=1, trees=5), dict(checks=64))
    templates = {}
    for r in read('evidence/sources.tsv'):
        if tag(r) not in wanted:
            continue
        with Image.open(cached(r['link'])) as im:
            image = np.array(im.convert('L'))
        points, desc = features(image, 5800)
        templates[len(templates)] = tag(r), points, image.shape
        matcher.add([desc])
    matcher.train()
    assert len(templates) == len(wanted) == 26
    return matcher, templates


def locate(matcher, templates, image):
    """Vote only if one feature is much closer than its nearest alternative.

    Fit a separate affine transform for each proposed match. Report the best
    competitor even when it has only a handful of inliers or is a composite.
    """
    y, desc = features(image, 12000)
    votes = defaultdict(list)
    for u, v in matcher.knnMatch(desc, k=2):
        if u.distance < .80*v.distance:
            votes[u.imgIdx].append(u)
    fits = []
    for i, (name, x, shape) in templates.items():
        pairs = votes[i]
        start = np.float32([x[m.trainIdx] for m in pairs])
        end = np.float32([y[m.queryIdx] for m in pairs])
        transform, mask = (None, None)
        if len(pairs) >= 3:
            transform, mask = cv.estimateAffine2D(start, end, ransacReprojThreshold=5)
        if transform is None:
            fits.append((0, name, 0, 0, None))
        else:
            keep = mask.ravel() != 0
            hull = cv.convexHull(start[keep])
            area = round(100 * cv.contourArea(hull) / np.prod(shape), 1)
            distinct = len(set(tuple(p.round()) for p in start[keep]))
            fits.append((int(mask.sum()), name, distinct, area, transform))
    fits.sort(reverse=True, key=lambda x: (x[0], x[2], x[3]))
    return fits


def compare():
    cv.setNumThreads(1)
    cv.setRNGSeed(17)
    pages = read('evidence/bound.tsv')
    matcher, templates = catalogue(pages)
    docs = {}
    for rec in pages:
        p = LIB / unquote(rec['scan'].split('/')[-1].split('#')[0])
        if p not in docs:
            assert hashlib.sha256(p.read_bytes()).hexdigest() == rec['sha256'], p
            docs[p] = pymupdf.open(p)
        page = docs[p][int(rec['pdf_page'])-1]
        fits = locate(matcher, templates, render(page))
        hits, name, distinct, area, _ = fits[0]
        second, other = fits[1][:2]
        print(f'{tag(rec):>6}  {name:>6} {hits:5d} {distinct:5d} {area:5.1f}%   {other:>6} {second:3d}', flush=True)
        yield dict(entry=rec['entry'], part=rec['part'], winner=name, inliers=hits,
                   locations=distinct, hull_percent=area, other=other, other_inliers=second)
    assert len(docs) == 25


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    results = list(compare())
    assert len(results) == 26
    assert all(r['winner'] == tag(r) for r in results)
    # Conservative repeat checks, chosen after inspecting the first run.
    # Different OpenCV and MuPDF builds can change individual matches.
    assert all(r['locations'] >= 80 and r['hull_percent'] >= 35 for r in results)
    assert all(r['inliers'] > 2*r['other_inliers'] for r in results)
    if not args.write:
        stored = read(OUTPUT)
        assert [(tag(r), r['winner']) for r in results] == [(tag(r), r['winner']) for r in stored]
    if args.write:
        with OUTPUT.open('w', encoding='utf8', newline='') as out:
            writer = csv.DictWriter(out, fieldnames=list(results[0]), delimiter='\t', lineterminator='\n')
            writer.writeheader()
            writer.writerows(results)
        print('PyMuPDF', pymupdf.VersionBind, 'OpenCV', cv.__version__, 'NumPy', np.__version__)


if __name__ == '__main__':
    run()
