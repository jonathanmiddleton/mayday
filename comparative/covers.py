"""Check the hand census of outer postage against Hance's index labels.

Standard library, Python 3.10+. No downloads. Optional --images DIR can hold
the public images below DIR/offsite/... or names with slashes changed to _.
See covers.md for coverage, identification sources and date limitations.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from csv import DictReader
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import re
from urllib.parse import unquote


HERE = Path(__file__).resolve().parent
BASE = "http://www.maydaymystery.org/mayday/"


def rows(path):
    with path.open(newline='', encoding='utf-8') as stream:
        return list(DictReader(stream, delimiter='\t'))


def dates(string):
    """Ignore padding and century abbreviations. Use both when two dates are given."""
    for item in string.split():
        if item == '1.16(17?).04':
            yield from dates('1.16.04 1.17.04')
        elif re.fullmatch(r'\d{1,2}\.\d{1,2}\.\d{2,4}', item):
            yield datetime.strptime(item, '%m.%d.%y' if len(item.split('.')[-1]) == 2 else '%m.%d.%Y').date()


def check(path, parent):
    data = rows(path)
    reports = {r['entry']: r for r in rows(parent / 'prior' / 'witnesses.tsv')
               if re.fullmatch(r'W\d{3}', r['entry']) and int(r['entry'][1:]) <= 427}
    assert len(reports) == 427
    by_cover = {}
    images = set()
    counts = Counter()
    for r in data:
        w = r['record']
        assert r['source'] == reports[w]['source']
        assert r['label'] == reports[w]['index_labels']
        assert r['image'].startswith(BASE + 'offsite/') and r['image'] not in images
        images.add(r['image'])
        counts[w] += 1
        assert int(r['side']) == counts[w]
        value = (int(r['pieces']), r['postage'])
        assert by_cover.setdefault(w, value) == value
    print('views', len(images), 'reports', len(by_cover),
          'pieces', sum(n for n, _ in by_cover.values()))
    print('postage by report', Counter(name for _, name in by_cover.values()))
    for mode in ('exact label', 'same calendar day'):
        indexed = defaultdict(set)
        for w, r in reports.items():
            label = r['index_labels']
            if label:
                for d in ([label] if mode == 'exact label' else dates(label)):
                    indexed[d].add(w)
        shared = [(str(d), sorted(group)) for d, group in indexed.items()
                  if len(group) > 1 and group.intersection(by_cover)]
        print(mode, len(shared), shared)
    return data


def images_at(folder, data):
    missing = []
    for r in data:
        name = unquote(r['image'][len(BASE):])
        assert '..' not in Path(name).parts
        a, b = folder / name, folder / name.replace('/', '_')
        if not (a.is_file() or b.is_file()):
            missing.append(r['image'])
            continue
        blob = (a if a.is_file() else b).read_bytes()
        if sha256(blob).hexdigest() != r['sha256'] or len(blob) != int(r['bytes']):
            raise ValueError('Different image at ' + r['image'])
    print('matching images', len(data) - len(missing), 'missing', len(missing))
    if missing:
        raise SystemExit('\n'.join(missing))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--images', type=Path)
    args = parser.parse_args()
    table = check(HERE / 'covers.tsv', HERE.parent)
    if args.images:
        images_at(args.images, table)
