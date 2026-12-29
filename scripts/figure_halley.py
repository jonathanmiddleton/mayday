"""Original diagnostic plot of star fit and excluded ephemeris measurements."""
import csv,math
from pathlib import Path
from xml.sax.saxutils import escape
from check_halley import fit,stars,project
import numpy as np
data=list(csv.DictReader(open('evidence/halley.csv')))
hip=stars()
p,r=fit(hip)
ink,land,teal,red,slate,tan='#162f3b','#f6f4ed','#105967','#b03f23','#506672','#b0c4c1'
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 704" role="img" aria-labelledby="cometT cometD" width="1100" height="704">',
     '<title id="cometT">A sky for forty degrees north</title><desc id="cometD">A reconstruction from 21 fixed stars checks the printed marks for the Moon, planets, comet and horizon against calculations. The six predicted lunar positions lie close to the six observed circles.</desc>',
     f'<rect width="1100" height="704" fill="{land}"/>']
def label(x,y,text,sz=18,c=ink,w=500,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{sz}" fill="{c}" font-weight="{w}" text-anchor="{anchor}">{escape(text)}</text>')
def circle(x,y,r,c,edge='none',w=0):
    svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{edge}" stroke-width="{w}"/>')
def line(points,c,w=2,dash='none'):
    a=' '.join(f'{x:.1f},{y:.1f}'for x,y in points)
    svg.append(f'<polyline points="{a}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def cross(x,y):
    line([(x-5,y),(x+5,y)],slate,2.5)
    line([(x,y-5),(x,y+5)],slate,2.5)
label(40,47,'One sky, three checks',28,ink,700)
cross(488,41);label(502,47,'Star used in fit',18)
circle(687,41,9,'none',teal,2);label(705,47,'Printed position')
circle(892,41,5,red);label(905,47,'Calculated',18)
line([(40,75),(1060,75)],tan,1.3)
def xy(x,y):return 550+(float(x)-323)*1.72,95+(float(y)-63)*1.72
for row in data:
    if row['fit_or_check']=='fit':
        x,y=xy(row['x_image'],row['y_image'])
        cross(x,y)
for body in ['Moon','Mars','1P/Halley']:
    pts=[xy(row['x_projected'],row['y_projected'])for row in data if row['body']==body]
    line(pts,'#d4b19c',1.7,'4 4')
for row in data:
    if row['fit_or_check']=='fit': continue
    x,y=xy(row['x_image'],row['y_image'])
    circle(x,y,10,'none',teal,2.3)
    u,v=xy(row['x_projected'],row['y_projected'])
    circle(u,v,5,red)
label(957,112,'Moon · Mar 29',18,teal,700,'end')
label(202,460,'Apr 3',17,teal,700,'end')
label(730,205,'Saturn',18,teal,700)
label(890,284,'Antares',17,slate)
label(628,276,'Mars',18,teal,700)
label(500,387,'Nunki',17,slate,'middle')
label(296,392,'Halley · Mar 15',17,teal,700,'middle')
label(396,525,'Mar 25',17,teal,700)
label(840,529,'Apr 5',17,teal,700)
def horizon(az):
    a=math.radians(az-180-p[2])
    return xy(p[4]+2*p[3]*math.sin(a),p[5]+2*p[3]*math.cos(a))
line([horizon(a)for a in range(123,186)],teal,2)
for az in (135,180):circle(*horizon(az),5,teal)
label(235,637,'SE',18,teal,700,'middle')
label(979,605,'S',18,teal,700,'middle')
label(550,121,'1986   /   MORNING',17,slate,700,'middle')
label(550,175,'40° N',45,ink,700,'middle')
label(550,207,'21 stars  ·  0.34 pixels per axis',18,slate,500,'middle')
label(354,333,'The Moon moves left',17,slate,500,'middle')
line([(425,345),(284,345)],slate,1.6)
line([(294,340),(283,345),(294,350)],slate,1.6)
svg.append('</svg>')
Path('figures/halley.svg').write_text('\n'.join(svg))
