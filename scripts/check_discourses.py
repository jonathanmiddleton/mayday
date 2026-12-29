"""Locate allusions in the Danish Kierkegaard edition, keeping texts and notes separate.

Run at repo root with Python 3.10+. Supply data/v1.9 from the Royal Danish Library's
SKS_tei, commit 27a6b110c24e97b381e010595b50f3ca3d4ca8c9 (CC0).
Only the paired txt.xml and kom.xml families are used. Without a path, recompute the
reported book and verse counts from evidence/discourses.tsv.
"""
import argparse
import csv
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from collections import Counter

TARGETS = (
    'Luk 11,23', 'Matt 12,30', 'Jak 1,17', '1 Kor 4,2', 'Jak 1,23-24',
    'Luk 11,21-22', '1 Kor 13,12', '1 Kor 4,7', 'Luk 8,15', 'Hebr 10,37',
)
# Preserve nonmatching editions in the denominator, including those with no Bible tags.
FIELDS = ['directory', 'text', 'commentary', 'tags', 'wording', 'Petersen', 'Adresseavisen', 'days 24 and 25']
TYPE = '{http://www.w3.org/XML/1998/namespace}id'
REPORT = Path('evidence/discourses.tsv')
PHRASE = re.compile(r'\bikke er med\b.{0,35}?\bi?mod\b', re.I)
ADDRESS = re.compile(r'^(.+?)\s*(\d+),\s*(\d+)(?:[-–](\d+))?$')


def reference(s):
    m = ADDRESS.fullmatch(s)
    if m:
        book, chapter, begin, end = m.groups()
        return (book, int(chapter), int(begin), int(end or begin))


def has(citation, target):
    if citation == target:
        return True
    c, t = reference(citation), reference(target)
    return bool(c and t and c[:2] == t[:2] and c[2] <= t[2] <= t[3] <= c[3])


def join_text(element):
    return ' '.join(''.join(element.itertext()).split())


def extract(root):
    for folder in sorted(root.iterdir()):
        txt, kom = [folder / f'{stem}.xml' for stem in ('txt', 'kom')]
        if not (txt.exists() or kom.exists()):
            continue
        counts = Counter()
        locations = []
        tags = 0
        if kom.exists():
            body = ET.parse(kom).find('.//{*}body')
            tagged = [node for node in body.iter() if node.get('type') == 'bible']
            tags = len(tagged)
            counts.update(map(join_text, tagged))
            for note in body.findall('.//{*}note'):
                values = [join_text(e) for e in note.iter() if e.get('type') == 'bible']
                if any(v in TARGETS for v in values):
                    locations.append([note.get('n'), note.get(TYPE), sorted(set(values) & set(TARGETS))])
        matched, flat = [], ''
        if txt.exists():
            text = ET.parse(txt).find('.//{*}body')
            # Allow breaks at inline markup as in the separate plain-text corpus.
            flat = ' '.join(' '.join(text.itertext()).split())
            matched = PHRASE.findall(flat)
            if matched:
                print('wording', folder.name, matched)
        result = [folder.name, int(txt.exists()), int(kom.exists()), tags, len(matched)]
        result += [len(re.findall(expression, flat)) for expression in (
            r'\bPetersen\b', r'\bAdresseavisen\b',
            r'\b24(?:de|ende)? og (?:den )?25(?:de|ende)?\b')]
        for key in TARGETS:
            result += [counts[key], sum(n for addr,n in counts.items() if has(addr, key))]
        if folder.name in ('dd','ota','2t44','4t43','ts','slv'):
            for item in locations:
                print(folder.name, *item)
        yield list(map(str, result))


def analyze(rows):
    print('directories, texts, commentary files, with scripture locations',
          len(rows), *[sum(int(r[n]) > 0 for r in rows) for n in (1,2,3)])
    print('Danish wording in', [r[0] for r in rows if int(r[4])])
    assert sum(int(r[1]) for r in rows) == 212
    assert sum(int(r[2]) for r in rows) == 211
    assert {r[0] for r in rows if int(r[4])} == {'dd','4t43','slv'}
    for j in range(5,8):
        titles = [r[0] for r in rows if int(r[j])]
        print(FIELDS[j], sum(int(r[j]) for r in rows), len(titles), titles)
    print('name and newspaper', [r[0] for r in rows if int(r[5]) and int(r[6])])
    for mode in range(2):
        print(['exact tags', 'including covering ranges in chapter'][mode])
        groups = {}
        for i, key in enumerate(TARGETS):
            col = len(FIELDS)+2*i+mode
            sources = {r[0] for r in rows if int(r[col])}
            print(key, sum(int(r[col]) for r in rows), len(sources),
                  sorted(sources) if len(sources) <= 9 else '')
            groups[key] = sources
        if mode == 0:
            assert not groups['Luk 11,23']
            assert groups['Matt 12,30'] == {'4t43','dd','slv'}
            assert groups['1 Kor 4,2'] == {'4t43'}
        for labels in [
                ['1 Kor 13,12', 'Jak 1,23-24'],
                ['1 Kor 13,12', 'Jak 1,23-24', 'Jak 1,17'],
                ['Matt 12,30', 'Luk 8,15'], ['Luk 11,21-22', 'Matt 12,30']]:
            print('together', labels, sorted(set.intersection(*(groups[v] for v in labels))))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', nargs='?', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    headers = FIELDS + [key + suffix for key in TARGETS for suffix in ('', ' incl ranges')]
    if args.write and not args.root:
        parser.error('--write requires an edition path')
    if args.root:
        fresh = list(extract(args.root))
        if args.write:
            with REPORT.open('w', encoding='utf8', newline='') as file:
                writer = csv.writer(file, delimiter='\t', lineterminator='\n')
                writer.writerow(headers)
                writer.writerows(fresh)
    with REPORT.open(encoding='utf8', newline='') as file:
        heading, *table = csv.reader(file, delimiter='\t')
    assert heading == headers
    if args.root:
        assert table == fresh
    analyze(table)
