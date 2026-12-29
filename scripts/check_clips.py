"""Measure the rectangular crops in the three public 2026 PDFs.

This reads the local image transform next to each clip, so any enclosing
page transform affects them in the same way. Only the unrotated transforms
used in these three files are supported. Writes measurements, no artwork.
Use --inspect to put the four original, already embedded stills in tmp/.
"""
import argparse
import csv
import re
from pathlib import Path
from urllib.parse import quote
import pymupdf
from collect import base, get

DOCS = {
    127: 'offsite/mayday05012026/MDM_ 5_1_26__ Complete.pdf',
    128: 'offsite/mayday06222026/6_25_26_ Presentation-1.pdf',
    129: 'offsite/mayday12062026/MDM_ WINTER_2026.pdf',
}
NUMBER = rb'(-?[\d.]+)\s+'
CLIP = re.compile(NUMBER*4 + rb're\s+W\*?\s+n\s+q\s+' + NUMBER*6 + rb'cm\b')


def bounds(page, im):
    ref, _, width, height, *_, name, _ = im[:9]
    stream = page.read_contents()
    token = b'/' + name.encode() + b' Do'
    if stream.count(token) != 1:
        raise ValueError(f'Check uses of {name} on page {page.number+1}')
    start = stream.split(token)[0].rsplit(b'Q', 1)[-1]
    m = CLIP.search(start)
    if not m:
        raise ValueError(f'Unrecognized clip for {name}')
    x, y, w, h, a, b, c, d, tx, ty = map(float, m.groups())
    assert a > 0 and d < 0 and b == c == 0
    def limit(t):
        return min(1, max(0, t))
    left, right = (width * limit((s-tx)/a) for s in (x, x+w))
    # PDF image space places the first raster row at v = 1.
    top, bottom = (height * limit(1-(s-ty)/d) for s in (y, y+h))
    return (ref, width, height, left, top, right, bottom)


def main(inspect):
    out = Path('evidence/clip-windows.tsv')
    out.parent.mkdir(exist_ok=True)
    with out.open('w', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow('entry page object width height left top right bottom fraction_visible link'.split())
        for entry, key in DOCS.items():
            with pymupdf.open(get(key)) as doc:
                for page in doc:
                    for im in page.get_images():
                        if min(im[2:4]) < 200:  # Braces and other small decorations
                            continue
                        ref, width, height, *xy = bounds(page, im)
                        x0, y0, x1, y1 = xy
                        farea = (x1-x0)*(y1-y0)/(width*height)
                        assert 0 < farea <= 1
                        link = base + quote(key) + f'#page={page.number+1}'
                        w.writerow([entry, page.number+1, ref, width, height,
                                    *(round(n, 3) for n in xy), round(farea, 6), link])
                        if farea < 0.999:
                            print(entry, page.number+1, ref, round(100*farea, 2), '% shown')
                            if inspect:
                                img = doc.extract_image(ref)
                                dest = Path('tmp') / f'clip-{entry}-{page.number+1}.{img["ext"]}'
                                dest.parent.mkdir(exist_ok=True)
                                dest.write_bytes(img['image'])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inspect', action='store_true')
    main(ap.parse_args().inspect)
