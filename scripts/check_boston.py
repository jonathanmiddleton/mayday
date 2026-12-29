"""Test the direction of Pinckney Street against the buildings named by contemporary records.
Reads map features in .research/maps if present and otherwise queries individual ways.
Data © OpenStreetMap contributors under ODbL. https://www.openstreetmap.org/copyright
"""
from pathlib import Path
import json, math, csv,sys,time,requests
from geographiclib.geodesic import Geodesic
g=Geodesic.WGS84
features=[
 ('pinckney',8647351,14,'Pinckney east'),
 ('pinckney',380662085,10,'Pinckney west'),
 ('boston00',29718019,29,'Massachusetts State House'),
 ('boston00',405941805,8,'Boston Athenaeum'),
 ('mit',32534638,12,'MIT sailing pavilion'),
 ('mit',32517707,26,'MIT Building 2, Mathematics'),
 ('mit',32517654,29,'MIT Building 4'),
 ('mit',32517642,35,'MIT Building 10, Great Dome'),
 ('mit',32517406,31,'MIT Building 3'),
 ('mit',32517447,31,'MIT Building 1'),
 ('mit',32517556,23,'MIT Building 5'),
 ('mit',24562763,34,'MIT Chapel'),
 ('widener',29725638,22,'Widener Library, Harvard')]
def fetch(group,ident,kind='way'):
    file=Path('.research/maps')/(group+'.json')
    if file.exists() and '--refresh' not in sys.argv:
        return json.loads(file.read_bytes())['elements']
    time.sleep(1)
    r=requests.get(f'https://api.openstreetmap.org/api/0.6/{kind}/{ident}/full.json',timeout=40,
        headers={'User-Agent':'MayDayResearch/1.0 historical site review'})
    r.raise_for_status()
    return r.json()['elements']
def read():
    ways={}
    for group,ident,original,label in features:
        data=fetch(group,ident)
        nodes={o['id']:(o['lat'],o['lon']) for o in data if o['type']=='node'}
        way=next(o for o in data if o['type']=='way' and o['id']==ident)
        ver=way['version']
        if ver!=original:print('Map version',label,original,'now',ver)
        ways[ident]=([nodes[i] for i in way['nodes']],label,ver)
    return ways
def bearing(a,b):
    t=g.Inverse(*a,*b)
    return t['azi1']%360,t['s12']
def signed(a,p,angle):
    az,d=bearing(a,p)
    return d*math.sin(math.radians(az-angle)),d*math.cos(math.radians(az-angle))
def geometry(pts,start,angle):
    # Project the vertices about the start onto the geodesic's normal.
    # Straight radial lines in this azimuthal equidistant projection are ellipsoidal geodesics.
    q=[signed(start,p,angle) for p in pts]
    seg=[]
    for (u,x),(v,y) in zip(q,q[1:]):
        if (u<0)!=(v<0):seg.append(x-u*(y-x)/(v-u))
    seg.sort()
    d=min(abs(v) for v,x in q)
    return (bool(seg),0 if seg else d,seg)
def getlines(data):
    east=data[8647351][0]
    west=data[380662085][0]
    if east[-1][1]>east[0][1]:east=east[::-1]
    if west[-1][1]>west[0][1]:west=west[::-1]
    assert east[-1]==west[0]
    a,b,c=east[0],east[-1],west[-1]
    for name,u,v in (('Entire street',a,c),('Eastern section',a,b),('Western section',b,c)):
        az,metres=bearing(u,v)
        yield name,u,az,metres
    yield 'True west',a,270,0
def run():
    ways=read()
    Path('evidence').mkdir(exist_ok=True)
    with Path('evidence/pinckney.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['Sightline','Origin latitude','Origin longitude','Initial azimuth degrees','Street length used, m','Building','Infinite line crosses outline','Nearest perpendicular distance on infinite line, m','Crossings from origin, m (negative behind)','OSM attribution https://www.openstreetmap.org/copyright'])
        for name,start,az,metres in getlines(ways):
            print(name,round(az,3),round(metres,1),'m')
            for k,(pts,label,ver) in ways.items():
                if k in (8647351,380662085):continue
                crossed,dist,seg=geometry(pts,start,az)
                v=' / '.join(f'{x:.1f}' for x in seg)
                link=f'https://www.openstreetmap.org/way/{k}/history/{ver}'
                w.writerow([name,*start,f'{az:.6f}',round(metres,1),label,crossed,round(dist,1),v,link])
                if name=='Entire street' or k==32517707:print('  ',label,v or 'miss '+str(round(dist,1)))
if __name__=='__main__':run()
