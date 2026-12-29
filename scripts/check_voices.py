"""Check the two limited tests in chapters/voices.md.

Use Python 3.10+, with ExifTool installed and the local archive populated.
Only production software and file dates are printed. Document identifiers
are compared for equality inside the sample and discarded.
"""
import argparse
from collections import defaultdict
import csv
from datetime import datetime
import json
from pathlib import Path
import subprocess
from urllib.parse import unquote, urlsplit


def rows(name):
    with (Path('evidence') / (name + '.tsv')).open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def early():
    # Manual observation checked against scans, see also evidence/cast.tsv.
    full = {1, 3, 5, 8, 12, 14, 20}
    partial = {11}
    dates = rows('calendar')
    md = {int(r['entry']) for r in dates if r['entry'].isdigit()
          and int(r['entry']) <= 25 and r['spring_window'] == '1'}
    for keep in (True, False):
        ids = [int(r['entry']) for r in dates if r['entry'].isdigit()
               and int(r['entry']) <= 25 and (keep or r['status'] == 'main')]
        print('With' if keep else 'Without', 'the disputed February 1988 clipping')
        # Give the alternation its best start on the first six.
        for last in (6, 14, 20, 24, 25):
            cases = [i for i in ids if i <= last]
            for name, pred in [('alternation', set(cases[::2])), ('spring', md)]:
                misses = sorted(i for i in cases if (i in pred) != (i in full | partial))
                print(f'{name:12} through {last:2} {len(cases)-len(misses):2}/{len(cases):2}',
                      'misses', misses or 'none')
            strict = sum((i in md) == (i in full) for i in cases)
            print('   spring, requiring all five characters', strict, '/', len(cases))


def greetings():
    # Use the same visible text and version check as the participation study.
    import re
    from screen_participation import body, read
    corpus = {k: body(v) for k, v in read().items()
              if v['source'].lower().endswith(('.txt', '.htm', '.html')) or k == 'W395'}
    print(len(corpus), 'readable pages, including replies')
    groups = {
        'greeting': r'\bgreetings\W+mr\W+hance\b',
        'political or theological': r'\belect(?:ed|ions?)?\b',
        'adding more theological vocabulary':
            r'\b(?:elect(?:ed|ions?|orum|s|ing)?|chosen?|predestinat\w+)\b',
        'assembly': r'\bsub.?(?:plenary|plenaries)\b',
        'metaphor': r'\b(?:fission|fusion|meltdown|meltin\w*)\b',
    }
    for label, regex in groups.items():
        found = [k for k, text in corpus.items() if re.search(regex, text, re.I)]
        print(label, len(found), *found)


def production():
    files = defaultdict(list)
    sheets = rows('sources')
    for r in sheets:
        rel = unquote(urlsplit(r['link']).path.removeprefix('/mayday/'))
        files[str(Path('.research') / rel)].append(r['entry'] + '.' + r['part'])
    print(len(sheets), 'sheets in', len(files), 'files')
    # Separate archival controls. The fifth item of W287 (the 1983 ad)
    # is already in the population above as 6.1.
    controls = ['paperslipfront', 'paperslipback', '08_may1_color_huge', '08_may1_color_small']
    for s in controls:
        files[f'.research/offsite/delivery05162008/{s}.jpg'].append('W287.' + s)
    missing = [k for k in files if not Path(k).exists()]
    if missing:
        raise SystemExit(f'Missing {len(missing)} files. First is {missing[0]}')
    tags = ['-XMP-xmpMM:' + t for t in
            ('History', 'DerivedFrom', 'DocumentID', 'OriginalDocumentID', 'InstanceID')]
    tags += ['-CreatorTool', '-Software', '-Producer', '-CreateDate', '-ModifyDate', '-FileType']
    data = json.loads(subprocess.check_output(['exiftool', '-j', '-struct', *tags, *files]))
    assert len(data) == len(files)
    links = defaultdict(set)
    by_id = {}
    creators = defaultdict(list)
    histories = defaultdict(list)
    for r in data:
        page = files[r['SourceFile']][0]
        by_id[page] = r
        if page.startswith('W287.'):
            continue
        for rec in (r, r.get('DerivedFrom', {})):
            for tag in ('DocumentID', 'OriginalDocumentID', 'InstanceID'):
                if rec.get(tag):
                    links[rec[tag]].add(page)
        if r.get('CreatorTool'):
            creators[r['CreatorTool']].append(page)
        for h in r.get('History', []):
            if h.get('SoftwareAgent', '').startswith('Adobe InDesign'):
                histories[page].append((h.get('When'), h.get('SoftwareAgent')))
    print('Files with at least one document identifier:', len(set().union(*links.values())))
    print('Groups sharing any such identifier:', [sorted(x) for x in links.values() if len(x)>1])
    for k, v in creators.items():
        print(k, ', '.join(v))
    print('InDesign histories', dict(histories))
    for k, r in by_id.items():
        if k in ('6.1','84.1','108.1','109.1','112.1','112.2','112.3',
                 '115.1','115.12','S1.1','S1.2','127.1','128.1','129.1') or k.startswith('W287.'):
            print(k, *(r.get(tag, '-') for tag in
                       ['CreatorTool', 'Software', 'Producer', 'CreateDate', 'ModifyDate']))
    clocks = [datetime.strptime(by_id[f'115.{n}']['CreateDate'], '%Y:%m:%d %H:%M:%S')
              for n in range(1, 13)]
    print('April 2022 strictly increasing', all(a < b for a, b in zip(clocks, clocks[1:])),
          (clocks[-1] - clocks[0]).total_seconds(), 'seconds')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--files', action='store_true', help='also inspect the cached files')
    parser.add_argument('--letters', action='store_true', help='check words in archived letters')
    args = parser.parse_args()
    early()
    if args.letters:
        greetings()
    if args.files:
        production()
