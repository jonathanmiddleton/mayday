"""Original diagrams for the May 1995 net and May 2003 two-sided path."""
from math import sin,cos,radians,sqrt
from pathlib import Path
from xml.sax.saxutils import escape
from check_spheres import read_meridian,ne,sw
ink='#162f3b'
land='#f6f4ed'
blue='#105967'
red='#b44123'
slate='#506672'
hair='#c4d1ce'
def begin(name,h,title,desc):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{h}" viewBox="0 0 1100 {h}" role="img" aria-labelledby="{name}Title {name}Desc">',
       f'<title id="{name}Title">{escape(title)}</title>',
       f'<desc id="{name}Desc">{escape(desc)}</desc>',
       f'<rect width="1100" height="{h}" fill="{land}"/>']
def save(name):
    fig.append('</svg>')
    Path('figures').mkdir(exist_ok=True)
    Path('figures/'+name+'.svg').write_text('\n'.join(fig))
def label(x,y,text,size=18,colour=ink,weight=500,anchor='middle',family='Arial, sans-serif',space=0):
    fig.append(f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{colour}" font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{space}">{escape(text)}</text>')
def path(d,stroke=slate,width=2,dash='',fill='none'):
    fig.append(f'<path d="{d}" stroke="{stroke}" stroke-width="{width}" stroke-dasharray="{dash or "none"}" fill="{fill}" stroke-linejoin="round" stroke-linecap="round"/>')
def dot(x,y,r,stroke,fill,w=0):
    fig.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{stroke}" fill="{fill}" stroke-width="{w}"/>')
def line(x,y,u,v,*args):path(f'M{x},{y}L{u},{v}',*args)
def arrow(x,y,angle,color):
    fig.append(f'<g transform="translate({x} {y})rotate({angle})">')
    path('M-6,-4L0,2L6,-4',color,3)
    fig.append('</g>')
def cube():
    global fig
    fig=begin('cube',546,'What the flat cross becomes','The four people take opposite faces by pairs. The Ark quotation and life from the dead fill the other two faces.')
    label(205,41,'The printed arrangement',26,ink,700,family='Georgia, serif')
    line(409,22,409,522,hair,1.5)
    cols=['#d1e5e5','#f3d7c9','#e3dfcb']
    def words(x,y,name,size=18):
        lines=name.split('|')
        for j,l in enumerate(lines):label(x,y+size*.34+(j-(len(lines)-1)/2)*(size+3),l,size,ink,600)
    for i,(x,y,k,name) in enumerate([(1,0,0,'Luther'),(0,1,1,'Cromwell'),(1,1,2,'Ark|quotation'),(2,1,1,'Gustavus|Adolphus'),(1,2,0,'Calvin'),(1,3,2,'Life from|the dead')]):
        x=40+110*x
        y=74+110*y
        path(f'M{x},{y}h110v110h-110Z',slate,1.6,'',cols[k])
        words(x+55,y+55,name,18 if i else 19)
    label(752,41,'Two views of the folded cube',26,ink,700,family='Georgia, serif')
    # First view has normals +z and +x at left and right, and +y at top.
    # Looking from the opposite corner with -y up exchanges left and right.
    for cx,top,left,right,kl,kr in [(588,'Luther','Ark|quotation','Gustavus|Adolphus',2,1),(916,'Calvin','Cromwell','Life from|the dead',1,2)]:
        fig.append(f'<g transform="translate({cx} 229)">')
        path('M0,-140L121,-70L0,0L-121,-70Z',slate,1.8,'',cols[0])
        path('M-121,-70L0,0V140L-121,70Z',slate,1.8,'',cols[kl])
        path('M121,-70L0,0V140L121,70Z',slate,1.8,'',cols[kr])
        words(0,-70,top,22)
        for x,name,angle in [(-60.5,left,30),(60.5,right,-30)]:
            fig.append(f'<g transform="translate({x} 35)skewY({angle})">')
            words(0,0,name,20)
            fig.append('</g>')
        fig.append('</g>')
    line(443,403,1062,403,hair,1.6)
    for k,title in enumerate(['Luther   /   Calvin','Cromwell   /   Gustavus Adolphus','Ark quotation   /   Life from the dead']):
        y=435+k*36
        path(f'M447,{y-14}h21v21h-21Z',slate,1.1,'',cols[k])
        label(486,y+3,title,20,ink,600,'start')
    label(1061,439,'OPPOSITE',15,slate,700,'end',space=1.5)
    label(1061,462,'FACES',15,slate,700,'end',space=1.5)
    save('cube')
def globe():
    global fig
    fig=begin('spheres',506,'Complete the meridian on the Berlin map','Read from the north pole to 62, then back up the far face. From 36 the three missing labels 21, 9, 1 appear in that order if one reads the map from bottom to top.')
    seq=read_meridian(1)+[1]
    assert seq[:10]==ne and seq[10:]==sw[::-1]
    for x in [380,760]:line(x,20,x,482,hair,1.5)
    cy,r=262,168
    for i,cx in enumerate([190,570]):
        title='Down the front' if i==0 else 'Up the back'
        label(cx,41,title,27,ink,700,family='Georgia, serif')
        label(cx,68,'Upper right text' if i==0 else 'Text continues to 36',18,slate)
        dot(cx,cy,r,slate,'#fbfaf6',1.6)
        # Looking straight at the selected meridian on each face, equally spaced.
        for a in [30,60,90,120,150]:
            dy=-r*cos(radians(a))
            dx=r*sin(radians(a))
            line(cx-dx,cy+dy,cx+dx,cy+dy,('#96afb1' if a==90 else hair),1.8 if a==90 else 1.3)
        for rx in [r*.5,r*.866]:
            fig.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{r}" fill="none" stroke="{hair}" stroke-width="1.3"/>')
        selected=seq[:7] if i==0 else seq[6:]
        for j,number in enumerate(selected):
            y=cy+(-1 if i==0 else 1)*r*cos(radians(j*30))
            x=cx
            ismap=(i==1 and j>3)
            c=red if ismap else blue
            if j>0:
                line(x,last,x,y,c,4,'6 5' if ismap else '')
                if j in [3,4]: arrow(x,(y+last)/2,180*i,c)
            last=y
        for j,number in enumerate(selected):
            y=cy+(-1 if i==0 else 1)*r*cos(radians(j*30))
            x=cx
            c=red if (i and j>3) else blue
            # Alternate the nearby labels close to the poles.
            if j in [1,5]:
                line(x,y,x+35,y,c,2.2)
                x+=40
            dot(x,y,16.4,land,c,1.5)
            label(x,y+5.9,str(number),16.5,'white',700)
        label(cx,478,'1     60     48     27     42     54     62' if i==0 else '62      3      15      36      21      9      1',18,ink,600)
    label(931,41,'The printed map',27,ink,700,family='Georgia, serif')
    label(931,68,'Read from the bottom up',18,slate)
    for y,col,phrase in [(111,blue,'Printed in the text'),(141,red,'Printed on the map')]:
        line(811,y-6,847,y-6,col,4,'5 4' if col==red else '')
        label(862,y,phrase,17,ink,500,'start')
    pa=[(958,210),(886,274),(828,386)]
    for (x,y),(u,v) in zip(pa[:-1],pa[1:]):
        line(x,y,u,v,red,3,'6 6')
        arrow((x+u)/2,(y+v)/2,228 if y==210 else 207,red)
    for (x,y),n in zip(pa,sw):
        dot(x,y,19,'none',red)
        label(x,y+7,str(n),21,'white',700)
    label(986,216,'Reichstag',16,slate,600,'start')
    label(918,285,'Brandenburg',16,slate,600,'start')
    label(918,304,'Gate',16,slate,600,'start')
    label(856,392,'Tiergarten',16,slate,600,'start')
    label(931,476,'21      →      9      →      1',20,red,700)
    save('spheres')
cube()
globe()
