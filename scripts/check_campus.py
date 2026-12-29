"""Check whether the last May 2026 coordinate is on Bridwell Library's mapped footprint.
OpenStreetMap contributors, ODbL. Requires requests. No location history is used.
"""
from pathlib import Path
import json, requests
url='https://api.openstreetmap.org/api/0.6/way/289392141/full.json'
def run():
    r=requests.get(url,timeout=35,headers={'User-Agent':'MaydayResearch/1.0 public library reference'})
    r.raise_for_status()
    obj=r.json()['elements']
    w=next(n for n in obj if n['type']=='way' and n['id']==289392141)
    points={n['id']:(n['lon'],n['lat']) for n in obj if n['type']=='node'}
    v=[points[n] for n in w['nodes']]
    assert v[0]==v[-1]
    x,y=-96.785732,32.8403
    hits=sum(1 for (x1,y1),(x2,y2) in zip(v,v[1:])
             if (y1<y)!=(y2<y) and x1+(y-y1)*(x2-x1)/(y2-y1)>x)
    print(w['tags']['name'],w['id'],'version',w['version'],w['timestamp'],'contains the point',bool(hits%2))
if __name__=='__main__':run()
