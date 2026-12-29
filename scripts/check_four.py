"""Cross-check the four-person groups against the master index.
Expansion uses one record per distinct arrangement. See four.psv for manual readings.
The diagram links only to original pages, without copying them."""
from pathlib import Path
import csv
from datetime import date
from collections import Counter
from html import escape
from build_cast import load,save,roles,four
path=Path('evidence')
items={r['entry']:r for r in load() if r['status']=='main'}
members={k:set(x for tag in roles for x in row[tag])for k,row in items.items()}
complete={k for k,m in members.items()if m.issuperset(four)}
with (path/'four.psv').open() as f:
    rec=list(csv.DictReader(f,delimiter='|'))
assert set(d['entry'] for d in rec)==complete
geometric={'sides','cross','corners','ring','paired'}
names=dict(L='Luther',G='Gustavus Adolphus',O='Oliver Cromwell',C='Calvin')
for i,r in enumerate(rec):
    meta=items[r['entry']]
    p=r['order']
    assert set(p)==set(names) and len(p)==4
    r['date']=meta['date']
    r['who_opposes_luther']=names[p[(p.index('L')+2)%4]] if r['layout']in geometric else ''
    r['luther_opposite_calvin']=int(r['who_opposes_luther']=='Calvin') if r['who_opposes_luther'] else ''
    r['image']=meta['pages'][int(r['page'])-1]
    if r['reuse']:
        ref=[s for s in rec if s['entry']==r['reuse'] and s['order']==p]
        assert ref
def tally(rr):return Counter(r['who_opposes_luther']or 'not applicable' for r in rr)
print('All appearances',tally(rec))
print('Without reprints',tally([r for r in rec if not r['reuse']]))
print('Without ring, paired rows or reprints',tally([r for r in rec if r['layout'] in ('cross','corners','sides') and not r['reuse']]))
print('All new crosses',tally([r for r in rec if r['layout'] in ('cross','sides') and not r['reuse']]))
print('Calvin separately', [i for i,s in members.items()if 'Calvin' in s and i not in complete])
print('Gustavus separately', [i for i,s in members.items()if 'Gustavus Adolphus' in s and i not in complete])
print('All other groups of two', [(i,sorted(s.intersection(four))) for i,s in members.items()if len(s.intersection(four))==2])
print('Notices including any two with the same exact set of dates')
m={i:frozenset(k for k,s in members.items() if i in s)for i in set.union(*members.values())}
print([(k,t,len(v)) for k,v in m.items() if len(v)>2 for t,w in m.items()if k<t and w==v])
save('four.csv',rec)
def chart():
    w,h=1194,834
    el=[f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="fourTitle fourDesc">',
        '<title id="fourTitle">Forty appearances of the Four</title>',
        '<desc id="fourDesc">Luther and Calvin most often face each other on a cross. Corners and lists vary. Five arrangements occur inside a reprint or a photograph.</desc>',
        f'<rect width="{w}" height="{h}" fill="#f5f4ee"/>']
    ink='#16313c';muted='#4c626f';light='#cedad8'
    def text(x,y,t,size=16,c=ink,b=500,a="middle"):
        el.append(f'<text text-anchor="{a}" x="{x}" y="{y}" font-family="Arial, sans-serif" fill="{c}" font-weight="{b}" font-size="{size}">{escape(str(t))}</text>')
    def dot(x,y,k,rad=14):
        el.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{"#106475" if k in "LC" else "#983c27"}"/>')
        text(x,y+5.2,k,15,'#fff',700)
    for k,x in zip('LCGO',[44,240,451,775]):
        dot(x,34,k);text(x+23,40,names[k],18,ink,600,'start')
    text(1164,40,'↺  Reused page',16,muted,500,'end')
    for j in range(6):
        y=68+143*j
        el.append(f'<path d="M24 {y} H1170" stroke="{light}"/>')
    for i,r in enumerate(rec):
        row,col=divmod(i,8)
        x=94+143.5*col;y=148+143*row
        k=r['layout']
        title=date.fromisoformat(r['date']).strftime('%b %Y')+(' ↺' if r['reuse'] else '')
        el.append(f'<a href="{escape(r["image"])}" target="_blank" rel="noopener"><title>{escape(r["note"])}</title><rect x="{x-70}" y="{y-79}" width="140" height="142" fill="transparent"/>')
        text(x,y-54,title,16,ink,650)
        if k in ('cross','sides','ring'):
            coords=[(0,-28),(30,0),(0,28),(-30,0)]
            if k!='ring':el.append(f'<path d="M{x-29} {y}h58 M{x} {y-28}v56" stroke="#a8b8b9" stroke-width="2"/>')
            else:el.append(f'<circle cx="{x}" cy="{y}" r="29" stroke="#a8b8b9" fill="none" stroke-width="2"/>')
        elif k in ('corners','paired'):
            coords=[(-24,-21),(24,-21),(24,21),(-24,21)]
            if k=='corners':el.append(f'<rect x="{x-24}" y="{y-21}" width="48" height="42" stroke="#a8b8b9" fill="none" stroke-width="2"/>')
        elif k=='columns':
            coords=[(-22,20),(-22,-20),(22,-20),(22,20)]
        else:coords=[(-46,0),(-15,0),(15,0),(46,0)]
        for (u,v),tag in zip(coords,r['order']):dot(x+u,y+v,tag,13.5)
        text(x,y+58,{'list':'list','text':'in text','paired':'two pairs','columns':'columns','row':'row'}.get(k,k),13,muted)
        el.append('</a>')
    text(27,812,'Read clockwise from the top or upper left for shapes, in print order for lists. Color distinguishes the two pairs.',16,muted,500,'start')
    el.append('</svg>')
    Path('figures/four.svg').write_text('\n'.join(el))
if __name__=='__main__':chart()
