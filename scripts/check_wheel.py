"""Recover the date, hour and probable city of the December 2004 astronomical wheel.
Run with --search to test every UT hour 1900-2099. Use --independent for a
JPL DE421 cross-check. Default uses Swiss Ephemeris data files read from
the publisher's public repo, or a previously downloaded local copy.
"""
from pathlib import Path
import csv,datetime as dt,sys,math,time
import numpy as np
from scipy.optimize import least_squares
import swisseph as swe

out=Path('evidence')
eph=Path('.research/eph')
data_url='https://raw.githubusercontent.com/aloistr/swisseph/master/ephe/'
flags=swe.FLG_SWIEPH|swe.FLG_SPEED
names='Sun Moon Mercury Venus Mars Jupiter Saturn Uranus Neptune Pluto'.split()
marked=np.array([18+49/60,295+45/60,352+25/60,27+1/60,307+51/60,
                 168,89+10/60,317+19/60,294+51/60,241+31/60])
cusps=np.array([107+56/60,134+47/60,162+2/60,189+10/60,229+54/60,260+42/60,
                287+56/60,314+47/60,342+2/60,9+10/60,49+54/60,80+42/60])
epoch=swe.julday(2005,5,1,19)
def configure():
    import requests
    eph.mkdir(exist_ok=True,parents=True)
    out.mkdir(exist_ok=True)
    for f in ['sepl_18.se1','semo_18.se1']:
        path=eph/f
        if not path.exists():
            r=requests.get(data_url+f,timeout=45)
            r.raise_for_status()
            path.write_bytes(r.content)
    swe.set_ephe_path(str(eph.absolute()))
def wrap(d):
    return (d+180)%360-180
def longitude(jd,i):
    row,used=swe.calc_ut(jd,i,flags)
    if not used & swe.FLG_SWIEPH: raise RuntimeError('Swiss Ephemeris data missing')
    return row[0]
def sky(jd):
    rows=np.array([swe.calc_ut(jd,i,flags)[0]for i in range(10)])
    return rows[:,0],rows[:,3],longitude(jd,11)
def iso(j):
    return (dt.datetime(2000,1,1,12)+dt.timedelta(seconds=round((j-2451545)*86400))).isoformat()+'Z'
def search():
    # Necessary condition: if every error is <= 3 arcmin, the difference
    # between Sun and Moon longitudes agrees to <= 6 arcmin by triangle inequality.
    start=swe.julday(1900,1,1,0)
    n=24*int(swe.julday(2100,1,1,0)-start)
    hits=[];passed=0;passed2=0
    for h in range(n):
        jd=start+h/24
        sun=longitude(jd,0)
        moon=longitude(jd,1)
        if abs(wrap((moon-sun)-(marked[1]-marked[0])))>.100001:continue
        passed+=1
        node=longitude(jd,11)
        if abs(wrap(sun-marked[0]-node))>.050001:continue
        passed2+=1
        longs,_,node=sky(jd)
        errors=60*wrap(longs-marked-node)
        hits.append((max(abs(errors)),iso(jd)))
        if h%50000==0:print('processed',h,flush=True)
    print('Hours',n,'elongation filter',passed,'then Sun and node',passed2,'then all',sorted(hits)[:5])
    winner=[t for e,t in hits if e<=3.0001]
    assert winner==[iso(epoch)]
    with (out/'wheel-search.csv').open('w',newline='')as f:
        w=csv.writer(f)
        w.writerow(['start_utc','end_exclusive_utc','hours','passing_elongation','also_sun_draconic','matching_all_ten','matching_date_utc'])
        w.writerow([iso(start),iso(start+n/24),n,passed,passed2,len(winner),*winner])
