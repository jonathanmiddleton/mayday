"""Draw a new diagram of the four rings. Optionally animate by changing the
azimuth with the slider in the HTML edition. It always shows the same graph."""
from check_icosahedron import model, alphabet, people
from pathlib import Path
from math import pi,sin,cos,sqrt
from itertools import combinations
import json
from xml.sax.saxutils import escape
ink='#162f3b';land='#f6f4ed';slate='#506672'
colors=['#075865','#a03e22','#4a539a','#256446']
P,adj=model()
R=198;O=(249,233);az=-.18;el=.245
points=[]
fig=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="481" viewBox="0 0 1100 481" role="img" aria-labelledby="icoTitle icoDesc" id="may93solid">',
     '<title id="icoTitle">The four rings of the May 1993 sphere</title>',
     '<desc id="icoDesc">A regular icosahedron viewed almost edge on has four levels of three vertices each. Each group is shown on a separate ring. I and J have no vertices.</desc>',
     f'<rect width="1100" height="481" fill="{land}"/>']
def label(x,y,text,size=18,colour=ink,weight=500,anchor='middle'):
    fig.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" fill="{colour}" font-weight="{weight}" text-anchor="{anchor}">{escape(text)}</text>')
def path(x,y,u,v,stroke=slate,width=2,dash='none',extra=''):
    fig.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{stroke}" stroke-width="{width}" stroke-dasharray="{dash}" fill="none" stroke-linecap="round" {extra}/>')
def dot(x,y,r,stroke,fill,w=0):
    fig.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{stroke}" fill="{fill}" stroke-width="{w}"/>')
dot(*O,R,'#b7c6c6','#fcfbf7',1.6)
for k,z in enumerate(P[::3,2]):
    w=R*sqrt(1-z*z)
    c=O[1]-R*cos(el)*z
    fig.append(f'<ellipse cx="{O[0]}" cy="{c:.1f}" rx="{w:.1f}" ry="{w*sin(el):.1f}" stroke="{colors[k]}" stroke-width="2.2" opacity=".67" fill="none" />')
for x,y,z in P:
    u=x*cos(az)+y*sin(az);v=y*cos(az)-x*sin(az)
    points.append([round(O[0]+R*u,1),round(O[1]+R*(v*sin(el)-z*cos(el)),1),v*cos(el)+z*sin(el)])
for i,j in combinations(range(12),2):
    if not adj[i,j]:continue
    x,y,v=points[i];u,w,t=points[j];back=v+t<0
    path(x,y,u,w,'#9cadad' if back else '#304752',1.9 if back else 2.35,'4 5' if back else 'none',
         f'data-pair="{i},{j}"')
for i,(x,y,v) in enumerate(points):
    fig.append(f'<g transform="translate({x},{y})" data-letter="{i}" data-vector="{",".join(str(round(c,8))for c in P[i])}">')
    dot(0,0,15,'white',colors[i//3],2)
    label(0,6,alphabet[i],17,'white',700)
    fig.append('</g>')
label(O[0],462,'The same 30 edges on a regular solid',17,slate)
path(491,26,491,453,'#c8d2d0',1.2)
label(534,57,'Four rings, twelve vertices',25,ink,700,'start')
label(534,86,'Starting at the upper face and moving down',17,slate,500,'start')
for k,names in enumerate([['Flacius','Owsley','Winthrop'],['Gerhard','Farragut','Schrödinger'],
                          ['Bradwardine','Kitchener','Melanchthon'],['Albrecht','Kurtz','Latimer + Ridley']]):
    y=140+71*k
    path(534,y+31,1068,y+31,'#c8d2d0',1.05)
    for j,name in enumerate(names):
        x=[548,730,887][j]
        dot(x,y,13,'white',colors[k],0)
        label(x,y+5.7,alphabet[3*k+j],16,'white',700)
        label(x+19,y+6,name,17.8,ink,500,'start')
label(534,416,'Two letters in the triangles have no vertex',17,slate,500,'start')
label(534,448,'I  ·  Chemnitz',19,ink,700,'start')
label(727,448,'J  ·  Captain Morgan',19,ink,700,'start')
fig.append('</svg>')
out=Path('figures')
out.mkdir(exist_ok=True)
(out/'icosahedron.svg').write_text('\n'.join(fig))
