"""Schematic differences between the Boston elevations and the two London dials."""
from pathlib import Path
import math
import csv
from xml.sax.saxutils import escape

ink, slate, highlight, dark, light, paper = '#152f3c', '#526970', '#af3d20', '#156372', '#d3e3e1', '#faf8f2'
parts = ['<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="ct cd" width="1050" height="606" viewBox="0 0 1050 606">',
         '<title id="ct">The square above the door and the hands of the clock</title>',
         '<desc id="cd">An upper door with a balcony, the basement windows and the square dial identify the east end in Boston before the clock was restored. The two London views give about ten and eleven minutes past four.</desc>']
add = parts.append


def box(x, y, w, h, c, border="none", width=2):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{border}" stroke-width="{width}"/>')


def text(x, y, s, size=18, weight=400, c=ink, anchor="middle"):
    add(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" fill="{c}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>')


def path(d, c=ink, w=2, fill="none"):
    add(f'<path d="{d}" stroke="{c}" fill="{fill}" stroke-linejoin="round" stroke-width="{w}"/>')


def dot(x, y, r, fill=paper, edge=ink, w=2):
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{edge}" stroke-width="{w}"/>')


def facade(x, west=False, old=False):
    add(f'<g transform="translate({x} 64)">')
    path('M-72 222V72H-80V51L-64 49L-57 25L0 3L57 25L64 49L80 51V72H72V222Z', slate, 2, '#edf0ec')
    path('M-77 74H77M-72 196H72M-72 144H72M-83 222H83', slate)
    if west:
        path('M-16 30L-8 21L0 25L8 21L16 30L0 26Z', slate)
    elif old:
        box(-14, 11, 28, 28, paper, highlight, 3)
        path('M-9 33L6 16M-9 25L-1 16M-1 33L9 22', highlight, 1)
    else:
        dot(0, 25, 16, paper, dark, 3)
        path('M-7 21L0 25L7 15', dark)
    box(-8, 46, 16, 21, slate)
    for i in (-46, 46):
        dot(i, 59, 7, paper, slate)
        for y in (94, 154):
            box(i-10, y, 20, 32, slate)
            path(f'M{i} {y}v32m-10 -16h20', paper, 1)
    if west:
        box(-10, 94, 20, 32, slate)
        box(-15, 172, 30, 49, highlight)
        path('M-23 169L0 154L23 169Z', highlight)
    else:
        box(-10, 154, 20, 32, slate)
        box(-13, 94, 26, 42, highlight)
        path('M-22 91L0 79L22 91ZM-27 127H27V138H-27Z', highlight, 3, paper)
        for i in (-46, 0, 46):
            box(i-11, 204, 22, 10, highlight)
    add('</g>')


def ray(deg, length):
    return length*math.sin(math.radians(deg)), -length*math.cos(math.radians(deg))


def dial(x, y, view):
    add(f'<g transform="translate({x} {y})">')
    dot(0, 0, 62, paper, dark, 3)
    for angle in range(0, 360, 6):
        a, b = ray(angle, 58)
        u, v = ray(angle, 49 if angle % 30 == 0 else 55)
        path(f'M{a:.1f} {b:.1f}L{u:.1f} {v:.1f}', slate, 2 if angle % 30 == 0 else 1)
    for key, c, r, w in [('hour_deg', ink, 31, 5), ('minute_deg', highlight, 51, 3)]:
        a, b = ray(float(data[view][key]), r)
        path(f'M0 0L{a:.1f} {b:.1f}', c, w)
    dot(0, 0, 4, ink)
    add('</g>')


box(0, 0, 1050, 606, paper)
text(32, 39, 'Boston   /   Old State House', 24, 700, ink, 'start')
text(1016, 38, 'Compare the ends before reading the dial', 17, 400, slate, 'end')
for x, title, sub, w, o in [(180, 'West', 'Door at street level', True, False),
                            (525, 'East in the clipping', 'Balcony under a square sundial', False, True),
                            (870, 'East after restoration', 'Round clock above the balcony', False, False)]:
    facade(x, w, o)
    text(x, 314, title, 20, 700, highlight if o else ink)
    text(x, 339, sub, 17, 400, slate)
path('M32 367H1018', light, 2)
with Path('evidence/clocks.csv').open() as f:
    data = {row['view']: row for row in csv.DictReader(f)}
text(32, 409, 'London   /   Palace of Westminster', 24, 700, ink, 'start')
for x, v in [(190, 'near'), (457, 'far')]:
    dial(x, 493, v)
    text(x, 584, f"{v.capitalize()}   ·   {float(data[v]['minute_deg']):.1f}°", 18, 700)
for i, sentence in enumerate(['The two views reappear in separate letters.',
                              'Both clocks read about ten past four.',
                              'The long hand differs by about seven degrees,',
                              'just over a minute. Shifting the estimated',
                              'centers by a fraction of a pixel can erase',
                              'the difference.']):
    text(613, 438+26*i, sentence, 18, 400, ink, 'start')
add('</svg>')
Path('figures/clocks.svg').write_text('\n'.join(parts)+'\n')
