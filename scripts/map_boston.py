"""Draw a scaled explanatory map from surveyed public features. Run from project root.
Geometry © OpenStreetMap contributors (ODbL). The line and notes are analytical additions.
"""
from check_boston import *
from xml.sax.saxutils import escape
def paths(edges):
    edges=[list(t) for t in edges]
    rings=[]
    while edges:
        cur=edges.pop()
        while cur[0]!=cur[-1]:
            for i,e in enumerate(edges):
                if cur[-1]==e[0]:cur+=edges.pop(i)[1:];break
                if cur[-1]==e[-1]:cur+=edges.pop(i)[-2::-1];break
            else:raise ValueError('unclosed loop')
        rings.append(cur)
    return rings
def river():
    p=Path('.research/ext/charles.json')
    if p.exists():data=json.loads(p.read_bytes())['elements']
    else:data=fetch('charles',4129875,'relation')
    rel=next(e for e in data if e['type']=='relation' and e['id']==4129875)
    nodes={x['id']:(x['lat'],x['lon']) for x in data if x['type']=='node'}
    ways={x['id']:x['nodes'] for x in data if x['type']=='way'}
    for role in ['outer','inner']:
        for ring in paths([ways[m['ref']] for m in rel['members'] if m['role']==role]):
            yield [nodes[n] for n in ring]
def run():
    ways=read()
    _,start,az,length=next(getlines(ways))
    sx,sy,scale=994,189,.39
    def xy(p):
        east,north=signed(start,p,0)
        return (sx+scale*east,sy-scale*north)
    def linept(d):
        t=g.Direct(*start,az,d)
        return xy((t['lat2'],t['lon2']))
    ink='#162f3b'; land='#f6f4ed';blue='#105967';red='#be4122';slate='#536871';rivercol='#cae3e6'
    a=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="362" viewBox="0 0 1100 362" role="img" aria-labelledby="bosTitle bosDesc">',
       '<title id="bosTitle">Pinckney Street points to MIT</title>',
       '<desc id="bosDesc">A straight line extended west across the Charles River encounters a sailing pavilion, Building 2 of the MIT mathematics department and Buildings 3 and 5. In the opposite direction it crosses the Massachusetts State House.</desc>',
       f'<rect width="1100" height="362" fill="{land}"/>']
    add=a.append
    def path(p):return 'M'+'L'.join(f'{x:.2f},{y:.2f}' for x,y in p)
    def line(p,c=ink,w=1.7,extra=''):add(f'<path d="{path(p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')
    def label(x,y,s,color=ink,size=21,weight=500,anchor='start',font='Arial, sans-serif',space=0):
        add(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" font-family="{font}" text-anchor="{anchor}" letter-spacing="{space}">{escape(s)}</text>')
    def dot(x,y,c=red,r=4.7):add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}"/>')
    add('<path d="'+' '.join(path([xy(p) for p in b])+'Z' for b in river())+f'" fill="{rivercol}" stroke="#95c5c9" stroke-width="1.2" fill-rule="evenodd"/>')
    for id,(b,lab,ver) in ways.items():
        if id in [8647351,380662085,29725638]:continue
        main=id in [32517707,29718019]
        add(f'<path d="{path([xy(p) for p in b])}Z" fill="{blue if main else "#caccc8"}" stroke="{blue if main else "#959f9e"}" stroke-width="1.2"><title>{escape(lab)}</title></path>')
    street=[xy(p) for p in ways[8647351][0]+ways[380662085][0]]
    line(street,ink,10)
    line([linept(-162),linept(2430)],'#ffffff',5.5)
    line([linept(-162),linept(2430)],red,3.25,'stroke-dasharray="11 7"')
    line(street,red,3.3)
    for d in (1020,1630,2350):
        x,y=linept(d)
        add(f'<path d="M{x-8},{y} l16,-8 l-4,8 l4,8 Z" fill="{red}"/>')
    for d in [0,length,2050]:dot(*linept(d),red,5)
    label(32,36,'CAMBRIDGE',slate,16,700,space=2.2)
    label(1068,36,'BOSTON',slate,16,700,'end',space=2.2)
    label(594,114,'Charles River',blue,28,400,'middle','Georgia, serif')
    label(594,142,'269.26°  ·  westbound',blue,17,500,'middle')
    label(222,82,'MIT Building 2',blue,23,700)
    label(222,106,'Mathematics',ink,18)
    line([(216,114),(204,139),(201,185)],blue)
    label(1029,90,'State House',ink,23,700,'end')
    line([(1003,100),(1025,127),(1037,166)],ink)
    label(872,172,'Pinckney Street',ink,19,700,'middle')
    label(347,269,'Sailing pavilion',slate,18)
    x,y=linept(1848);line([(x,y+4),(x+21,240),(338,263)],slate)
    label(223,280,'2.03 km',red,24,700,'middle')
    label(223,302,'from the east end',ink,17,500,'middle')
    x,y=linept(2050);line([(x,y+10),(x+14,255)],red)
    label(862,238,'595 m along the street',ink,17,500,'middle')
    line([(sx-scale*length,208),(sx-scale*length,215),(sx,215),(sx,208)],slate,1.2)
    line([(42,71),(42,84),(42+scale*250,84),(42+scale*250,71)],ink,2.2)
    label(42+scale*125,74,'250 m',ink,15,600,'middle')
    label(1074,343,'North up   /   Selected buildings   /   © OpenStreetMap contributors, ODbL',slate,15,500,'end')
    add('</svg>')
    Path('figures').mkdir(exist_ok=True)
    Path('figures/boston.svg').write_text('\n'.join(a))
if __name__=='__main__':run()
