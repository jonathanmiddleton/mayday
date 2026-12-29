"""Exploratory follow-up to helmsman.py. No new scoring of the holdout.
With no arguments, reads the frozen sheet-to-letter hit list. Use --make
to rebuild, and --indices for the two period directories as unmodified HTML.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from random import Random
import re

from helmsman import HERE, INDEX, digest, letters, match, printed, read_tsv, sources


HISTORIC = {
    '20171110231517': '2ef849bbabef8bc3f253202a0ac742ab4c1719c6f478a2e98b4695bb0b55c9bc',
    '20180313074207': 'e4da99098bcd3f0f59f3f72c8f7780c15fa34679667d6c5b83f7e920cf8b0544',
}
TARGET = 'W385'


def directories(paths):
    names = {int(r['entry']): r['discussion'].split('/')[-1] for r in read_tsv(INDEX)
             if r['entry'].isdigit() and int(r['entry']) <= 103}
    assert set(names) == set(range(1, 104))
    for stamp, path in zip(HISTORIC, paths or ()):
        raw = path.read_bytes()
        assert digest(raw) == HISTORIC[stamp]
        lines = [m.groups() for m in re.finditer(
            r'<li>\s*<a href="([^"]+)"[^\n]*?\(updated: ([^)]+)\)', raw.decode('latin1'), re.I)]
        assert [v[0] for v in lines] == [names[i] for i in range(1, 104) if i != 86]
        when = lines[61][1]
        print(stamp, len(lines), 'rows, no May 2009.', when, 'at',
              [k for k in names if (names[k], when) in lines][:16],
              'of', sum(t == when for _, t in lines))


def extract(folder, reread, out):
    archive = letters(folder)
    counts = sources(archive)
    # Unique in the whole series, then only in the prints through Oct 2017.
    series = [printed(folder), printed(folder, reread)]
    exact = []
    for until in [129, 103]:
        hits = defaultdict(lambda: [0, 0])
        for j, pages in enumerate(series):
            available = {k: v for k, v in pages.items() if int(k.partition('.')[0]) <= until}
            singles, pairs = match(archive, available, False, counts)
            for link in singles:
                hits[link][j] = 1 + int(link in pairs)
        exact.extend((until, w, k, *hits[w, k]) for w, k in sorted(hits))
    out.write_text('through\tarchive\tsheet\tfirst\tsecond\n' +
                   ''.join('\t'.join(map(str, row)) + '\n' for row in exact))


def records(rows, through, positions, criterion, need):
    by_record = defaultdict(set)
    for r in rows:
        pos = int(r['sheet'].split('.')[0])
        if int(r['through']) != through or pos not in positions:
            continue
        a, b = int(r['first']), int(r['second'])
        if {'one': a, 'two': b, 'both': min(a, b), 'either': max(a, b)}[criterion] >= need:
            by_record[r['archive']].add(positions[pos])
    return by_record


def longest(places):
    winner = tuple(sorted(places)[:2])
    for i, j in combinations(sorted(places), 2):
        gap = j - i
        if i - gap in places:
            continue
        last = j
        while last + gap in places:
            last += gap
        if (last - i) // gap + 1 > len(winner):
            winner = tuple(range(i, last + 1, gap))
    return winner


def counts(sets):
    traces = {w: longest(v) for w, v in sets.items()}
    print('W385', len(sets.get(TARGET, ())), traces.get(TARGET, ()),
          'others >= 4', sorted((w, len(sets[w]), len(r)) for w, r in traces.items()
                                  if w != TARGET and len(r) >= 4))


def shuffle(sets, positions, runs, groups):
    # Test the effect of exchanging directory positions, keeping the sizes
    # and overlaps of the records fixed. Repeat restricted to the same decade.
    cells = defaultdict(list)
    for k, v in positions.items():
        cells[groups[k]].append(v)
    observed = len(longest(sets[TARGET]))
    eligible = [w for w, v in sets.items() if w != TARGET and len(v) >= observed]
    similar = [w for w in eligible if len(sets[w]) <= len(sets[TARGET])]
    random = Random(20180127)
    result = Counter()
    for _ in range(runs):
        trans = {}
        for cell in cells.values():
            trans.update(zip(cell, random.sample(cell, len(cell))))

        def reaches(w):
            return len(longest({trans[k] for k in sets[w]})) >= observed

        for_target = reaches(TARGET)
        for_similar = for_target or any(reaches(w) for w in similar)
        for_all = for_similar or any(reaches(w) for w in eligible if w not in similar)
        result.update({'target': for_target, 'similar': for_similar, 'all': for_all})
    print('>=', observed, 'for 1 /', len(similar)+1, '/', len(eligible)+1, 'eligible records in',
          len(cells), 'groups', dict(result), '/', runs)


def run(rows, runs):
    assert longest({1, 7, 4, 16, 2, 10}) == (1, 4, 7, 10)
    assert longest({1, 7, 4, 16, 2, 3, 10}) == (1, 2, 3, 4)
    dates = {int(r['entry']): r['date'] for r in read_tsv(INDEX) if r['entry'].isdigit()}
    for last, skip in [(129, None), (103, None), (103, 86)]:
        # Counting includes the slots occupied by the disputed and duplicate
        # notices 17 and 33. They cannot be hits in the main comparison.
        places = {i: i-int(bool(skip and i > skip)) for i in range(1, last+1) if i != skip}
        print('last', last, 'missing', skip)
        for need in (2, 1):
            for rule in ('both', 'one', 'two', 'either'):
                print(need, rule, end=' ')
                counts(records(rows, 129, places, rule, need))
        if last == 103:
            for need in (2, 1):
                for rule in ('both', 'either'):
                    print(need, 'retest', rule, end=' ')
                    counts(records(rows, 103, places, rule, need))
            data = records(rows, 129, places, 'either', 1)
            print('W385 slots', sorted(data[TARGET]))
            print('All largest runs of five or more',
                  [(w, longest(v)) for w, v in data.items() if len(longest(v)) >= 5])
            strict = records(rows, 129, places, 'either', 2)
            print('Triples at gap six for two matches on either reading',
                  [(w, i) for w, v in strict.items() for i in sorted(v) if {i+6, i+12} <= v])
            for groups in ({k: 0 for k in places}, {k: dates[k][:3] for k in places}):
                shuffle(data, places, runs, groups)


if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('--indices', type=Path, nargs=2)
    p.add_argument('--make', nargs=2, type=Path, metavar=('CACHE', 'REREAD'))
    p.add_argument('--file', type=Path, default=HERE / 'spacing.tsv')
    p.add_argument('--runs', type=int, default=10000)
    args = p.parse_args()
    directories(args.indices)
    if args.make:
        extract(*args.make, args.file)
    run(read_tsv(args.file), args.runs)
