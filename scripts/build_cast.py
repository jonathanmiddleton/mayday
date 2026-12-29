"""Generate the chronological register and name counts offline.
Inputs are a frozen archive index and manual readings, one record per notice.
Run python scripts/build_cast.py from the project root. Standard library only.
"""
from collections import Counter,defaultdict
from pathlib import Path
from datetime import datetime as dt
from urllib.parse import quote
import json, csv, re
folder=Path('evidence')
base='http://www.maydaymystery.org/mayday/'
roles=['action','citation_or_picture','opposition']
four=['Luther','Calvin','Gustavus Adolphus','Cromwell']
aliases={
 'Martin Luther':'Luther','Dr Johnson':'Samuel Johnson','Kitchener Pasha':'Kitchener',
 'Yeats':'W. B. Yeats','Blake':'William Blake','Aquinas':'Thomas Aquinas',
 'Cantor':'Georg Cantor','Occam':'William of Ockham','Pavlov':'Ivan Pavlov',
 'Marvell':'Andrew Marvell','MacNab':'McNab','Croce':'J. Croce',
 'Olaf Petersson':'Olof Petersson','Deep Ellum cell':'Deep Ellum Section',
 'Christ':'Jesus','Eliot':'T. S. Eliot',
}
exceptions={
 20:'1988-04-27',33:'1990-12-05',41:'1992-09-02',42:'1992-12-02',
 56:'1999-04-29',71:'2004-04-30',104:'2018-04-25',128:'2026-06-22'}
explain={
 5:'Image reads 1982. Retain 1983 index slot.',
 17:'Disputed clipping. Date has independent support. Omitted from counts.',
 20:'Called May 1. Feb 2026 instruction gives Apr 27.',
 24:'Partial face at edge.',25:'Partial face at edge.',
 33:'Additional clipping of 32. Omitted from counts.',
 35:'Right side clipped. Face unknown.',
 41:'Masthead Sept 2. Listed under Sept 1. First file is the heading.',
 42:'Discussion heading Dec 2. Index Dec 1. A later date also occurs inside the item.',
 53:'File suggests Dec 1. Heading and index Dec 3.',
 56:'Called May 1. Index also gives Apr 29.',
 71:'Called May 1. Apr 30 is the issue date.',
 77:'No face found.',
 88:'Index and file March 26. Discussion heading still reads Dec 9, 2009.',
 90:'Heading corrected to Dec 1 by editor. File suggests Dec 8.',
 92:'Index Dec 7. Discussion heading Dec 12.',
 98:'Follow Dec 2 index and file. Heading still reads May 1.',
 104:'Called May 1. Index also gives Apr 25.',
 107:'No face found.',110:'2021 heading despite 20 in filenames.',
 115:'Labeled May 1. Posted Apr 29.',
 116:'Face in a reproduced clipping from May 2001.',
 117:'No face found. Letter to Sally.',
 124:'Heading says eight pages. Seven linked.',
 125:'Heading says eight pages. Nine linked.',
 128:'June 22 listing in recent updates. Filename specifies June 25. One year printed 2206.',
 'S1':'Dated Aug 5. Envelope and listing Aug 6.',
 'S2':'Sent Dec 2 according to Hance. Listed under Dec 3.',
 'S3':'Communication filed separately from the series.',
 'S4':'Posting date. Neither sheet carries its own 2026 date.',
}
npages={127:7,128:6,129:3}
def archive_date(a):
    if a['n'] in exceptions:return exceptions[a['n']]
    m,d,y=a['label'].replace('.','').replace(',','').split()
    return dt.strptime(f'{m[:3]} {d} {y}','%b %d %Y').date().isoformat()
def url(path):
    return base+quote(path)
def load():
    notes={}
    for filename in ('cast-notes.psv','cast-other.psv'):
        with (folder/filename).open(encoding='utf-8') as f:
            rows=csv.reader(f,delimiter='|')
            next(rows)
            for row in rows:
                assert len(row)==6 and row[0] not in notes and row[4]
                notes[row[0]]=row[1:]
    result=[]
    for a in json.loads((folder/'notices.json').read_text(encoding='utf-8')):
        k=a['n'];uid=str(k); f=notes.pop(uid)
        tags={}
        for r,s in zip(roles,f[:3]):
            tags[r]=list(dict.fromkeys(aliases.get(t,t) for t in s.split('/') if t))
        allnames=list(x for role in roles for x in tags[role])
        assert all(x==x.strip() for x in allnames)
        p=[url(x) for x in a['files']]
        if k in npages:
            p=[p[0]+'#page='+str(j+1) for j in range(npages[k])]
        role='supplement' if uid.startswith('S') else 'duplicate' if k==33 else 'disputed' if k==17 else 'main'
        result.append(dict(entry=uid,date=archive_date(a),status=role,index_label=a['label'],
                          **tags,scene=f[3],note=explain.get(k,''),essay=f[4],
                          discussion=url(a['page']),pages=p))
    assert not notes
    return sorted(result,key=lambda x:x['date'])
def counts(rows):
    by_name=defaultdict(list)
    for row in rows:
        if row['status']!='main':continue
        for role in roles:
            for name in row[role]:by_name[name].append((row['date'],row['entry'],role))
    freq=[]
    for name,occ in by_name.items():
        ids=list(dict.fromkeys(k for d,k,r in occ))
        n=Counter(r for d,k,r in occ)
        freq.append(dict(name=name,notices=len(ids),**{r:n[r] for r in roles},
                         first=occ[0][0],last=occ[-1][0],entries=' '.join(ids)))
    return sorted(freq,key=lambda x:(-x['notices'],x['name'].casefold()))
def save(name,rows):
    with (folder/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t' if name.endswith('.tsv') else ',',lineterminator='\n')
        w.writeheader()
        w.writerows({k:' | '.join(v) if isinstance(v,list) else v for k,v in d.items()} for d in rows)
if __name__=='__main__':
    rows=load(); freq=counts(rows); assert len(rows)==133
    save('cast.tsv',rows)
    save('people.csv',freq)
    save('sources.tsv',[dict(entry=r['entry'],date=r['date'],status=r['status'],
        part=i,link=f,discussion=r['discussion']) for r in rows for i,f in enumerate(r['pages'],1)])
    main=[r for r in rows if r['status']=='main']
    print('Rows, files or PDF pages, labels, total distinct notice/name pairs',len(main),
        sum(len(r['pages']) for r in main),len(freq),sum(x['notices'] for x in freq))
    groups=[set(x for role in roles for x in r[role]) for r in main]
    print('The four',Counter(len(g.intersection(four)) for g in groups))
    print('Solo appearances of either Ridley or Latimer',[r['entry'] for r,g in zip(main,groups)
        if len(g.intersection(['Ridley','Latimer']))==1])
    print('All four',[r['entry'] for r,g in zip(main,groups) if g.issuperset(four)])
    print('Missing face',[r['entry'] for r,g in zip(main,groups) if 'Smiley' not in g])
