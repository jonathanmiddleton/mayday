"""Look for distinct, separated triples as in helmsman-plan.md.

Run after tone.py. The optional locations switch prints positions
using token counts. It does not write the underlying text into the tables.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from datetime import date
from itertools import combinations
from pathlib import Path
import re

from returns import HERE, INDEX, MAIN, ledger, links, resolve
from tone import digest, extend, letters, local, printed, read_tsv, spans, text


def sources(archives):
    occur = Counter()
    for words in archives.values():
        occur.update({q for _, q in spans(words, 3)})
    return occur


def match(archives, sheets, only, counts):
    where = defaultdict(lambda: defaultdict(list))
    for s, page in sheets.items():
        for j, key in spans(page, 3):
            where[key][s].append(j)
    evidence = defaultdict(lambda: defaultdict(set))
    for w, words in archives.items():
        for i, q in spans(words, 3):
            page = where.get(q, {})
            if len(page) != 1 or (only and counts[q] != 1):
                continue
            (s, js), = page.items()
            for j in js:
                piece = extend(words, sheets[s], i, j, 3)
                evidence[w, s][piece].add(q)
    pairs = {}
    for k, pieces in evidence.items():
        choices = ((x, y) for x, y in combinations(sorted(pieces), 2)
                   if x.far(y) and len(pieces[x] | pieces[y]) >= 2)
        pair = max(choices, key=lambda p: sorted(v.count for v in p), default=None)
        if pair:
            pairs[k] = pair
    return evidence, pairs


def checks():
    a, b = tuple('abc'), tuple('def')
    s = {'first': a + tuple('....') + b}

    def valid(left, right, only=False):
        return set(match(left, right, only, sources(left))[1])

    for gap in (3, 4):
        message = {'x': b + ('.',) * gap + a}
        assert bool(valid(message, s)) == (gap == 4)
    same_order = {'x': a + tuple('wxyz') + b}
    assert valid(same_order, s)
    assert not valid(same_order, dict(s, other=b + tuple('....') + a))
    assert not valid(dict(same_order, other=a), s, only=True)
    # Two copies of a single admissible triple do not suffice.
    assert not valid({'x': a + tuple('1111') + a}, {'y': a + tuple('2222') + a})
    # A longer common phrase cannot be split into two matches.
    long = {'x': tuple('abcdefghijklmnopqrst')}
    assert not valid(long, long)


def brief(label, pairs):
    by_letter = defaultdict(set)
    for w, s in pairs:
        by_letter[w].add(s)
    print(label, len(pairs), 'pairs on', len(by_letter), 'records')
    for unit in ('sheet', 'notice'):
        totals = {w: len(v if unit == 'sheet' else {q.split('.')[0] for q in v})
                  for w, v in by_letter.items()}
        print(unit, sorted(Counter(totals.values()).items()),
              sorted((w, v) for w, v in totals.items() if v > 1))
    print('W385', sorted(by_letter['W385']))


def comparisons(folder, reread, out, show):
    checks()
    arc = letters(folder)
    counts = sources(arc)
    panels = [printed(folder), printed(folder, reread)]
    for pages, record in zip(panels, ['tone.inputs.tsv', 'reread.inputs.tsv']):
        check = read_tsv(HERE / record)
        assert len(check) == len(pages)
        assert set(pages) == {r['sheet'] for r in check}
        differences = [r['sheet'] for r in check
                       if digest(' '.join(pages[r['sheet']]).encode()) != r['sha256']]
        if differences:
            print('WARNING: Different text', record, *differences)
    rows = ['only_one_mail\tarchive\tsheet\tfirst_a\tfirst_b\tsecond_a\tsecond_b']
    for only in (False, True):
        tables = []
        for j, corpus in enumerate(panels, 1):
            evidence, result = match(arc, corpus, only, counts)
            tables.append(result)
            print('only_one_mail', only, 'unique hits', len(evidence))
            brief('read ' + str(j), result)
            if not only:
                print('single or more for W385', sorted(s for w, s in evidence if w == 'W385'))
        x, y = tables
        brief('both', set(x).intersection(y))
        for w, s in sorted(set(x) | set(y)):
            row = [int(only), w, s]
            for table in tables:
                if (w, s) in table:
                    p, q = table[w, s]
                    row.extend([p.locations(), q.locations()])
                    if show:
                        print(w, s, p, q)
                else:
                    row.extend(['-', '-'])
            rows.append('\t'.join(map(str, row)))
    if out:
        out.write_text('\n'.join(rows) + '\n')


# Keep the same separator within a US month/day/year. Guard against
# partial matches inside a longer numeral or a dotted decimal sequence.
NUMBER = re.compile(r'(?<![0-9./-])([01]?\d)([/.\-])([0-3]?\d)\2((?:19|20)?\d\d)(?!\d|[./-]\d)')


def parse(s, dates):
    for m in NUMBER.finditer(s):
        mm, _, dd, yy = m.groups()
        y = int(yy)
        if len(yy) == 2:
            y += 1900 if y >= 69 else 2000
        try:
            day = date(y, int(mm), int(dd))
        except ValueError:
            continue
        target, basis = resolve(day, dates)
        if basis in MAIN:
            yield int(target), day, basis, m


def date_pairs(folder):
    dates, marks = ledger()
    g = {k: set() for k in dates}
    for i, j in links(marks):
        g[i].add(j)
    for k in (29, 102, 104):
        print('citing', k, sorted(i for i in g if k in g[i]))
    for a, b in ((29, 102), (56, 69)):
        print('both', a, b, sorted(i for i in g if {a, b} <= g[i]))
    nums = matched = full = bracket = may = spaced = docs = count = 0
    words = Counter()
    used = Counter()
    for row in read_tsv(INDEX.resolve().parent.parent / 'prior' / 'witnesses.tsv')[:427]:
        path = local(folder, row['source'])
        if path.suffix.lower() not in {'.htm', '.html', '.txt'}:
            continue
        count += 1
        blob = path.read_bytes()
        assert digest(blob) == row['sha256']
        s = ' '.join(text(blob).split())
        w = row['entry']
        nums += len(NUMBER.findall(s))
        refs = list(parse(s, dates))
        matched += len(refs)
        docs += bool(refs)
        for a, d, c, m in refs:
            words[c] += 1
        for (a, first, _, m), (b, last, _, n) in zip(refs, refs[1:]):
            if a == b:
                continue
            full += 1
            used[w] += 1
            if not re.fullmatch('[ ,;&–-]{1,10}', s[m.end():n.start()]):
                continue
            together = [i for i in g if {a, b} <= g[i]]
            enclosed = (s[max(0, m.start()-1):m.start()] == '[' and s[n.end():n.end()+1] == ']')
            bracket += enclosed
            may += (first.month, first.day) == (last.month, last.day) == (5, 1)
            spaced += 1
            print(w, m[0], n[0], a, b, 'same notice', together, 'square brackets', enclosed)
    assert count == 419
    print('numeric', nums, 'match', matched, dict(words), 'in', docs, 'documents')
    print('pairs', full, 'in', dict(used), 'adjacent', spaced, 'bracketed', bracket, 'May 1 pair', may)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('reread', type=Path)
    parser.add_argument('--out', type=Path)
    parser.add_argument('--locations', action='store_true')
    args = parser.parse_args()
    date_pairs(args.folder)
    comparisons(args.folder, args.reread, args.out, args.locations)
