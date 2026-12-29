"""Redraw June's graph independently in the standard Petersen layout."""
from pathlib import Path
from math import sin,cos,pi
from check_graph import petersen,spokes
from xml.sax.saxutils import escape
ink='#162f3b'
land='#f6f4ed'
blue='#105967'
red='#be4122'
slate='#506672'
colors=['#155593','#ac421d','#237757','#813682']
fig=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="478" viewBox="0 0 1100 478" role="img" aria-labelledby="graphTitle graphDesc">',
     '<title id="graphTitle">How the June 2025 figure works</title>',
     '<desc id="graphDesc">The blue cycle goes in numerical order, the red in steps of two. Four colours suffice for all edges when same numbers connect. The tiny dashed link between the two ones is the edge Dominus explains in the source text.</desc>',
     f'<rect width="1100" height="478" fill="{land}"/>']
def label(x,y,text,size=18,colour=ink,weight=500,anchor='middle'):
    fig.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" fill="{colour}" font-weight="{weight}" text-anchor="{anchor}">{escape(text)}</text>')
def path(d,stroke=slate,width=2.5,dash=''):
    fig.append(f'<path d="{d}" stroke="{stroke}" stroke-width="{width}" stroke-dasharray="{dash or "none"}" fill="none" stroke-linecap="round"/>')
def dot(x,y,r,stroke,fill,w=0):
    fig.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{stroke}" fill="{fill}" stroke-width="{w}"/>')
def line(x,y,u,v,*args):
    path(f'M {x} {y} L {u} {v}',*args)
def pent(x,y):
    return {p+str(n+1):(x+r*sin(n*pi*.4),y-r*cos(n*pi*.4)) for n in range(5) for p,r in (('B',151),('R',75))}
layout={'B1':(204,195),'R1':(157,232),'B2':(187,374),'B3':(266,303),'B4':(108,146),'B5':(187,76),
        'R2':(108,303),'R3':(334,225),'R4':(40,225),'R5':(266,146)}
sample=[1,2,1,2,3,1,2,1,2,3,2,3,3,4,4]
for n in set(sum(petersen,())):
    assert len(set(k for e,k in zip(petersen,sample) if n in e))==3
for x in [367,733]:
    line(x,21,x,450,'#cdd6d5',1.5)
for index,(x,pts,title,sub) in enumerate([
   (184,layout,'01   Two circuits','The two 1s are pulled apart.'),
   (550,pent(550,234),'02   Same numbers paired','Outer pentagon, inner star.'),
   (916,pent(916,234),'03   One valid coloring','Each junction has three colors.')]):
    label(x,38,title,22,ink,700)
    for j,(a,b) in enumerate(petersen):
        col=blue if j<5 else red if j<10 else '#78888e'
        if index==2:col=colors[sample[j]-1]
        x1,y1=pts[a]
        x2,y2=pts[b]
        if not index and (a,b)==('R5','R2'):
            path(f'M {x1} {y1} Q 90 147 {x2} {y2}',col,2.9,'2 5')
        elif not index and (a,b)==('B3','B4'):
            path(f'M {x1} {y1} Q 119 324 {x2} {y2}',col,2.9)
        else:
            line(x1,y1,x2,y2,col,5.3 if index==2 else 3,'3 5' if index==0 and j==10 else '')
        if index==2:
            t=.66 if 5<=j<10 else .5
            if 5<=j<10:t=.5
            xx=x1*(1-t)+t*x2
            yy=y1*(1-t)+t*y2
            dot(xx,yy,10,land,col,1)
            label(xx,yy+4.7,str(sample[j]),13,'white',700)
    for k,(u,v) in pts.items():
        if index==2:
            dot(u,v,6.8,land,ink,1.2)
        else:
            dot(u,v,15,land,blue if k[0]=='B' else red,2)
            label(u,v+6,k[1],17,'white',700)
    label(x,424,sub,17,slate)
    if index==0:label(x,451,'Gray dashes restore edge 15.',16,slate)
    if index==1:label(x,451,'Five matching edges in gray.',16,slate)
    if index==2:label(x,451,'The numbers on edges are colors.',16,slate)
fig.append('</svg>')
Path('figures').mkdir(exist_ok=True)
Path('figures/graph.svg').write_text('\n'.join(fig))
