"""Plate solution for the printed sky chart on December 2024 sheet 5.
Reads positions only. Requires numpy, scipy, requests, skyfield and skyfield-data.
Star positions are Hipparcos ICRS, unpropagated J1991.25. The chart is small
enough for this. Never use this approximation for precision astrometry.
"""
from pathlib import Path
import csv,requests
import numpy as np
from scipy.optimize import least_squares
from skyfield.api import load,load_file
from skyfield_data import get_skyfield_data_path

hip_url='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I%2F239%2Fhip_main&Vmag=%3C%3D5&-out=HIP%2CVmag%2CRAICRS%2CDEICRS&-out.max=12000'
jpl='https://ssd.jpl.nasa.gov/api/horizons.api'
cache=Path('.research/sky')
def read(url,name,params=None):
    path=cache/name
    if not path.exists():
        cache.mkdir(parents=True,exist_ok=True)
        r=requests.get(url,params=params,timeout=55)
        r.raise_for_status()
        path.write_bytes(r.content)
        path.with_suffix('.url').write_text(r.url)
    return path.read_text()
def stars():
    data=read(hip_url,'hip.tsv').splitlines()
    return {int(t[0]):[float(t[2]),float(t[3])]for t in map(str.split,data) if len(t)==4 and t[0].isdigit()}
# Pixel centers x from the left, y from the top of the archive's 620 x 815 image.
# Includes delta Aquilae (HIP 95501), initially confused with lambda (93805)
# which is the next dot to the lower right. No wandering body is used to fit.
marked={80763:(502,159),85927:(445,271),85696:(450,271),82396:(497,223),
        82514:(507,250),81266:(498,174),78265:(543,136),78401:(530,117),
        78820:(515,104),88635:(378,246),89931:(354,250),90185:(363,284),
        90496:(332,225),92041:(309,246),92855:(293,246),93506:(291,276),
        93864:(278,262),100064:(130,188),100345:(128,206),99473:(131,107),
        95501:(197,74)}
def project(p,ad):
    # Rotate at center a0,d0, project stereographically, rotate in plane,
    # scale and translate. Left and up on the picture are the positive sky axes.
    a0,d0,ang=np.deg2rad(p[:3])
    s,x0,y0=p[3:]
    a,d=np.deg2rad(np.asarray(ad).T)
    X=-np.cos(d)*np.sin(a-a0)
    Y=np.cos(d)*np.cos(a-a0)*np.sin(d0)-np.sin(d)*np.cos(d0)
    Z=np.cos(d)*np.cos(a-a0)*np.cos(d0)+np.sin(d)*np.sin(d0)
    fac=2*s/(1+Z)
    x=fac*(X*np.cos(ang)-Y*np.sin(ang))+x0
    y=fac*(Y*np.cos(ang)+X*np.sin(ang))+y0
    return np.column_stack([x,y])
def fit(hip,marks=marked,lat=None):
    ad=np.array([hip[h]for h in marks])
    xy=np.array(list(marks.values()))
    p0=np.array([250.,40.,-25.,270.,330.,-155.])
    free=lambda p:p if lat is None else np.insert(p,1,lat)
    r=least_squares(lambda p:(project(free(p),ad)-xy).ravel(),p0 if lat is None else np.delete(p0,1))
    return free(r.x),np.mean(r.fun**2)**.5
def skyrows(p):
    ts=load.timescale(builtin=True)
    ep=load_file(str(Path(get_skyfield_data_path())/'de421.bsp'))
    a,d=np.deg2rad(p[:2])
    unit=[np.cos(a)*np.cos(d),np.sin(a)*np.cos(d),np.sin(d)]
    for day in [15,25,26,36]:
        # For a reference meridian at 90 W, local mean solar time is UT - 6h.
        t=ts.utc(1986,3,day,10)
        x,y,z=t.M@unit
        lst=(np.rad2deg(np.arctan2(y,x))/15)%24
        h=10+((lst-t.gast+6+12)%24-12)/1.0027379
        print(t.utc_strftime('%b %d'),'LST and local solar hour at 90 W',round(lst,4),round(h-6,3))
    # Reference epoch 10:30 UTC every day. No local parallax correction,
    # as in a conventional finder chart. Original time convention unknown.
    for name,data in {
        'Moon':[(29,574,81),(30,504,145),(31,423,203),(32,333,246),(33,235,273),(34,128,287)],
        'Mars':[(15,405,178),(25,372,195),(36,341,210)],
        'Saturn barycenter':[(25,477,126)]}.items():
        for day,x,y in data:
            t=ts.utc(1986,3,day,10,30)
            ra,dec,_=ep['earth'].at(t).observe(ep[name.lower()]).apparent().radec()
            yield [name,t.utc_strftime('%Y-%m-%d %H:%M'),[ra.hours*15,dec.degrees],[x,y]]
    q=dict(format="text",COMMAND="'90000030;'",OBJ_DATA="'NO'",MAKE_EPHEM="'YES'",EPHEM_TYPE="'OBSERVER'",CENTER="'500@399'",START_TIME="'1986-03-14'",STOP_TIME="'1986-04-07'",STEP_SIZE="'1 h'",QUANTITIES="'1,2,9'",ANG_FORMAT="'DEG'",EXTRA_PREC="'YES'",CSV_FORMAT="'YES'",CAL_FORMAT="'BOTH'")
    tab=read(jpl,'halley1986.txt',q)
    assert '1P/Halley' in tab
    r=list(csv.reader(tab.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()))
    for day,x,y in [(15,175,254),(25,254,292),(36,478,320)]:
        i=(day-14)*24
        yield ['1P/Halley',r[i][0].strip(),list(map(float,r[i][4:6])),[x,y]]
def run():
    hip=stars()
    p,rms=fit(hip)
    assert 39<p[1]<41 and rms<.5
    print('center RA and Dec, turn, scale, center x and y',np.round(p,4),'rms',round(rms,4))
    print('free center Dec, range with one star dropped',np.round(np.percentile([fit(hip,{k:v for k,v in marked.items() if k!=i})[0][1] for i in marked],[0,100]),3))
    for d in [40,32.23,54+21.3/60,55]:
        print('rms with Dec fixed',round(d,4),round(fit(hip,lat=d)[1],4))
    for a in [-45,0]:
        ang=np.deg2rad(a-p[2])
        print('horizon azimuth',180+a,'pixels',np.round(p[4:]+2*p[3]*np.array([np.sin(ang),np.cos(ang)]),1))
    Path('evidence').mkdir(exist_ok=True)
    rows=[['HIP '+str(h),'J1991.25',hip[h],xy]for h,xy in marked.items()]
    other=list(skyrows(p))
    with open('evidence/halley.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['body','epoch_or_UT','RA_deg','declination_deg','x_image','y_image','x_projected','y_projected','error_px','fit_or_check'])
        for name,date,ad,xy in rows+other:
            pt=project(p,np.array([ad]))[0]
            err=float(np.linalg.norm(pt-xy))
            use='fit' if name.startswith('HIP') else 'check'
            if use=='check':print(name,date,round(err,2))
            w.writerow([name,date,*np.round(ad,6),*xy,*np.round(pt,4),round(err,4),use])
if __name__=='__main__':run()
