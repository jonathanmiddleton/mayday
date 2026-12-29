"""Can three consecutive cross-reference entries gather four consecutive chapters?

Plan in evidence/gestalt-sequence-plan.md. Offline, Python 3.10+. The published
OpenBible data are used as a reference, not as the advertiser's Bible.
"""
import itertools
import random
from collections import Counter, defaultdict
from statistics import mean

from check_gestalt import ROW, SEED, SOURCES, by_book, by_chapter, census, data, quantile, write


def windows(values, n):
    return zip(*(values[i:] for i in range(n)))


def read_index():
    keys = list(census()['kjv'])
    index = {k:i for i,k in enumerate(keys)}
    ch = list(dict.fromkeys(map(by_chapter,keys)))
    ids = {c:i for i,c in enumerate(ch)}
    cv = [ids[by_chapter(k)] for k in keys]
    listed = {k for g in ROW.values() for k in g}
    entries = [defaultdict(set) for _ in keys]
    masks = [dict() for c in ch]
    on_sheet = [dict() for c in ch]
    for line in data(SOURCES/'cross-references-2026-12-28.zip','cross_references.txt')[1:]:
        a,ref,_ = line.split('\t')
        b,_,end = ref.partition('-')
        if a not in index or b not in index or (end and end not in index):
            continue
        if end and (index[b]>index[end] or by_book(b)!=by_book(end)):
            continue
        u = index[a]
        start = cv[u]
        # Bit n denotes verse n of a source chapter. Look up a window
        # by shifting the second and third masks back one and two places.
        n = int(a.split('.')[2])
        for v in range(index[b],index[end or b]+1):
            dst = cv[v]
            if dst == start:
                continue
            entries[u][dst].add(ref)
            masks[start][dst] = masks[start].get(dst,0) | (1<<n)
            if keys[v] in listed:
                on_sheet[start][dst] = on_sheet[start].get(dst,0) | (1<<n)
    selected = list(dict.fromkeys(ids[by_chapter(k)] for group in ROW.values() for k in group))
    assert sorted(selected) == selected and len(selected)==55
    return ch,selected,masks,on_sheet,keys,entries


def measure(ordered, masks):
    """Count starts in the sheet, only once even if many windows in the book fit."""
    short = long = middle = loose = 0
    for a,b,c in windows(ordered,3):
        if ((masks[b].get(a,0) & (masks[b].get(c,0)>>1))
              or (masks[a].get(b,0) & (masks[a].get(c,0)>>1))
              or (masks[c].get(a,0) & (masks[c].get(b,0)>>1))):
            short += 1
    for a,b,c,d in windows(ordered,4):
        ordered_match = loose_match = False
        for s,i,j,k in ((b,a,c,d),(a,b,c,d),(c,a,b,d),(d,a,b,c)):
            t = masks[s]
            if i not in t or j not in t or k not in t:
                continue
            x,y,z = t[i],t[j],t[k]
            if x & (y>>1) & (z>>2):
                if s==b:
                    middle += 1
                ordered_match = loose_match = True
                break
            if not loose_match:
                loose_match = bool((x & (z>>1) & (y>>2)) or (y & (x>>1) & (z>>2)) or
                                   (y & (z>>1) & (x>>2)) or (z & (x>>1) & (y>>2)) or
                                   (z & (y>>1) & (x>>2)))
        long += ordered_match
        loose += loose_match
    return middle,long,loose,short


def show_examples(ordered, ch, keys, entries, on_sheet, masks):
    """Second implementation for the real windows. Work directly from the references."""
    out = []
    checks = [set() for _ in range(4)]
    exact = [set() for _ in range(4)]
    ns = {k:i for i,k in enumerate(ch)}
    for pos,key in enumerate(keys):
        src = ns[by_chapter(key)]
        if src not in ordered:
            continue
        for n in (3,4):
            if pos+n-1>len(keys) or by_chapter(keys[pos+n-2])!=ch[src]:
                continue
            for start,window in enumerate(windows(ordered,n)):
                if src not in window:
                    continue
                other = tuple(t for t in window if t!=src)
                for dest in itertools.permutations(other):
                    if any(not entries[pos+j].get(x) for j,x in enumerate(dest)):
                        continue
                    is_ordered = dest==other
                    if n==3 and not is_ordered:
                        continue
                    scope = ([3] if n==3 else
                             [2] + ([1] if is_ordered else []) + ([0] if src==window[1] and is_ordered else []))
                    v = int(key.split('.')[2])
                    exact_n = sum(bool(on_sheet[src].get(x,0) & (1<<(v+j))) for j,x in enumerate(dest))
                    for i in scope:
                        checks[i].add(start)
                        if exact_n == n-1:
                            exact[i].add(start)
                    raw = [' '.join(sorted(entries[pos+j][x])) for j,x in enumerate(dest)]
                    out.append([n, ' '.join(ch[x] for x in window),key,window.index(src)+1,
                                int(is_ordered),exact_n,*raw,*([''] if n==3 else [])])
    assert tuple(map(len,checks))==measure(ordered,masks)
    assert tuple(map(len,exact))==measure(ordered,on_sheet)
    write('gestalt-sequence-routes',['length','chapters','start','source_position','in_order',
          'targets_on_sheet','first','second','third'],out)


def compare(ch, original, masks, on_sheet, draws=20000):
    labels = ['source_second','any_source','any_target_order','two_consecutive']
    out = []
    for scope,chosen in [('all',original),
                         ('gospels',[x for x in original if by_book(ch[x]) in ('Matt','Mark','Luke','John')])]:
        needs = Counter(by_book(ch[x]) for x in chosen)
        plan = [([i for i,c in enumerate(ch) if by_book(c)==b],n) for b,n in needs.items()]
        real = measure(chosen,masks)
        exact = measure(chosen,on_sheet)
        methods = {'sample_in_books':[], 'shuffle_actual':None}
        if scope=='gospels':
            # After seeing the two overlapping hits, ask how much of the
            # apparent rarity is due to the shared story of two meals.
            methods['keep_Mark_6_8'] = ['Mark.6','Mark.8']
            methods['keep_meals'] = ['Matt.14','Mark.6','Mark.8']
            methods['keep_Matt12_14_Mark6_8'] = ['Matt.12','Matt.14','Mark.6','Mark.8']
        for method, kept in methods.items():
            samples = [[] for _ in real]
            rand = random.Random(SEED)
            pinned = [ch.index(s) for s in kept or []]
            restricted = [([v for v in pool if v not in pinned],n-len(set(pool) & set(pinned)))
                          for pool,n in plan]
            for _ in range(draws):
                if kept is not None:
                    order = sorted(pinned + [v for pool,n in restricted for v in rand.sample(pool,n)])
                else:
                    order = rand.sample(chosen,len(chosen))
                for sample,val in zip(samples,measure(order,masks)):
                    sample.append(val)
            for k,x,y,s in zip(labels,real,exact,samples):
                s.sort()
                out.append([scope,method,k,x,y,f'{mean(s):.4f}',*(quantile(s,q) for q in (.05,.50,.95)),
                            s.count(x),sum(h>x for h in s),draws])
    write('gestalt-sequences',['scope','control','measure','observed','all_targets_exact',
          'mean','p05','median','p95','ties','higher','draws'],out)


if __name__=='__main__':
    chapters,chosen,masks,sheet,keys,entries = read_index()
    show_examples(chosen,chapters,keys,entries,sheet,masks)
    compare(chapters,chosen,masks,sheet)
