"""Run the comparison set out in anchor-plan.md. Python 3.10+, standard library.

    python3 -B comparative/anchor.py /path/to/TSK.zip > /tmp/anchor.tsv

References in treasury-methods.md. OpenBible.info, CC BY 4.0.
"""
import argparse
from collections import Counter
import csv
from pathlib import Path
import sys

from treasury import BOOK, CH, INDEX, KEYS, OB, load


ACTS = 'Acts.27.29'
A, B = 'Ps.130.6', 'Heb.6.19'
PREV = {y: x for x, y in zip(KEYS, KEYS[1:]) if CH[x] == CH[y]}
NEXT = {v: k for k, v in PREV.items()}
assert len(NEXT) == len(PREV) == 29913


def ordered(d):
    """Cross-book ordered pairs, without forming the full Cartesian product."""
    k = len(d)
    return k*k - sum(n*n for n in Counter(BOOK[v] for v in d).values())


def group(items, graph):
    return {source: graph[source] for source in items}


def where(result, limit=18):
    return ' '.join(sorted(result, key=INDEX.__getitem__)) if len(result) <= limit else '-'


def compute(out, edition, mode, g):
    def row(*fields):
        out.writerow([edition, mode, *fields])

    outward = {v: {w for w in ns if BOOK[w] != BOOK[v]} for v, ns in g.items()}
    mutual = {v: {w for w in ns if v in g[w]} for v, ns in outward.items()}
    both_ch = [v for v, ns in g.items() if {CH[A], CH[B]} <= {CH[x] for x in ns}]
    both = [v for v, ns in g.items() if {A, B} <= ns]
    back = [v for v in both if {A, B} <= mutual[v]]
    for key, data in [('chapters', both_ch), ('verses', both), ('reciprocal', back)]:
        row(key, '-', '-', 'all', len(g), len(data), '-', '-', where(data))

    for arcs, links in [('mutual', mutual), ('outward', outward)]:
        denom = {v: ordered(ns) for v, ns in links.items()}
        counts = {v: Counter(BOOK[w] for w in ns) for v, ns in links.items()}
        # If the previous A points to the previous B, current B is the
        # successor of that target. The same logic applies in reverse.
        for left, shift in [('-', PREV), ('+', NEXT)]:
            for right, inverse in [('-', NEXT), ('+', PREV)]:
                poss = {a: {inverse[t] for t in outward[u] if t in inverse}
                        for a, u in shift.items()}
                matches, fixed, have_a, have_b = {}, [], {}, {}
                for v, ns in links.items():
                    total = fixed_a = fixed_b = 0
                    if denom[v]:
                        for a in ns:
                            if a not in poss:
                                continue
                            valid = ns & poss[a]
                            total += len(valid)
                            if a == A:
                                fixed_a += len(valid)
                                if B in valid:
                                    fixed.append(v)
                            fixed_b += B in valid
                    matches[v] = total
                    if A in ns:
                        have_a[v] = fixed_a
                    if B in ns:
                        have_b[v] = fixed_b

                def store(tag, items, universe):
                    found = [v for v, n in items.items() if n]
                    row(arcs, left, right, tag, sum(bool(universe[v]) for v in items),
                        len(found), sum(universe[v] for v in items), sum(items.values()),
                        where(found) or '-')

                store('all', matches, denom)
                store('Acts.27', group((v for v in KEYS if CH[v] == CH[ACTS]), matches), denom)
                store(A, have_a, {v: len(links[v])-counts[v][BOOK[A]] for v in have_a})
                store(B, have_b, {v: len(links[v])-counts[v][BOOK[B]] for v in have_b})
                row(arcs, left, right, 'both', len(back if arcs == 'mutual' else both),
                    len(fixed), '-', '-', where(fixed) or '-')
                example = [f'{a}>{b}' for a in sorted(links[ACTS], key=INDEX.get)
                           for b in sorted(links[ACTS] & poss.get(a, set()), key=INDEX.get)]
                assert len(example) == matches[ACTS]
                row(arcs, left, right, ACTS, int(denom[ACTS] > 0), int(bool(example)),
                    denom[ACTS], len(example), ' '.join(example) or '-')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('crosswire', type=Path)
    args = p.parse_args()
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow(['edition', 'ranges', 'test', 'step_A', 'step_B', 'scope',
                  'sources', 'source_hits', 'ordered_pairs', 'pair_hits', 'details'])
    for label, z, tsk in [('TSK', args.crosswire, True), ('OB', OB, False)]:
        for mode in ('expand', 'single', 'within'):
            compute(out, label, mode, load(z, tsk, single=mode == 'single',
                                           within=mode == 'within'))


if __name__ == '__main__':
    main()
