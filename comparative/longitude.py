"""A check of 240° on the May 2003 globe, after the original tests.
The label rows start on the left rim and cross the near side first.
No radial distances or angles measured on a perspective view.
"""
from argparse import ArgumentParser
from itertools import combinations
from math import isqrt
from pathlib import Path
import re
from xml.sax.saxutils import escape

from returns import ledger, links


# Read left to right around the front and return right to left behind.
# Each parallel starts just below 2 on the rim (or with 2 itself).
ROWS = (
    (2, 60, 59, 5, 6, 56, 55, 9, 10, 52, 51, 13),
    (14, 48, 47, 17, 18, 44, 43, 21, 22, 40, 39, 25),
    (26, 27, 28, 29, 30, 31, 37, 36, 35, 34, 33, 32),
    (20, 42, 41, 23, 24, 38, 49, 15, 16, 46, 45, 19),
    (8, 54, 53, 11, 12, 50, 61, 3, 4, 58, 57, 7),
)
# Separately transcribed from the small circled numbers outside the globe.
FIRST = (1, 5, 17, 29, 23, 11, 62, 58, 46, 34, 40, 52)
SECOND = (1, 60, 48, 27, 42, 54, 62, 3, 15, 36, 21, 9)
LAST = (26, 27, 28, 29, 30, 31, 37, 36, 35, 34, 33, 32)


def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n)+1))


def check():
    assert sorted(sum(ROWS, ())) == list(range(2, 62))
    cols = list(zip(*ROWS))
    for i in range(6):
        assert all(n + m == 63 for n, m in zip(cols[i], cols[i+6][::-1]))
    assert [sum(row) for row in ROWS] == [378] * 5
    great = [(1,) + v + (62,) + cols[(k+6) % 12][::-1] for k, v in enumerate(cols)]
    assert FIRST in great and SECOND in great and LAST == ROWS[2]
    where = [i for i, v in enumerate(cols) if all(map(prime, v))]
    assert where == [great.index(FIRST)]
    origin, = where
    print('East  | values between poles | primes | multiples of 3')
    for k in range(12):
        v = cols[(origin+k) % 12]
        print(f'{k * 30:>4}° |', '  '.join(f'{n:>2}' for n in v),
              '|', sum(map(prime, v)), '|', sum(n % 3 == 0 for n in v))
    print('Equatorial endpoints for +240 and -240, giving all possible origins')
    for i, start in enumerate(LAST):
        print(start, LAST[(i+8) % 12], LAST[(i-8) % 12])
    print('Continue on equator from first three labels instead of 29',
          [(q, LAST[(LAST.index(q) + 8) % 12]) for q in LAST[:3]])
    return origin


def compare_table(origin):
    """Verify every row of the independently written Markdown table."""
    table = Path(__file__).with_suffix('.md').read_text().split('### All twelve alternatives')[1]
    count = 0
    for row in table.splitlines():
        if not re.match(r'^\| \d+°', row):
            continue
        degrees, label, _, east, west = [value.strip(' *°') for value in row.split('|')[1:-1]]
        j = (origin + count) % 12
        assert (int(degrees), int(label), int(east), int(west)) == (
            count*30, LAST[j], LAST[(j+8) % 12], LAST[(j-8) % 12])
        count += 1
    assert count == 12
    print('Twelve equator rows checked.')


def dates():
    notices, marks = ledger()
    graph = {k: set() for k in notices}
    for k, j in links(marks):
        graph[k].add(j)
    print('links', sum(map(len, graph.values())))
    for j in (1, 29, 54, 56, 69, 71, 102, 104):
        print('including', j, sorted(i for i in graph if j in graph[i]))
    for q in [(56, 69), *combinations((1, 29, 54, 102), 2)]:
        print('both', q, sorted(i for i in graph if set(q) <= graph[i]))


