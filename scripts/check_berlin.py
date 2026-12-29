"""Verify the independent hotel captures and quantify the ambiguity of the map.
Run from the project root. Pass --offline to test the geometric models alone.
The image coordinates refer to the published 1500 x 2403 scan, in pixels
relative to its upper left. Image measurements are good to about 1-2 pixels.
"""
from pathlib import Path
import csv, math, sys
import numpy as np

def hotel():
    import requests
    from bs4 import BeautifulSoup
    sources=[('berlinhotel03','20030423144857',''),('berlinhru','20050825192830','ru/main.php')]
    d=Path('.research/ext')
    d.mkdir(exist_ok=True,parents=True)
    motto='das freundliche Hotel direkt am Kurfürstendamm'
    with open('evidence/hotel.csv','w',newline='')as out:
        w=csv.writer(out)
        w.writerow(['capture','source','German slogan in title','match in body','ad'])
        for name,t,part in sources:
            p=d/(name+'.html')
            url='https://web.archive.org/web/'+t+'id_/http://www.hotel-california.de/'+part
            if not p.is_file():
                r=requests.get(url,timeout=50)
                r.raise_for_status()
                if t not in r.url:raise ValueError('different capture '+r.url)
                p.write_bytes(r.content)
            s=BeautifulSoup(p.read_bytes().decode('cp1252'),'lxml')
            assert motto in s.title.get_text()
            plain=''.join(s.body.stripped_strings)
            key,notice=('Добро пожаловать в гостиницу «Калифорния»','December 2008') if part else ('Kurfürstendamm 35','May 2003')
            # Initial D is a separate drop cap. Remove all typesetting gaps on both sides.
            assert ''.join(key.split()) in ''.join(plain.split())
            w.writerow([t,url,'yes',key,notice])
            print(notice,'checked on',t[:8])

def berlin():
    # Exact landmark labels on http://www.maydaymystery.org/mayday/offsite/03-may1big.jpg
    # Horizontal and vertical offsets undo the margins of the measured rectangle.
    centers=np.array([[505.25,110.75],[415.75,210.0],[343.25,384.75]])+np.array([9,1523])
    # Public 600 x 557 CD image 11sphere.jpg. Use centers on the BACK of the sphere.
    original=[[293.75,31],[368.5,64.25],[436,168],[451.25,249.25]]
    # Orthographic images of points on one meridian are affine images of points
    # (cos t, sin t), where t is angular distance from the pole.
    def meridian(a):
        t=np.deg2rad([0,a,90-a,90])
        return np.c_[np.cos(t),np.sin(t)]
    cases=[('disk drawing',original),
           ('equally spaced',meridian(30)),('arctic circle and tropic',meridian(23.44))]
    results=[]
    for name,src in cases:
        # One affine transformation with no spare parameters for each three-point fit.
        A=np.c_[src,np.ones(4)]
        P=np.linalg.solve(A[:3],centers)
        assert np.max(np.abs(A[:3]@P-centers))<1e-6
        prediction=A[3]@P
        results.append([name,*prediction])
    spread=max(math.dist(v[1:],w[1:]) for v in results for w in results)
    assert spread>140
    print('Fits through the same three points separate by up to',round(spread),'pixels at 36')
    with open('evidence/berlin-map.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['1500 x 2403 scan','label','x from left','y from top','status'])
        for k,(x,y) in zip([1,9,21],centers):
            w.writerow(['measured label',k,round(x),round(y),'observed'])
        for name,x,y in results:
            w.writerow([name,36,round(x),round(y),'hypothetical projection'])
if __name__=='__main__':
    Path('evidence').mkdir(exist_ok=True)
    berlin()
    if '--offline' not in sys.argv:hotel()
