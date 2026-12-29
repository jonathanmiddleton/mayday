"""Build the two redrawings and the self-contained page for the June 2025 graph."""
from pathlib import Path
from xml.sax.saxutils import escape
import argparse
import csv
import json

from check_joins import REPORT, EDGES, ROOT, valid, paths

# In both drawings a crossing without a dot is not a vertex. Each edge
# has a place for an optional letter to make the solution legible in grayscale.
INK = '#172b36'
PAPER = '#fdfaf3'
PENS = {'R':'#b63424','B':'#1558a5','G':'#08724c','K':'#1e2024'}
PEN_NAMES = dict(R='red', B='blue', G='green', K='black')
LABELS = ['Luther','Calvin','Gustavus','Cromwell']
LAYOUT = {
    'R1':(70,154), 'B1':(300,154), 'B5':(520,154), 'B4':(740,154), 'R4':(970,154),
    'B2':(70,404), 'R2':(300,404), 'R5':(520,404), 'R3':(740,404), 'B3':(970,404)}
INK_POS = [(185,154),(185,404),(855,404),(855,154),(520,213),
           (185,279),(520,506),(855,279),(630,154),(410,154),
           (568,354),(630,404),(410,404),(375,364),(520,52)]
CURVE = {6:'Q 520 608',14:'Q 520 -50',10:'Q 285 279',13:'Q 515 279'}
# A second layout follows the source more closely. Center dots are separated.
DIAMOND = {'R1':(253,350),'B1':(350,253),'R2':(194,506),'B2':(350,662),
           'R3':(662,350),'B3':(506,506),'R4':(38,350),'B4':(194,194),
           'R5':(506,194),'B5':(350,38)}
D_CURVE = {7:'Q 136 564',12:'Q 129 121'}
D_INK_POS = [(301.5,301.5),(272,584),(584,428),(116,272),(428,116),
             (350,588),(428,584),(411,514),(272,116),(350,145),
             (545,350),(584,272),(407,182),(116,428),(126,350)]
INK_DEFAULT = 'RBRBGGKGRBGBRGK'


def reading():
    data = []
    with REPORT.open(encoding='utf8') as stream:
        for record in csv.DictReader(stream, delimiter='\t'):
            row = ''.join(record[a+'-'+b] for a,b in EDGES)
            assert valid(row) and row.startswith('RBRB')
            swaps = paths(row)
            assert int(record['black']) == row.count('K')
            assert int(record['swap_1_4']) == ('14' in swaps)
            assert int(record['swap_2_3']) == ('23' in swaps)
            data.append(row)
    assert len(data)==len(set(data))==120 and data[0]==INK_DEFAULT
    return data


def drawing(diamond=False):
    layout, curves, mids = ((DIAMOND, D_CURVE, D_INK_POS)
                            if diamond else (LAYOUT, CURVE, INK_POS))
    width,height = (700,700) if diamond else (1040,558)
    site = 'page' if diamond else 'tracks'
    desc = ('All fifteen edges with the two central 1s separated.' if diamond else
            'From left to right the upper path links Luther and Cromwell through blue 5. '
            'The lower links Calvin and Gustavus through red 5. At each point, all three edges have different colors.')
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="{site}-title {site}-desc">',
           f'<title id="{site}-title">The two fives in the June 2025 notice</title>',
           f'<desc id="{site}-desc">{escape(desc)}</desc>',
           f'<rect width="{width}" height="{height}" fill="{PAPER}"/>']
    def label(x,y,s,sz,col=INK,font='Arial, sans-serif',weight=700):
        return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{sz}" font-weight="{weight}" '
                f'text-anchor="middle" fill="{col}">{escape(s)}</text>')

    order = [10,13,5,7,4,6,14,0,1,2,3,8,9,12,11]
    assert len(set(order)) == len(order) == 15
    for i in order:
        a,b = EDGES[i]
        x,y=layout[a]
        xx,yy=layout[b]
        curve = curves.get(i, 'L')
        d=f'M {x} {y} {curve} {xx} {yy}'
        width=7 if diamond else (10 if i in (0,1,2,3,8,9,11,12) else 6)
        edge = f'{a} to {b}'
        dash = ' stroke-dasharray="10 10"' if diamond and i==12 else ''
        svg.append(f'<g class="edge" data-edge="{i}"><title>{edge}, {PEN_NAMES[INK_DEFAULT[i]]}</title>')
        svg.append(f'<path d="{d}" fill="none" stroke="{PAPER}" stroke-width="{width+10}"/>')
        svg.append(f'<path class="stroke" d="{d}" fill="none" stroke="{PENS[INK_DEFAULT[i]]}" stroke-width="{width}"{dash}/></g>')

    for i,(x,y) in enumerate(mids):
        col = INK_DEFAULT[i]
        radius = 13 if diamond else 15
        svg.append(f'<g class="key" data-key="{i}"><circle cx="{x}" cy="{y}" r="{radius}" stroke="{PAPER}" stroke-width="2" fill="{PENS[col]}"/>')
        svg.append(label(x,y+(5 if diamond else 6),col,15 if diamond else 18,'white')+'</g>')

    for v,(x,y) in layout.items():
        r = 23 if diamond else 27
        tone = PENS[v[0]]
        svg.append(f'<g><circle cx="{x}" cy="{y}" r="{r}" stroke="{tone}" stroke-width="3" fill="{PAPER}"/>')
        svg.append(label(x,y+(7 if diamond else 8),v,20 if diamond else 23,tone)+'</g>')
    if not diamond:
        for x,y,t in ((185,45,'1  Luther'), (855,45,'4  Cromwell'),
                      (185,532,'2  Calvin'),(855,532,'3  Gustavus')):
            svg.append(label(x,y,t,24))
        svg.append(label(520,108,'Via blue 5',21,PENS['B']))
        svg.append(label(520,466,'Via red 5',21,PENS['R']))
    return '\n'.join(svg+['</svg>'])


def build():
    rows=reading()
    data = dict(ink=PENS, names=PEN_NAMES, edges=EDGES, rows=rows)
    data = json.dumps(data, ensure_ascii=False, separators=(',',':'))
    template=(ROOT/'scripts/joins.template.html').read_text(encoding='utf8')
    for marker, payload in (('@@ROWS@@', data),('@@FLAT@@',drawing()),('@@DIAMOND@@',drawing(True))):
        assert template.count(marker)==1
        template=template.replace(marker,payload)
    return {ROOT/'figures/joins.svg':drawing()+'\n',ROOT/'explore/joins.html':template}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    check = parser.parse_args().check
    for out, content in build().items():
        if not check:
            out.write_text(content,encoding='utf8')
        elif out.read_text(encoding='utf8')!=content:
            raise SystemExit(f'Out of date: {out}')
        print(('Verified' if check else 'Wrote'),out.relative_to(ROOT))
