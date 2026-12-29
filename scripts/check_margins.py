"""Check the date references in the May 1, 2000 announcement.

Python 3.10+, standard library. Run from the repository root. The default
check uses the public observations in this repository. Save an unmodified
index (Wayback id_ form, URLs in chapters/margins.md) and supply it as
--march, --april, --may or --october to verify the historical list as well.
"""
import argparse
import csv
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
E = ROOT / 'evidence'
# The short dates in this block are the readings on the ad, including both
# appearances of the two shared dates. The labels are for locating the rows.
R = '8/24/81 5/1/86 1/20/88 4/27/88 3/8/89 9/5/90 1/16/91 12/4/91 12/1/92'.split()
L = '9/14/87 4/27/88 5/1/89 12/5/90 8/28/91 12/1/92 12/7/94 5/1/97 12/1/99'.split()
NAMES = [
    'Mistah Kurtz', 'Matthias Flacius', 'Schrödinger', 'Bradwardine',
    'de Moivre', 'Ireton', 'Ridley and Latimer', 'Melanchthon',
    'Captain Morgan', 'Winthrop', 'Little Orphan Children', 'Chemnitz',
    'Morphy', 'Alberich', 'Asylum Choir', 'Owsley', 'Midget Tag Team',
    'Gustaf Karlsson Horn'
]
DATES = ('4/8/87 4/4/88 9/27/89 3/20/91 9/1/92 5/1/94 12/4/96 4/29/99 '
         '5/1/87 11/30/88 5/1/92 5/1/95 5/1/98 5/1/85 5/1/90 1/22/92 '
         '12/6/95 11/22/83').split()
OTHER = {'Left triangle':'5/1/91', 'Right triangle':'5/1/93',
         'Upper right stamp':'5/1/87', 'Left stamp':'5/1/94', 'Lower right stamp':'5/1/95'}


def read(p):
    with p.open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))


def write(file,rows):
    with (E/file).open('w',encoding='utf-8',newline='') as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def iso(short):
    m,d,y = map(int,short.split('/'))
    return date(1900+y,m,d).isoformat()


def labels(row):
    return {row['index_date'],row['also_listed']} - {''}


class Anchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.active = False

    def handle_starttag(self,tag,attrs):
        if tag=='a' and 'href' in dict(attrs):
            target = dict(attrs)['href']
            self.active = '/' not in target and target.endswith('.html')
            if self.active:
                self.links.append([target,''])

    def handle_data(self,data):
        if self.active:
            self.links[-1][1] += data

    def handle_endtag(self,tag):
        if tag=='a':
            self.active = False


def verify(path,rows):
    parser = Anchors()
    parser.feed(path.read_bytes().decode('latin-1'))
    assert [a for a,b in parser.links]==[r['page'] for r in rows],path
    for (_,text),r in zip(parser.links,rows):
        t = text.replace('.','').replace(',','').strip()
        t = t.replace('Sept ','Sep ').replace('April ','Apr ').replace('March ','Mar ')
        for d in labels(r):
            q = date.fromisoformat(d)
            us = str(q.month)+'/'+str(q.day)+'/'+d[2:4]
            month = ('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec').split()[q.month-1]
            assert f'{month} {q.day} {q.year}' in t or us in t or (
                f'{month} {q.day}) {q.year}' in t or f'{month} {q.day} (Apr 29) {q.year}' in t
            ), (text, r)
    print('Matched',len(rows),'links and captions:',path)


