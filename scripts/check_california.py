"""Compare two datum assumptions at California & Front, and test them on five other points.
All map evidence is public OpenStreetMap geometry (ODbL). No geocoder needed.
The compact selection in evidence/sf-streets.json stores only relevant public features.
Pass --refresh-local to regenerate from the local OSM bounding-box cache.
"""
from pathlib import Path
import sys,math,statistics,csv,requests,json
import pyproj
from geographiclib.geodesic import Geodesic
G=Geodesic.WGS84
def projection():
    d=Path('.research/proj')
    d.mkdir(exist_ok=True,parents=True)
    for n in ['us_noaa_conus.tif','us_noaa_cnhpgn.tif']:
        p=d/n
        if not p.exists():
            r=requests.get('https://cdn.proj.org/'+n,timeout=55)
            r.raise_for_status()
            p.write_bytes(r.content)
    pyproj.datadir.append_data_dir(str(d.resolve()))
    # Require the operation covering northern California, not a ballpark fallback.
    return pyproj.Transformer.from_pipeline('urn:ogc:def:coordinateOperation:EPSG::8593')
def save_geometry():
    local=Path('.research/maps')
    data={'source':'OpenStreetMap contributors, Open Database License, https://www.openstreetmap.org/copyright',
          'selection':'Named streets suitable for cars from 5 May 2000 extracts, plus named public landmarks for 2002'}
    for site in ['may00sf'+str(i)for i in range(1,6)]+['aqua']:
        d=json.loads((local/(('may00sf2b' if site=='may00sf2' else site)+'.json')).read_bytes())['elements']
        pts={o['id']:[o['lat'],o['lon']]for o in d if o['type']=='node'}
        rows=[]
        for o in d:
            t=o.get('tags',{})
            h=t.get('highway')
            if site=='aqua':
                if o['id'] not in {1279447597,260286448,1454042337,260286441,397146706,254466686,1594488799,1594488800,260286438}:continue
            elif not (o['type']=='way' and h in ['trunk','residential','primary','secondary','tertiary','unclassified','living_street'] and 'name' in t):continue
            rows.append(dict(label=t.get('name') or t['addr:housenumber']+' '+t['addr:street'],
                         source=f"https://www.openstreetmap.org/{o['type']}/{o['id']}/history/{o['version']}",
                         id=o['id'],type=h or t.get('building') or 'point',
                         pts=[pts[n]for n in o.get('nodes',[o['id']])]))
        data[site]=rows
    Path('evidence/sf-streets.json').write_text(json.dumps(data,indent=1))
def offset(p,t):
    inv=G.Inverse(*p,*t)
    az=math.radians(inv['azi1'])
    return inv['s12']*math.sin(az),inv['s12']*math.cos(az)
def distance(p,coords):
    xy=[offset(p,pt) for pt in coords]
    if len(xy)==1:return (math.hypot(*xy[0]),False)
    inside=False
    dist=math.inf
    for (x,y),(u,v) in zip(xy,xy[1:]):
        dx,dy=u-x,v-y
        if (y<0)!=(v<0) and x-y*dx/dy>0:inside=not inside
        f=max(0,min(1,-(x*dx+y*dy)/(dx*dx+dy*dy or 1)))
        dist=min(dist,math.hypot(x+dx*f,y+dy*f))
    return dist,inside and coords[0]==coords[-1]
def run():
    if '--refresh-local' in sys.argv:save_geometry()
    tr=projection()
    data=json.loads(Path('evidence/sf-streets.json').read_text())
    rows=[]
    for row in csv.DictReader(open('evidence/2000-points.csv')):
        if row['cluster']=='sf':
            rows.append(('may00sf'+row['row'],(float(row['north']),float(row['east']))))
    def record(p,unit,way,mode,dist,inside,role):
        w.writerow([unit,mode,round(p[0],8),round(p[1],8),role,way['label'],round(dist,2),'inside' if inside else '',way['source']])
    with open('evidence/california.csv','w',newline='') as file:
        w=csv.writer(file)
        w.writerow(['site','assumption','result north','result east','test','landmark','metres to outline or point','containment','source'])
        for mode,cvt in [('WGS84',lambda y,x:(y,x)),('NAD27, EPSG 8593',tr.transform)]:
            mean=[]
            for key,pt in rows:
                p=cvt(*pt)
                d,way=min(((distance(p,o['pts'])[0],o) for o in data[key]),key=lambda u:u[0])
                record(p,key,way,mode,d,False,'nearest street axis')
                mean.append(d)
            print(mode,'2000 distance to nearest street centerline', [round(n,1)for n in mean], 'median',round(statistics.median(mean),1))
            p=cvt(37.7935911,-122.398402)
            print('2002',mode,p)
            for way in data['aqua']:
                if way['id'] not in {1279447597,260286448,1454042337,260286441}:continue
                d,inside=distance(p,way['pts'])
                record(p,'May 2002',way,mode,d,inside,'point' if way['type']=='point' else 'outline')
                print(way['label'],round(d,1),'inside' if inside else '')
                assert inside==(way['id']==(1279447597 if mode=='WGS84' else 260286448))
            if mode!='WGS84':assert abs(p[0]-37.79352111)<1e-6 and abs(p[1]+122.39948502)<1e-6
if __name__=='__main__':run()
