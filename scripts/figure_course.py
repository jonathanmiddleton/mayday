"""Draw the East Africa to India comparison, north up.

From the repository root, after check_course.py and check_ports.py, pass
the folder containing the Natural Earth physical land ZIPs, or use the
default. Requires pyshp, shapely and the check_course.py requirements.

https://naturalearth.s3.amazonaws.com/50m_physical/ne_50m_land.zip
https://naturalearth.s3.amazonaws.com/10m_physical/ne_10m_land.zip
"""
import csv
from math import cos, radians
from pathlib import Path
import sys
from xml.sax.saxutils import escape

import shapefile
from shapely.geometry import shape, box

from check_course import W, direct, inverse, mombasa, exchange, points
from check_ports import loadports, MORA


base = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.research/ext/coast')
ink, blue, clay, slate = '#162f3b', '#085365', '#ac391e', '#405d69'
paper, sea, land = '#f7f5ef', '#d7eaed', '#efe5ce'
s = [
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 728" '
    'width="1200" height="728" role="img" aria-labelledby="course caption">',
    '<title id="course">Testing the bearing in the December 2026 notice</title>',
    '<desc id="caption">Start at the point printed twice in May at Kilindini. '
    'At sea the plotted route at 54 degrees ends near Mumbai, the 51 degree '
    'alternative well to the northwest. In the enlarged harbour the destination '
    'falls next to the listed Mora tide station. Four port codes surround it. '
    'The arc of bearings from 53.5 to 54.5 degrees spans the enlargement.</desc>',
    f'<rect width="1200" height="728" fill="{paper}"/>',
]


def label(x, y, words, size=18, color=ink, bold=500, anchor='start', halo=False):
    edge = f' paint-order="stroke" stroke="{paper}" stroke-width="4" stroke-linejoin="round"' if halo else ''
    s.append(f'<text x="{x:.2f}" y="{y:.2f}" font-family="Arial,sans-serif" '
             f'font-size="{size}" fill="{color}" font-weight="{bold}" '
             f'text-anchor="{anchor}"{edge}>{escape(words)}</text>')


def curve(coords, color, width=1.5, dash='', fill='none', close=''):
    d = 'M' + ' '.join(f'{x:.2f},{y:.2f}' for x, y in coords) + close
    s.append(f'<path d="{d}" fill="{fill}" stroke="{color}" '
             f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" '
             f'stroke-dasharray="{dash or "none"}"/>')


def dot(p, r, fill, line=paper, width=2):
    x, y = p
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{fill}" '
             f'stroke="{line}" stroke-width="{width}"/>')


def square(p, color):
    x, y = p
    s.append(f'<rect x="{x-5:.2f}" y="{y-5:.2f}" width="10" height="10" '
             f'fill="{color}" stroke="{paper}" stroke-width="2"/>')


def borders(geo):
    if geo.is_empty:
        return
    if geo.geom_type == 'Polygon':
        yield geo.exterior
        yield from geo.interiors
    elif hasattr(geo, 'geoms'):
        for g in geo.geoms:
            yield from borders(g)


def frame(tag, left, center, scale, level):
    # Equidistant cylindrical projection at the centre latitude.
    lat, lon = center
    k = scale * cos(radians(lat))
    x, y = left + 283, 349

    def project(p):
        a, b = p
        return (x + k*(b-lon), y - scale*(a-lat))

    region = box(lon-288/k, lat-264/scale, lon+288/k, lat+264/scale)
    rect = f'x="{left}" y="92" width="566" height="514"'
    s.append(f'<clipPath id="{tag}"><rect {rect}/></clipPath>')
    s.append(f'<g clip-path="url(#{tag})"><rect {rect} fill="{sea}"/>')
    with shapefile.Reader(str(base/f'ne_{level}m_land.zip')) as f:
        for sh in f.iterShapes(bbox=region.bounds):
            q = shape(sh.__geo_interface__).intersection(region).simplify(.54/scale)
            outline = []
            for b in borders(q):
                xy = [project((a,b)) for b,a in b.coords]
                outline.append('M'+' '.join(f'{u:.1f},{v:.1f}' for u,v in xy)+'Z')
            if outline:
                d = ' '.join(outline)
                s.append(f'<path d="{d}" fill="{land}" fill-rule="evenodd" '
                         'stroke="#8d9e91" stroke-width="1.1"/>')
    return project


def legend(x, y, length, color, dash, words):
    curve([(x,y),(x+length,y)], color, 3, dash)
    label(x+length+12, y+6, words, 18, color, 700)


def scale_bar(proj, position, miles):
    x, y = proj(position)
    x2 = proj(direct(W, position, 90, miles))[0]
    curve([(x,y-6),(x,y),(x2,y),(x2,y-6)], ink, 2)
    label((x+x2)/2, y-10, f'{miles:,} NM', 16, ink, 700, 'middle', True)


def finish(left):
    s.append('</g>')
    s.append(f'<rect x="{left}" y="92" width="566" height="514" '
             'fill="none" stroke="#9fafaa"/>')


