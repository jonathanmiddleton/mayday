"""Compare mail headers to the dates already in Hance's spring 2000 index.

Run with no arguments for an offline recount. Use --refresh to read the public
numbered pages (with scripts/collect.py's local cache). Keeps only calendar
dates, no addresses. The numbers are those of the files, not the W register.
"""
import argparse
import csv
from datetime import date, timedelta
from email.utils import parsedate
from pathlib import Path
import re

FOLDER = Path(__file__).resolve().parents[1] / 'evidence'
OUT = FOLDER / 'anniversaries.tsv'
BASE = 'http://www.maydaymystery.org/mayday/texts/'
HEAD = re.compile(r'\bdate\s*:\s*([^<\r\n]+)', re.I)


def tsv(path):
    with path.open(encoding='utf-8') as src:
        return list(csv.DictReader(src, delimiter='\t'))


def read_dates():
    from collect import get
    dates = {}
    for n in range(60, 236):
        if n == 150:  # marked offline
            continue
        key = f'texts/freaks{n}.html'
        path = get(key)
        if not path:
            raise FileNotFoundError(key)
        found = []
        for header in HEAD.findall(path.read_text(encoding='latin1')):
            y, m, d = parsedate(header)[:3]
            if (n, y) == (85, 100):  # Thu, 23 Mar 100 between March 19 and 23, 2000
                y = 2000
            assert 1999 <= y < 2012
            found.append(date(y, m, d))
        dates[n] = found
    return dates


def day(d):
    return d.month, d.day


def hits(d, targets):
    if d is None:
        return []
    return [str(k) for k, v in targets.items() if d.year > v.year and day(d) == day(v)]


def write(dates, targets):
    with OUT.open('w', encoding='utf-8', newline='') as dst:
        writer = csv.writer(dst, delimiter='\t', lineterminator='\n')
        writer.writerow(['file', 'first_date_header', 'other_date_headers', 'spring_2000_matches', 'source'])
        for n, values in dates.items():
            d = values[0] if values else None
            writer.writerow([n, d, ' '.join(map(str, values[1:])), ' '.join(hits(d, targets)),
                             f'{BASE}freaks{n}.html'])


def summary(label, timed, targets):
    found = {i: tuple(hits(d, targets)) for i, d in timed.items()}
    pairs = [i for i in timed if i + 1 in timed and timed[i] < timed[i + 1]]
    same = [i for i in timed if timed.get(i + 1) == timed[i]]
    wins = [i for i in pairs if found[i] and found[i + 1]]
    print(label, 'calendar days', len({day(v) for v in targets.values()}),
          'messages with anniversary', sum(map(bool, found.values())), '/', len(timed))
    print('Different dates', len(wins), '/', len(pairs), 'with starts', wins)
    print('Same date', sum(bool(found[i]) for i in same), '/', len(same))
    for i in wins:
        print(i, timed[i], found[i], i + 1, timed[i + 1], found[i + 1])
    return wins


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh', action='store_true')
    refresh = parser.parse_args().refresh
    index = tsv(FOLDER / 'index-2000.tsv')
    targets = {int(r['entry']): date.fromisoformat(r['index_date']) for r in index}
    assert len(targets) == 48
    if refresh:
        write(read_dates(), targets)
    rows = tsv(OUT)
    assert [int(r['file']) for r in rows] == [i for i in range(60, 236) if i != 150]
    timed = {int(r['file']): date.fromisoformat(r['first_date_header'])
             for r in rows if r['first_date_header']}
    for r in rows:
        assert r['spring_2000_matches'].split() == hits(timed.get(int(r['file'])), targets)
    assert all(timed[i] <= timed[j] for i, j in zip(timed, list(timed)[1:]))
    print(len(timed), 'pages with a header on', len(set(timed.values())), 'dates')
    wins = summary('Frozen list', timed, targets)
    assert 90 in wins and hits(timed[90], targets) == ['19'] and hits(timed[91], targets) == ['13']
    summary('February changes only', timed,
            {int(r['entry']): date.fromisoformat(r['index_date']) for r in index
             if r['change'].startswith('2000-02')})
    summary('First spring', {i: d for i, d in timed.items() if d < date(2000, 5, 1)}, targets)
    main = {int(r['entry']): date.fromisoformat(r['date']) for r in tsv(FOLDER / 'cast.tsv')
            if r['status'] == 'main'}
    summary('All earlier main entries', timed, main)
    gap = (timed[91] - timed[90]).days
    starts = {day(d) for d in targets.values()}
    candidates = sorted(m for m in starts if day(date(2000, *m) + timedelta(days=gap)) in starts)
    print('Calendar pairs', gap, 'days apart, using 2000 dates', candidates)


if __name__ == '__main__':
    run()
