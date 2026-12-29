"""A compact visual transcription and independent test of the winter 2004 chart."""
from pathlib import Path
import csv,math
from xml.sax.saxutils import escape
ink='#162f3b'
land='#f6f4ed'
blue='#105967'
red='#be4122'
slate='#536871'
a=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="498" viewBox="0 0 1100 498" role="img" aria-labelledby="wheelTitle wheelDesc">',
   '<title id="wheelTitle">Comparing the chart with May 1, 2005 at 19 UT</title>',
   '<desc id="wheelDesc">After accounting for the true lunar node the greatest remaining difference is 2.08 arcminutes, for Saturn. The root mean square error is one arcminute.</desc>',
   f'<rect width="1100" height="498" fill="{land}"/>']
def label(x,y,s,color=ink,size=21,weight=500,anchor='start',font='Arial, sans-serif',space=0):
    a.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" font-family="{font}" text-anchor="{anchor}" letter-spacing="{space}">{escape(s)}</text>')
def line(x,y,u,v,col,w=1):
    a.append(f'<path d="M{x},{y} L{u},{v}" stroke="{col}" stroke-width="{w}"/>')
def ordinal(x):
    n=round(float(x)*60)
    deg,minute=divmod(n,60)
    sign,deg=divmod(deg,30)
    return f'{deg}°{minute:02d}′',('Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces'.split()[sign%12])
def number(x):
    n=round(float(x)*60)
    d,m=divmod(n,60)
    return f'{d}°{m:02d}′'
rows=list(csv.DictReader(open('evidence/wheel-planets.csv')))
label(27,37,'The sky on May 1, 2005 at 19 UT',ink,29,600,'start','Georgia, serif')
label(1072,36,'Zero at the ascending node of the Moon',blue,21,500,'end')
line(27,56,1073,56,'#90a6aa',1.2)
for x,tag in [(28,'BODY'),(157,'ON THE PAGE'),(387,'FROM 0° ARIES'),(552,'FROM THE NODE'),(786,'DIFFERENCE IN ARCMINUTES')]:
    label(x,84,tag,slate,15,700,space=.8)
for i in range(-3,4):
    x=865+37*i
    label(x,111,str(i).replace('-','−'),slate,16,500,'middle')
    line(x,120,x,453,'#97acb1'if i==0 else '#d5dddb',1.6 if i==0 else .9)
for j,z in enumerate(rows):
    y=j*34+140
    v=float(z['residual_arcmin'])
    label(28,y,z['body'],ink,21,600)
    dg,sign=ordinal(z['printed_deg'])
    label(220,y,dg,ink,20,500,'end')
    label(232,y,sign,ink,20)
    label(486,y,number(z['ecliptic_lon_deg']),slate,21,500,'end')
    label(659,y,number(z['draconic_deg']),blue,21,700,'end')
    x=865+37*v
    col=red if abs(v)>1.45 else blue
    line(865,y-7,x,y-7,col,2.4)
    a.append(f'<circle cx="{x:.2f}" cy="{y-7}" r="5.6" fill="{col}"/>')
    label(1070,y,f'{v:+.2f}′'.replace('-','−'),col,20,600,'end')
line(27,462,1073,462,'#90a6aa',1.2)
label(27,486,'Angles in the middle columns are rounded. Differences use full precision. One arcminute is 1/60 of a degree.',slate,18)
a.append('</svg>')
Path('figures/wheel.svg').write_text('\n'.join(a))
