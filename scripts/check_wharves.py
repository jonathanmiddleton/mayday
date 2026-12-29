"""Distances to public bridge and wharf outlines near the 2005 and 2020 announcements.
Uses saved OpenStreetMap way outlines, projecting short segments
from each printed point with GeographicLib. Refresh reads the current geometry.
"""
import csv,math,requests
from pathlib import Path
from geographiclib.geodesic import Geodesic
G=Geodesic.WGS84
places=[('San Mateo–Hayward Bridge',37.5833,-122.25,1011332299,4,'mateo'),
        ('Salem Wharf',42+31.4/60,-(70+52.6/60),759657612,4,'salem'),
        ('First Parish Cambridge',42.3751,-71.1186,427504032,9,'parish'),
        ('Old Burying Ground',42.3751,-71.1186,427504034,4,'burying')]
def calculate(lat,lon,coords):
    pts=[]
    for a,b in coords:
        d=G.Inverse(lat,lon,a,b)
        t=math.radians(d['azi1'])
        pts.append((math.sin(t)*d['s12'],math.cos(t)*d['s12']))
    def dist(P,Q):
        (x,y),(u,v)=P,Q
        dx,dy=u-x,v-y
        f=max(0,min(1,-(x*dx+y*dy)/(dx*dx+dy*dy or 1)))
        return math.hypot(x+dx*f,y+dy*f)
    return min(dist(p,q)for p,q in zip(pts,pts[1:]))
def live_footprint(way,version):
    r=requests.get(f'https://api.openstreetmap.org/api/0.6/way/{way}/full.json',headers={'User-Agent':'MaydayPublicSitesResearch/1.0'},timeout=35)
    r.raise_for_status()
    obj=r.json()['elements']
    coords={o['id']:(o['lat'],o['lon'])for o in obj if o['type']=='node'}
    shape=next(o for o in obj if o['type']=='way' and o['id']==way)
    if shape['version']!=version:raise ValueError(f'Update version number for {way} before refreshing')
    return [coords[n]for n in shape['nodes']]
if __name__=='__main__':
    import sys
    p=Path('evidence/wharves.csv')
    if '--refresh' in sys.argv:
        with p.open('w',newline='')as f:
            c=csv.writer(f);c.writerow(('site','way_id','way_version','order','lat','lon','credit'))
            for name,_,_,way,v,_ in places:
                for i,(x,y) in enumerate(live_footprint(way,v)):
                    c.writerow((name,way,v,i,x,y,'© OpenStreetMap contributors | ODbL | https://www.openstreetmap.org/copyright'))
    rows=list(csv.DictReader(p.open()))
    for name,x,y,way,v,_ in places:
        coords=[(float(r['lat']),float(r['lon'])) for r in rows if r['site']==name]
        print(name,round(calculate(x,y,coords),1),'m')
