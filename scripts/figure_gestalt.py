"""Draw both cross-reference routes. Check labels against the computed sequences."""
from pathlib import Path
import csv
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
evidence = ROOT / 'evidence'
with (evidence/'gestalt-sequence-routes.tsv').open(encoding='utf8') as f:
    runs = [r for r in csv.DictReader(f,delimiter='\t')
            if r['length']=='4' and r['source_position']=='2' and r['in_order']=='1']
assert [r['start'] for r in runs]==['Matt.14.13','Mark.6.51']
assert runs[0]['chapters'].split()[1:] == runs[1]['chapters'].split()[:3]
ink='#132e38'
paper='#faf8ef'
grey='#506470'
teal='#086556'
red='#ad411f'
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="518" viewBox="0 0 1120 518" role="img" aria-labelledby="title desc">',
       '<title id="title">Five chapters in the order of Jessica’s worksheet</title>',
       '<desc id="desc">Matthew 14 verses 13 through 15 carry references to Matthew 12, Mark 6 and Mark 8 in order. Mark 6 verses 51 through 53 carry references to Matthew 14, Mark 8 and Luke 5. Only Matthew 14 verse 28 itself is among the six targets in the worksheet.</desc>',
       f'<rect width="1120" height="518" fill="{paper}"/>']


def label(x,y,s,size=18,colour=ink,anchor='middle',bold=False,serif=False):
    family = 'Georgia, Times New Roman, serif' if serif else 'Arial, Helvetica, sans-serif'
    svg.append(f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
               f'font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{colour}">{escape(s)}</text>')


def arrow(left,right,from_y,to_y,turn,colour,legend):
    m=(left+right)/2
    d = 1 if to_y>turn else -1
    bend = 15*d
    sign = 1 if left<right else -1
    svg.append(f'<path d="M{left},{from_y} V{turn+bend} Q{left},{turn} {left+15*sign},{turn} '
               f'H{right-15*sign} Q{right},{turn} {right},{turn+bend} V{to_y-d*5}" '
               f'stroke="{colour}" stroke-width="2.6" fill="none"/>')
    svg.append(f'<path d="M{right},{to_y} l-6,{-11*d} h12 Z" fill="{colour}"/>')
    w = 9.7 * len(legend) + 12
    svg.append(f'<rect x="{m-w/2}" y="{turn-13}" width="{w}" height="25" fill="{paper}"/>')
    label(m,turn+6,legend,17,colour,bold=True)
    svg.append(f'<circle cx="{left}" cy="{from_y}" r="4" fill="{colour}"/>')

label(35,37,'Reading the two meals together',30,ink,'start',True,True)
label(1085,35,'QUOTES    /    ROWS 26–31',15,grey,'end',True)
label(35,69,'Follow three successive entries under Matthew 14 in the printed reference book.',20,teal,'start')
xs = [140,350,560,770,980]
chapters=['Matthew 12','Matthew 14','Mark 6','Mark 8','Luke 5']
for i,(x,ch,r,ref,subject) in enumerate(zip(xs,chapters,['26','27','28','29','30–31'],
    ['40','28','20','4','5'],['Jonah’s sign','Peter on the water','Herod listens','Bread for 4,000','Nets come up empty'])):
    svg.append(f'<path d="M{x-94} 198h188 M{x-94} 318h188" stroke="#bbc8c6" stroke-width="1.5"/>')
    label(x,220,'ROW'+('S ' if i==4 else ' ')+r,14,grey,bold=True)
    label(x,250,ch,25,ink,bold=True,serif=True)
    label(x,274,'verse '+ref,18,teal if i==1 else grey,bold=i==1)
    label(x,301,subject,17)
for start,end,y,legend in [(314,140,135,'13 → 12:15'),(386,560,154,'14 → 6:34'),(350,770,100,'15 → 8:3')]:
    arrow(start,end,185,186,y,teal,legend)
for start,end,y,legend in [(524,350,409,'51 → 14:28–32'),(588,789,373,'52 → 8:17, 18, 21'),(556,980,436,'53 → 5:1')]:
    arrow(start,end,332,331,y,red,legend)
label(35,472,'Now follow three entries under Mark 6. Only the first target includes a verse on the sheet.',20,red,'start')
label(35,500,'Each arrow starts at a verse in the source chapter. The target is in the chapter at the arrowhead.',16,grey,'start')
svg.append('</svg>')
(ROOT/'figures/gestalt.svg').write_text('\n'.join(svg)+'\n',encoding='utf8')
