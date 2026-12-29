"""Measure the partial date in the two bottom repeats of the 1994 ad.

Run offline from the repository root with the PDF in .research/ext/scans/
(see chapters/scans.md) and the 1998 MathSoft table in
.research/ext/mathsoftTable.html (link in chapters/cycle.md).
The measurements describe a scan, not a classifier for other handwriting.
"""
import csv
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re

from bs4 import BeautifulSoup
import numpy as np
from PIL import Image
import pymupdf

ROOT = Path('.research/ext')
# Each tuple gives the top of a horizontal band and the x bounds of
# (month, slash, day, slash, 8, 9), half open, in the embedded photograph.
# The last window stops short of the closing parenthesis.
COPIES = {
    'left':  (9581, [1518, 1570, 1605, 1630, 1656, 1695, 1736]),
    'right': (9635, [4405, 4455, 4489, 4514, 4545, 4583, 4617]),
}


def photo():
    with open('evidence/bound.tsv', encoding='utf8') as f:
        r = next(r for r in csv.DictReader(f, delimiter='\t') if r['entry'] == '46')
    data = (ROOT/'scans'/r['scan'].split('/')[-1]).read_bytes()
    assert sha256(data).hexdigest() == r['sha256']
    with pymupdf.open(stream=data, filetype='pdf') as d:
        (xref, *rest), = d[0].get_images()
        with Image.open(BytesIO(d.extract_image(xref)['image'])) as im:
            assert im.size == (6081, 9891)
            return np.asarray(im.convert('L'))


def width(fragment, threshold, depth):
    dark = fragment < threshold
    # Align the tops independently. The two slashes begin much higher.
    rows = np.flatnonzero(dark.sum(axis=1) >= 2)
    top = int(rows[0])
    assert top+depth <= fragment.shape[0]
    support = np.flatnonzero(dark[top:top+depth].sum(axis=0) >= 2)
    return int(support[-1]-support[0]+1)


def examine():
    data = photo()
    print('copy  threshold  depth | month  day  8  9   (pixels)')
    for name, (y, edges) in COPIES.items():
        for limit in [100, 120, 140, 160]:
            for h in [10, 12]:
                values = [width(data[y:y+30, edges[i]:edges[i+1]], limit, h)
                          for i in (0, 2, 4, 5)]
                month, day, eight, nine = values
                print(f'{name:5} {limit:7} {h:8} |', *(f'{v:3}' for v in values))
                assert 2 * day <= eight and day <= 12 and eight >= 22 and month >= 28 and nine >= 18
    with open('evidence/cast.tsv', encoding='utf8') as f:
        candidates = [r['date'] for r in csv.DictReader(f, delimiter='\t')
                      if r['date'][:4] == '1989']
    print('Indexed 1989 dates:', *candidates)
    assert [s for s in candidates if s.endswith('-01')] == ['1989-05-01']


def table():
    raw = (ROOT/'mathsoftTable.html').read_bytes()
    print('MathSoft document', sha256(raw).hexdigest())
    soup = BeautifulSoup(raw, 'html.parser')
    rows = [cell.get_text(strip=True) for tr in soup.select('tr') if (cell := tr.find('td'))]
    fractions = [m[1] for row in rows if (m := re.match(r'[0-9]+\.([0-9]+)', row))]
    q = '714827007'
    nine = [s[:9] for s in fractions if len(s) >= 9]
    ten = [s[:10] for s in fractions if len(s) >= 10]
    near = [s for s in nine if sum(a != b for a, b in zip(s, q)) <= 1]
    missing = [(s, i+1) for s in ten for i in range(10) if s[:i]+s[i+1:] == q]
    print('At most one substitution', len(nine), near)
    print('One dropped digit', len(ten), missing)
    assert (len(nine), len(ten), near, missing) == (211, 158, [], [('7147827007', 4)])


if __name__ == '__main__':
    examine()
    table()
