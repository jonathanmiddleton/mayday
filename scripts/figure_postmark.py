"""Draw the measured chords and their inferred endpoints. No image file needed."""
import csv
from math import cos, sin, radians
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]


def rows(name):
    with (ROOT/'evidence'/'chart209'/(name+'.tsv')).open() as src:
        return list(csv.DictReader(src, delimiter='\t'))


measured = {r['point']:r for r in rows('angles')}
model = {k:float(r['modeled_deg']) for k,r in measured.items()}
model['O'] = 180.
center = 369, 394
radius = 241
ink, quiet, green, red = '#1a3539', '#4b6466', '#00675d', '#ab361c'
paper, light = '#fffcf4', '#dbeee9'
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1220 754" role="img" aria-labelledby="title desc">',
       '<title id="title">A wheel dated January 30, 2004 from a small piece of its left edge</title>',
       '<desc id="desc">Two chords from the lunar node and Moon meet at Mercury. Seven additional bodies fit. Two lower lines were reserved for checking the fit.</desc>',
       f'<rect width="1220" height="754" fill="{paper}"/>']


def point(angle, r=radius):
    theta = radians(angle-30)
    return (center[0]-r*cos(theta),center[1]+r*sin(theta))


def line(start, end, color, w=1, extra=''):
    x,y = start
    u,v = end
    out.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{u:.2f}" y2="{v:.2f}" stroke="{color}" stroke-width="{w}" {extra}/>')


def dot(x,y,r,fill,stroke='none',w=1):
    out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>')


def text(x,y,s,size,color=ink,anchor='start',bold=False,serif=False):
    font = 'Georgia, Times New Roman, serif' if serif else 'Arial, Helvetica, sans-serif'
    out.append(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
               f'fill="{color}" text-anchor="{anchor}" font-weight="{700 if bold else 400}">{escape(s)}</text>')


def draw():
    text(37,42,'CHICAGO    /    16 APRIL 2004    /    FIRST ENCLOSURE',16,green,bold=True)
    text(35,90,'A date from the edge of a circle',39,ink,bold=True,serif=True)
    # Mark only the approximate extent of the chart. Its stepped right
    # boundary is the original scan width after undoing the horizontal jumps.
    def project(x,y):
        k = radius/540.763
        return center[0]+k*(x-891.899), center[1]+k*(y-459.81)
    # Reduced to three broad bands for legibility.
    frame = [(0,35),(625,35),(600,164),(600,469),(681,469),(681,604),(584,604),(584,696),(0,696)]
    corners = ' '.join(f'{max(x,21):.1f},{y:.1f}' for x,y in (project(*p) for p in frame))
    out.append(f'<polygon points="{corners}" fill="{light}"/>')
    text(33,226,'SCAN AREA',14,green,bold=True)
    for a in range(0,360,2):
        line(point(a,radius+1),point(a,radius+(12 if a%30==0 else 6 if a%10==0 else 3)),
             quiet,1.6 if a%30==0 else .8)
    dot(*center,radius,'none',ink,1.3)
    # The diagram draws only the selected chords, not the missing portion
    # of the original or a reconstruction of the entire source page.
    marks = {k:point(a) for k,a in model.items()}
    for row in rows('lines'):
        a,b = row['start'],row['end']
        if row['use']=='check':
            line(marks[a],marks[b],green,2,'stroke-dasharray="8 5"')
        elif b!='C':
            line(marks[a],marks[b],'#809897',1.4)
    for a in 'NM':
        line(marks[a],marks['C'],red,2.8)
    for k in 'ATDKO':
        dot(*marks[k],4.3,paper,quiet,1.7)
    for k in 'NMC':
        dot(*marks[k],6.4,red,paper,1.5)
    for k in 'BEJSUV':
        dot(*marks[k],5.6,green,paper,1.5)
    for k,x,y,anchor in [('N',142,278,'end'),('M',126,313,'end'),('B',124,489,'end'),
                         ('V',347,133,'middle'),('U',447,139,'middle'),('C',590,269,'start'),
                         ('J',374,666,'middle'),('E',541,168,'start'),('S',573,213,'start')]:
        name = 'Node' if k=='N' else measured[k]['interpretation']
        color = red if k in 'NMC' else green
        text(x,y,name,19,color,anchor,True)
        if k in 'ES':
            p = marks[k]
            line(p, (x-7,y-6),color,1.5)
    line((38,594),(85,594),red,2.8)
    text(99,600,'Mercury',17)
    line((38,624),(85,624),green,2,'stroke-dasharray="8 5"')
    text(99,630,'Test lines',17)
    dot(61,654,4.3,paper,quiet,1.7)
    text(99,660,'Other points',17)
    line((723,37),(723,679),'#bed0ca',1.2)
    text(759,42,'BEST FIT    /    30 JANUARY 2004',16,green,bold=True)
    text(759,86,'Relative to the lunar node',28,ink,bold=True,serif=True)
    text(759,123,'Point',17,quiet,bold=True)
    text(1023,123,'Measured',17,quiet,'end',True)
    text(1168,123,'Model',17,quiet,'end',True)
    for i,k in enumerate('MBJCSEUV'):
        y = 164+40*i
        line((759,y-28),(1168,y-28),'#cad9d2')
        color = red if k in 'MC' else ink
        r = measured[k]
        text(759,y,r['interpretation'],20,color)
        text(1023,y,f"{float(r['observed_deg']):.2f}°",20,color,'end')
        text(1168,y,f"{model[k]:.2f}°",20,color,'end')
    stats = rows('controls')[1]
    assert stats['frame']=='relative' and stats['best']=='7' and stats['second']=='4'
    line((759,466),(1168,466),green,1.6)
    text(759,512,'7 further matches',30,green,bold=True,serif=True)
    for i,label in enumerate(['The Moon sets the candidate times.',
                              'Of 6,040 passages tested, only one',
                              'fits seven more bodies within 1°.',
                              'The next best fits four.']):
        text(759,548+30*i,label,20)
    line((36,692),(1183,692),'#bed0ca',1.2)
    text(36,728,'Approximate scan area in green. Lines extend beyond the fragment to show their inferred endpoints. Model at 15:36 UT.',17,quiet)
    out.append('</svg>')
    (ROOT/'figures'/'postmark.svg').write_text('\n'.join(out)+'\n')


if __name__ == '__main__':
    draw()
