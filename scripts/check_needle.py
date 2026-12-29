"""Check the printed positions against the archived US Board on Geographic Names
Arizona gazetteer, feature coordinates only. Run from the investigation directory.
The 2015 point and 2023 comparison points are manual readings of the facsimiles.
No feature identification or numerical agreement implies a physical cache or safe access.
"""
import csv, requests, itertools
from pathlib import Path
from geographiclib.geodesic import Geodesic
from scipy.spatial import cKDTree
import numpy as np
URL="https://prd-tnm.s3.amazonaws.com/StagedProducts/GeographicNames/Archive/MainDomestic/AZ_Features_20210825.txt"
URL14="https://web.archive.org/web/20141208031205id_/http://en.wikipedia.org/wiki/Weavers_Needle"
URL15="http://www.maydaymystery.org/mayday/offsite/15-dec2.jpg"
URL23A="http://www.maydaymystery.org/mayday/offsite/mayday2023/005.PNG"
URL23B="http://www.maydaymystery.org/mayday/offsite/mayday12022023/001.jpg"
URL26="http://www.maydaymystery.org/mayday/texts/26-dec6.html"
def data():
    path=Path('.research/ext/AZ_Features_20210825.txt')
    if not path.exists():
        path.parent.mkdir(parents=True,exist_ok=True)
        req=requests.get(URL,timeout=70)
        req.raise_for_status()
        path.write_bytes(req.content)
    return list(csv.DictReader(path.read_text(encoding='utf-8-sig').splitlines(),delimiter='|'))
def xyz(latlon):
    lat,lon=np.deg2rad(latlon).T
    return np.column_stack([np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)])
def measure(p,q):
    inv=Geodesic.WGS84.Inverse(*p,*q)
    return inv['s12'], inv['azi1'] % 360
def dec(s):
    return int(s[:2])+int(s[2:4])/60+int(s[4:9])/3600000,-int(s[9:12])-int(s[12:14])/60-int(s[14:])/3600000
def valid(s):
    return (int(s[:2])<=90 and int(s[9:12])<=180 and
            max(map(int,(s[2],s[4],s[12],s[14])))<6)
def fmt(s):
    return f'{s[:2]}°{s[2:4]}′{s[4:6]}.{s[6:9]}″ N {s[9:12]}°{s[12:14]}′{s[14:16]}.{s[16:]}″ W'
def historic_map():
    import pyproj
    directory=Path('.research/proj')
    directory.mkdir(parents=True,exist_ok=True)
    grid=directory/'us_noaa_conus.tif'
    if not grid.exists():
        r=requests.get("https://cdn.proj.org/"+grid.name,timeout=70)
        r.raise_for_status()
        grid.write_bytes(r.content)
    pyproj.datadir.append_data_dir(str(directory.resolve()))
    tr=pyproj.Transformer.from_pipeline('+proj=hgridshift +grids=us_noaa_conus.tif')
    lon,lat=tr.transform(-111-22/60-11/3600,33+25/60+59/3600)
    print("Map grid comparison",lat,lon)
    assert (round(lat,7),round(lon,7))==(33.4331056,-111.3704066)
def run():
    historic_map()
    source=data(); ids={o['FEATURE_ID']:i for i,o in enumerate(source)}
    pts=np.array([(float(r['PRIM_LAT_DEC']),float(r['PRIM_LONG_DEC'])) for r in source])
    assert len(pts)==48514
    assert np.allclose(pts[ids['35931']],[33.4331056,-111.3704066],rtol=0,atol=1e-9)
    assert source[ids['35931']]['FEATURE_NAME']=='Weavers Needle'
    tree=cKDTree(xyz(pts))
    def best(p):
        # Chord distance supplies a complete shortlist. One degree of angular
        # distance costs >= 110.56 km on WGS84. 6,330 km is a lower bound on
        # the two radii of curvature. Include every possible closer record.
        x=xyz([p])[0]
        j=tree.query(x)[1]
        bound=measure(p,pts[j])[0]/6330000+1e-10
        cand=tree.query_ball_point(x,bound)
        return min((measure(p,pts[i])[0],i) for i in cand)
    orig='3322591841112213467'
    one=sorted({orig[:i]+x+orig[i+1:] for i in range(len(orig))
                for x in '0123456789' if x!=orig[i] and valid(orig[:i]+x+orig[i+1:])})
    allmins=[f'33{m:02d}59184111{n:02d}13467' for m,n in itertools.product(range(60),repeat=2)]
    out=Path('evidence');out.mkdir(exist_ok=True)
    with (out/'needle.csv').open('w',newline='') as file:
        writer=csv.writer(file)
        writer.writerow(['test','print or variant','latitude','longitude','feature id','nearest name or test object','GNIS north','GNIS east','offset m','bearing to feature','ad'])
        def row(desc,label,p,i,ad):
            d,a=measure(p,pts[i]);r=source[i]
            writer.writerow([desc,label,f'{p[0]:.10f}',f'{p[1]:.10f}',r['FEATURE_ID'],r['FEATURE_NAME'],*pts[i],round(d,4),round(a,6),ad])
        row('printed','original',dec(orig),best(dec(orig))[1],URL15)
        row('printed','versus Needle',dec(orig),ids['35931'],URL15)
        for desc,strings in [('one digit',one),('all minutes',allmins)]:
            near=sorted((best(dec(s)),s) for s in strings)
            print(desc,len(strings),[(fmt(s),round(d,4),source[i]['FEATURE_NAME']) for (d,i),s in near[:4]])
            for (_,i),s in near[:(len(near) if desc=='one digit' else 10)]:
                row(desc,fmt(s),dec(s),i,URL15)
            assert len(one)==144 and len(allmins)==3600
            assert near[0][0][1]==ids['35931'] and near[0][0][0]<.15
        others=[('May 2023, west presumed',(33+22/60+49/3600,-111-21/60-36/3600),URL23A),
                ('December 2023, Children',(33+27/60+52/3600,-111-12/60-28/3600),URL23B),
                ('December 2023, Bradwardine',(33.4344,-111.3719),URL23B)]
        for lab,p,ad in others:
            row('comparison',lab,p,best(p)[1],ad)
        for code in ['35931','31914','2057450']:
            row('landmark',code,dec(orig),ids[code],URL15)
        print('May 2023 to Dec 2015',measure(others[0][1],dec(orig)))
        print('Bradwardine to Needle',measure(others[2][1],pts[ids['35931']]))
if __name__=='__main__':run()
