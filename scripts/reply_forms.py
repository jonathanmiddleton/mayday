"""Read the page labels preserved in the Mayday submission forms.

Use from the repository root. No network requests. Populate the cache using
check_witnesses.py first. See evidence/replies-plan.md and chapters/forms.md.
"""
import csv
from collections import Counter, defaultdict
from datetime import date, datetime
from email.utils import parsedate_to_datetime
from hashlib import sha256
from pathlib import Path
import re

from check_witnesses import cache, local, read

HEADER = re.compile(
    r'^[ \t>]*(?:<pre>)?(page|url|subject|date|sent|fecha)[ \t]*[:=][ \t]*([^<>\r\n]{1,177})'
    r'|from the form located at the URL:\s*([^\s<>]+)', re.I | re.M)
FILE = re.compile(r'([\w.-]+\.html?)', re.I)
# The target number is the discussion on which each literal label was used.
# Preserve the archive's spelling, even where a row differs from the filename.
ALIASES = {
    'XX-mar8.html':      ('24',   'earlier filename'),
    'delivery11162004.html': ('W198', 'old form error'),
    'deilvery02162004.html': ('W204', 'form spelling'),
    '10-apr30.html':     ('89', 'form spelling'),
    '13-june19.html':    ('94', 'form spelling'),
    '14-jun25.html':     ('96', 'form spelling'),
}
# Separate consecutive messages in one file and assign only their own dates.
# Tuple format (number of label fields, index into the list of dated lines).
SPLIT = {
    'W008': [(2,None), (2,None)],   # Quotes the ends of W009 and W010.
    'W009': [(1,0), (2,None)],     # One header at the head of the first.
    'W051': [(1,1), (1,2)],       # The first date belongs to different mail.
    'W139': [(1,None), (1,None)],
    'W155': [(1,0), (1,1)],
    'W170': [(1,0)],              # Later reply included in the same file.
    'W195': [(2,0), (2,1)],
    'W226': [(1,0), (1,1), (1,2)],
    'W264': [(2,0)],              # Same time twice.
    'W406': [(2,0), (2,1)],
}


def forms(k, item):
    f = cache / local(item['source'])
    if f.suffix.lower() not in {'.html', '.htm', '.txt'}:
        return
    binary = f.read_bytes()
    assert sha256(binary).hexdigest() == item['sha256'], k
    fields, times = [], []
    for m in HEADER.finditer(binary.decode('latin1')):
        key = 'form' if m[3] else m[1].lower()
        value = m[3] or m[2]
        if key in ('date','sent','fecha'):
            try:
                t = parsedate_to_datetime(value.strip())
            except (ValueError,TypeError,OverflowError):
                continue
            times.append(t)
            continue
        candidates = FILE.findall(value)
        if not candidates and key == 'subject':
            # A few subjects omit the extension. Preserve that too.
            bare = re.search(r'new clue\s+(\d\d-\w+)\s*$', value, re.I)
            if bare:
                candidates = [bare[1]]
        if candidates:
            assert len(candidates) == 1, k
            fields.append((key,candidates[0]))
    if not fields:
        return
    assert len(times) <= 1 or k in SPLIT, k
    clusters = SPLIT.get(k, [(len(fields), 0 if times else None)])
    i = 0
    for index, (n, at) in enumerate(clusters, 1):
        pairs = fields[i:i+n]
        assert len(dict(pairs)) == n, (k,fields)
        i += n
        yield index, dict(pairs), times[at] if at is not None else None
    assert i == len(fields), k


def filename_date(name):
    match = re.fullmatch(r'(?:delivery|letter)(\d{8})\.html', name)
    if match:
        return datetime.strptime(match[1], '%m%d%Y').date().isoformat()
    return ''


