"""Put the 1993 and 2015 events into comparable new layouts. No source images."""
from check_hasse import march, may, dec, d, redundant, past, tests
from pathlib import Path
from xml.sax.saxutils import escape
from math import dist
tests()
ink='#162f3b'
land='#f6f4ed'
blue='#105967'
red='#b03f23'
slate='#506672'
fig=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="506" viewBox="0 0 1100 506" role="img" aria-labelledby="orderingTitle orderingDesc">',
     '<title id="orderingTitle">Which lines carry new information?</title>',
     '<desc id="orderingDesc">March’s arrow from 11 to 42 and the time line from 11 to 12 can be inferred from paths through 41. In May both are gone. In December 2015 a shortcut goes from 2004 to 2013 even though the path through 2014 already provides that relation.</desc>',
     f'<rect width="1100" height="506" fill="{land}"/>',
     f'<defs><marker id="inorder" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{blue}"/></marker><marker id="inferredOrder" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{red}"/></marker></defs>']
def label(x,y,text,size=18,colour=ink,weight=500,anchor='middle'):
    fig.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" fill="{colour}" font-weight="{weight}" text-anchor="{anchor}">{escape(text)}</text>')
def path(x,y,u,v,stroke=slate,width=2.5,dash='',arrow=False):
    arr='marker-end="url(#inferredOrder)"' if arrow and dash else 'marker-end="url(#inorder)"' if arrow else ''
    fig.append(f'<path d="M{x} {y} L{u} {v}" stroke="{stroke}" stroke-width="{width}" stroke-dasharray="{dash or "none"}" fill="none" stroke-linecap="round" {arr}/>')
def dot(x,y,r,stroke,fill,w=0):
    fig.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{stroke}" fill="{fill}" stroke-width="{w}"/>')
path(372,25,372,478,'#cbd4d2',1.2)
path(703,25,703,478,'#cbd4d2',1.2)
for x,h,sub,foot,bot in [
 (187,'March 1993','Read each row to the right.','Two links repeat an order','the other paths already give.'),
 (537,'May 1993','Read up from 11.','Both links disappear.','All 16 comparisons survive.'),
 (902,'December 2015','Read up from February 1988.','The dashed link skips 2014.','It adds no new comparison.')]:
    label(x,40,h,23,ink,700)
    label(x,70,sub,17,slate)
    label(x,441,foot,18,ink,600)
    label(x,468,bot,17,slate)
p={'11':(72,125),'12':(248,125),'21':(263,201),'22':(336,201),'31':(153,280),'41':(127,365),'42':(278,365)}
q={'11':(514,380),'41':(514,312),'31':(514,246),'21':(514,180),'22':(514,114),'12':(423,180),'42':(638,239)}
r={d[k]:z for k,z in zip('ABCDEFG',[(777,387),(777,270),(777,152),(901,340),(1027,292),(1027,196),(1027,100)])}
for n,y in enumerate([125,201,280,365]):
    label(24,y+5,'P'+str(n+1),15,slate)
    path(44,y,351,y,'#cad3d2',1.8)
for l,nodes in [(march,p),(may,q),(dec,r)]:
    for a,b in l:
        x,y=nodes[a]
        u,v=nodes[b]
        s=(a,b) in redundant(l)
        end=17.5/dist(nodes[a],nodes[b]) if l==march else 0
        path(x,y,u+(x-u)*end,v+(y-v)*end,red if s else blue,2.9 if s else 2.3,'5 6' if s else '',l==march)
    for k,(x,y) in nodes.items():
        if l==dec:
            fig.append(f'<rect x="{x-53}" y="{y-18}" width="106" height="36" rx="9" stroke="{blue}" stroke-width="1.9" fill="{land}"/>')
            label(x,y+5.5,k,18,ink,600)
        else:
            dot(x,y,16.5,blue,blue if k in past else land,2)
            label(x,y+5.6,k,16.5,'white' if k in past else blue,600)
fig.append('</svg>')
Path('figures').mkdir(exist_ok=True)
Path('figures/order.svg').write_text('\n'.join(fig))