def progressions(rows,observed):
    """All full-length increasing arithmetic progressions of link positions."""
    size = len(observed)
    for a in range(len(rows)):
        for step in range(1,(len(rows)-1-a)//(size-1)+1):
            hits = sum(iso(d) in labels(rows[a+j*step]) for j,d in enumerate(observed))
            yield hits,a+1,step


def test(title,rows):
    n = len(rows)
    right = list(progressions(rows,R))
    left = list(progressions(rows,L))
    def score(indices,observed):
        return sum(1<=i<=n and iso(d) in labels(rows[i-1]) for i,d in zip(indices,observed))
    return dict(list_used=title,links=n,
                right_fixed=score([1+4*i for i in range(9)],R),
                left_fixed=score([n-5*(8-i) for i in range(9)],L),
                right_best=max(right)[0],left_best=max(left)[0],
                right_fits=sum(q[0]==9 for q in right),
                left_fits=sum(q[0]==9 for q in left))


def audit(april):
    # Establish the two spacings independently, allowing every positive step.
    assert [i for i in progressions(april,R) if i[0]==9]==[(9,1,4)]
    assert [i for i in progressions(april,L) if i[0]==9]==[(9,8,5)]
    out = []
    def log(where,d,pos,gap='',prediction=''):
        row = april[pos-1]
        assert iso(d) in labels(row), (d,row)
        out.append(dict(location=where,printed=d,april_position=pos,entry=row['entry'],
                        observed_count=gap,fourth_from_previous=prediction))
    right = list(range(1,34,4))
    left = list(range(8,49,5))
    for name,obs,indices in [('R',R,right),('L',L,left)]:
        for j,(d,p) in enumerate(zip(obs,indices),1):
            log(name+str(j),d,p)
    assert set(left)&set(right)=={13,33}
    rest = sorted(set(range(1,49)) - set(left) - set(right))
    assert len(rest)==32
    # Use dates only, before making any claims about what a name means.
    def position(d):
        found = [i for i,r in enumerate(april,1) if iso(d) in labels(r)]
        assert len(found)==1
        return found[0]
    roster = list(map(position,DATES))
    assert rest[3::4]==roster[:8]
    start = 0
    counts = []
    for j,(d,name,p) in enumerate(zip(DATES,NAMES,roster),1):
        # Compare the next choice from the OBSERVED previous removal. This is
        # a local test. Uninterrupted counting first fails on the 11th line.
        fourth = rest[(start+3)%len(rest)]
        idx = rest.index(p)
        count = (idx-start)%len(rest)+1
        log(f'{j}. {name}',d,p,count,fourth)
        counts.append(count)
        rest.pop(idx)
        start = idx % len(rest)
    assert counts == [4]*10+[7,4,4,4,5,4,4,4]
    assert out[28]['fourth_from_previous']==24 and out[32]['fourth_from_previous']==16
    for loc,d in OTHER.items():
        log(loc,d,position(d))
    assert len(out)==41 and len({r['printed'] for r in out})==36
    print('Roster positions:',roster)
    print('Counts after each actual choice:',counts)
    print('Positions left over:',sorted(set(range(1,49))-{r['april_position'] for r in out}))
    # Cross-check the independent transcriptions and preserve all five repetitions.
    peers = [r for r in read(ROOT/'comparative'/'references.tsv') if r['entry']=='58']
    assert sorted(r['printed'] for r in peers)==sorted({r['printed'] for r in out})
    assert [r['printed'] for r in read(ROOT/'comparative'/'roster.tsv')]==DATES
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ('march','april','may','october'):
        p.add_argument('--'+k,type=Path)
    args = p.parse_args()
    current = [r for r in read(E/'cast.tsv') if r['entry'].isdigit() and int(r['entry'])<58]
    april = read(E/'index-2000.tsv')
    assert len(april)==48 and all(int(r['april_position'])==i for i,r in enumerate(april,1))
    old = sorted([r.copy() for r in april if r['october_position']],key=lambda r:int(r['october_position']))
    assert len(old)==39
    for r in old:
        if r['entry']=='20':
            r.update(index_date='1988-05-01',also_listed='')
    march = april.copy()
    march[20],march[21] = march[21],march[20]
    may = april+[dict(page='00-may1.html',index_date='2000-05-01',also_listed='')]
    for path,rows in [(args.march,march),(args.april,april),(args.may,may),(args.october,old)]:
        if path:
            verify(path,rows)
    # Be generous to present-day controls: retain every earlier date alternative.
    by_id = {r['entry']:r for r in april}
    modern = [by_id.get(r['entry'],dict(index_date=r['date'],also_listed='')) for r in current]
    assert all(Path(current[int(r['entry'])-1]['discussion']).name==r['page'] for r in april)
    main_only = [r for r,c in zip(modern,current) if c['status']=='main']
    trials = [('October 1999',old),('March 2000',march),('April 2000',april),
              ('Remove disputed listing',[r for r in april if r['entry']!='17']),
              ('Omit duplicate',[r for r in april if r['entry']!='33']),
              ('Drop both',[r for r in april if r['entry'] not in ('17','33')]),
              ('May 4 including new ad',may),('Full register up to 1999',modern),
              ('Main entries up to 1999',main_only)]
    controls = [test(k,rows) for k,rows in trials]
    assert [(r['right_fixed'],r['left_fixed']) for r in controls[:3]]==[(0,0),(8,9),(9,9)]
    for c in controls:
        print(*c.values())
    write('margin-controls.tsv',controls)
    write('margin-dates.tsv',audit(april))


if __name__=='__main__':
    main()
