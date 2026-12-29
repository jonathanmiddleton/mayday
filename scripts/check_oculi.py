"""Recheck chapter oculi from root. Add --pages with the cached Hance files.

We compare the text of a file, which may include comments, with the Sunday
on or immediately before the header day. The four actual hits are each in
the body of a form. W155 has two submissions on the same day.
"""
from collections import defaultdict
import argparse
from datetime import date, timedelta
import hashlib
import re

from check_advisory import easter, read, lesson

# A reproducible English screen, no identification of allusions or translations.
VERSE = re.compile(r'\b(?:m(?:att?(?:hew)?|[kt]|ark)|lu?k(?:e)?|john|jn|jno)\.?\s*'
                   r'(?:\d+|[XVI]+)[.:, \-]+\s*\d+(?:[–-]\d+)?', re.I)
KNOWN = {
    'W110': 'Matthew 9:27', 'W146': 'Matthew 13:13',
    'W155': 'Matthew 10:42', 'W251': 'Luke 11:23',
}


def check_pages(entries):
    from check_witnesses import read as read_witnesses, cache, local
    witnesses = read_witnesses()
    hits = {}
    for entry in entries:
        record = witnesses[entry]
        page = (cache / local(record['source'])).read_bytes()
        assert hashlib.sha256(page).hexdigest() == record['sha256']
        matches = VERSE.findall(page.decode('latin1'))
        if matches:
            hits[entry] = matches
    assert hits == {k:[v] for k,v in KNOWN.items()}, hits


def service(sunday):
    # The four dates land in this part of the year, where Sunday names
    # run continuously and each can be given by its Easter offset.
    assert sunday.weekday() == 6
    weeks = (sunday-easter(sunday.year)).days // 7
    if -6 <= weeks <= -2:
        return f'Lent {weeks+7}'
    if 9 <= weeks <= 31:
        return f'Trinity {weeks-8}'
    raise ValueError(sunday)


def check(pages):
    days = defaultdict(set)
    for row in read('evidence/replies.tsv'):
        if row['header']:
            days[row['entry']].add(date.fromisoformat(row['header'][:10]))
    print(len(days), 'distinct files with dated forms')
    assert len(days) == 184
    if pages:
        check_pages(days)
    for table in ('lutheran', 'sundays'):
        texts = {x['service']: x['gospel'] for x in read('comparative/'+table+'.tsv')}
        print(table)
        hits = []
        for item,ref in KNOWN.items():
            day, = days[item]
            sunday = day - timedelta(days=(day.weekday()+1) % 7)
            gospel = texts[service(sunday)]
            location = ref.replace('Matthew', 'Matt').replace(' ', '.').replace(':','.')
            hit = location in lesson(gospel)
            when = [k for k,v in texts.items() if location in lesson(v)]
            if hit:
                hits.append(item)
            print(item, day, ref, sunday, service(sunday), gospel, hit, 'in 52 Sundays', when)
        assert hits == ['W251']
    for year in (1843,1989,2001,2006):
        print('Lent 3', easter(year)-timedelta(weeks=4))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pages', action='store_true')
    check(parser.parse_args().pages)
