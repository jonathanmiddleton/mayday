"""Compare the 3,4 offsets in choir-plan.md. Python 3.10+, PyMuPDF.

    python3 -B comparative/choir.py --counts /tmp/choir.tsv --cases /tmp/choir-cases.tsv

Geometry uses integer positions, independent of the physical aspect ratio. All
cells containing the same date are reassigned together. For repeated names,
any one match gives the point. A score by target notice and label (or ordered
pair of labels) is additive over notices, permitting an exact recurrence.
"""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import factorial
from pathlib import Path

from actors import CAST, get_cast, labels
from omega_pairs import DATES, TARGETS, output
from returns import ledger, links
from triangle import AT, GROUPS, GRID


def names_at(include_groups):
    result = defaultdict(set)
    for name, cells in AT.items():
        if include_groups or name not in GROUPS:
            for cell in cells:
                result[cell].add(name)
    return dict(result)


def offsets(p, a, b):
    """Return date endpoint followed by the endpoint with the legs exchanged."""
    for dr, dc in product((-1, 1), repeat=2):
        u, v = p[0] + dr*a, p[1] + dc*b
        x, y = p[0] + dr*b, p[1] + dc*a
        if (u, v) in GRID:
            yield (u, v), (x, y)
        if (x, y) in GRID:
            yield (x, y), (u, v)


def locations(names, a, b, both, positions=DATES):
    """For each slot, possible labels before testing the cast of the target."""
    slots = defaultdict(set)
    for n, points in positions.items():
        for p in points:
            slots[p].add(n)
    hits = {n: defaultdict(set) for n in TARGETS}
    for p, group in names.items():
        for q, r in offsets(p, a, b):
            for slot in slots.get(q, ()):
                for start in group:
                    if not both:
                        hits[slot][start,].add((p, q))
                    else:
                        for other in names.get(r, set()) - {start}:
                            hits[slot][start, other].add((p, q, r))
    return hits


def distribution(matrix):
    """All 9! sums. For each prefix keep the still-available columns."""
    n = len(matrix)

    @lru_cache(None)
    def ways(columns):
        if not columns:
            return Counter({0: 1})
        row = matrix[n - len(columns)]
        out = Counter()
        for i, col in enumerate(columns):
            for s, freq in ways(columns[:i] + columns[i+1:]).items():
                out[s + row[col]] += freq
        return out

    counts = ways(tuple(range(n)))
    assert sum(counts.values()) == factorial(n)
    return counts


def compare(actions, keep, a, b, both, examples, positions=DATES):
    names = names_at(keep)
    hits = locations(names, a, b, both, positions)
    mode = 'two' if both else 'one'
    scope = 'all' if keep else 'individual'
    matrix = []
    for target in TARGETS:
        row = []
        for slot in TARGETS:
            keys = sorted(k for k in hits[slot] if actions[target].issuperset(k))
            row.append(len(keys))
            if target == slot and (a, b) == (3, 4) and keep:
                for k in keys:
                    for pts in sorted(hits[slot][k]):
                        p, q = pts[:2]
                        r = pts[2] if both else ('-', '-')
                        examples.append([mode, target, k[0], *p, *q,
                                         k[-1] if both else '-', *r])
        matrix.append(row)
    counts = distribution(matrix)
    actual = sum(row[i] for i, row in enumerate(matrix))
    assert counts[actual] > 0
    below = sum(v for x, v in counts.items() if x < actual)
    above = sum(v for x, v in counts.items() if x > actual)
    return [mode, scope, a, b, sum(len(v) for v in hits.values()), actual,
            below, counts[actual], above, min(counts), max(counts),
            ' '.join(f'{k}:{v}' for k, v in sorted(counts.items()))]


