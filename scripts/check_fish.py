"""Test the April 2004 card and Matthew's observation. Run at the project root."""
from itertools import accumulate, count, takewhile
from math import factorial
from pathlib import Path
import csv


def check():
    # T(k) increases strictly, so the first value past 999 ends the search.
    sums = takewhile(lambda x: x < 1000, accumulate(count(1)))
    index = {v: i for i, v in enumerate(sums, 1)}
    rows = []
    for value, rank in index.items():
        if value < 100:
            continue
        reverse = int(str(value)[::-1])
        if reverse not in index:
            result = 'reverse is not triangular'
        elif reverse == value:
            result = 'equal'
        elif reverse < 100:
            result = 'shorter'
        else:
            result = 'different with same length'
        rows.append([rank, value, reverse, index.get(reverse, ''), result])
    assert len(rows) == 31 and rows[0][:2] == [14, 105] and rows[-1][:2] == [44, 990]
    assert [r[:4] for r in rows if r[-1].startswith('different')] == [
        [17, 153, 351, 26], [26, 351, 153, 17]]
    assert [r[1] for r in rows if r[-1] == 'shorter'] == [120, 190, 300, 630, 820]
    assert [r[1] for r in rows if r[-1] == 'equal'] == [171, 595, 666]
    assert sum(factorial(i) for i in range(1, 6)) == 153
    assert 153 == sum(int(d)**3 for d in '153')
    with Path('evidence/fish.csv').open('w', newline='') as f:
        output = csv.writer(f, lineterminator='\n')
        output.writerow(['rank', 'triangular', 'reverse', 'reverse_rank', 'result'])
        output.writerows(rows)
    for row in rows:
        if row[3]:
            print(*row)


def draw():
    slate, navy, rust, teal, paper = '#506773', '#112f40', '#b44924', '#00665d', '#f7f6ef'
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1020" height="545" viewBox="0 0 1020 545" role="img" aria-labelledby="fishT fishD">',
             '<title id="fishT">A count of the coins and the reversed number</title>',
             '<desc id="fishD">The seventeenth triangular number, 153, is the sum of the first five positive factorials. Its reverse 351 is the twenty-sixth triangular number. No other distinct three-digit triangular numbers reverse into one another.</desc>',
             f'<rect width="1020" height="545" fill="{paper}"/>']

    def label(x, y, s, size=19, weight=400, color=slate, anchor='middle'):
        parts.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{s}</text>')

    label(36, 42, 'What do you get if you turn 153 around?', 27, 700, navy, 'start')
    label(982, 40, 'April 2004', 18, 500, slate, 'end')
    parts.append('<path d="M36 63H984 M36 473H984" stroke="#c5cfca" stroke-width="2"/>')
    for x, rank, color, source in [(255, 17, teal, 'On the card'), (765, 26, rust, 'Digits reversed')]:
        label(x, 98, source, 19, 600)
        label(x, 149, str(sum(range(rank+1))), 47, 700, color)
        for n in range(1, rank+1):
            for k in range(n):
                cx = x + (k-(n-1)/2)*12
                cy = 410 - (rank-n)*9.5
                parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4" fill="{color}"/>')
        label(x, 450, f'1 + 2 + 3 + … + {rank}', 22, 700, navy)
    parts.append(f'<path d="M413 130H606 M593 120L606 130L593 140" stroke="{slate}" fill="none" stroke-width="2"/>')
    label(255, 219, '1! + 2! + 3! + 4! + 5!', 22, 600, teal)
    label(510, 514, 'Of 31 three-digit triangular numbers, only this pair reverses to a different number on the same list.', 19, 400, navy)
    assert sum(1 for p in parts if p.startswith('<circle ')) == 153 + 351
    Path('figures/fish.svg').write_text('\n'.join(parts + ['</svg>', '']))


if __name__ == '__main__':
    check()
    draw()
