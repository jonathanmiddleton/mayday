"""The cash delivery of May 2002. Run check_captures.py first.

No inference about who controlled the dates. Dates are fields from different
sources. Controls describe opportunities, they cannot measure intent.
"""
import csv
from collections import Counter, defaultdict
from datetime import date, timedelta
from fractions import Fraction
from pathlib import Path
import re

CDX = Path('.research/ext/cdx')
OUTPUT = Path('evidence/receipt.tsv')


def read(path):
    with open(path, encoding='utf8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def positive_divisors(n):
    return [i for i in range(1, n + 1) if n % i == 0]


def means(n):
    ds = positive_divisors(n)
    return Fraction(sum(ds), len(ds)), len(ds) / sum(Fraction(1, k) for k in ds)


def dates():
    # One line per heading on this December 2001 page. Drop undated material.
    page = (CDX / '20011221114446_01-may1.html').read_text(encoding='latin1')
    headings = Counter()
    for line in page.splitlines():
        if '<b>' not in line.lower():
            continue
        m = re.search(r'(?<!\d)(\d{1,2})[./](\d{1,2})[./](?:20)?01(?!\d)', line)
        if not m:
            continue
        d = date(2001, *map(int, m.groups()))
        headings[d] += 1
        if 'Bobby' in line:
            bobby = d
    assert sum(headings.values()) == 53
    assert headings[bobby] == 1
    assert page.count('19/5') == 1 and 'Sum of the divisors is 240' in page
    return headings, bobby


def figure(a,b):
    from html import escape

    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="456" viewBox="0 0 940 456" role="img" aria-labelledby="title desc">',
         '<title id="title">The 114 dollar coins and the 240 days</title>',
         '<desc id="desc">The smaller group of nineteen coins gives the numerator of the harmonic mean. Regrouping the other ninety-five into five equal rows suggests the denominator. The sum of the eight divisors is a separate fit to elapsed days.</desc>',
         '<rect width="940" height="456" fill="#faf8f2" rx="10"/>',
         '<g font-family="Helvetica,Arial,sans-serif" fill="#183441">']
    def label(x,y,t,sz=19,c='#183441',w=400,an='start'):
        s.append(f'<text x="{x}" y="{y}" font-size="{sz}" font-weight="{w}" text-anchor="{an}" fill="{c}">{escape(t)}</text>')

    def line(x,y,x2,y2,c='#b1bfb9',w=1.5):
        s.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"/>')

    label(36,37,'20 SEPTEMBER 2001    /    BOBBY’S COMMENT',16,'#466366',700)
    label(36,79,'1   +   2   +   3   +   6   +   19   +   38   +   57   +   114   =   240',26,w=700)
    label(36,114,'Arithmetic mean    240 ÷ 8 = 30',21)
    label(467,114,'Harmonic mean    114 ÷ 30 = 19/5',21)
    line(36,136,904,136)
    label(36,167,'14 MAY 2002    /    HANCE’S COUNT',16,'#466366',700)
    for r in range(1+b):
        fill,stroke = ('#afc3ca','#506d7a') if r==0 else ('#e8b655','#956222')
        y=196+24*r+(7 if r else 0)
        for q in range(a):
            s.append(f'<circle cx="{47+26*q}" cy="{y}" r="9" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')
    label(574,204,'19 Anthony dollars',23,w=700)
    label(574,264,'95 Sacagawea dollars',23,w=700)
    label(574,296,'5 × 19, regrouped here',19,'#835518')
    line(36,348,904,348)
    label(36,380,'18 MAY 2002    /    THE REQUEST FOR A RECEIPT',16,'#466366',700)
    label(36,423,'20 September 2001',24,w=700)
    label(902,423,'18 May 2002',24,w=700,an='end')
    line(275,415,382,415,'#27776b',3)
    line(639,415,730,415,'#27776b',3)
    label(510,423,'240 days elapsed',24,'#206b60',700,'middle')
    Path('figures/receipt.svg').write_text('\n'.join(s+['</g></svg>','']),encoding='utf8')


