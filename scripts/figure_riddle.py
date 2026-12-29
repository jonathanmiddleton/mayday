"""A flat view of both sides of the 2023 icosahedron, with one fixed rim."""
from pathlib import Path
import math
from check_riddle import edges,dots
paper='#f7f5ee'
ink='#193943'
red='#bb3329'
blue='#1654a0'
yellow='#f6c64d'
tones={'R':red,'B':blue,'Y':yellow}
art=['<svg xmlns="http://www.w3.org/2000/svg" id="riddle23" role="img" aria-labelledby="rt rd" width="1120" height="514" viewBox="0 0 1120 514">',
'<title id="rt">The two possible reverse sides of the June 2023 riddle under the minimum rule</title>',
'<desc id="rd">Each view fixes the same six outside points. The front as in the ad has one yellow pair G and I touching. The two optimum reverse views have two matching pairs each. Dark double strokes show same color joins.</desc>',
f'<rect width="1120" height="514" fill="{paper}"/>']
def txt(x,y,w,size,color=ink,weight=500,extra=''):
    art.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" font-family="Arial,sans-serif" text-anchor="middle" font-weight="{weight}" font-size="{size}" {extra}>{w}</text>')
def line(a,b,color,width,extra=''):
    art.append(f'<line x1="{a[0]:.2f}" y1="{a[1]:.2f}" x2="{b[0]:.2f}" y2="{b[1]:.2f}" stroke="{color}" stroke-width="{width}" {extra}/>')
def pt(cx,cy,scale,angle):
    u=math.radians(angle)
    return cx+scale*math.cos(u),cy+scale*math.sin(u)
def draw(k,title,cs,footer):
    cx=190+370*k
    txt(cx,36,title,22,weight=700)
    cy=222
    coords=[pt(cx,cy,142,(-120+60*i)) for i in range(6)]
    coords.extend(pt(cx,cy,70,-120+120*i) for i in range(3))
    coords.extend(pt(cx,cy,70,60+120*i) for i in range(3))
    ids=list(range(6))+([9,10,11] if k else [6,7,8])
    for i,j in edges:
        if i not in ids or j not in ids:continue
        same=(cs[i]==cs[j])
        extra=f'data-line="{i}{j}"' if not k else ''
        line(coords[i],coords[j],ink if same else '#899b9b',8 if same else 2.1,extra)
        if same or not k:
            attrs=f'data-middle="{i}{j}"' if not k else ''
            line(coords[i],coords[j],paper,2.6 if same else 0,attrs)
    for i in ids:
        x,y=coords[i]
        extra=f'data-dot="{i}"' if not k else ''
        art.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" stroke="{ink}" stroke-width="1.6" r="17.8" fill="{tones[cs[i]]}" {extra}/>')
        txt(x,y+6,dots[i],18,ink if cs[i]=='Y' else 'white',700,f'data-letter="{i}"' if not k else '')
    txt(cx,412,footer,18,weight=700,extra='data-first-foot="1"' if not k else '')
    if k:line((cx-185,20),(cx-185,425),'#cbd4cd',1.5)
draw(0,'Printed face','RBYBRBYRY','G–I')
draw(1,'Behind it · 1','RBYBRBYRYBYR','A–L   ·   D–J')
draw(2,'Behind it · 2','RBYBRBYRYRYB','B–L   ·   E–J')
line((34,445),(1086,445),'#cbd4cd',1.5)
for i,(c,t) in enumerate([(red,'Red'),(yellow,'Yellow'),(blue,'Blue')]):
    x=118+154*i
    art.append(f'<circle cx="{x}" cy="479" r="10" fill="{c}" stroke="{ink}" stroke-width="1.3"/>')
    txt(x+53,485,t,17)
line((621,476),(678,476),ink,2.6)
line((621,482),(678,482),ink,2.6)
txt(859,485,'A line joining dots of the same color',18)
art.append('</svg>')
Path('figures').mkdir(exist_ok=True)
Path('figures/riddle.svg').write_text('\n'.join(art))