def fit():
    longs,speeds,node=sky(epoch)
    print('JD, true node, mean node',epoch,node,longitude(epoch,10))
    def stats(off):
        errs=60*wrap(longs-off-marked)
        return np.sqrt(np.mean(errs**2)),np.max(abs(errs))
    for typ,v in [('Tropical',0),('True node',node),('Mean node',longitude(epoch,10))]:
        print(typ,'RMS and max arcmin',*np.round(stats(v),3))
    for typ,idx in [('Fagan-Bradley',swe.SIDM_FAGAN_BRADLEY),('Lahiri',swe.SIDM_LAHIRI)]:
        swe.set_sid_mode(idx)
        print(typ,'RMS and max arcmin',*np.round(stats(swe.get_ayanamsa_ut(epoch)),3))
    estimate=np.median(wrap(longs-marked))
    print('Median common offset degrees',estimate,'max discrepancy from true node model',stats(node)[1])
    with (out/'wheel-planets.csv').open('w',newline='')as f:
        w=csv.writer(f)
        w.writerow(['ut','body','printed_deg','ecliptic_lon_deg','true_node_deg','draconic_deg','residual_arcmin','motion_deg_per_day'])
        for name,x,y,d in zip(names,marked,longs,speeds):
            w.writerow([iso(epoch),name,*np.round([x,y,node,(y-node)%360,wrap(y-node-x)*60,d],7)])
    assert stats(node)[1]<2.1
    assert {names[k] for k in np.where(speeds<0)[0]}=={'Jupiter','Pluto'}
    print('Abs. disagreement in Sun–Moon elongation, arcmin',abs(wrap((longs[1]-longs[0])-(marked[1]-marked[0])))*60)
    types={'K':'Koch','P':'Placidus','O':'Porphyry','R':'Regiomontanus','C':'Campanus','A':'Equal','W':'Whole sign'}
    def errors(coord,key='K',t=epoch):
        vals=swe.houses(t,*coord,key.encode())[0]
        return wrap(vals-cusps-longitude(t,11))*60
    def figures(x):
        return [round(float(np.sqrt(np.mean(x*x))),5),round(float(max(abs(x))),5)]
    def best(key,t=epoch,indices=(0,1,2,3,4,5)):
        idx=list(indices)
        if key=='W':return [36.,-115.]  # All whole-sign cusps share a degree. One fixed comparison.
        def objective(x):
            return errors(x,key,t)[idx]
        # Fit a number of common house systems separately. Cusp opposites
        # are redundant. The starting longitudes lie in western North America.
        # Test three starting latitudes. Every system has the same upper meridian except A and W.
        fits=[least_squares(objective,[x,-110],bounds=([-64,-179],[64,179]))for x in [-35,0,35]]
        return min(fits,key=lambda r:r.cost).x
    with (out/'wheel-houses.csv').open('w',newline='')as f:
        w=csv.writer(f)
        w.writerow(['system_or_check','ut','lat','lon','RMS_arcmin','max_abs_arcmin']+['error_house_%d_arcmin'%i for i in range(1,7)])
        def save(name,x,e,t=epoch):
            w.writerow([name,iso(t),*np.round(x,7),*figures(e),*np.round(e[:6],5)])
            print(name,np.round(x,5),figures(e))
        for key,name in types.items():
            x=best(key)
            save(name,x,errors(x,key))
        # Initially use only the horizon and meridian. Check the other four.
        x=best('K',indices=(0,3))
        save('Koch two axes only',x,errors(x))
        for n,pt in [('Las Vegas (UNLV)',[36.175,-(115+8/60+11/3600)]),
                     ('Las Vegas (rounded minutes)',[36+10/60,-115-9/60]),('Tucson',[32.22,-110.96]),
                     ('San Francisco',[37.77,-122.42]),('Dallas',[32.78,-96.80]),
                     ('The Cromwell on the Strip (2020)',[36.1147,-115.1728])]:
            save(n,pt,errors(pt))
        for shift in [-4,-1,1,4]:
            t=epoch+shift/1440
            x=best('K',t)
            save('Koch shifted %d min'%shift,x,errors(x,t=t),t)
    assert max(abs(errors(best('K'))))<.6
def independent():
    # Mean geocentric position is insufficient here. Use apparent positions
    # in the true ecliptic of date and the geometric Moon state for the orbit.
    from skyfield.api import load,load_file
    from skyfield_data import get_skyfield_data_path
    from skyfield.framelib import ecliptic_frame
    t=load.timescale(builtin=True).utc(2005,5,1,19)
    p=load_file(str(Path(get_skyfield_data_path())/'de421.bsp'))
    m=(p['moon']-p['earth']).at(t)
    rot=ecliptic_frame.rotation_at(t)
    x,y,_=np.cross(rot@m.xyz.au,rot@m.velocity.au_per_d)
    asc=np.degrees(np.arctan2(x,-y))%360
    observer=p['earth'].at(t)
    cols=['sun','moon','mercury','venus','mars']+[k.lower()+' barycenter' for k in names[5:]]
    actual=np.array([observer.observe(p[k]).apparent().frame_latlon(ecliptic_frame)[1].degrees for k in cols])
    errs=60*wrap(actual-asc-marked)
    print('DE421 node',asc,'residuals in arcminutes',np.round(errs,3))
    assert np.max(abs(errs))<2.1
    with (out/'wheel-de421.csv').open('w',newline='')as f:
        w=csv.writer(f);w.writerow(['body','draconic_deg','residual_arcmin','true_node_deg'])
        for k,a,e in zip(cols,actual,errs):w.writerow([k,(a-asc)%360,e,asc])
if __name__=='__main__':
    configure()
    fit()
    if '--independent' in sys.argv:independent()
    if '--search' in sys.argv:search()
