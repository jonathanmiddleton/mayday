"""Check the three W385 source pages for a common posting history.
Use copies of the 2017/2018 directory pages in spacing.py, and for the
comment-heading comparison the 2017 directory plus the text cache. This
comparison concerns dated public headings, not human identities.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from datetime import date
from itertools import combinations, product
from pathlib import Path
import html
import re

from spacing import HISTORIC, digest
from returns import HERE

EARLY = '56ec602a37553e9cd5efa8043fe0c23739fdbf1debff8c91d11161a9f87bc22c'

# Simple headings only. Keep the same separators on both sides of the day.
HEADING = re.compile(r'<b>\s*([^<>]+?)\s*</b>\s*(\d{1,2})([./-])(\d{1,2})\3(\d{4})\b', re.I)
ANCHOR = (62, 68, 74)


def getrows(path):
    data = path.read_bytes()
    assert digest(data) in [*HISTORIC.values(), EARLY]
    entries = re.findall(r'<li>\s*<a href="([^"]+)"[^\n]*?\(updated: ([^)]+)\)',
                         data.decode('latin1'), re.I)
    assert len(entries) == (96 if digest(data) == EARLY else 102)
    assert [entries[j-1][0] for j in ANCHOR] == ['01-jan17.html', '02-dec4.html', '04-dec1.html']
    return dict(enumerate(entries, 1))


def headings(path, cutoff):
    eligible = defaultdict(set)
    for name, m, _, d, y in HEADING.findall(path.read_text(encoding='latin1')):
        try:
            day = date(int(y), int(m), int(d))
        except ValueError:
            continue
        if date(1998, 1, 1) <= day <= cutoff:
            eligible[' '.join(html.unescape(name).casefold().split())].add(day)
    return eligible


def inventory(indices, folder, ref):
    combined = {}
    for directory in indices:
        combined.update(directory)
    data = ['slot\tentry\tdiscussion\t2015-07-10\t2017-11-10\t2018-03-13\tcurrent_page_sha256']
    for i, (name, _) in combined.items():
        labels = [copy.get(i, (name, '-')) for copy in indices]
        assert all(n == name for n, _ in labels)
        data.append('\t'.join((str(i), str(i + (i >= 86)), name,
                              *(when for _, when in labels), digest((folder/'texts'/name).read_bytes()))))
    encoded = '\n'.join(data) + '\n'
    if ref:
        ref.write_text(encoded)
    else:
        assert encoded == (HERE/'maintenance.tsv').read_text(), 'Changed page or directory'


def triples(index, folder, cutoff):
    grouped = defaultdict(list)
    for k, (_, label) in index.items():
        grouped[label].append(k)
    print('Copy with', len(grouped), 'labels, batch sizes', sorted(map(len, grouped.values()), reverse=True)[:5])
    print('Update labels on the three pages:', [index[i][1] for i in ANCHOR])
    print('All same-label sets of three:', sum(1 for v in grouped.values() for _ in combinations(v, 3)))
    seen = {k: headings(folder/'texts'/name, cutoff) for k, (name, _) in index.items()}
    print('Dated headings through', cutoff, 'on', sum(bool(v) for v in seen.values()), 'pages')
    counts = Counter()
    same = []
    six = []
    for i, j, k in combinations(index, 3):
        gap = j-i if k-j == j-i else None
        batch = len({index[p][1] for p in (i, j, k)}) == 1
        shared = set(seen[i]).intersection(seen[j], seen[k])
        four = False
        for q in shared:
            if any((max(t)-min(t)).days <= 3 for t in product(*(seen[p][q] for p in (i, j, k)))):
                four = True
                break
        if gap == 6 and four:
            six.append((i, j, k))
        if gap and batch and four:
            same.append((i, j, k))
        for what in ['all', 'equal' if gap else '', 'six' if gap == 6 else '']:
            if what:
                counts[what, 'all'] += 1
                counts[what, 'same update'] += batch
                counts[what, 'one public label'] += bool(shared)
                counts[what, 'within four days'] += four
                counts[what, 'both'] += batch and four
    print('all, one update, one public name, one name in four days, last with one update')
    for what in ('all', 'equal', 'six'):
        print(what, *(counts[what, k] for k in
              ('all', 'same update', 'one public label', 'within four days', 'both')))
    print('Gap six and four days:', six)
    print('Equally spaced on one update and in four days by same label:', same)


if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('folder', type=Path)
    p.add_argument('--copies', nargs=3, type=Path, help='July 2015, November 2017, March 2018')
    p.add_argument('--write', type=Path, help='Write update labels and digests instead of comparing.')
    args = p.parse_args()
    if args.copies:
        indices = [getrows(path) for path in args.copies]
    else:
        from spacing import read_tsv
        data = read_tsv(HERE/'maintenance.tsv')
        indices = [{int(r['slot']): (r['discussion'], r[k]) for r in data if r[k] != '-'}
                   for k in ('2015-07-10', '2017-11-10', '2018-03-13')]
    inventory(indices, args.folder, args.write)
    for directory, day in zip(indices, [date(2015, 7, 10), date(2017, 11, 10), date(2017, 11, 10)]):
        triples(directory, args.folder, day)
