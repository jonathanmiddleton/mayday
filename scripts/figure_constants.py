"""Original chart of matched suffixes. No source image or image editing."""
from pathlib import Path
import csv
from html import escape
out=Path('figures');out.mkdir(exist_ok=True)
data=list(csv.DictReader(open('evidence/coordinate-endings.csv')))
X=900
a=['<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="pi-name pi-info" viewBox="0 0 900 518"><title id="pi-name">The extra digits of the May 2000 coordinates</title><desc id="pi-info">Eight four-digit endings in Calvin’s lower list match consecutive stretches in the first 38 digits of pi. None in the other three lists do.</desc>']
def rect(x,y,w,h,c,r=4):
    a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
ink='#162f43';grey='#496071';dark='#006856';terra='#9f472a'
def txt(x,y,s,c=ink,sz=17,weight=500,fam='Arial,sans-serif',align='start'):
    a.append(f'<text x="{x}" y="{y}" font-family="{fam}" fill="{c}" font-size="{sz}" font-weight="{weight}" text-anchor="{align}">{escape(str(s))}</text>')
mono='Menlo,Consolas,monospace'
rect(0,0,900,518,'#f4f5f2',14)
txt(28,37,'CALVIN   /   SOUTHERN AFRICA',dark,15,750)
txt(873,37,'MAY 2000      •      8 OF 10 ENDINGS MATCH',grey,14,700,align='end')
txt(28,72,'Start with the first 38 digits of π, counting the initial 3.',ink,22,650)
sa=[d for d in data if d['group']=='sa']
valid=[int(d['index_in_first_38_digits_of_pi_incl_integer_zero_based']) for d in sa if d['index_in_first_38_digits_of_pi_incl_integer_zero_based']!='']
for i,v in enumerate('31415926535897932384626433832795028841'):
    x=33+i*22.4
    k=next((k for k,j in enumerate(valid) if j<=i<j+4),None)
    if i in valid:rect(x-9,92,86,38,'#cbe7de' if k%2==0 else '#d5e2ee')
    txt(x,119,v,grey if k is None else (dark if k%2==0 else ink),22,700 if k is not None else 400,mono,'middle')
    if i==0:a.append(f'<circle cx="{x+11.5}" cy="121" r="2.2" fill="{dark}"/>')
txt(28,167,'Compare the last four digits of each component, in printed order.',ink,18,550)
for col,label in enumerate(['Degrees south','Degrees east']):
    x=28+col*432
    txt(x,203,label,grey,15,700)
    txt(x+240,203,'Digits in π',grey,15,700)
for i,d in enumerate(sa):
    x=28+i%2*432; y=237+(i//2)*41
    k=d['index_in_first_38_digits_of_pi_incl_integer_zero_based']
    hot=bool(k)
    clr=(dark if i%2==0 else ink)if hot else terra
    s=d['before_last_four'].lstrip('-')
    txt(x,y,s,grey,22,500,mono)
    rect(x+69,y-25,64,33,(('#cbe7de'if i%2==0 else '#d5e2ee')if hot else '#f1d9ce'))
    txt(x+74,y,d['ending'],clr,22,700,mono)
    txt(x+240,y,f'{int(k)+1} – {int(k)+4}' if hot else 'No match',clr,18,650)
    if hot:
        a.append(f'<path d="M {x+146} {y-7} h 77" stroke="{clr}" opacity=".64" stroke-width="1.1" stroke-dasharray="2.2,4"/>')
rect(20,435,860,63,'#e7ebeb',8)
for j,(label,key) in enumerate([('Los Angeles','la'),('San Francisco','sf'),('Dallas','smu')]):
    count=sum(bool(d['index_in_first_38_digits_of_pi_incl_integer_zero_based']) for d in data if d['group']==key)
    txt(49+j*281,472,label,ink,17,620)
    txt(272+j*281,472,f'{count} / 10',grey,17,600,mono,'end')
a.append('</svg>')
(out/'constants.svg').write_text('\n'.join(a))
