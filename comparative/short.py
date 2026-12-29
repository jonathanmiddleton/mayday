"""Can a W385-size window in a longer text reach the same number of sources?
A match must be fully inside the window, including any extension at either end.
Any successful pair is enough in a reading. The two readings need not agree
on which phrases matched. As in helmsman.py, the unit is a sheet.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from helmsman import letters, match, printed, sources


def inside(terms, size, width):
    """Set of all permitted zero-based starting offsets in this record."""
    positions = set()
    for x, y in combinations(sorted(terms), 2):
        if not x.far(y) or len(terms[x] | terms[y]) < 2:
            continue
        low = max(0, y.archive + y.count - width)
        high = min(x.archive, max(0, size - width))
        positions.update(range(low, high + 1))
    return positions


def run(folder, path, out):
    messages = letters(folder)
    series = printed(folder), printed(folder, path)
    n = len(messages['W385'])
    print('target', n, 'short or equal', sum(len(v) <= n for v in messages.values()))
    print('words', sum(map(len, messages.values())))
    counts = sources(messages)
    rows = ['one_mail\twidth\twitness\twords\twindows\tbest_count\tfirst_start\tsheets']
    for only in [False, True]:
        tables = [match(messages, p, only, counts) for p in series]
        candidates = sorted(set(tables[0][1]) & set(tables[1][1]))
        for width in (n, n // 2, 2*n):
            wins = defaultdict(lambda: defaultdict(set))
            for key in candidates:
                w, s = key
                x, y = (inside(single[key], len(messages[w]), width) for single, _ in tables)
                for pos in x & y:
                    wins[w][pos].add(s)
            peak = Counter()
            windows = hits = 0
            maxima = []
            for w, tokens in messages.items():
                todo = max(1, len(tokens) - width + 1)
                assert all(0 <= k < todo for k in wins[w])
                windows += todo
                hits += sum(len(p) >= 3 for p in wins[w].values())
                where = min(wins[w], key=lambda p: (-len(wins[w][p]), p), default=0)
                best = sorted(wins[w].get(where, []))
                peak[len(best)] += 1
                if len(best) >= 2 or w == 'W385':
                    maxima.append((w, where + 1, len(best)))
                rows.append('\t'.join(map(str, (int(only), width, w, len(tokens), todo,
                                                len(best), where + 1, ' '.join(best) or '-'))))
                if width >= len(tokens):
                    assert best == sorted(s for u, s in candidates if u == w)
            print(int(only), width, 'windows', windows, '>= 3', hits, 'peaks', sorted(peak.items()), maxima)
    if out:
        out.write_text('\n'.join(rows) + '\n')


if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('folder', type=Path)
    p.add_argument('path', type=Path)
    p.add_argument('--out', type=Path)
    options = p.parse_args()
    run(options.folder, options.path, options.out)