def controls(actions, pdf):
    """Additional tests after discovering the two reversed pairs."""
    from triangle import centre

    names = names_at(True)
    print('Two names with the reversed move available in the other direction:')
    for a in range(1, 7):
        for b in range(a+1, 7):
            hits = locations(names, a, b, True)
            out = set()
            for t in TARGETS:
                for key, places in hits[t].items():
                    for u in TARGETS:
                        if t >= u:
                            continue
                        for p, q, r in places:
                            for v, w, z in hits[u].get(key[::-1], ()):
                                if (p, r) == (z, v):
                                    out.add((t, u, p, r, q, w))
            for match in sorted(out):
                print((a, b), *match)
    for p in [(12,5), (9,2), (11,6), (7,3), (10,2), (6,5)]:
        print(p, sorted(q for q, _ in offsets(p, 3, 4)))
    for group in (['Chemnitz', 'Jenny Geddes', 'Ireton'],
                  ['Midget Tag Team', 'Asylum Choir'],
                  ['Midget Tag Team', 'Asylum Choir', 'Latimer', 'Ridley']):
        print(group, [t for t in actions if set(group) <= actions[t]])

    for p in ((9,2), (11,6)):
        x, y = centre(p)
        for q, _ in offsets(p, 3, 4):
            u, v = centre(q)
            print('physical', p, q, round(((x-u)**2 + (y-v)**2)**.5, 2))
    if pdf:
        from triangle import check_pdf, X, Y
        import pymupdf
        check_pdf(pdf)
        with pymupdf.open(pdf) as d:
            for box in d[0].search_for('5/1/03'):
                print('May 2003', box)
                if Y[7] < box.y0 < Y[8]:
                    assert X[1] <= box.x0 < box.x1 <= X[2]

    for drop in [{(8,1)}, {(8,1), (8,2)}]:
        pos = {n: [p for p in cells if p not in drop] for n, cells in DATES.items()}
        for dual in (True, False):
            print('omit', sorted(drop), *compare(actions, True, 3, 4, dual, [], pos)[:-1])


