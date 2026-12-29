"""Compare both Boston positions with the early transcription, on WGS84.
The 2000 web comment uses W twice. The author names Boston so the first
value is treated as north, as in the two notices. Distances to the street
and building are to nearest linked segment, using an azimuthal equidistant
projection centered on each point. © OpenStreetMap contributors, ODbL.
"""
import csv
from pathlib import Path
from check_boston import bearing,signed,fetch
points = {'2000 printed':(42.358002,-71.062206),
          '2000 web comment':(42.3508002,-71.062206),
          '2005 printed':(42.350804,-71.062207),
          '2021 printed':(42+21/60+31.57/3600,-(71+3/60+28.1/3600))}
features=[('boston00',405941805,'Boston Athenaeum'),('boston00',117744712,'Congregational House'),
          ('boston05',8651676,'Kneeland Street'),('boston05',8641909,'Knapp Street'),
          ('oldhouse',29608515,'Old State House')]
def segment(a,b):
    x,y=a
    dx,dy=b[0]-x,b[1]-y
    u=max(0,min(1,-(x*dx+y*dy)/(dx*dx+dy*dy or 1)))
    return ((x+u*dx)**2+(y+u*dy)**2)**.5
def run():
    out=Path('evidence/echo.csv')
    out.parent.mkdir(exist_ok=True)
    with out.open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['from','latitude','longitude','to','distance_m','map_feature'])
        for i,(k,q) in enumerate(points.items()):
            for label,p in list(points.items())[i+1:]:
                w.writerow([k,*q,label,round(bearing(q,p)[1],4),''])
        for group,ident,what in features:
            data=fetch(group,ident)
            nodes={o['id']:(o['lat'],o['lon']) for o in data if o['type']=='node'}
            way=next(o for o in data if o['type']=='way' and o['id']==ident)
            url=f'https://www.openstreetmap.org/way/{ident}/history/{way["version"]}'
            for k,q in points.items():
                xy=[signed(q,nodes[n],0) for n in way['nodes']]
                w.writerow([k,*q,what,round(min(segment(a,b) for a,b in zip(xy,xy[1:])),3),url])
if __name__=='__main__':run()
