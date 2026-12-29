"""Post hoc control on chapter plus verse. See evidence/gestalt-followup.md.

Run from a local checkout with Python >=3.10. Uses only the two published data
archives. No need for the Bible texts, network, or Jessica's original file.
"""
from collections import Counter, defaultdict
from random import Random
from statistics import mean

from check_gestalt import (BOOKS, ROW, CHECK_ROWS, HINT, SOURCES, SEED, by_book,
                           by_chapter, census, data, quantile, write)


def total(ref):
    return sum(map(int,ref.split('.')[1:]))


def read_edges(keys, index):
    for line in data(SOURCES/'cross-references-2026-12-28.zip', 'cross_references.txt')[1:]:
        a,loc,score = line.split('\t')
        b,_,end = loc.partition('-')
        if a not in index or b not in index or (end and end not in index):
            continue
        if by_book(a)==by_book(b):
            continue
        if end and (index[b]>index[end] or by_book(b)!=by_book(end)):
            continue
        yield index[a], index[b], index[end or b], bool(end), int(score)


def diagram(keys, edges, single, votes):
    """All arrows are between different books. Reverse only for choosing the first pair."""
    adj = [set() for k in keys]
    for a,b,end,is_range,s in edges:
        if (single and is_range) or (votes and s<votes):
            continue
        adj[a].update(range(b,end+1))
    return adj


def counts(versions, keys, index):
    edges = list(read_edges(keys, index))
    names = list(map(by_book,keys))
    old = set(BOOKS[:39])
    totals = list(map(total,keys))
    paired = {n:{index[r] for r,f in d.items() if f==3} for n,d in versions.items()}
    joint = set.union(*paired.values())
    write('gestalt-both',['verse','chapter_plus_verse','kjv','asv'],
          [[keys[i],totals[i],int(i in paired['kjv']),int(i in paired['asv'])]
           for i in sorted(joint)])
    start = tuple(sorted(index[h] for h in HINT))
    out,examples = [],[]
    for label,single,votes in [('ranges',False,None), ('single',True,None),
                               ('ranges5',False,5), ('single5',True,5)]:
        adj = diagram(keys, edges, single, votes)
        result = defaultdict(Counter)
        for x,ns in enumerate(adj):
            for y in sorted(ns):
                reverse = x in adj[y]
                if x>y and reverse:
                    continue
                i,j = sorted((x,y))
                domains = ['all']
                if (names[i] in old) != (names[j] in old):
                    domains.append('OT-NT')
                for name,both in paired.items():
                    if i in both and j in both:
                        domains += [name+'_both']
                        if 'OT-NT' in domains:
                            domains += [name+'_both_OT-NT']
                common = adj[i] & adj[j]
                eq = totals[i]==totals[j]
                closure = sorted(k for k in common if eq and totals[k]==totals[i])
                # i and j point only to other books. Their intersection
                # necessarily lies outside both of their own books.
                if closure:
                    assert all(names[k] not in (names[i],names[j]) for k in closure)
                    examples.append((label,keys[i],keys[j],int(reverse),totals[i],
                                     len(common),' '.join(keys[k] for k in closure),
                                     ' '.join(domains[1:])))
                for d in domains:
                    for rule in ['either','mutual'] if reverse else ['either']:
                        r = result[rule,d]
                        r['pairs'] += 1
                        r['shared'] += bool(common)
                        r['equal'] += eq
                        r['triples'] += bool(closure)
                        r['two_words_third_kjv'] += bool(paired['kjv'].intersection(closure))
                        r['two_words_third_asv'] += bool(paired['asv'].intersection(closure))
                        if (i,j)==start:
                            r['hint'] += 1
                            r['mark'] += index['Mark.8.18'] in closure
        for (rule,d),r in sorted(result.items()):
            out.append([label,rule,d]+[r[k] for k in ['pairs','shared','equal','triples',
                          'two_words_third_kjv','two_words_third_asv','hint','mark']])
    write('gestalt-totals',['targets','pair','domain','linked','share_third',
          'equal_sums','share_equal_third','third_with_both_kjv','third_with_both_asv',
          'hints_included','hints_close_at_Mark_8_18'], out)
    write('gestalt-triples',['targets','a','b','mutual','sum','shared','same_sum_targets',
                            'subsets'], sorted(examples))


def list_checks(keys, index, n):
    sums = list(map(total,keys))
    records = []
    for label, sample in [('all',set(index[v] for group in ROW.values() for v in group)),
                ('numbered',{index[v] for r,g in ROW.items() if r not in CHECK_ROWS for v in g})]:
        observed = Counter(sums[i] for i in sample)
        print(label, len(sample), observed.most_common(6))
        for name, rule in [('book',by_book),('chapter',by_chapter)]:
            rand = Random(SEED)
            needs = Counter(rule(keys[i]) for i in sorted(sample))
            pools = {k:[] for k in needs}
            for i,k in enumerate(keys):
                if (g:=rule(k)) in pools:
                    pools[g].append(i)
            plan = [(pools[k],num) for k,num in needs.items()]
            results = {'sum26':[], 'maximum':[], 'maximum_ge_obs26':[]}
            for _ in range(n):
                rep = Counter()
                for pool,num in plan:
                    if num==1:
                        rep[sums[rand.choice(pool)]] += 1
                    else:
                        rep.update(sums[v] for v in rand.sample(pool,num))
                results['sum26'].append(rep[26])
                results['maximum'].append(max(rep.values()))
            results['maximum_ge_obs26'] = results['maximum']
            for stat,values in results.items():
                values.sort()
                threshold = max(observed.values()) if stat=='maximum' else observed[26]
                records.append([label,len(sample),name,stat,threshold,f'{mean(values):.3f}',
                                *(quantile(values,q) for q in (.05,.50,.95)),
                                sum(v==threshold for v in values),sum(v>threshold for v in values),n])
    write('gestalt-counts',['case','locations','sample_within','measure','threshold','mean',
                           'p05','median','p95','ties','higher','draws'],records)


if __name__=='__main__':
    versions = census()
    keys = list(versions['kjv'])
    idx = {k:i for i,k in enumerate(keys)}
    counts(versions,keys,idx)
    list_checks(keys,idx,20000)