def checks():
    n = 114
    total = sum(positive_divisors(n))
    arithmetic, harmonic = means(n)
    a, b = harmonic.numerator, harmonic.denominator
    print('Divisors', positive_divisors(n), 'total', total,
          'arithmetic', arithmetic, 'harmonic', harmonic)
    assert (total, arithmetic, harmonic) == (240, 30, Fraction(19, 5))
    assert (a, a*b) == (19, 95) and a + a*b == n
    figure(a,b)
    matches = []
    for k in range(2, 1001):
        _, h = means(k)
        if h.denominator > 1 and h.numerator * (1 + h.denominator) == k:
            matches.append(k)
    print('Other totals 2–1000 fitting this rule (denominator >1)',
          [m for m in matches if m != n])

    headings, bobby = dates()
    main = {int(r['entry']):date.fromisoformat(r['source_date'])
            for r in read('evidence/calendar.tsv') if r['status']=='main'}
    headers = defaultdict(list)
    for row in read('prior/witnesses.tsv'):
        for s in set(row['header_dates'].split()):
            headers[date.fromisoformat(s)].append(row['entry'])
    dates_2000 = {v.month*100+v.day:k for k,v in main.items() if v.year == 2000}
    later = bobby + timedelta(days=total)
    assert main[59] == bobby.replace(year=2000)
    assert later == date(2002, 5, 18) and headers[later] == ['W160']
    assert b'Date: 18 May 2002' in (CDX / '20020706103653_freaks137.html').read_bytes()

    def indexes(name):
        source = (CDX / name).read_text(encoding='latin1')
        return list(map(int,re.findall(r'texts/freaks(\d+)\.html',source)))
    assert indexes('20020414124136_recent.html')[:2] == [135,134]
    assert indexes('20020602050557_recent.html')[:3] == [137,136,135]
    assert b'url:  01-may1.html' in (CDX / '20020703191907_freaks125.html').read_bytes()
    assert b'url:  02-may1.html' in (CDX / '20020706103653_freaks137.html').read_bytes()
    rows = [['comment_date','headings','same_day_in_2000','after_240_days',
             'dated_message','any_of_eight_divisors_or_sum_or_mean']]
    possible = sorted({*positive_divisors(n),total,int(arithmetic)})
    for d,count in sorted(headings.items()):
        target = d + timedelta(days=total)
        offsets = [f'{g}d {w}' for g in possible for w in headers.get(d + timedelta(days=g), [])]
        rows.append([d,count,dates_2000.get(100*d.month+d.day,''),
                     target,' '.join(headers.get(target,[])),', '.join(offsets)])
    print('Dates',len(headings),'same day previous year, 240 days later, any offset',
          [sum(bool(line[j]) for line in rows[1:]) for j in (2,4,5)])
    restricted = [r for r in rows[1:] if r[0] > date(2001,5,22)]
    print('After the prompt',len(restricted),[sum(bool(r[i]) for r in restricted) for i in (2,4,5)])
    # Fixed start date, allowing the source, wrapper and receipt to be linked
    # via the published headings even if we have no email header for one of them.
    for end in [date(2002,4,28),date(2002,4,30),main[66],date(2002,5,14),later]:
        print(end,(end-bobby).days)
    print('Headers among possible offsets from Bobby',
          next(r[-1] for r in rows[1:] if r[0]==bobby))
    print('Other W headers in range',
          sum(min(headings)+timedelta(days=total) <= d <= max(headings)+timedelta(days=total)
              and d != later for d in headers))
    with OUTPUT.open('w', encoding='utf8', newline='') as f:
        csv.writer(f, delimiter='\t', lineterminator='\n').writerows(rows)
    # Count each older target at most once per main notice.
    links = defaultdict(set)
    for r in read('comparative/references.tsv'):
        if not (r['entry'].isdigit() and r['candidate'].isdigit()):
            continue
        i, j = int(r['entry']), int(r['candidate'])
        if i in main and j in main and main[i] > main[j]:
            links[i].add(j)
    print('After #66', sum(d>main[66] for d in main.values()))
    for which in [{59}, {66}, {59,66}, {48,49,59,66}]:
        print(sorted(which), sorted(k for k in links if main[k]>main[66] and which<=links[k]))
    print('Targets in 76', sorted(links[76]))
    print('At least as many older references as 76',
          sorted(k for k in links if len(links[k])>=len(links[76])))


if __name__ == '__main__':
    checks()
