"""Recheck the comparisons after the W385 plan. Uses hand readings of
the 2017 and 2025 scans, not an inferred global correspondence.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from csv import DictReader
from itertools import combinations, permutations
from pathlib import Path

from helmsman import INDEX, digest, ledger, links, local, parse, read_tsv, text

# Number, name, color of NAME, referenced issue number, level
KEY = ((1, 'L', 'red', 1, 4), (2, 'C', 'blue', 29, 2),
       (3, 'G', 'red', 54, 3), (4, 'O', 'blue', 102, 1))
# Top, right, bottom, left in #125.8.
TIPS = ((5, 'blue'), (3, 'red'), (2, 'blue'), (4, 'red'))
# Corners, row by row, on sheets 3 and 4.
VIEWS = (';!#★', '#★;!')
# Name order and signs clockwise from the top. L Luther, O Oliver.
PAGES = {102: ('LOCG', '!★#;'), 103: ('LOCG', '★#;!'),
         104: ('LOCG', '★#;!')}
COLOURS = {person: ink for num, person, ink, ref, level in KEY}
LEVELS = {person: level for num, person, ink, ref, level in KEY}
NUMBERS = {person: num for num, person, ink, ref, level in KEY}
CROSS = '24b78b56f3f5dc57a5eb2aecd963e6fa962ddad59f05de98831d0b6bfcc32a15'


def arms(path):
    if digest(path.read_bytes()) != CROSS:
        print('The independent inventory changed. Compare against 3bf1440.')
    with path.open(encoding='utf-8') as f:
        rows = [r for r in DictReader(f, delimiter='|') if r['layout'] == 'cross']
    assert all(sorted(r['order']) == sorted(NUMBERS) for r in rows)

    def turns(order):
        return ''.join(str(LEVELS[c]) for c in order)

    def mismatches(order, colors):
        return ''.join(c for c, (_, ink) in zip(order, TIPS) if colors[c] != ink)

    def exact(order):
        return ''.join(c for c, (n, _) in zip(order, TIPS) if NUMBERS[c] == n)

    next_page = {**COLOURS, 'L': 'blue', 'O': 'red'}
    print('order, levels, matching numbers, color misses, after p9')
    for layout in sorted({r['order'] for r in rows}):
        print(layout, turns(layout), exact(layout) or '-', mismatches(layout, COLOURS),
              mismatches(layout, next_page) or '-', [r['entry'] for r in rows
                                                      if r['order'] == layout])
    for key in (rows, [r for r in rows if not r['reuse']]):
        counts = Counter(turns(r['order']) for r in key)
        print(len(key), 'crosses', counts, 'either direction', counts['4321'] + counts['4123'])
    # How much is fixed just by choosing the earlier top and bottom?
    for order in ('LGCO', 'LOCG'):
        assert set(mismatches(order, COLOURS)) == set('LO')
        assert not mismatches(order, next_page)
    print('Tip numbers only, permutations:', Counter(len(exact(s)) for s in permutations('LGCO')))
    assert VIEWS[0] == VIEWS[1][2:] + VIEWS[1][:2]
    for issue, (order, signs) in PAGES.items():
        table = dict(zip(signs, order))
        print(issue, [''.join(table[x] for x in plane) for plane in VIEWS],
              'blue names at positions', [[i+1 for i, x in enumerate(v)
                   if COLOURS[table[x]] == 'blue'] for v in VIEWS])


def pairs(folder):
    dates, marks = ledger()
    sources = defaultdict(set)
    for a, b in links(marks):
        sources[b].add(a)
    ids = [ref for _, _, _, ref, _ in KEY]
    assert [int(x['candidate']) for x in marks if x['entry'] == '125'
            and x['part'] == '8'] == ids
    for i, j in combinations(ids, 2):
        print('joint citations', i, j, sorted(sources[i] & sources[j]))
    blue = [item[3] for item in KEY if item[2] == 'blue']
    if not folder:
        return
    total = Counter()
    for row in read_tsv(INDEX.resolve().parent.parent / 'prior' / 'witnesses.tsv')[:427]:
        file = local(folder, row['source'])
        if file.suffix.lower() not in {'.htm', '.html', '.txt'}:
            continue
        data = file.read_bytes()
        assert digest(data) == row['sha256']
        record = ' '.join(text(data).split())
        refs = list(parse(record, dates))
        for (a, _, _, m), (b, _, _, n) in zip(refs, refs[1:]):
            if a == b:
                continue
            gap = n.start() - m.end()
            together = sources[a] & sources[b]
            for limit in (2, 10, None):
                if limit is None or gap <= limit:
                    total[limit, 'pairs'] += 1
                    total[limit, 'joint'] += bool(together)
            if [a, b] == blue:
                print('both blue dates', row['entry'], gap, sorted(together))
    print('At most 2, 10 or any number of separating characters', dict(total))


def chart(path):
    """Map the signs by position without reproducing the source pictures."""
    from xml.sax.saxutils import escape
    ink, quiet, red, blue, line = '#132a44', '#384f64', '#a53522', '#165c9a', '#d0d9df'
    names = {'L': 'Luther', 'C': 'Calvin', 'G': 'Gustavus', 'O': 'Cromwell'}
    years = {1: '1981', 29: '1990', 54: '1998', 102: '2017'}
    colors = {'red': red, 'blue': blue}
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 666"'
           ' role="img" aria-labelledby="t d"><title id="t">The same signs, two sets of names</title>'
           '<desc id="d">The blue pair, Calvin and Cromwell, occupies one row using the May 2017 '
           'assignments. With the October assignments the pair occupies the left column.</desc>'
           '<rect width="1060" height="666" fill="#fffdf9"/>'
           '<g font-family="Arial, sans-serif">']

    def label(x, y, value, size=19, color=ink, weight=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                   f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')

    label(28, 42, 'Two ways to read the signs on the globes', 31, ink, 700)
    label(28, 76, 'Each name carries the color of the name in the June 2025 list on sheet 8.', 20, quiet)
    for i, (n, who, color, ref, level) in enumerate(KEY):
        x = 28 + i*254
        label(x, 125, str(n), 22, quiet, 700)
        label(x+28, 125, names[who], 23, colors[color], 700)
        label(x+28, 155, f'May {years[ref]}  ·  ' + ('I', 'II', 'III', 'IV')[level-1], 18, quiet)
    svg.append(f'<path d="M28 179H1030M28 585H1030" stroke="{line}" stroke-width="2"/>')
    label(28, 219, 'Use the signs of', 19, quiet, 600)
    label(438, 219, 'Sheet 3', 20, ink, 700, 'middle')
    label(839, 219, 'Sheet 4', 20, ink, 700, 'middle')
    for line_no, entry in enumerate((102, 103)):
        y = 240 + line_no*170
        title = 'May 2017' if not line_no else 'October 2017'
        subtitle = 'Cited in the pair' if not line_no else 'Submission page'
        label(28, y+42, title, 22, ink, 700)
        label(28, y+72, subtitle, 18, quiet)
        label(28, y+104, 'One row' if not line_no else 'One column', 19, blue, 700)
        order, signs = PAGES[entry]
        table = dict(zip(signs, order))
        for i, view in enumerate(VIEWS):
            for j, mark in enumerate(view):
                x, top = 249+i*400+(j%2)*190, y+(j//2)*69
                who = table[mark]
                is_blue = COLOURS[who] == 'blue'
                fill = '#e0eefb' if is_blue else '#faefe8'
                svg.append(f'<rect x="{x}" y="{top}" width="187" height="66" rx="4" fill="{fill}"/>')
                if mark == '★':
                    svg.append(f'<path transform="translate({x+25} {top+33})" '
                               f'd="M0 -14L3 -4L14 -4L5 2L9 13L0 6L-9 13L-5 2L-14 -4L-3 -4Z" fill="{ink}"/>')
                else:
                    label(x+25, top+42, mark, 29, ink, 700, 'middle')
                label(x+49, top+41, names[who], 21, blue if is_blue else red, 600)
    label(28, 620, 'The printed signs on sheets 3 and 4 are all blue. The names shown beside them here are inferred.', 18, quiet)
    label(28, 649, 'The two rows of signs trade places from sheet 3 to sheet 4. Neither reading fixes a permanent pairing.', 18, quiet)
    svg.append('</g></svg>')
    path.write_text('\n'.join(svg)+'\n', encoding='utf-8')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--folder', type=Path)
    parser.add_argument('--four', type=Path, default=INDEX.parent / 'four.psv')
    parser.add_argument('--svg', type=Path)
    args = parser.parse_args()
    if args.svg:
        chart(args.svg)
    arms(args.four)
    pairs(args.folder)
