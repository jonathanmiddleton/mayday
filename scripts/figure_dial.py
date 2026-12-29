"""Sun declination and MST on the Tucson dial. Regenerate after check_dial."""
from pathlib import Path
from check_dial import *
from xml.sax.saxutils import escape
ink,land,teal,red,slate,tan='#162f3b','#f6f4ed','#105967','#b03f23','#506672','#b0c4c1'
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 644" role="img" aria-labelledby="sunT sunD" width="1100" height="644">',
     '<title id="sunT">Reading the Tucson sundial</title><desc id="sunD">A mark on the eleven to twelve interval intersects the noon loop in February. The same shadow appears at 11.30 in October. Both are close to the measured shadow. December 7 is too far north.</desc>',
     f'<rect width="1100" height="644" fill="{land}"/>']
def label(x,y,text,sz=18,c=ink,w=500,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{sz}" fill="{c}" font-weight="{w}" text-anchor="{anchor}">{escape(text)}</text>')
def circle(x,y,r,c,edge='none',w=0):
    svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{edge}" stroke-width="{w}"/>')
def line(points,c,w=2,dash='none'):
    a=' '.join(f'{x:.1f},{y:.1f}'for x,y in points)
    svg.append(f'<polyline points="{a}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
label(36,48,'The same shadow, twice a year',28,ink,700)
label(1063,46,'FLANDRAU   /   TUCSON',17,teal,700,'end')
line([(36,72),(1064,72)],tan,1.3)
M=np.loadtxt('evidence/dial-matrix.csv',delimiter=',')
p=trans(np.linalg.inv(M),2*(np.array([730.41,281.67])-[296.75,217.75]))[0]
def xy(a):return [405+575*a[0],1000-575*a[1]]
line([(40,425),(626,425)],tan,1.6)
label(40,452,'Equinox',16,slate)
for hr in [10,11,11.5,12,13,14]:
    curve=loop(hr)
    pts=[xy(a) for a in curve]
    c=teal if hr==12 else red if hr==11.5 else slate
    line(pts+[pts[0]],c,2.5 if hr in (11.5,12) else 1.5, '6 4' if hr==11.5 else 'none')
    x,y=xy(curve[354])
    label(x,y-16,'11:30' if hr==11.5 else str(hr),17,c,700,'middle')
x,y=xy(p)
circle(x,y,11,'none',ink,1.5);circle(x,y,5,ink,'white',1)
line([(x+9,y-6),(545,208),(642,208)],ink,1.5)
line([(659,112),(659,538)],tan,1.5)
label(688,137,'One mark on the wire',23,ink,700)
label(688,173,'The black dot is the measured',19)
label(688,198,'position of the bead’s shadow.',19)
label(688,223,'Read it where two curves meet.',19)
for i,(s,l,c) in enumerate([('Late February','About noon, MST',teal),('Mid-October','About 11:30 a.m., MST',red)]):
    y=295+i*100
    line([(690,y-7),(739,y-7)],c,3,'7 4' if i else 'none')
    label(756,y,s,22,c,700)
    label(756,y+30,l,19,ink)
label(688,485,'The dashed curve is calculated.',19,slate)
label(688,512,'Whole hours are engraved.',19,slate)
line([(36,579),(1064,579)],tan,1.3)
label(36,615,'View from above. The photograph alone gives neither a season nor a year.',19,slate)
svg.append('</svg>')
Path('figures/dial.svg').write_text('\n'.join(svg))
