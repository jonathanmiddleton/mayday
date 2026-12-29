"""Check individual rows in the public answer register. No network access required.

With no files named, examine the print, correspondence and supplementary
registers. Use --all-print or --all-mail to require every entry in the named index.
"""
from argparse import ArgumentParser
from collections import Counter
import csv
from datetime import date
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PRINT = ('early', 'middle', 'late')
SUPPLEMENTS = ('external-long', 'external-social', 'external-manual')
CREDIT_FILES = ('additional-credits', 'manual-credits', 'social-credits')
CREDIT_FIELDS = 'entry item relationship credit when source note'.split()
ROLES = {'earlier': 'Earlier evidence', 'also': 'Additional credit',
         'correction': 'Correction', 'copy': 'Archived copy'}
FIELDS = 'entry item clue result standing credit when source check note'.split()
STATES = ('solved', 'partial', 'proposed', 'refuted', 'none')
CONTACT = re.compile(r'[\w.+-]+@[\w.-]+\.\w+|(?<!\d)\d{3}-\d{3}-\d{4}(?!\d)')


def read_tsv(path):
    with path.open(encoding='utf8', newline='') as stream:
        yield from csv.DictReader(stream, delimiter='\t', quoting=csv.QUOTE_NONE)


def registers():
    return [ROOT / 'prior' / (name + '.tsv')
            for name in (*PRINT, *('mail-' + p for p in PRINT), *SUPPLEMENTS)]


def print_index():
    return {r['entry']: r for r in read_tsv(ROOT / 'evidence/cast.tsv')}


def weburl(s):
    u = urlsplit(s)
    return (u.scheme in {'https', 'http'} and u.hostname and not u.username
            and not any(ch.isspace() for ch in s))


def problems(row, allowed, *, credit=False):
    fields = CREDIT_FIELDS if credit else FIELDS
    if list(row) != fields or None in row.values():
        yield f'expected {len(fields)} tab-separated fields'
        return
    for key, value in row.items():
        if not value.strip() and (key != 'note' or credit):
            yield f'empty {key}'
        if re.search(r'[\x00-\x1f\x7f-\x9f\ufffd]', value):
            yield f'control or replacement character in {key}'
        if CONTACT.search(value) or '/Users/' in value or '.research/' in value:
            yield f'check for contact details or local paths in {key}'
    if allowed is not None and row['entry'] not in allowed:
        yield 'unknown entry or wrong register'
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', row['item']):
        yield 'bad item slug'
    if credit and row['relationship'] not in ROLES:
        yield 'unknown relationship'
    if not credit and row['standing'] not in STATES:
        yield 'unknown standing'
    if not weburl(row['source']):
        yield 'expected public source URL'
    # Preserve wording for ambiguous, malformed or estimated dates in the archive.
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', row['when']):
        try:
            date.fromisoformat(row['when'])
        except ValueError:
            yield 'check ISO date'


def credits(rows):
    """Attach additional evidence to an existing question without changing its score."""
    by_key = {(r['entry'], r['item']): r for r in rows}
    seen = set()
    attached = []
    for name in CREDIT_FILES:
        path = ROOT / 'prior' / (name + '.tsv')
        count = Counter()
        with path.open(encoding='utf8', newline='') as stream:
            reader = csv.DictReader(stream, delimiter='\t', quoting=csv.QUOTE_NONE)
            if reader.fieldnames != CREDIT_FIELDS:
                raise ValueError(f'{path.name} wrong header')
            for i, row in enumerate(reader, 2):
                issues = list(problems(row, None, credit=True))
                key = row.get('entry'), row.get('item')
                if key not in by_key or by_key[key]['standing'] == 'none':
                    issues.append(f'no parent question for {key}')
                target = (*key, row.get('credit'), row.get('source'))
                if target in seen:
                    issues.append(f'duplicate credit for {key}')
                if issues:
                    raise ValueError(f'{path.name} line {i} ' + ', '.join(issues))
                seen.add(target)
                attached.append(row)
                count[row['relationship']] += 1
        print(f'{path.name}   {sum(count.values())} references   ' +
              '  '.join(f'{s} {count[s]}' for s in ROLES if count[s]))
    return attached


def validate(paths, all_print=False, all_mail=False):
    index = print_index()
    ranges = dict(early=set(map(str, range(1, 43))), middle=set(map(str, range(43, 71))))
    ranges['late'] = index.keys() - ranges['early'] - ranges['middle']
    mail = {r['entry'] for r in read_tsv(ROOT / 'prior/witnesses.tsv')}
    seen = set()
    failures = []
    rows = []
    for path in paths:
        if path.stem.startswith('mail-'):
            allowed = mail
        elif path.stem.startswith('external-'):
            allowed = mail | index.keys()
        else:
            allowed = ranges.get(path.stem, index.keys())
        counts, sources, entries = Counter(), set(), set()
        with path.open(encoding='utf8', newline='') as stream:
            reader = csv.DictReader(stream, delimiter='\t', quoting=csv.QUOTE_NONE)
            if reader.fieldnames != FIELDS:
                failures.append(f'{path.name} wrong header')
                continue
            for i, row in enumerate(reader, 2):
                issues = list(problems(row, allowed))
                key = row['entry'], row['item']
                if key in seen:
                    issues.append(f'duplicate {key}')
                seen.add(key)
                if issues:
                    failures.append(f'{path.name} line {i} ' + ', '.join(issues))
                    continue
                counts[row['standing']] += 1
                sources.add(row['source'])
                entries.add(row['entry'])
                rows.append(row)
        print(f'{path.name}   {len(entries)} entries   {len(sources)} source URLs'
              f'   {sum(counts.values())} rows  ' +
              '  '.join(f'{s} {counts[s]}' for s in STATES if counts[s]))
    if all_print:
        missing = [k for k in index if not any(r['entry'] == k for r in rows)]
        if missing:
            failures.append('missing notices ' + ', '.join(missing))
    if all_mail:
        missing = sorted(mail - {r['entry'] for r in rows})
        if missing:
            failures.append('missing witnesses ' + ', '.join(missing))
    if failures:
        raise ValueError('\n'.join(failures))
    return rows


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('paths', nargs='*', type=Path)
    parser.add_argument('--all-print', action='store_true')
    parser.add_argument('--all-mail', action='store_true')
    args = parser.parse_args()
    files = args.paths or registers()
    try:
        records = validate(files, all_print=args.all_print, all_mail=args.all_mail)
        if not args.paths:
            credits(records)
    except ValueError as e:
        raise SystemExit(str(e))
