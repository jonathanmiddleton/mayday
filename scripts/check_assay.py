"""Check the two distinct position formats on the sixth page of Winter 2024.
The rounded published Canberra feature coordinate, not the location of any
particular antenna, is the comparison point. Map data © OpenStreetMap contributors.
"""
import csv,sys
from pathlib import Path
from pyproj import Transformer
from check_boston import fetch
from check_wharves import calculate,G
from check_cambridge import inside

def run():
    out=Path('evidence')
    out.mkdir(exist_ok=True)
    shape=out/'fedny-outline.csv'
    ident=278042228
    if not shape.exists() or '--refresh' in sys.argv:
        data=fetch('fedny',ident)
        coords={o['id']:(o['lat'],o['lon'])for o in data if o['type']=='node'}
        way=next(o for o in data if o['type']=='way' and o['id']==ident)
        assert way['version']==12
        with shape.open('w',newline='')as f:
            w=csv.writer(f)
            w.writerow(['latitude','longitude','way','version','credit'])
            for n in way['nodes']:w.writerow([*coords[n],ident,way['version'],'© OpenStreetMap contributors | ODbL | https://www.openstreetmap.org/copyright'])
    vertices=[(float(r['latitude']),float(r['longitude'])) for r in csv.DictReader(shape.open())]
    bank=(40.7084,-74.0087)
    assert vertices[0]==vertices[-1] and inside(*bank,vertices)
    # In a UTM zone identifier the letter H is the latitude band, southern hemisphere.
    t=Transformer.from_crs(32755,4326,always_xy=True)
    u=Transformer.from_crs(4326,32755,always_xy=True)
    utm=(679955,6080640)
    x,y=t.transform(*utm)
    match=(-(35+24/60+5/3600),148+58/60+54/3600)
    east,north=u.transform(*match[::-1])
    assert -40<=y< -32 and (round(east),round(north))==utm
    residual=G.Inverse(y,x,*match)['s12']
    assert residual < 0.4
    with (out/'assay.csv').open('w',newline='')as f:
        w=csv.writer(f)
        w.writerow(['place','latitude','longitude','comparison','metres','utm_55s_east','utm_55s_north'])
        w.writerow(['NY Fed',*bank,'inside to closest boundary',round(calculate(*bank,vertices),3),'',''])
        w.writerow(['printed grid',y,x,'from published coordinates',round(residual,3),*utm])
        w.writerow(['Canberra complex',*match,'from printed grid',round(residual,3),round(east,3),round(north,3)])
    print((out/'assay.csv').read_text())
if __name__=='__main__':run()
