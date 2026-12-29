"""Diagram the scan registration tested in check_piers.py. Run at repo root."""
from pathlib import Path
import math
from check_piers import evaluate, project

b, edges, tri, sites, buildings = evaluate()
ink = '#153936'
quiet = '#465c5c'
sea = '#14685f'
red = '#b33020'
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 706" role="img" aria-labelledby="title desc">',
       '<title id="title">Where does the line cross California Street?</title>',
       '<desc id="desc">A street map on the left locates the triangle. On the right the line touches eight buildings, including the one at number 240. The point in 2002 falls on the line only when interpreted on an older datum.</desc>',
       '<rect width="1160" height="706" fill="#faf8f1"/>',
       '<g font-family="system-ui, sans-serif" fill="'+ink+'">']
add = out.append


def text(x, y, words, size=17, weight=450, color=ink, align='start', angle=0):
    add(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" font-weight="{weight}" fill="{color}" transform="rotate({angle} {x} {y})">{words}</text>')


def path(pts, color, width=1.6, fill='none', close=False, dash='', alpha=1):
    d = 'M' + ' '.join(f'{x:.2f},{y:.2f}' for x,y in pts) + (' Z' if close else '')
    if dash:
        dash = f'stroke-dasharray="{dash}"'
    add(f'<path d="{d}" stroke="{color}" stroke-width="{width}" {dash} fill="{fill}" opacity="{alpha}"/>')


text(34, 48, 'A triangle on the way to the ferry', 34, 690)
text(35, 82, 'July 2000  /  Letter 3     ·     San Francisco', 19, 500, quiet)
path([(35,106),(1124,106)], '#cbd2c8')
text(35, 148, 'The triangle', 24, 680)
text(577, 148, 'The crossing, enlarged', 24, 680)


def small(x, y):
    return 0.827*x-29, 0.827*y+72


def large(x, y):
    return 6.55*(x-445)+574, 6.55*(y-255)+186


def disk(x, y, r, color, edge=ink):
    add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" stroke="{edge}" stroke-width="1.8" fill="{color}"/>')


# Diagram of select streets. The only landmarks with metric readings are the
# numbered targets and the surveyed triangle, treated separately below.
for x in [147,199,251,303,357,411,450,488,528,564]:
    path([small(x-17,178),small(x+11,min(530,700-x*.64))],'#cad0c9')
for x,y in [(97,345),(95,383),(103,424),(98,465),(110,501),(106,541)]:
    path([small(x,y),small(min(547,960-y*1.19),y-(min(547,960-y*1.19)-x)*.12)],'#cad0c9')
path([small(93,345),small(567,284)],quiet,1.7)
path([small(263,593),small(658,205)],'#98aaa8',3.4)
path([small(570,132),small(645,220),small(691,295)],'#86acb4',7)
path([small(*p) for p in list(tri.exterior.coords)[:-1]],red,3,'#c33b2514',True)
for p in list(tri.exterior.coords)[:-1]:
    disk(*small(*p),4.5,'#fbecbd',red)
text(33,436,'Sutter',16,580)
text(33,457,'Street',16,580)
text(43,533,'Union Square',16,580)
text(305,194,'Ferry Building',16,580)
text(97,326,'California Street',15,550,quiet,angle=-6.9)
text(300,485,'Market Street',15,550,quiet,angle=-44)
text(286,577,'Selected streets, schematic',15,480,quiet,'middle')
path([small(445,255),small(529,255),small(529,329),small(445,329)],sea,2,'none',True)
path([small(529,255), (558,185)],sea,1.2,dash='4 4')
path([small(529,329), (558,574)],sea,1.2,dash='4 4')

# Local enlargement. Preserve scale and angle in scan coordinates.
add('<clipPath id="detail"><rect x="575" y="183" width="548" height="391"/></clipPath>')
add('<g clip-path="url(#detail)">')
add('<rect x="575" y="183" width="548" height="391" fill="#eef0e8"/>')
for r in buildings:
    pts = [large(*project(b, p)) for p in r['polygon']]
    tone = '#b5d4cb' if r['numbers'].startswith('240') else '#d6dcd4'
    path(pts, '#70867f', 1.25, tone, True)
for a,c,half,n in edges[:2]:
    seg = [large(x, a*x+c) for x in [444,532]]
    path(seg,red,half*2*6.55,alpha=.18)
    path(seg,red,1.9)
path([large(445,298.8), large(528,288.7)],'#677c78',1.8)
path([large(483,253),large(493.5,338)],'#677c78',1.8)
add('</g>')
text(676,469,'California St',15,610,quiet,angle=-6.9)
text(881,553,'Front',14,620,quiet,angle=-98)
for x,y,n in [(603,332,'260'),(727,310,'220'),(918,342,'150'),(1010,221,'100'),(770,536,'201'),(1001,542,'101')]:
    text(x,y,n,14,550,quiet)

def spot(name, n, dx, dy, label):
    x,y = large(*project(b,sites[name]))
    disk(x,y,6.3,'#fff',ink)
    px,py = x+dx, y+dy
    path([(x,y),(px,py)],ink,1.5)
    disk(px,py,12,ink)
    text(px,py+5,n,14,680,'white','middle')
    text(px+18,py+6,label,16,650)

spot('May_2002_WGS84','1',-3,-82,'As printed')
spot('May_2002_NAD27, EPSG 8593','2',-82,-157,'2002 on NAD27')
spot('May_2003_Tadich','3',-83,131,'240 California')
path([(35,600),(1124,600)], '#cbd2c8')
text(35,635,'The red band is about eight scan pixels across. It touches eight of the ten numbered buildings shown.',19,570)
text(35,675,'Street positions from US Census TIGER/Line. Building outlines and restaurant pin © OpenStreetMap contributors (ODbL).',15,450,quiet)
add('</g></svg>')
Path('figures/ferry.svg').write_text('\n'.join(out)+'\n')
