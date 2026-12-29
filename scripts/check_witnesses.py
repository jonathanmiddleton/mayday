"""Verify public correspondence copies against prior/witnesses.tsv.

Use from the repository root. The manifest lists individual resources,
including discussion and context pages. It is not a mirror. Default mode
is offline. --fetch downloads only missing entries, without overwriting.
Specify optional IDs, for example --fetch W019 W209, to limit the check.
"""
import argparse
from collections import Counter
import csv
from email.utils import parsedate_to_datetime
import hashlib
from pathlib import Path
from urllib.parse import urljoin
from datetime import datetime
import re
import sys

from collect import base, cache, get, local
from bs4 import BeautifulSoup

MANIFEST = Path('prior/witnesses.tsv')
FIELDS = 'entry label index_labels header_dates source bytes sha256'.split()


def dates(path, content):
    # The archive sometimes displays a header and sometimes hides it in an
    # HTML comment. Extract explicit mail-style dates throughout, in file
    # order. These include forwards and replies. Keep local calendar days.
    if path.suffix.lower() not in {'.html', '.htm', '.txt'}:
        return ''
    block = content.decode('latin1')
    headers = re.findall(r'(?i)\b(?:Date|Sent|Fecha)\s*:\s*([^<\r\n]{1,84})', block)
    found = []
    for value in headers:
        if not re.search(r'\d{1,2}:\d\d', value):
            continue
        try:
            found.append(str(parsedate_to_datetime(value.strip()).date()))
        except (ValueError, TypeError, OverflowError):
            continue
    return ' '.join(found)


def details(path):
    data = path.read_bytes()
    return dates(path, data), str(len(data)), hashlib.sha256(data).hexdigest()


def date_labels(page):
    # Keep every distinct calendar label for a direct link. Some anchors
    # are wrapped in a surrounding table even when no date is available.
    found = {}
    for link in reversed(BeautifulSoup(page, 'lxml').find_all('a', href=True)):
        path = local(urljoin(base+'recent.html', link['href']))
        if not path:
            continue
        cells = link.find_parent('tr')
        value = next(cells.stripped_strings, '') if cells else ''
        values = found.setdefault(path, [])
        if re.fullmatch(r'[0-9./?()-]{5,21}', value) and value not in values:
            values.append(value)
    return {k:' '.join(v) for k,v in found.items()}


def summarize(sources, listed):
    counts = Counter()
    for row in sources.values():
        stamps = row['index_labels'].split()
        headers = row['header_dates'].split()
        counts['direct'] += local(row['source']) in listed
        counts['label'] += bool(stamps)
        counts['header'] += bool(headers)
        if stamps and headers:
            counts['both'] += 1
            days = []
            for ts in stamps:
                fmt = '%m.%d.%'+('Y' if len(ts.split('.')[-1]) == 4 else 'y')
                days.append(str(datetime.strptime(ts, fmt).date()))
            if set(days).isdisjoint(headers):
                counts['different'] += 1
                print('No overlapping dates', row['entry'], *days, '/', *headers)
    print('Date and link counts', dict(counts))


def read():
    with MANIFEST.open(encoding='utf8', newline='') as stream:
        table = csv.DictReader(stream, delimiter='\t')
        if table.fieldnames != FIELDS:
            raise ValueError('Bad manifest fields')
        rows = list(table)
    if len(rows) < 427 or any(len(rows) != len({r[k] for r in rows}) for k in ('source', 'label')):
        raise ValueError('Missing or duplicated sources')
    for ordinal, row in enumerate(rows, 1):
        ident = f'W{ordinal:03d}'
        key = local(row['source'])
        if (row['entry'] != ident or not key or not row['label']
                or not re.fullmatch(r'[0-9a-f]{64}', row['sha256'])
                or int(row['bytes']) < 1):
            raise ValueError(f'Check manifest record {ident}')
    return {row['entry']:row for row in rows}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('entry', nargs='*')
    parser.add_argument('--fetch', action='store_true')
    parser.add_argument('--dates', action='store_true',
                        help='check direct links and date labels on recent.html')
    args = parser.parse_args()
    sources = read()
    if args.dates:
        index = get('recent.html') if args.fetch else cache/'recent.html'
        if not index or not index.is_file():
            parser.error('missing recent.html. Use --fetch --dates to request it')
        listed = date_labels(index.read_bytes())
        for row in sources.values():
            if listed.get(local(row['source']), '') != row['index_labels']:
                print('Date label changed', row['entry'], file=sys.stderr)
        summarize(sources, listed)
    chosen = dict.fromkeys(args.entry) if args.entry else sources
    if chosen.keys() - sources.keys():
        parser.error('unknown IDs '+str(chosen.keys()-sources.keys()))
    totals = Counter()
    for key in chosen:
        row = sources[key]
        relative = local(row['source'])
        path = cache/relative
        if not path.exists() and args.fetch:
            get(relative)
        if not path.is_file():
            totals['absent'] += 1
            if args.fetch or args.entry:
                print('Missing', key, relative)
            continue
        expected = tuple(row[k] for k in ('header_dates','bytes','sha256'))
        actual = details(path)
        if expected != actual:
            print(key, relative, 'differs from recorded copy', actual)
            totals['changed'] += 1
        else:
            totals['exact'] += 1
    print(f"{len(chosen)} records, {totals['exact']} exact copies, "
          f"{totals['absent']} absent, {totals['changed']} changed")
    if totals['changed'] or totals['absent'] and (args.fetch or args.entry):
        sys.exit(1)


if __name__ == '__main__':
    main()
