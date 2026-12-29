"""Compare the writing on the sword, without publishing any of the scans.

Input locations as in check_bound.py. Run from the repository root. Use
--write to save the column means and their plot. Dependencies and sources
are documented in chapters/hilt.md.
"""
import argparse
import csv
import hashlib
from html import escape
from pathlib import Path

import cv2 as cv
import numpy as np
import pymupdf
from PIL import Image

from check_bound import HOME, LIB, read

# Corners of the rectangular grip, measured in a 1,250-pixel-wide rendering.
# Hance's GIF (799 x 1201) is the coordinate system for the comparison.
# We sample the two papers at double resolution to reduce rounding errors.
GRIP = {'20': (134, 712, 286, 809), '83': (145, 1687, 276, 1770)}
COLUMNS = (117, 197)
BANDS = {'Coordinates': (412, 440), 'Inside grip': (441, 454),
         'Just below': (463, 479), 'Farther below': (482, 512)}
X0, Y0 = 90, 392
TSV = Path('evidence/hilt.tsv')
SVG = Path('figures/hilt.svg')


def paper(rec):
    path = LIB / rec['scan'].split('/')[-1]
    assert hashlib.sha256(path.read_bytes()).hexdigest() == rec['sha256']
    left, top, right, bottom = GRIP[rec['entry']]
    with pymupdf.open(path) as doc:
        page = doc[0]
        f = 1250 / page.rect.width
        box = pymupdf.Rect(left-60, top-56, right+60, bottom+110) / f
        pix = page.get_pixmap(matrix=pymupdf.Matrix(f*2, f*2),
                              colorspace=pymupdf.csGRAY, clip=box)
        image = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
        x = np.arange(138, dtype=np.float32) + X0
        y = np.arange(126, dtype=np.float32) + Y0
        # Grip on the GIF runs x = 111..204, y = 399..457.
        xx, yy = np.meshgrid(2*(left+(x-111)*(right-left)/93)-pix.x,
                             2*(top+(y-399)*(bottom-top)/58)-pix.y)
        return cv.remap(image, xx, yy, cv.INTER_LINEAR).astype(np.float32)


def ink(im):
    # Normalize each sample to the ink and paper in the same local window.
    dark, light = np.percentile(im[5:68, 10:125], [4, 86])
    return np.clip((light-im)/(light-dark), 0, 1).astype(np.float32)


def strips(images, name, sigma):
    a, b = BANDS[name]
    for im in images:
        smoothed = cv.GaussianBlur(im, (0, 0), sigma)
        yield smoothed[a-Y0:b-Y0, COLUMNS[0]-X0:COLUMNS[1]-X0]


def score(x, y):
    return np.corrcoef(x.ravel(), y.ravel())[0, 1]


def peaks(line):
    local = np.where((line[:-2] < line[1:-1]) & (line[2:] < line[1:-1]))[0] + 1
    return sorted(int(i) for i in local[np.argsort(line[local])[-5:]])


def figure(curves, marks):
    art = ['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="555" '
           'viewBox="0 0 1120 555" role="img" aria-labelledby="title desc">',
           '<title id="title">Five peaks inside the grip</title>',
           '<desc id="desc">The strongest marks in the website image line up with the '
           'later print at offsets 8, 15, 23, 30 and 38. The first printing has no '
           'corresponding pattern. All three plots use the same darkness scale.</desc>',
           '<rect width="1120" height="555" fill="#faf8ef"/>']
    ink_color, faint = '#132e38', '#536772'

    def label(x, y, text, size=16, bold=False, color=ink_color, serif=False, anchor='start'):
        font = 'Georgia, Times New Roman, serif' if serif else 'Arial, Helvetica, sans-serif'
        art.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                   f'font-family="{font}" text-anchor="{anchor}" '
                   f'font-weight="{700 if bold else 400}">{escape(text)}</text>')

    label(36, 43, 'Five marks inside the sword grip', 32, True, serif=True)
    label(1085, 40, 'APRIL 1988   /   APRIL 2008', 15, True, faint, anchor='end')
    label(36, 78, 'Mean darkness by column, below the coordinates and above the bottom rule. Same scale throughout.', 18, color=faint)
    x = lambda i: 258 + 10*i
    for k in marks:
        art.append(f'<path d="M{x(k)} 118 V484" stroke="#cfb992" stroke-dasharray="4 4"/>')
        label(x(k), 111, str(k), 15, True, '#895b1a', anchor='middle')
    style = [('First printing', '1988 newspaper', '#64767c'),
             ('Hance’s copy', 'On the site by 2005', '#a64730'),
             ('Reused strip', '2008 newspaper', '#18776e')]
    for i, (data, (name, source, color)) in enumerate(zip(curves, style)):
        bottom = 217 + 133*i
        label(36, bottom-40, name, 21, True, color)
        label(36, bottom-14, source, 16, color=faint)
        for j in [0, 1, 2, 3]:
            y = bottom - j*32
            art.append(f'<path d="M258 {y} H1048" stroke="{"#9eaaa8" if j==0 else "#e4e3d8"}"/>')
            if j in (0, 3):
                label(1088, y+5, '0.3' if j else '0', 14, color=faint, anchor='end')
        points = ' '.join(f'{x(k)},{bottom-320*value:.1f}' for k, value in enumerate(data))
        art.append(f'<polyline fill="none" stroke="{color}" stroke-width="2.6" points="{points}"/>')
        if i:
            for k in marks:
                art.append(f'<circle cx="{x(k)}" cy="{bottom-320*data[k]:.1f}" r="4.2" fill="{color}"/>')
    label(36, 529, 'Column offsets start at zero at x = 117 on the website image. Higher peaks indicate more ink.', 16, color=faint)
    art.append('</svg>')
    SVG.write_text('\n'.join(art)+'\n', encoding='utf8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    records = {r['entry']: r for r in read('evidence/bound.tsv')}
    file = HOME / 'offsite' / '88-may1.gif'
    with Image.open(file) as im:
        assert im.size == (799, 1201)
        web = np.array(im.convert('L'), dtype=np.float32)[Y0:Y0+126, X0:X0+138]
    images = list(map(ink, (paper(records['20']), web, paper(records['83']))))
    for name in BANDS:
        first, copy, last = strips(images, name, 1)
        print(f'{name:<18} {score(first, copy): .4f} {score(last, copy): .4f}')
    for blur in (.6, .8, 1, 1.2, 1.4):
        first, copy, last = strips(images, 'Inside grip', blur)
        scores = [score(copy, np.roll(last, shift, axis=1)) for shift in range(80)]
        left = peaks(copy.mean(axis=0))
        right = peaks(last.mean(axis=0))
        print(f'Blur {blur:>3}  r = {scores[0]:.3f}   {left}   {right}')
        assert np.argmax(scores) == 0 and scores[0] > .75
        assert max(abs(i-j) for i, j in zip(left, right)) <= 1
    data = [x.mean(axis=0) for x in strips(images, 'Inside grip', 1)]
    marks = peaks(data[1])
    assert marks == peaks(data[2]) == [8, 15, 23, 30, 38]
    if args.write:
        with TSV.open('w', newline='') as stream:
            writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
            writer.writerow(['offset','paper_1988','hance','paper_2008'])
            for i, values in enumerate(zip(*data)):
                writer.writerow([i] + [f'{v:.6f}' for v in values])
        figure(data, marks)
    else:
        stored = read(TSV)
        for key, y in zip(['paper_1988','hance','paper_2008'], data):
            assert np.allclose([float(x[key]) for x in stored], y, atol=.005)


if __name__ == '__main__':
    main()
