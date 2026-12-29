"""Reproduce the checks on the Travelers' Advisory and the two Sundays.

Run from the repository root with Python 3.10 or newer. No downloads.
For the optional verse check, cache eng-kjv_vpl.zip, grcbyz_vpl.zip and
grcsbl_vpl.zip from https://ebible.org/Scriptures/ in .research/ext/.
The first may also be named eng-kjv-vpl.zip. No verse text is distributed.
See comparative/sundays.md for the scope of the two 52-Sunday samples.
"""
from datetime import date, timedelta
import csv
from pathlib import Path
import re
import sys
import zipfile

from check_mirror import verses

sys.path.insert(0, str(Path('comparative').resolve()))
from sundays import lesson


def read(path):
    with open(path, 'r', encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def cast():
    notices = [x for x in read('evidence/cast.tsv') if x['status'] == 'main']
    assert len(notices) == 127
    for column in ('action', 'either'):
        hits = {}
        for i in notices:
            names = set(i['action'].split(' | '))
            if column == 'either':
                names.update(i['citation_or_picture'].split(' | '))
            if {'Chemnitz', 'Melanchthon'} <= names:
                hits[int(i['entry'])] = 'Matthias Flacius' in names
        print(column, 'C + M', sorted(hits))
        trio = [i for i in hits if hits[i]]
        print(column, 'C + M + F', trio)
        if column == 'action':
            assert trio == [29, 36, 56, 70]
        else:
            assert 32 in trio
    dates = {}
    for x in read('comparative/references.tsv'):
        source = (x['entry'], x['part'])
        dates.setdefault(source, set()).add(x['candidate'])
    print('Both October and December 1990', [k for k, v in dates.items() if {'31', '32'} <= v])


def easter(year):
    """Gregorian Easter, integer algorithm of Meeus/Jones/Butcher."""
    a = year % 19
    b, c = divmod(year, 100)
    d, e = divmod(b, 4)
    f = (b+8)//25
    g = (b-f+1)//3
    h = (19*a+b-d-g+15) % 30
    i, k = divmod(c, 4)
    l = (32+2*e+2*i-h-k) % 7
    m = (a+11*h+22*l)//451
    month, day = divmod(h+l-7*m+114, 31)
    return date(year, month, day+1)


def season(year):
    """Advent III in December, then Quinquagesima and Ascension the next year."""
    christmas = date(year, 12, 25)
    third = christmas - timedelta(days=8 + christmas.weekday())
    pascha = easter(year+1)
    return third, pascha - timedelta(weeks=7), pascha + timedelta(days=39)


def forms():
    """If witness copies are present, check the page field, not the subject."""
    found, missing = [], []
    for r in read('prior/witnesses.tsv'):
        relative = r['source'].split('/mayday/')[-1]
        if not relative.endswith(('.txt', '.html', '.htm')):
            continue
        f = Path('.research') / relative
        if not f.exists():
            missing.append(r['entry'])
            continue
        if re.search(rb'(?im)^\s*url:\s*03-dec3\.html\s*$', f.read_bytes()):
            found.append(r['entry'])
    print('Witness fields with 03-dec3.html', found)
    if not missing:
        assert found == ['W197', 'W201', 'W203', 'W207', 'W208']
    else:
        print('Cannot check all fields. Missing', len(missing), 'source files.')


def intervals():
    a, q, asc = season(2003)
    assert a == date(2003, 12, 14) and q == date(2004, 2, 22) and asc == date(2004, 5, 20)
    values = read('prior/witnesses.tsv')
    headers = {r['entry']: r['header_dates'].split() for r in values}
    print('Advent III, Quinquagesima, Ascension', a, q, asc)
    for i in (199, 200, 201):
        assert headers[f'W{i}'] == ['2004-01-20']
    print('Possible arrival dates after Advent III',
          [(date(2004, 1, d)-a).days for d in (16, 17)])
    # Count header dates only once across any number of messages.
    days = {date.fromisoformat(s) for dates in headers.values() for s in dates}
    # The malformed W075 header reads 23 Mar 100. Three other files
    # already supply 23 March 2000.
    assert {date(100, 3, 23), date(2000, 3, 23)} <= days
    days = {d for d in days if d.year >= 1981}
    pairs = [(d, d+timedelta(days=88)) for d in sorted(days) if d+timedelta(days=88) in days]
    print(len(days), 'modern days', len(pairs), 'pairs 88 days apart')
    print('Leads shared before Quinquagesima and Ascension')
    for y in range(min(days).year, max(days).year+1):
        _, first, second = season(y-1)
        for x, z in pairs:
            if 1 <= (first-x).days <= 88:
                assert first-x == second-z
                print(y, (first-x).days, x, z)
    for j in range(3):
        print(['after Advent III', 'before Quinquagesima', 'before Ascension'][j],
              sorted(str(d) for d in days if any(
                  (d == season(y)[j] + timedelta(days=33 if j == 0 else -33))
                  for y in (d.year-1, d.year))))
    rows = []
    for n in (197, 201, 203, 207, 208):
        d = date.fromisoformat(headers[f'W{n}'][0])
        rows.append(((d-a).days, (q-d).days, (asc-d).days))
        print(f'W{n}: since Advent III, to Quinquagesima, to Ascension', rows[-1])
    assert rows[0][0] == rows[2][1] == 9
    assert rows[1][1] == rows[4][2] == 33


def source_id(ref):
    book, ch, v = ref.split('.')
    prefix = {'John': 'JOH', 'Luke': 'LUK', 'Matt': 'MAT', 'Mark': 'MAR'}[book]
    return f'{prefix} {ch}:{v}'


def bible_text():
    top = Path('.research/ext')
    for fn in ('eng-kjv-vpl.zip', 'eng-kjv_vpl.zip'):
        if (top/fn).exists():
            with zipfile.ZipFile(top/fn) as f:
                eng = f.read('eng-kjv_vpl.txt').decode('utf-8-sig')
            yield 'KJV', {' '.join(fields[:2]): re.findall('[a-z]+', fields[2].lower())
                          for row in eng.splitlines() if len(fields := row.split(maxsplit=2)) == 3}
            break
    for name in ('grcsbl', 'grcbyz'):
        if (top/(name+'_vpl.zip')).exists():
            yield name, verses(name)


def check_gospels(sequence, name, source):
    def hits(pattern):
        results = {}
        for r in sequence:
            found = [k for k in map(source_id, lesson(r['gospel']))
                     if any(re.match(pattern, s) for s in source[k])]
            if found:
                results[r['service']] = found
        return results
    # The Greek verb also means "look up". Keep that in the second test.
    blind = hits('blind$' if name == 'KJV' else 'τυφλ')
    sight = hits('sight$' if name == 'KJV' else 'αν[αε]βλε')
    print(name, 'blind', blind)
    print(name, 'sight/look up', sight)
    print(name, 'same service', sorted(blind.keys() & sight.keys()))
    assert blind.keys() & sight.keys() == {'Advent 3', 'Quinquagesima'}


def lessons():
    available = list(bible_text())
    for table in ['sundays', 'lutheran']:
        print(table)
        services = read(f'comparative/{table}.tsv')
        assert len(services) == 52
        for ref in ('1Cor.13.12', '1Cor.4.2'):
            found = [r['service'] for r in services if ref in lesson(r['epistle'])]
            print(ref, found)
            assert found == (['Quinquagesima'] if ref == '1Cor.13.12' else ['Advent 3'])
        print('1 Corinthians epistles', sum(x['epistle'].startswith('1Cor.') for x in services))
        for name, text in available:
            check_gospels(services, name, text)
    if len(available) != 3:
        print('Passed only for the editions present. See file header to run the other checks.')


if __name__ == '__main__':
    cast()
    forms()
    intervals()
    lessons()
