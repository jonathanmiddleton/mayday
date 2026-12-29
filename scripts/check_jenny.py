"""Jenny Geddes on the Strip and two stops in California.
Inputs saved from OpenStreetMap with attribution, common data license and source versions.
Regenerate the inputs with --fetch. They change with edits to ways and referenced nodes.
Outputs are measurements in a local tangent plane and a plan with schematic streets.
"""
from pathlib import Path
import csv, json,sys,math,time
from xml.sax.saxutils import escape
root=Path('evidence')
sites={
 'Vegas':(36.1147,-115.1728,.0045,'strip36',{
   25723909:'Bellagio',25723910:'Spa Tower',22971030:'Fountains',27831697:'Paris',
   27831699:'Eiffel replica',27897921:'Tower west',27897922:'Tower east',
   61239326:'Casino on the NE corner',126267789:'Octavius',1176928048:'Augustus',
   674621870:'South Las Vegas Boulevard',423686458:'East Flamingo Road'}),
 'Los Angeles':(34.0536,-118.2430,.0017,'la23',{6818222557:'Homeboy Diner',1738808199:'Los Angeles place label'}),
 'Julian':(33.0787,-116.6020,.0020,'pc23',{759476829:'Miner’s Diner',526639033:'Mom’s Pie House',526639084:'Apple Alley Bakery',1190963683:'Julian Pie Company'})}
src=root/'jenny-map.json'
if '--fetch' in sys.argv or not src.exists():
 import requests
 out=dict(attribution='© OpenStreetMap contributors',license='https://www.openstreetmap.org/copyright',ODbL='https://opendatacommons.org/licenses/odbl/1-0/',places={})
 for site,(lat,lon,pad,key,ids) in sites.items():
    path=Path('.research/maps')/(key+'.json')
    if path.exists() and '--fetch' not in sys.argv:
        ds=json.loads(path.read_text())['elements']
    else:
        w=pad/math.cos(math.radians(lat))
        b=f'{lon-w:.6f},{lat-pad:.6f},{lon+w:.6f},{lat+pad:.6f}'
        time.sleep(1)
        r=requests.get('https://api.openstreetmap.org/api/0.6/map.json',params={'bbox':b},headers={'User-Agent':'MayDayStudy/1.0 (public landmark comparison)'},timeout=45)
        r.raise_for_status()
        ds=r.json()['elements']
    node={d['id']:[d['lat'],d['lon']]for d in ds if d['type']=='node'}
    for d in ds:
        if d['id'] in ids and d['type'] in ['way','node']:
            tag=ids[d['id']]
            out['places'][tag]=dict(site=site,source='https://www.openstreetmap.org/{}/{}/history/{}'.format(d['type'],d['id'],d['version']),lat_lon=[node[i]for i in d.get('nodes',[d['id']])])
 src.write_text(json.dumps(out,ensure_ascii=False,indent=1))
def to_xy(x,y):
    a,b=x
    rad=math.pi/180; w=math.sqrt(1-0.00669437999014*math.sin(a*rad)**2)
    return [(rad*(d-b)*6378137*math.cos(a*rad)/w,rad*(c-a)*6335439.3273/w**3) for c,d in y]
def nearest(p):
    if len(p)==1:return False,math.hypot(*p[0])
    cross=0;dist=1e6
    for (x,y),(u,v) in zip(p,p[1:]):
        dx,dy=u-x,v-y
        f=min(1,max(0,-(x*dx+y*dy)/(dx*dx+dy*dy or 1)))
        dist=min(dist,math.hypot(x+f*dx,y+f*dy))
        if (x<0)!=(u<0) and y-x*dy/dx>0:cross+=1
    return p[0]==p[-1] and cross%2==1,dist

geo={}
with (root/'jenny.csv').open('w',newline='')as f:
 w=csv.writer(f)
 w.writerow(['site','printed_latitude','printed_longitude','landmark','source','inside_outline','distance_to_point_or_nearest_edge_m'])
 for k,obj in json.loads(src.read_text())['places'].items():
    site=obj['site'];x=sites[site][:2]
    p=geo[k]=to_xy(x,obj['lat_lon'])
    inside,dist=nearest(p)
    w.writerow([site,*x,k,obj['source'],int(inside),round(dist,1)])
    if k in ['Homeboy Diner','Julian Pie Company','Miner’s Diner','Mom’s Pie House','Apple Alley Bakery','Casino on the NE corner','South Las Vegas Boulevard','East Flamingo Road']:print(k,inside,round(dist,1))