def pdf_cells(pdf_path):
    import pymupdf
    from triangle import X, Y, check_pdf
    check_pdf(pdf_path)
    with pymupdf.open(pdf_path) as book:
        for (r, c), word in {
                (3, 1): 'Horn', (3, 2): 'Frankfurt 60313', (3, 5): 'Ι',
                (6, 1): 'dividend', (7, 1): 'Alberich', (7, 2): 'Frankfurt (ECB)',
                (7, 3): 'Chemnitz', (8, 2): '5/1/03', (9, 1): '107:29', (12, 7): '5/1/98'}.items():
            box = pymupdf.Rect(X[c-1], Y[r-1], X[c], Y[r])
            words = ' '.join(book[0].get_text(clip=box).split())
            assert word in words
            print((r, c), words if (r, c) != (3, 5) else 'Ι. Inspect date visually, bad font mapping.')


def diagram(dest, origin):
    navy, ink, green, rust = '#152c42', '#354c61', '#00685d', '#9b3c1f'
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 596"'
           ' role="img" aria-labelledby="t d">',
           '<title id="t">Turning east from the prime meridian in the May 2003 notice</title>',
           '<desc id="d">Twelve columns, one per meridian. From equator label 29 move eight '
           'spaces east to 32. Going eight spaces west reaches 36.</desc>',
           '<rect width="1160" height="596" fill="#fffdf9"/>',
           '<g font-family="Arial, sans-serif">']
    add = out.append

    def label(x, y, content, size=19, bold=400, fill=ink, align='middle'):
        add(f'<text x="{x}" y="{y}" text-anchor="{align}" font-weight="{bold}" '
            f'font-size="{size}" fill="{fill}">{escape(str(content))}</text>')

    label(36, 41, 'Eight places east from 29', 32, 700, navy, 'start')
    label(36, 75, 'Each column is one meridian between the poles numbered 1 and 62. Read down from the top.', 20, 400, ink, 'start')
    x = lambda k: 176 + k * 83
    for j in range(5):
        y = 177 + j * 52
        if j == 2:
            add(f'<rect x="25" y="{y-31}" width="1110" height="46" rx="5" fill="#e7ecef"/>')
        label(41, y, ['North', '', 'Equator', '', 'South'][j], 18, 600, navy, 'start')
    label(41, 123, 'East', 18, 600, navy, 'start')
    for k in range(12):
        h = x(k)
        if k == 0:
            add(f'<rect x="{h-32}" y="94" width="64" height="318" rx="10" fill="#173652"/>')
        if k in (4, 8):
            add(f'<rect x="{h-33}" y="94" width="66" height="318" rx="9"'
                f' stroke="{green if k == 8 else rust}" stroke-width="2" fill="none"/>')
        color = {0: '#ffffff', 4: rust, 8: green}.get(k, ink)
        label(h, 123, f'{k*30}°', 20, 700, color)
        for j, row in enumerate(ROWS):
            y, n = 177 + j * 52, row[(k+origin) % 12]
            if j == 2 and k in (4, 8):
                add(f'<circle cx="{h}" cy="{y-8}" r="22" fill="{color}"/>')
            label(h, y, n, 22, 700 if j == 2 or k == 0 else 400,
                  '#ffffff' if j == 2 and k in (4, 8) else color)
    for k in range(8):
        h = x(k)
        add(f'<path d="M{h} 439h68m-9 -6l9 6 -9 6" stroke="{green}" stroke-width="3" fill="none"/>')
    label(36, 493, '0°   ·   29', 22, 700, navy, 'start')
    label(398, 493, '120°   ·   36', 22, 700, rust, 'start')
    label(777, 493, '240°   ·   32', 22, 700, green, 'start')
    for a, b, c, y in [
            ('All five numbers are prime.', 'West by 240° gives this column.', 'The address at the end of the text', 526),
            ('5 marks the Hotel. 29 marks Alberich.', '36 marks the two kingdoms.', 'is the Hotel California in Berlin.', 554)]:
        for h, v in zip((36, 398, 777), (a, b, c)):
            label(h, y, v, 18, 400, ink, 'start')
    add('</g></svg>')
    dest.write_text('\n'.join(out) + '\n')


if __name__ == '__main__':
    arg = ArgumentParser(description=__doc__)
    arg.add_argument('--pdf', type=Path)
    arg.add_argument('--svg', type=Path)
    opts = arg.parse_args()
    start = check()
    compare_table(start)
    dates()
    if opts.pdf:
        pdf_cells(opts.pdf)
    if opts.svg:
        diagram(opts.svg, start)
