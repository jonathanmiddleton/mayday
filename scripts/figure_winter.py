"""Draw the result of the enumeration, including the other six-clue solution for the interactive report."""
from check_winter import check, clues
from pathlib import Path
from xml.sax.saxutils import escape

m,other,_,_,counts,_=check()
ink='#152f3c'; slate='#4b646f'; blue='#125c68'; clay='#a43a22'
f=['<svg id="winter12" xmlns="http://www.w3.org/2000/svg" width="1080" height="630" viewBox="0 0 1080 630" role="img" aria-labelledby="wintertitle winterdesc">',
'<title id="wintertitle">Seven interior clues pick out one square</title>',
'<desc id="winterdesc">The first six clues marked in dark blue allow two squares. The seventh, 41 at row three, column three, selects the one shown here. Its pale green border matches the December 1999 advertisement.</desc>',
'<rect width="1080" height="630" fill="#f6f4ed"/>']
def txt(x,y,s,sz=18,w=400,fg=ink,align='middle',attrs=''):
    f.append(f'<text x="{x}" y="{y}" text-anchor="{align}" fill="{fg}" font-family="Arial, sans-serif" font-size="{sz}" font-weight="{w}" {attrs}>{escape(str(s))}</text>')
def line(x,y,x2,y2,col='#abbdbe',lw=1):
    f.append(f'<path stroke="{col}" stroke-width="{lw}" d="M {x} {y} L{x2} {y2}"/>')
def box(x,y,w,h,color):
    f.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')
txt(27,44,'The completed square',25,700,ink,'start','data-caption="winter"')
co={(i-1,j-1) for i,j,v in clues}
for i,row in enumerate(m):
    for j,v in enumerate(row):
        edge=i in (0,11) or j in (0,11)
        given=(i,j) in co
        color=clay if (i,j)==(2,2) else blue if given else '#d8e9e6' if edge else '#fffffb'
        x,y=28+42*j,71+i*42
        box(x,y,42,42,color)
        txt(x+21,y+27,v,18,700 if edge or given else 400,'#fff' if given else blue if edge else ink,
          attrs=f'data-winter-cell="{i+1}-{j+1}" data-match="{v}" data-other="{other[i][j]}"')
for i in range(13):
    v=ink if i in (0,12) else '#b6c4c3'
    line(28,71+i*42,532,71+i*42,v)
    line(28+i*42,71,28+i*42,575,v)
txt(28,609,'Pale border',17,700,blue,'start')
txt(133,609,'All 44 values printed in December 1999',17,400,slate,'start')
txt(578,44,'How many possibilities remain?',25,700,ink,'start')
for x,align,title in [(580,'start','Row'),(652,'start','Column'),(796,'end','Value'),(1044,'end','Squares')]:
    txt(x,94,title,17,700,slate,align)
line(578,108,1048,108,ink,1.5)
for k,n in enumerate(counts):
    y=143+k*47
    color=(blue if k else slate) if k<7 else clay
    if k:
        r,c,v=clues[k-1]
        txt(583,y,r,19,400,ink,'start')
        txt(681,y,c,19,400,ink)
        box(745,y-25,54,33,color)
        txt(772,y,v,19,700,'white')
    else:txt(581,y,'No clues',18,400,slate,'start')
    txt(1045,y,f'{n:,}',20,700 if k>=6 else 400,color,'end')
    line(578,y+12,1048,y+12)
txt(579,533,'Six clues allow two squares.',20,700,blue,'start')
txt(579,566,'The seventh position would read 22 or 41.',18,400,ink,'start')
txt(579,599,'The December 2001 page prints 41.',18,700,clay,'start')
f.append('</svg>')
Path('figures').mkdir(exist_ok=True)
Path('figures/winter.svg').write_text('\n'.join(f))
