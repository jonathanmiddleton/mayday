"""Recount the human classifications in mottos.tsv. Python 3.10+."""
from collections import Counter
from datetime import date
from itertools import pairwise
from score import HERE, occasion, read_tsv


def run(description, pairs, labels):
    print(description, len(pairs))
    for codes in [('F','DM'),('DM','F'),('F','D'),('F','M')]:
        hits = [(a,b) for a,b in pairs if labels[a] in codes[0] and labels[b] in codes[1]]
        print(*codes,len(hits),hits)


def compare(labels, days):
    seq = list(labels)
    active = [i for i in labels if labels[i] != '-']
    print(Counter(labels.values()), 'included',len(active))
    run('All', list(pairwise(seq)),labels)
    run('Quotations', list(pairwise(active)),labels)
    both = [(i,j) for i in seq for j in seq if days[i].year==days[j].year
            and occasion(days[i])=='spring' and occasion(days[j])=='December']
    run('Spring to winter',both,labels)
    run('Both have mottos',[(a,b) for a,b in both if a in active and b in active],labels)
    for x in 'FDM':
        print(x, [(u,v) for u,v in pairwise(seq) if labels[u]==x])


def main():
    rows = read_tsv(HERE/'mottos.tsv')
    obs = read_tsv(HERE/'observations.tsv')
    original = {r['entry']+'.'+r['part']: r for r in obs}
    assert all((r['date'],r['source']) == (original[r['sheet']]['date'],original[r['sheet']]['source']) for r in rows)
    assert len(rows)==127
    labels = {int(r['sheet'].split('.')[0]):r['label'] for r in rows}
    days = {int(r['entry']):date.fromisoformat(r['date']) for r in obs}
    assert list(labels)==list(days)
    compare(labels,days)
    for change in [{85:'.'}, {14:'D',111:'M',115:'.',128:'M'}, {84:'.'}]:
        print('Sensitivity', change)
        compare(labels | change,days)


if __name__=='__main__':
    main()