route = direct(W, mombasa)
alt = direct(W, mombasa, 51.157)
assert round(inverse(W, alt, exchange)[1]) == 106
assert round(inverse(W, route, MORA)[1], 2) == .31
ports = loadports(base/'unlocode2025.zip')
ranks = [r['unlocode'] for r in csv.DictReader(open('evidence/port-check.csv'))
         if r['start'] == 'Mombasa'][:4]
assert ranks == ['INURA', 'INNHV', 'INBOM', 'INTHN']
coded = {code: p for code, p in ports if code in ranks}
stations = {r['site']: (float(r['lat']), float(r['lon']))
            for r in csv.DictReader(open('evidence/harbour.csv')) if r['model']=='WGS84'}

label(23,38,'The course from Kilindini',27,ink,700)
label(23,69,'Both lines travel 2,399 nautical miles on WGS84.',19,slate)
label(611,38,'Mumbai Harbour',27,ink,700)
label(611,69,'Four ports match 54° and come within 1% of 2,399 NM.',19,slate)
P = frame('ocean',23,(7.5,56),12.72,50)
for a in [0,10,20]:
    curve([P((a,30)), P((a,82))], '#b3c0bb', 1, '5 6')
for b in [40,50,60,70]:
    curve([P((-14,b)),P((29,b))], '#b3c0bb', 1, '5 6')
label(37,439,'Equator',16,slate)
label(102,161,'Arabian',19,slate)
label(102,184,'Peninsula',19,slate)
label(48,355,'East Africa',19,slate)
label(519,141,'India',19,slate,600)
label(357,465,'INDIAN OCEAN',18,slate)
for bearing, color, dash in [(51.157,clay,'7 6'),(54,blue,'')]:
    xy = [P(direct(W,mombasa,bearing,2399*i/140)) for i in range(141)]
    curve(xy,color,3.4,dash)
    dot(xy[-1],6.3,color)
dot(P(mombasa),6,ink)
dot(P(points['Zanzibar']),4,slate)
label(118,501,'Kilindini  ·  Mombasa',19,ink,700)
label(118,530,'Zanzibar',17,slate)
curve([P(alt),(461,151),(414,151)],clay,1.5)
label(406,156,'106 NM from the exchange',17,clay,700,'end',True)
curve([P(route),(534,237),(534,255)],blue,1.5)
label(511,278,'Mumbai',19,blue,700,'middle',True)
scale_bar(P,(-10.6,60),500)
finish(23)

R = frame('bay',611,(18.911,72.9),846,10)
sweep = [R(direct(W,mombasa,53.5+i/140)) for i in range(141)]
curve(sweep,'#ad7c30',3,'4 6')
for pt, side, angle in [(sweep[0],-1,'53.5°'),(sweep[-1],-1,'54.5°')]:
    dot(pt,4,'#936319')
    label(pt[0]+14*side,pt[1]+6,angle,17,'#855a14',700,'end',True)
curve([R(direct(W,mombasa,54,2399-i/5)) for i in range(130)],blue,3.4)
for code, name, x, y, side in [
    ('INTHN','Thane',967,111,'start'),('INNHV','Nhave',970,299,'start'),
    ('INURA','Uran',998,412,'start'),('INBOM','Mumbai',806,302,'end')]:
    p = R(coded[code])
    if code=='INURA':
        curve([p,(967,406),(987,406)],blue)
    if code=='INNHV':
        curve([p,(966,300)],blue)
    square(p,blue)
    label(x,y,name,18,blue,700,side,True)
for key, x, y, side in [
    ('Apollo Bandar',802,378,'end'),('Trombay',956,250,'start'),
    ('Mora',998,329,'start')]:
    p = R(stations[key])
    if key=='Apollo Bandar':
        curve([p,(808,372)],slate)
    if key=='Mora':
        curve([p,(983,323)],slate)
    dot(p,4.6,paper,ink,2)
    label(x,y,key,17,ink,600,side,True)
dot(R(exchange),5,ink)
label(817,339,'Stock exchange',17,ink,600,'end',True)
x,y = R(route)
curve([(x-8,y+1),(x+8,y+1)],clay,3.3)
curve([(x,y-2),(x,y+8)],clay,3.3)
curve([(x+7,y+1),(983,365)],clay,1.5)
label(995,371,'Endpoint',19,clay,700,'start',True)
scale_bar(R,(18.638,72.59),5)
finish(611)
legend(28,640,38,blue,'','Printed 54°')
legend(252,640,38,clay,'7 6','Drawn angle 51.16°')
square((624,640),blue)
label(640,646,'Port',18,ink,600)
dot((715,640),4.6,paper,ink,2)
label(730,646,'Tide station',18,ink,600)
legend(854,640,35,'#95671f','4 6','Varying the bearing')
curve([(23,668),(1177,668)],'#c2ceca',1)
label(23,697,'The endpoint is 0.31 NM from Mora. Rounding 54° to the nearest degree allows a spread of 38.5 NM.',19,ink,600)
label(23,719,'Natural Earth coastlines  ·  UN/LOCODE 2025-1  ·  Jawaharlal Nehru Port master plan  ·  North up  ·  Generalized shorelines',15,slate)
s.append('</svg>')
Path('figures/course.svg').write_text('\n'.join(s)+'\n')