def draw(path):
    """Equal grid steps, showing only rows 5-12. Diagram, not a facsimile."""
    from html import escape
    from math import hypot

    navy, blue, green = '#172f48', '#164c92', '#006148'
    muted = '#486278'
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1148" height="808" '
           'viewBox="0 0 1148 808" role="img" aria-labelledby="t d">',
           '<title id="t">Two readings of the April 2004 grid</title>',
           '<desc id="d">Moving up from the Choir by four rows and across three gives '
           'Bradwardine then the Tag Team. Up three and across four gives May 1989. The two moves '
           'from Geddes to the left give Ireton, Chemnitz and May 2003.</desc>',
           '<rect x="0" y="0" width="1148" height="808" fill="#fafbfa"/>',
           '<g font-family="Helvetica,Arial,sans-serif">']
    add = out.append

    def text(x, y, s, sz, color, middle=False, bold=False):
        add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz}" fill="{color}" '
            f'text-anchor="{"middle" if middle else "start"}" '
            f'font-weight="{700 if bold else 400}">{escape(s)}</text>')

    def arrow(p, q, color, dashed=False):
        x, y = point(p)
        u, v = point(q)
        norm = hypot(u-x, v-y)
        a, b = (u-x)/norm, (v-y)/norm
        u -= 39*a
        v -= 39*b
        dots = ' stroke-dasharray="9 6"' if dashed else ''
        add(f'<line x1="{x+38*a:.2f}" y1="{y+38*b:.2f}" x2="{u-a*11:.2f}" '
            f'y2="{v-b*11:.2f}" stroke="{color}" stroke-width="4"{dots}/>')
        add(f'<path d="M {u:.2f} {v:.2f} l {-14*a-8*b:.2f} {-14*b+8*a:.2f} '
            f'l {16*b:.2f} {-16*a:.2f} Z" fill="{color}"/>')

    text(36, 46, "Read the names, then exchange the distances", 32, navy, bold=True)
    text(36, 78, "Count rows from the top of the original. The two drawings show rows 5 through 12.", 21, muted)
    add('<path d="M 574 106 V 718" stroke="#ccd5dc"/>')
    for i, (title, p, q, r, labels_) in enumerate([
        ('May 2023 · The Choir and the Team', (9,2), (5,5), (6,6),
         [('Asylum','Choir'), ('Tag','Team'), ('May 1','1989')]),
        ('June 2025 · Geddes and Chemnitz', (11,6), (7,3), (8,2),
         [('Jenny','Geddes'), ('Chemnitz',), ('May 1','2003')])]):
        left, y0, unit = 75 + 565*i, 180, 64
        text(left-23, 126, title, 23, navy, bold=True)

        def point(t):
            return left+(t[1]-.5)*unit, y0+(t[0]-4.5)*unit

        for a, b in sorted(GRID):
            if a < 5:
                continue
            x, y = point((a, b))
            fill = '#e6ebf1' if b == 4 else 'white'
            if a == 8 and b < 3:
                fill = '#e0efe9'
            add(f'<rect x="{x-32}" y="{y-32}" width="64" height="64" '
                f'fill="{fill}" stroke="#bdc9d1"/>')
            if b == 1:
                text(x-54, y+6, str(a), 18, muted, True)
            if a == 5:
                text(x, y-45, str(b), 18, muted, True)
        add(f'<path d="M {left+64} 373 V 435" stroke="#e0efe9" stroke-width="4"/>')
        x, y = point((q[0],p[1]))
        u, v = point(p)
        tx, ty = point(q)
        side = 1 if i == 0 else -1
        add(f'<path d="M {u} {v-38} V {y} H {tx-51*side}" fill="none" stroke="{blue}" '
            f'stroke-width="4"/>')
        add(f'<path d="M {tx-38*side} {ty} l {-15*side} -8 v 16 Z" fill="{blue}"/>')
        add(f'<circle cx="{x}" cy="{y}" r="7" fill="{blue}"/>')
        name = ("Bradwardine", "Ireton")[i]
        width = (112, 70)[i]
        add(f'<rect x="{x-width/2}" y="{y-32}" width="{width}" height="24" rx="4" '
            f'fill="white"/>')
        text(x, y-15, name, 16, blue, True, True)
        for pos, lines, color in zip((p, q, r), labels_, (navy, blue, green)):
            x, y = point(pos)
            add(f'<rect x="{x-32}" y="{y-32}" width="64" height="64" '
                f'rx="4" fill="{color}"/>')
            for j, s in enumerate(lines):
                text(x, y+5+(j-(len(lines)-1)/2)*19, s, 12 if len(s)>7 else 15,
                     'white', True, True)
        arrow(p, r, green, True)
        orient = 'right' if i == 0 else 'left'
        text(left, 728, '4 up, 3 ' + orient, 20, blue, bold=True)
        text(left+208, 728, '3 up, 4 ' + orient, 20, green, bold=True)
    text(36, 779, 'Green marks the earlier date. Cells on paper are wider than tall. Both routes are proposed readings.', 20, muted)
    out.extend(['</g>', '</svg>'])
    path.write_text('\n'.join(out)+'\n', encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cast', type=Path, default=CAST)
    parser.add_argument('--counts', type=Path)
    parser.add_argument('--cases', type=Path)
    parser.add_argument('--pdf', type=Path, help="Verify position of the date in 04_may1.pdf")
    parser.add_argument('--svg', type=Path)
    args = parser.parse_args()
    actions = labels(get_cast(args.cast))
    assert len(GRID) == 84 and set(AT) == actions[71] - {'Matthias'}
    assert set(DATES) == {b for a, b in links(ledger()[1]) if a == 71}
    cases, rows = [], []
    for both, keep in product((True, False), repeat=2):
        group = []
        for a in range(1, 7):
            for b in range(a+1, 7 if both else 12):
                group.append(compare(actions, keep, a, b, both, cases))
        rows.extend(group)
        key = next(r for r in group if r[2:4] == [3, 4])
        print(*key[:-1])
        for alts in [group] if both else [[r for r in group if r[3] <= 6], group]:
            ties = sum(r[5] == key[5] for r in alts)
            higher = sum(r[5] > key[5] for r in alts)
            max_score = max(r[5] for r in alts)
            print(len(alts), 'shapes including 3,4, higher', higher, 'equal', ties,
                  'best', max_score, [r[2:4] for r in alts if r[5] == max_score])
    for row in cases:
        print(*row)
    controls(actions, args.pdf)
    if args.svg:
        draw(args.svg)
    if args.counts:
        output(args.counts, ('moves','scope','short','long','possible','observed',
                             'lower','equal','higher','minimum','maximum','frequencies'), rows)
    if args.cases:
        output(args.cases, ('moves','target','start','start_row','start_col','date_row',
                            'date_col','second','second_row','second_col'), cases)


if __name__ == '__main__':
    main()
