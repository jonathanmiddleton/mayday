"""The Wolfram model projected onto two wireframes. No pixels of the source used."""
from pathlib import Path
from xml.sax.saxutils import escape
from check_globe import np,project
c=np.loadtxt('evidence/globe-camera.csv',delimiter=',',skiprows=1)
ink,land,teal,red,slate,tan='#162f3b','#f6f4ed','#105967','#b03f23','#506672','#b0c4c1'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="663" viewBox="0 0 1100 663" role="img" aria-labelledby="glbT glbD">',
     '<title id="glbT">The two rows that meet at infinity</title><desc id="glbD">Points along parallel rows with imaginary parts plus and minus one accumulate at the same point when projected onto a Riemann sphere. </desc>',
     f'<rect width="1100" height="663" fill="{land}"/>']
def label(x,y,txt,sz=18,fg=ink,w=500,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{sz}" fill="{fg}" font-weight="{w}" text-anchor="{anchor}">{escape(txt)}</text>')
def line(pts,fg=tan,w=1.2,dash='none'):
    z=' '.join(f'{x:.2f},{y:.2f}'for x,y in pts)
    svg.append(f'<polyline points="{z}" fill="none" stroke="{fg}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def circle(x,y,r,fill=land,stroke=ink,w=2):
    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>')
def sphere(z):return (project(c,z)-c[:2])*1.49+[818,345]
def mark(x,y,p,s=1):
    if p:
        n=9*s
        svg.append(f'<path d="M{x-n:.2f} {y:.2f} l{n} {-n} l{n} {n} l{-n} {n} Z" stroke="{land}" stroke-width="1.8" fill="{red}"/>')
    else:circle(x,y,7*s,teal,land,1.8)
label(37,50,'A meeting at infinity',29,ink,700)
mark(595,42,1,1.3);label(615,49,'Double poles',20)
mark(823,42,0,1.3);label(843,49,'Double zeros',20)
line([(36,77),(1064,77)])
label(46,126,'On the plane',22,ink,700)
label(46,157,'Two rows extend to the left.',18,slate)
xx=lambda k:495-k*64
for k in range(7):
    x=xx(k);line([(x,208),(x,492)],tan if k else ink,1.1)
    label(x+6,368,str(-k).replace('-','−'),16,slate)
line([(60,345),(537,345)],ink)
label(59,266,'+i',20,red,700,'end');label(59,437,'−i',20,teal,700,'end')
for j,fg in [(1,red),(-1,teal)]:
    y=345-j*86;line([(75,y),(525,y)],fg,2)
    line([(86,y-6),(75,y),(86,y+6)],fg,2)
r=c[2]*1.49
circle(818,345,r,'#e3ece8',teal,1.3)
# Front-facing wireframe
for latitude in [-30,0,30,60]:
    phase=np.linspace(.1,3.07,241)
    p=np.deg2rad(latitude)
    z=1j*np.tan(np.pi/4+p/2)*np.exp(1j*(phase+c[-1]))
    vis=(np.cos(p)*np.sin(phase)*np.cos(c[3])+np.sin(p)*np.sin(c[3]))>1/c[4]
    if vis.any():line(sphere(z[vis]),ink if latitude==0 else tan,1.6 if latitude==0 else 1.2)
for phase in np.arange(.2,3.16,.29):
    p=np.linspace(-1.56,np.pi/2-.001,200)
    z=1j*np.tan(np.pi/4+p/2)*np.exp(1j*(phase+c[-1]))
    vis=(np.cos(p)*np.sin(phase)*np.cos(c[3])+np.sin(p)*np.sin(c[3]))>1/c[4]
    if vis.any():line(sphere(z[vis]))
for j,fg in [(1,red),(-1,teal)]:
    line(sphere(-np.geomspace(.87,1000,180)+1j*j),fg,1.9)
for k in range(6,0,-1):
    svg.append(f'<g data-pair="{k}"><title>n = {k}, pole at −{k} + i and zero at −{k} − i</title>')
    for j in [1,-1]:
        mark(xx(k),345-j*86,j==1,1.32)
        x,y=sphere(-k+1j*j)
        mark(x,y,j==1,1.21 if k<4 else .9 if k<6 else .68)
    svg.append('</g>')
x,y=sphere(-1e8)
circle(x,y,5,ink,land,1)
label(x,y-15,'∞',29,ink,600,'middle')
label(45,542,'On the sphere',22,ink,700)
label(45,572,'Both rows approach the north pole.',18,slate)
line([(36,602),(1064,602)])
label(37,638,'The first two pairs help fix the view. The next four pairs fall within 1.2 pixels of the printed marks.',18,slate)
svg.append('</svg>')
Path('figures/globe.svg').write_text('\n'.join(svg))
