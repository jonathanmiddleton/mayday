"""Which neighboring rows in Jessica's worksheet survive a change of order?

From repo root, python3 scripts/check_neighbors.py. Offline, Python >=3.10.
No workbook or Bible quotations needed. Derived from comparative/order.tsv,
check_gestalt.ROW and OpenBible.info CC BY 4.0 (evidence/sources/README.md).
"""
from collections import Counter, defaultdict
import csv
from itertools import groupby, pairwise, permutations
from random import Random

from check_gestalt import ROW, ROOT, SEED, by_book, by_chapter, write, BOOKS
from check_gestalt_sequence import read_index, windows

REFERENCE = {k:v[0] for k,v in ROW.items()}
BOOK = {k:BOOKS.index(by_book(v)) for k,v in REFERENCE.items()}
CHAPTER = {k:by_chapter(v) for k,v in REFERENCE.items()}
N = 20000


def records():
    with (ROOT / 'comparative/order.tsv').open(encoding='utf-8') as f:
        sheet = {int(r['row']):r for r in csv.DictReader(f, delimiter='\t')}
    assert set(sheet) == set(ROW)
    assert all(sheet[r]['targets'].split(',') == list(v) for r,v in ROW.items())
    repeated = Counter(int(r['sst']) for r in sheet.values())
    assert [(k,n) for k,n in repeated.items() if n>1]==[(142,2)]
    return sheet


def orders(sheet,selected):
    lst = sorted(selected,key=lambda i:(int(sheet[i]['sst']), i))
    return {'stored':lst, 'by_book':sorted(lst,key=BOOK.get), 'display':sorted(lst)}


def row_pairs(chapters, keys, entries):
    """Single-target, inclusive-range and destination-chapter matches, either way."""
    index = {v:i for i,v in enumerate(keys)}
    ch = {v:i for i,v in enumerate(chapters)}
    pairs = defaultdict(lambda: [set(),set(),set()])
    for i,ai in ROW.items():
        for j,aj in ROW.items():
            if CHAPTER[i]==CHAPTER[j]:
                continue
            key = min(i,j),max(i,j)
            for x in ai:
                for y in entries[index[x]].get(ch[CHAPTER[j]],()):
                    first, _, last = y.partition('-')
                    label = x + '→' + y
                    pairs[key][2].add(label)
                    if any(index[first] <= index[z] <= index[last or first] for z in aj):
                        pairs[key][1].add(label)
                    if y in aj:
                        pairs[key][0].add(label)
    return pairs


def four_runs(ch_set, masks):
    """Index candidate destination triples on consecutive verses."""
    found = defaultdict(set)
    for c in ch_set:
        t = masks[c]
        for a,b,d in permutations(sorted(ch_set & set(t)),3):
            if t[a] & (t[b]>>1) & (t[d]>>2):
                for j in range(4):
                    series = [a,b,d]
                    series.insert(j,c)
                    found[tuple(series)].add(c)
    return found


def prep(rows,flags,nos,found):
    codes = [flags[e] for e in pairwise(rows)]
    cl = [key for key,grp in groupby(nos[i] for i in rows)]
    hits = [v for v in windows(cl,4) if v in found]
    return (codes.count(3),sum(c>=2 for c in codes),
            len(codes)-codes.count(0),len(hits)), hits


def overlap(variant, comparisons, notes):
    for old,new in (('stored','by_book'),('by_book','display'),('stored','display')):
        before = set(pairwise(comparisons[old]))
        after = list(pairwise(comparisons[new]))
        same = [p for p in after if p in before]
        flips = [p for p in after if p[::-1] in before]
        added = len(after)-len(same)-len(flips)
        notes.append([variant,old,new,len(after),len(same),len(flips),added,
                      " ".join(f'{a}-{b}' for a,b in same),
                      " ".join(f'{a}-{b}' for a,b in flips)])
        print(variant, old,new,len(after),len(same),len(flips),added)


def score():
    sheet = records()
    chapters,selected,masks,_,keys,entries = read_index()
    links = row_pairs(chapters,keys,entries)
    nos = {r:chapters.index(v) for r,v in CHAPTER.items()}
    found = four_runs(set(selected),masks)
    flags = {}
    for i,j in permutations(ROW,2):
        match = links[min(i,j),max(i,j)]
        flags[i,j] = next((k for k,v in zip((3,2,1),match) if v),0)
    unique = [i for i in ROW if ROW[i] not in [ROW[k] for k in ROW if k<i]]
    assert set(ROW)-set(unique)=={31,47,49}
    notes,stats,pairs = [],[],[]
    for variant, rows in [('all',list(ROW)),('no_blue_repeat',[x for x in ROW if x!=31]),
                          ('distinct',unique)]:
        layouts = orders(sheet,rows)
        overlap(variant,layouts,notes)
        data = []
        for label,seq in layouts.items():
            result,runs = prep(seq,flags,nos,found)
            data.append(result)
            print(label,result,[[chapters[x] for x in r] for r in runs])
            for i,j in pairwise(seq):
                edges = links[min(i,j),max(i,j)]
                pairs.append([variant,label,i,j,','.join(ROW[i]),','.join(ROW[j]),
                              *[' '.join(sorted(s)) for s in edges]])
        rng = Random(SEED)
        # Start each draw from the same order.
        groups = [list(g) for b,g in groupby(sorted(rows),key=BOOK.get)]
        hist = [Counter() for _ in range(4)]
        for _ in range(N):
            perm = [r for group in groups for r in rng.sample(group,len(group))]
            values,_ = prep(perm,flags,nos,found)
            for dist,result in zip(hist,values):
                dist[result]+=1
        for metric,d,m in zip(('single','inclusive','chapter','four'),hist,zip(*data)):
            display = m[-1]
            avg = sum(n*f for n,f in d.items())/N
            geq = sum(f for n,f in d.items() if n>=display)
            print(metric, m, round(avg,3),geq)
            stats.append([variant, metric,*m,avg,geq,N,
                          ' '.join(f'{n}={d[n]}' for n in sorted(d))])
    write("neighbors-overlap","rows old new pairs same reversed new_pairs retained_rows reversed_rows".split(),notes)
    write("neighbors","rows layout first next a b single inclusive chapter".split(),pairs)
    write("neighbors-counts","rows metric stored grouped actual mean geq_actual trials histogram".split(),stats)


if __name__ == '__main__':
    score()