def catalogue(w):
    lookup = {}
    with Path('evidence/sources.tsv').open(encoding='utf8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            name = Path(r['discussion']).name
            if name:
                lookup[name] = (r['entry'],r['date'])
    for k,r in w.items():
        name = Path(r['source']).name
        lookup[name] = (k, filename_date(name))
    return lookup


def collect():
    witnesses = read()
    lookup = catalogue(witnesses)
    targets = {k:(name,day) for name,(k,day) in lookup.items()}
    rows = []
    for k, item in witnesses.items():
        for seq, fields, when in forms(k,item):
            labels = {s if '.' in s else s+'.html' for s in fields.values()}
            key, name, target_day, how = '', '', '', ''
            if len(labels) != 1:
                assert k == 'W251'
                how = 'conflicting labels'
            else:
                label = labels.pop()
                if label in ALIASES:
                    key, how = ALIASES[label]
                    name, target_day = targets[key]
                else:
                    name = label
                    key, target_day = lookup[label]
                    how = 'filename'
                if name != label and how == 'form spelling':
                    html = (cache/'texts'/name).read_bytes().decode('latin1')
                    assert 'submitclue.php?page='+label in html, (name,label)
                if not key.startswith('W'):
                    assert target_day, key
                else:
                    assert target_day == filename_date(name)
                if k == 'W008':
                    how += ', quotation'
            # The target date is the nominal issue date or that in a delivery
            # filename. It is never a claim about the day a form was uploaded.
            age = ''
            if when and target_day:
                age = (when.date() - date.fromisoformat(target_day)).days
            rows.append(dict(entry=k, part=seq,
                             header=when.isoformat() if when else '',
                             site_labels=item['index_labels'],
                             subject=fields.get('subject',''), form=fields.get('form',''),
                             url=fields.get('url',''), page=fields.get('page',''),
                             match=how, target=key, filename=name,
                             target_date=target_day, days=age))
    return rows


def grouped(rows):
    """One row per day. Use the date written in each header, not an inferred zone."""
    group = defaultdict(list)
    for row in rows:
        if row['days'] != '':
            group[row['header'][:10]].append(row)
    for day, pool in sorted(group.items()):
        # All clock readings within any one day have compatible stated offsets.
        stamps = [datetime.fromisoformat(z['header']) for z in pool]
        assert len({t.utcoffset() for t in stamps}) == 1
        assert len(set(stamps)) == len(pool)
        ordered = sorted(pool, key=lambda z: z['header'])
        changes = []
        for z in ordered:
            if not changes or z['target'] != changes[-1]['target']:
                changes.append(z)
        days = [z['target_date'] for z in changes]
        name = ('one' if len(changes) == 1
                else 'forward' if all(a < b for a, b in zip(days,days[1:]))
                else 'back' if all(a > b for a, b in zip(days,days[1:]))
                else 'mixed')
        yield dict(day=day, first=min(stamps).time(), last=max(stamps).time(),
                   seconds=int((max(stamps)-min(stamps)).total_seconds()),
                   labels=' '.join(z['entry']+'.'+str(z['part']) for z in ordered),
                   targets=' '.join(z['target'] for z in changes),
                   messages=len(ordered), runs=len(changes),
                   distinct=len({z['target'] for z in changes}),
                   direction=name)


def statistics(rows):
    good = [z for z in rows if z['days'] != '']
    assert len(rows) == 221 and len({z['entry'] for z in rows}) == 212
    assert sum(not z['header'] for z in rows) == 31
    assert [z['entry'] for z in rows if not z['target']] == ['W251']
    assert all(z['days'] >= 0 for z in good) and len(good) == 189
    assert sum(z['target'].startswith('W') for z in good) == 15
    months = Counter()
    for z in good:
        day = date.fromisoformat(z['header'][:10])
        # Skip same-day messages. Compare target dates, not the age of the archive. Even a more recent ad needn't have been
        # online until much later. A different header provides a comparison.
        intervals = ((day-date.fromisoformat(y['header'][:10])).days for y in good
                     if y['target_date'] > z['target_date'] and y['header'][:10] < str(day))
        gap = min(intervals, default=None)
        if z['days'] >= 365:
            months['old'] += 1
            if gap is not None:
                months['newer'] += 1
                months['within90'] += gap <= 90
                months['within30'] += gap <= 30
    assert months == dict(old=47, newer=43, within90=42, within30=29)
    print('Older forms and evidence of recent alternatives', dict(months))
    timeline = list(grouped(rows))
    assert all(d['runs']==d['distinct'] for d in timeline)
    assert Counter(d['runs'] for d in timeline) == {1:133, 2:13, 3:5, 5:1}
    for lo,hi in ((1999,1999),(2000,2000),(2001,2012)):
        samples = [z for z in good if lo <= int(z['header'][:4]) <= hi]
        print(lo, hi, len(samples), 'dated,', sum(z['days'] >= 365 for z in samples),
              'at least a year,', sum(z['days'] <= 31 for z in samples), '0 to 31 days')
    print('Days with three or more targets')
    for d in timeline:
        if d['runs'] >= 3:
            print(d['day'], d['targets'], d['direction'], d['seconds'])
    path = [z for z in good if z['header'].startswith('2009-08-29')]
    return timeline, path


def archived(path):
    base = Path('.research/ext/cdx')
    # check_captures.py verifies the required captures separately.
    raw = (base/'20090918095034_recent.html').read_text(encoding='latin1')
    links = re.findall(r'href="texts/([^"]+)"', raw, re.I)
    assert [links.index(z['filename'])+1 for z in path] == [2,8,10,11,12]
    assert all('freaks'+str(n)+'.html' not in links for n in range(218,223))
    for file, label in [('20040502084353_delivery01162004.html','delivery11162004.html'),
                        ('20040502091159_delivery02162004.html','deilvery02162004.html')]:
        html = (base/file).read_text(encoding='latin1')
        assert 'VALUE="new clue '+label+'"' in html
        assert 'name="url" value="'+label+'"' in html
    print('Index positions and both pairs of form errors verified.')


def main():
    import argparse
    from io import StringIO
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true',help='compare without writing')
    parser.add_argument('--archives', action='store_true',help='check three cached Wayback pages too')
    args = parser.parse_args()
    rows = collect()
    days, path = statistics(rows)
    if args.archives:
        archived(path)
    for name, data in [('replies',rows), ('reply-days',days)]:
        out = StringIO()
        writer = csv.DictWriter(out, fieldnames=list(data[0]), delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)
        tsv = Path('evidence')/(name+'.tsv')
        if args.check:
            assert out.getvalue()==tsv.read_text(encoding='utf8'), tsv
        else:
            tsv.write_text(out.getvalue(),encoding='utf8')
        print(tsv, len(data), 'rows')


if __name__ == '__main__':
    main()
