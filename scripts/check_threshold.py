"""Test the wording of two invitation scenes against four English Bibles.

Usage: python scripts/check_threshold.py --out evidence/threshold.tsv
Reads the eBible verse-per-line editions, cached under .research/ext/.
Reports references only. Choose --dir if the ZIP files are held elsewhere.
"""
import argparse
import csv
from pathlib import Path
import re
import urllib.request
import zipfile

EDITIONS = ('eng-kjv', 'eng-asv', 'engDRA', 'engwebp')
DOOR = re.compile(r'\bdoors?\b')
HEAR = re.compile(r'\b(?:hear|hearest|heareth|hears|hearing|heard|heardest)\b')
COME_IN = re.compile(r'\bcome in\b')
BROAD_DOOR = re.compile(r'\b(?:doors?|doorways?|gates?|entrances?|thresholds?)\b')
BROAD_HEAR = re.compile(r'\b(?:listen(?:s|ing|ed|eth)?|hearken(?:s|ing|ed|eth)?|sound(?:s|ed|ing)?|voices?)\b')
BROAD_IN = re.compile(r'\b(?:enter(?:s|ed|est|eth|ing)?|(?:cometh|comest|comes|coming|came|go|goeth|goest|goes|going|went) in)\b')


def verses(code, cache):
    cache.mkdir(exist_ok=True, parents=True)
    path = cache / f'{code}-vpl.zip'
    if not path.exists():
        with urllib.request.urlopen(f'https://ebible.org/Scriptures/{code}_vpl.zip', timeout=90) as f:
            path.write_bytes(f.read())
    with zipfile.ZipFile(path) as z:
        data = z.read(f'{code}_vpl.txt').decode('utf-8-sig')
    out = {}
    for row in data.splitlines():
        book, cv, words = row.split(' ', 2)
        ref = book + ' ' + cv
        if ref in out or not re.fullmatch(r'\d+:\d+', cv):
            raise ValueError(f'Unexpected reference {ref}')
        out[ref] = ' '.join(re.findall('[a-z]+', words.lower()))
    return out


def tests(verses):
    def search(pattern):
        return {ref for ref, words in verses.items() if pattern.search(words)}

    d, h, c = map(search, (DOOR, HEAR, COME_IN))
    openings = search(BROAD_DOOR)
    ears = h | search(BROAD_HEAR)
    motion = c | search(BROAD_IN)
    yield 'door(s)', d
    yield 'door(s) + come in', d & c
    yield 'door(s) + hear', d & h
    yield 'door(s) + hear + come in', d & h & c
    yield 'opening + sound or hearing + motion', openings & ears & motion
    refs = list(verses)
    for radius in (1, 4):
        # Each door verse is counted once. Adjacency may cross chapter boundaries.
        matches = set()
        for i, ref in enumerate(refs):
            if ref in d:
                near = {v for v in refs[max(i-radius, 0):i+radius+1] if v.split()[0] == ref.split()[0]}
                if near & h and near & c:
                    matches.add(ref)
        yield f'door(s) + hear + come in within {radius} either way', matches


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--dir', type=Path, default=Path('.research/ext'))
    p.add_argument('--out', type=Path)
    a = p.parse_args()
    table = [['edition', 'verses', 'test', 'matches', 'references_if_under_50']]
    for code in EDITIONS:
        v = verses(code, a.dir)
        print(code, len(v))
        for name, rr in tests(v):
            where = ', '.join(r for r in v if r in rr) if len(rr) < 50 else '…'
            print('  ', name, len(rr), where[:138])
            table.append([code, len(v), name, len(rr), where])
    if a.out:
        with a.out.open('w', encoding='utf-8', newline='') as f:
            csv.writer(f, delimiter='\t', lineterminator='\n').writerows(table)


if __name__ == '__main__':
    main()
