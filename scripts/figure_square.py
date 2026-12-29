"""Three derived views of the 2017 Latin-square puzzle, drawn without a scan."""
from check_square_sudoku import *
from xml.sax.saxutils import escape
ink='#162f3b';land='#f6f4ed';slate='#506672';blue='#105967';clay='#ac4023'
sol,a,b=test()
fig=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="484" viewBox="0 0 1100 484" role="img" aria-labelledby="squareTitle squareDesc" id="may17square">',
    '<title id="squareTitle">Which numbers did they choose to print?</title>',
    '<desc id="squareDesc">In ascending order the printed numbers fill eight spokes plus four extras. In the completed puzzle those four flank 41. The reflected rule for splitting a number into two Sudoku digits is the three by three magic square.</desc>',
    f'<rect width="1100" height="484" fill="{land}"/>']
def label(x,y,text,size=18,col=ink,weight=500):
    fig.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" fill="{col}" font-weight="{weight}" text-anchor="middle">{escape(str(text))}</text>')
def path(x,y,u,v,stroke=slate,width=1.2):
    fig.append(f'<path d="M{x} {y} L{u} {v}" stroke="{stroke}" stroke-width="{width}" fill="none"/>')
def rect(x,y,w,color,extra=''):
    fig.append(f'<rect x="{x}" y="{y}" width="{w}" height="{w}" fill="{color}" {extra}/>')
def grid(x,y,d,n):
    w=n*d
    for i in range(n+1):
        strong=(n==9 and i%3==0)or i in (0,n)
        col='#172c32' if strong else '#afbfbe'
        k=2 if strong else .8
        path(x+i*d,y,x+i*d,y+w,col,k)
        path(x,y+i*d,x+w,y+i*d,col,k)
for x,title,caption1,caption2 in [(190,'In counting order','33 numbers on four lines','Four more in red'),(565,'In the completed square','Printed entries in color','All four extras touch 41'),(928,'The mirror rule','Rows and columns total 15','Both diagonals total 15')]:
    label(x,43,title,23,ink,700)
    label(x,426,caption1,17,ink,600)
    label(x,452,caption2,16,slate)
extra={18,30,52,64}
for name,x in [('chart',28),('filled',403)]:
    for i,j in product(A,repeat=2):
        t=9*i+j
        n=t+1 if name=='chart' else sol[t]
        fg='#fff' if n in printed else slate
        fill=clay if n in extra else blue if n in printed else '#fffefa'
        u=x+j*36;v=74+i*36
        rect(u,v,36,fill)
        label(u+18,v+24,n,17.7,fg,700 if n in printed else 500)
    grid(x,74,36,9)
x=793;y=100
for i,j in product(range(3),repeat=2):
    u=x+j*90;v=y+i*90
    rect(u,v,90,'#fffefa')
    label(u+15,v+19,3*i+j+1,14,slate)
    label(u+45,v+62,front[j][i],38,blue,700)
grid(x,y,90,3)
fig.append('</svg>')
Path('figures').mkdir(exist_ok=True)
Path('figures/square.svg').write_text('\n'.join(fig))
