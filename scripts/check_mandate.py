"""Check the public materials for the address to Ridley and Latimer.

Run from the repository root after populating the local archive. Supply the
external PDF as .research/ext/RL.pdf or pass its path as the only argument.
No network access. The typography comparison requires the three original
PDFs, even where a JPG alternative is also available. The OCR screen is
optional. See chapters/mandate.md.
"""
from collections import defaultdict
import csv
import hashlib
from pathlib import Path
import re
import sys

from bs4 import BeautifulSoup
import pymupdf

from check_witnesses import cache, local, read

EXTERNAL = 'bca4672c268cafddd9c9b63cc5190a0d3f9a16f20e210f4ec2c396279ac85750'


def words(text):
    return ' '.join(re.findall('[a-z]+', text.lower()))


def closings():
    matched = defaultdict(list)
    n = 0
    for ident, row in read().items():
        path = cache/local(row['source'])
        if path.suffix.lower() not in ('.txt', '.html', '.htm'):
            continue
        n += 1
        data = path.read_bytes()
        assert hashlib.sha256(data).hexdigest() == row['sha256'], ident
        text = data.decode('latin1')
        if path.suffix.lower() != '.txt':
            text = BeautifulSoup(text, 'lxml').get_text(' ')
        for m in re.finditer(r'\bbeyond this i am not authori([sz])ed to communicate\b', words(text)):
            matched[m[1]].append(ident)
    print(n, 'text files, -s-', matched['s'], '-z-', matched['z'])
    assert n == 419 and not matched['z']
    assert matched['s'] == ['W274', 'W279', 'W302', 'W357', 'W360']


def people():
    with open('evidence/cast.tsv', encoding='utf8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))

    def ids(*names, action=False):
        keys = ('action',) if action else ('action', 'citation_or_picture')
        return [r['entry'] for r in rows if r['status'] == 'main'
                and all(any(name in r[k].split(' | ') for k in keys) for name in names)]
    pair = 'Ridley', 'Latimer'
    for names in [pair, ('Truman Wetmore',), ('Bartimaeus',), (*pair, 'Truman Wetmore', 'Jenny Geddes')]:
        print(names, 'any', ids(*names), 'active', ids(*names, action=True))
    assert len(ids(*pair)) == 25 and len(ids(*pair, action=True)) == 19
    assert ids(*pair, 'Truman Wetmore') == ids(*pair, 'Truman Wetmore', 'Jenny Geddes') == ['71', '80']
    assert ids('Bartimaeus') == ['80']


def page(ident, path):
    with pymupdf.open(path) as d:
        p = d[0]
        assert abs(p.rect.width - 612) < 1 and abs(p.rect.height - 792) < 1
        if ident == 'external':
            assert len(d) == 1 and hashlib.sha256(path.read_bytes()).hexdigest() == EXTERNAL
            assert words(p.get_text()).endswith('beyond this i am not authorized to communicate rth for the orphanage')
            assert not any(d.metadata[k] for k in ['author', 'creationDate', 'modDate'])
        spans = [s for b in p.get_text('dict', flags=0)['blocks']
                 for line in b.get('lines', []) for s in line['spans']
                 if s['text'].replace('\u200b', '').strip()]
        x, y = (min(s['bbox'][i] for s in spans) for i in [0, 1])
        print(ident, d.metadata['producer'], d.metadata['creationDate'] or 'undated',
              round(x, 1), round(y, 1), spans[0]['font'], round(spans[0]['size'], 1))
        if ident != '128':
            assert d.metadata['producer'].endswith('Google Docs Renderer')
            assert abs(x - 54) < .5 and abs(y - 37) < 1
        assert spans[0]['font'] == 'TimesNewRomanPS-BoldMT'


def screen():
    ocr = sorted((cache/'print').glob('[01]??-*.txt'))
    if len(ocr) != 129:
        print('Skipped optional screen of 129 local OCR files')
        return
    for term in ['6930', 'impunity', 'Frog Fund', 'Wetmore']:
        print(term, [p.stem[:3] for p in ocr if re.search(term, p.read_text(), re.I)])


if __name__ == '__main__':
    closings()
    people()
    screen()
    with open('evidence/cast.tsv', encoding='utf8') as stream:
        for row in csv.DictReader(stream, delimiter='\t'):
            if row['entry'] in {'127', '128', '129'}:
                page(row['entry'], cache/local(row['pages'].split(' | ')[0]))
    page('external', Path(sys.argv[1]) if len(sys.argv) > 1 else cache/'ext/RL.pdf')