# Map of the buildings near the two road labels. Label the towers for comparison with the oblique view.
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 580" width="1100" height="580" role="img" aria-labelledby="jtitle jdesc">',
     '<title id="jtitle">The changing name at one Las Vegas intersection</title>',
     '<desc id="jdesc">The 2020 point is in the roadway by the casino once named the Barbary Coast. Looking northeast across Bellagio gives the view on page eleven in 2022.</desc>',
     '<rect width="1100" height="580" fill="#f5f4ee"/>']
ink='#17333e';petrol='#0f6973';rust='#983b29';gray='#516970'
def text(x,y,s,size=17,color=ink,b=500,anchor='start',opt=''):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{b}" text-anchor="{anchor}" font-family="Arial,sans-serif" fill="{color}" {opt}>{escape(s)}</text>')
def line(x,y,u,v,c='#c4d2d0',sw=1,dash=''):
    out.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{sw}" {dash}/>')
def pos(x,y):return round(394+x*.71,1),round(163-y*.71,1)
def paint(name,col):
    pts=' '.join('{},{}'.format(*pos(*p))for p in geo[name])
    out.append(f'<polygon points="{pts}" fill="{col}"/>')
text(27,40,'The Strip at Flamingo Road',25,ink,700)
line(29,163,717,163,'#d1d9d6',18)
line(394,64,394,513,'#d1d9d6',16)
for i in ['Bellagio','Spa Tower','Fountains','Paris','Eiffel replica','Tower west','Tower east','Octavius','Augustus','Casino on the NE corner']:
    paint(i,'#b6dfe1' if i=='Fountains' else rust if i=='Casino on the NE corner' else petrol if i in ['Bellagio','Spa Tower','Paris','Eiffel replica']else '#8fa4a9')
text(224,84,'Caesars Palace',18,ink,600,'middle')
text(698,144,'The Cromwell in 2020',15,rust,700,'end')
text(639,168,'Flamingo Rd',14,ink,600,'middle')
text(398,447,'Las Vegas Blvd',14,ink,600,'middle','transform="rotate(-90 398 447)"')
text(352,167,'2020',15,rust,700,'middle')
out.append(f'<circle cx="394" cy="163" r="10" fill="#f5f4ee" stroke="{rust}" stroke-width="2"/><circle cx="394" cy="163" r="5" fill="{rust}"/>')
text(443,239,'Bally’s in 2020',16,ink,600)
text(69,246,'Bellagio',18,ink,700)
text(195,385,'Fountains',16,petrol,600)
line(260,369,304,323,petrol,1)
text(139,469,'Spa Tower',15,ink,500)
text(441,383,'Eiffel replica',15,ink,500,'middle')
text(545,413,'Paris',18,ink,700,'middle')
text(51,403,'View in 2022',15,ink,600)
line(52,387,153,325,rust,3,'stroke-dasharray="6 4"')
out.append(f'<path d="M152 325 l-15 1 8 12 Z" fill="{rust}"/>')
line(674,377,674,427,ink,2)
out.append(f'<path d="M674 373 l-7 16 7 -3 7 3 Z" fill="{ink}"/>')
text(674,365,'N',16,ink,700,'middle')
line(560,465,702,465,ink,2)
for x in [560,631,702]:line(x,459,x,470,ink,2)
text(631,488,'200 m',14,ink,500,'middle')
line(740,28,740,509)
text(770,40,'One corner, three names',24,ink,700)
for j,(u,v,z) in enumerate([('2010     Newspaper map','Barbary Coast','An older map labels it 21.'),('2013     Map in the mail','Bill’s Gamblin’ Hall','Closed that February.'),('2020     Cromwell’s paragraph','The Cromwell','The pin falls in the junction.'),('2022     A view from above','Looking northeast','The Bellagio is in front.')]):
 y=89+108*j
 text(770,y,u,16,gray,600)
 text(770,y+31,v,22,rust if j<3 else ink,700)
 text(770,y+58,z,16,ink)
 if j!=3:line(770,y+76,1066,y+76)
line(26,520,1073,520)
text(28,547,'36.1147° N, 115.1728° W     •     Selected outlines © OpenStreetMap contributors, ODbL. Streets simplified.',15,gray)
text(28,568,'Casino names follow the dates of the clippings. The arrow shows an approximate direction of view.',14,gray)
out.append('</svg>')
Path('figures/jenny.svg').write_text('\n'.join(out))
