"""Check the newspaper and the 1998 bilingual review. See montreal.md.

    python3 -B comparative/montreal.py .research/texts/04_may1.pdf BOC_Review_Revue_BdC_1998_03.pdf

Inputs are the public PDFs, not HTML reprints. Python 3.10+, PyMuPDF.
"""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re

import pymupdf

from triangle import GRID, X, Y

PAPER = '71852580f9d9ee7dbb0fce5dac89bb4fdfac25865407a900aab046f4a7415ea4'
BANK = '4fa51dcd8157078ad2018f7d39ea59f21b0ee9be3786604eac8cf16c916c4212'


def words(s):
    return re.findall(r'[^\W\d_]+', s.casefold())


def box(rc):
    r,c = rc
    return pymupdf.Rect(X[c-1], Y[r-1], X[c], Y[r])


def measure(page):
    text = {rc:page.get_text(clip=box(rc)) for rc in sorted(GRID)}
    for term in ['Frankfurt', 'ECB', 'integrate', 'marchés']:
        print(term, [rc for rc,s in text.items() if term in s])
    eta = text[3,3].split()
    assert eta[0] == 'Η' and eta[-2:] == ['ouvert','et']
    spans = [s for b in page.get_text('dict', clip=box((3,3)))['blocks']
             for line in b.get('lines',[]) for s in line['spans']]
    line, = [s for s in spans if s['text'].endswith('ouvert')]
    assert line['font'] == 'Helvetica'
    size, end = line['size'], line['bbox'][2]
    # Estimate advance, not ink. Measure the shaded map border from a scan line.
    advance = pymupdf.get_text_length('s', fontname='helv', fontsize=size)
    scale = 24
    strip = page.get_pixmap(matrix=pymupdf.Matrix(scale,scale),
                            clip=pymupdf.Rect(375,403,380,405), colorspace=pymupdf.csGRAY)
    at = next(x for x, v in enumerate(strip.samples[:strip.width], strip.x) if v < 200)
    print('Line end, with s, shaded rule, points:', *(round(n,2) for n in (end,end+advance,at/scale)))
    return words(' '.join(eta[1:]))


def match(doc, q):
    counts = Counter()
    near = []
    abbrev = []
    for i,page in enumerate(doc,1):
        t = page.get_text()
        if '(ECB)' in t and '(BCE)' in t:
            abbrev.append(i)
        w = words(t)
        for j in range(len(w)-len(q)+1):
            n = sum(a==b for a,b in zip(q,w[j:j+len(q)]))
            counts[n] += 1
            if n >= len(q)-1:
                near.append((i,n,w[j+len(q)-2:j+len(q)+1]))
    print('Within-page windows',sum(counts.values()),'of',len(q),'words, by matching positions',sorted(counts.items()))
    print('All within one substitution (PDF page, count, last two and next)',near)
    print('Both abbreviations',abbrev)
    assert near == [(77,10,['ouverts','et','intégrés'])]
    assert abbrev == [77]
    # Paragraph order in each language, without relying on OCR block numbers.
    blocks = doc[76].get_text('blocks')
    for end,abbr,lead in [(False,'(ECB)','Thus, in a world'),(True,'(BCE)','Ainsi, dans un monde')]:
        col = [' '.join(b[4].split()) for b in blocks if (b[0] > 350) == end]
        assert any(abbr in a and b.startswith(lead) for a,b in zip(col,col[1:]))


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('newspaper',type=Path)
    cli.add_argument('review',type=Path)
    args = cli.parse_args()
    for f, wanted in [(args.newspaper,PAPER),(args.review,BANK)]:
        if sha256(f.read_bytes()).hexdigest()!=wanted:
            raise ValueError(f'Check PDF version: {f}')
    with pymupdf.open(args.newspaper) as p, pymupdf.open(args.review) as d:
        match(d, measure(p[0]))
