"""Checks for the margin of Hebrews and the two deliveries in 2003.

Run from the repository root with Python 3.10+. The margin transcription is
manual. For two optional Greek word checks put the grcsbl_vpl.zip and
grcbyz_vpl.zip archives from https://ebible.org/Scriptures/ in .research/ext
and give --greek. For alternative lists supply --others /path/to/TSK.zip
from the public domain CrossWire TSK module, version 1.4. This also uses
the dated OpenBible.info CC BY 4.0 download. See comparative/treasury-methods.md
for sources, version, permissions and cautions on the comparison.
"""
import argparse
import csv
from collections import defaultdict
import itertools
from pathlib import Path
import sys

sys.path.insert(0, str(Path('comparative').resolve()))
import treasury as t
from check_mirror import words, verses

wanted = ('Heb.11.6', 'Luke.8.15', 'Hab.2.3', 'Hab.2.4')
pivot = tuple('Heb.10.' + str(i) for i in range(35, 39))
heb = [v for v in t.KEYS if t.BOOK[v] == 'Heb']
assert len(heb) == 303 and len(t.SHEET) == 63


def table(path):
    with open(path, encoding='utf-8', newline='') as f:
        yield from csv.DictReader(f, delimiter='\t')


def distinct(sets, used=frozenset()):
    if not sets:
        return True
    return any(distinct(sets[1:], used | {v}) for v in sets[0] - used)


def windows(keys, size):
    for j in range(len(keys) - size + 1):
        if t.BOOK[keys[j]] == t.BOOK[keys[j + size - 1]]:
            yield keys[j:j + size]


def measure(data, keys, verbose=False):
    positive = {k: data.get(k, set()) & t.SHEET for k in keys}
    n = 0
    loose, full, exact = [], [], []
    for window in windows(keys, 4):
        n += 1
        targets = [positive[k] for k in window]
        if len(set.union(*targets)) < 4:
            continue
        loose.append(window[0])
        if not distinct(targets):
            continue
        full.append(window[0])
        if all(y in d for y, d in zip(wanted, targets)):
            exact.append(window[0])
    if verbose:
        print(' Maximal consecutive stretches with at least one match')
        matches = [ref for ref in keys if positive[ref]]
        for _, group in itertools.groupby(enumerate(matches),
                                           key=lambda iv: t.INDEX[iv[1]] - iv[0]):
            run = [k for i, k in group]
            if len(run) > 1:
                print(' ', run[0], run[-1], len(run), distinct([positive[k] for k in run]))
        print(' Any four addresses, starting at', loose)
    print(' ', len(keys), 'verses,', sum(map(bool, positive.values())), 'with a hit,',
          n, 'windows,', len(loose), 'any four,', len(full), 'one each,',
          len(exact), 'specified in order', exact)
    if full:
        print('  Starts for one each', full if len(full) <= 12 else full[:12] + ['...'])
    return loose, full, exact


def show(name, data, manual=False):
    print(name)
    print(' ', ' | '.join(', '.join(sorted(data.get(k, set()) & t.SHEET)) or '-'
                          for k in pivot))
    measure(data, heb, verbose=manual)
    if not manual:
        measure(data, t.KEYS)
    # How often does the same test work for only the last three?
    triples = [a for a, b, c in windows(heb if manual else t.KEYS, 3)
               if wanted[1] in data.get(a, ()) and wanted[2] in data.get(b, ())
               and wanted[3] in data.get(c, ())]
    print('  Last three, start', triples)


def printed():
    direct = defaultdict(set)
    wide = defaultdict(set)
    for r in table('evidence/reward.tsv'):
        a, b = r['source'], r['target']
        assert a in heb and b in t.SHEET and r['kind'] in ('direct', 'range')
        assert int(r['scan']) == int(r['page']) // 2 + 57
        assert b not in wide[a], (a, b)
        wide[a].add(b)
        if r['kind'] == 'direct':
            direct[a].add(b)
    assert all(v in direct[k] for k, v in zip(pivot, wanted))
    for label, data in [('direct', direct), ('incl. ranges', wide)]:
        show('NA27 ' + label, data, True)


def order():
    by_entry = defaultdict(set)
    for r in table('comparative/references.tsv'):
        if r['candidate'].isdigit():
            by_entry[r['entry']].add(int(r['candidate']))
    for targets in ({21}, {23}, {23, 36}, {21, 23, 36}, {21, 23, 24, 36},
                    {20, 36}):
        print('Dates of', sorted(targets), 'on', sorted(
            int(k) for k, dates in by_entry.items() if dates >= targets))
    print('Worksheet positions in the same order as the references:')
    entries = {r['targets']: r for r in table('comparative/order.tsv')
               if r['targets'] in wanted}
    for v in wanted:
        r = entries[v]
        print(v, r['row'], r['sst'], r['style'])
    # The label tying both messages to the December form is in each copy.
    for i in (146, 147):
        path = Path(f'.research/texts/freaks{i}.html')
        if path.exists():
            assert b'02-dec4.html' in path.read_bytes()


def greek():
    for tag in ('grcsbl', 'grcbyz'):
        nt = verses(tag)
        for prefix in ('μισθαποδο', 'ὑπομον', 'ἔζησεν'):
            start, = words(prefix)
            result = [ref for ref, text in nt.items() if any(
                w == start if prefix == 'ἔζησεν' else w.startswith(start) for w in text)]
            print(tag, prefix, len(result), result if len(result) < 10 else [
                k for k in result if k.startswith(('HEB ', 'LUK ', 'REV ', 'ROM '))])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--greek', action='store_true')
    p.add_argument('--others', type=Path, metavar='TSK_ZIP')
    args = p.parse_args()
    order()
    printed()
    if args.greek:
        greek()
    if args.others:
        for path, flag in [(args.others, True), (t.OB, False)]:
            for single in (True, False):
                label = path.name + (' direct' if single else ' including ranges')
                show(label, t.load(path, flag, single=single))


if __name__ == '__main__':
    main()
