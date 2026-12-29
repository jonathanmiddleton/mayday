"""Check public geographical references in the three 2026 May Day installments.
Requires geographiclib and pygeomag. All latitudes and longitudes are in degrees, east positive.
The route tests interpret the indicated bearing as clockwise from true north.
"""
import csv, math
from pathlib import Path
from geographiclib.geodesic import Geodesic
from pygeomag import GeoMag
NM=1852
W=Geodesic.WGS84
MEAN=Geodesic(6371000,0)
mombasa=(-4.06370,39.67606)
repeat=(-(4+3/60+49/3600),39+40/60+34.4/3600)
usno=(38+55/60+17/3600,-(77+4/60+1/3600))
exchange=(18.92988,72.83320)  # GeoNames 6619701
points={'Mombasa':mombasa,'Rendezvous':repeat,'Zanzibar':(-6.2,39.2),
        'Cape Town':(-33.9,18.4),'Naval Observatory':usno,
        'SMU coordinate':(32.8403,-96.785732)}
def direct(g,start,angle=54.0,miles=2399.0):
    d=g.Direct(*start,angle,miles*NM)
    return d['lat2'],d['lon2']
def inverse(g,a,b):
    d=g.Inverse(*a,*b)
    return d['azi1']%360,d['s12']/NM
def rhumb(a,b):
    y1,x1,y2,x2=map(math.radians,[*a,*b])
    dpsi=math.log(math.tan(math.pi/4+y2/2)/math.tan(math.pi/4+y1/2))
    t=math.atan2(x2-x1,dpsi)
    return math.degrees(t)%360,6371000*(y2-y1)/math.cos(t)/NM
def run():
    out=Path('evidence')
    out.mkdir(exist_ok=True)
    print('Two printed fixes separated by',round(W.Inverse(*mombasa,*repeat)['s12'],3),'metres.')
    print('Mean sphere constant-bearing course to BSE, degrees and NM',rhumb(mombasa,exchange))
    sites = {
        'Mora':(18+55/60,72+56/60),
        '1989 as degrees and minutes':(19,72+48/60),
        '1989 as decimal degrees':(19,72.48),
        'Apollo Bandar':(18+55/60,72+50/60),
        'Trombay':(19+2/60,72+57/60),
        'Bombay Stock Exchange':exchange,
        'INBOM':(18+58/60,72+49/60),
        'Mumbai Port Authority':(18+54/60,72+49/60)
    }
    print('Bearing rounding width at endpoint (NM)',inverse(W,direct(W,mombasa,53.5),direct(W,mombasa,54.5))[1])
    d = GeoMag().calculate(*mombasa,alt=0,time=2026+339/365).d
    print('December 6 WMM2025 magnetic declination at departure',d,'endpoint from 54 magnetic',direct(W,mombasa,54+d))
    with (out/'harbour.csv').open('w',newline='') as f:
        c = csv.writer(f)
        c.writerow(['model','site','lat','lon','bearing_from_Mombasa','distance_nm','residual_to_endpoint_nm','both_round'])
        for label,g in [('WGS84',W),('sphere 6371 km',MEAN)]:
            for name,q in sites.items():
                a,b=inverse(g,mombasa,q)
                r=inverse(g,direct(g,mombasa),q)[1]
                c.writerow([label,name, *[round(x,7) for x in (*q,a,b,r)],(round(a),round(b))==(54,2399)])
    assert tuple(round(u*60) for u in direct(W,mombasa))==tuple(round(u*60) for u in sites['Mora'])
    with (out/'course.csv').open('w',newline='') as f:
        c=csv.writer(f)
        c.writerow(['model','start','start_lat','start_lon','bearing_deg','length_nm','end_lat','end_lon','remaining_to_BSE_nm','bearing_to_BSE_deg','distance_to_BSE_nm'])
        for label,g in [('WGS84',W),('sphere 6371 km',MEAN)]:
            for k,p in points.items():
                q=direct(g,p)
                d=inverse(g,q,exchange)[1]
                t,l=inverse(g,p,exchange)
                row=[label,k,*p,54,2399,*q,d,t,l]
                print(label,k,'arrive %.5f %.5f, residual %.3f NM, inverse %.3f degrees for %.3f NM'%(*q,d,t,l))
                c.writerow([round(x,7) if isinstance(x,float) else x for x in row])
if __name__=='__main__': run()
