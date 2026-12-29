"""Recompute the two June 1989 midnight readings. Needs requests. Both epochs are 00:00 UT.
Run with --year to check all midnights in calendar 1989.
The source is JPL Horizons Observer quantity 2 at the geocenter. No musical material is used.
"""
import csv
import datetime as dt
import time, sys
from pathlib import Path
import requests
BASE='https://ssd.jpl.nasa.gov/api/horizons.api'
DST=Path('evidence')
BODIES={'Sun':10,'Moon':301,'Mercury':199,'Venus':299}
WANTED=[23*60+24,4*60+19,19*60+46,22*60+37]
def fetch(n,year):
    start,end=('1989-01-01','1989-12-31') if year else ('1989-06-25','1989-06-26')
    q=dict(format="text",COMMAND=f"'{n}'",OBJ_DATA="'NO'",MAKE_EPHEM="'YES'",EPHEM_TYPE="'OBSERVER'",CENTER="'500@399'",START_TIME=f"'{start}'",STOP_TIME=f"'{end}'",STEP_SIZE="'1 d'",QUANTITIES="'2'",ANG_FORMAT="'DEG'",EXTRA_PREC="'YES'",CSV_FORMAT="'YES'",CAL_FORMAT="'BOTH'")
    url=requests.Request("GET",BASE,params=q).prepare().url
    cache=Path('.research/sky')/(str(n)+start+'.txt')
    cache.parent.mkdir(parents=True,exist_ok=True)
    if not cache.exists():
        time.sleep(1)
        r=requests.get(url,timeout=45)
        r.raise_for_status()
        if '$$SOE' not in r.text:raise ValueError(r.text[:1000])
        cache.write_text(r.text)
    js=cache.read_text()
    data=js.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()
    values={}
    for line in csv.reader(data):
        day=dt.datetime.strptime(line[0].strip(),'%Y-%b-%d %H:%M').date()
        d=float(line[5])
        values[day]=(line[1].strip(),d)
    return url,values
def calc(year=False):
    sources={}; pos={}
    for b,n in BODIES.items():
        sources[b],pos[b]=fetch(n,year)
    matches=[]
    DST.mkdir(exist_ok=True)
    with (DST/('sky-1989.csv' if year else 'sky-midnights.csv')).open('w',newline='') as fp:
        w=csv.writer(fp)
        w.writerow(['UT_date_at_00_00','JD_UT','body','declination_degrees','unsigned_rounded_arcmin','printed_arcmin','absolute_error_arcmin','matches_to_arcmin','source'])
        for date,(jd,d) in pos['Sun'].items():
            errs=[]
            for (b,data),v in zip(pos.items(),WANTED):
                jd2,x=data[date]
                assert jd2==jd
                m=abs(x)*60
                errs.append(abs(m-v))
                w.writerow([date,jd,b,f'{x:.9f}',round(m),v,f'{abs(m-v):.4f}',int(round(m)==v),sources[b]])
            matches.append((max(errs),str(date),[round(v,3) for v in errs]))
    print('Smallest maximum errors in arcminutes, then day and individual errors')
    for row in sorted(matches)[:5]:print(row)
    print('Matching all four to the minute',sum(x[0]<.5 for x in matches),'out of',len(matches))
if __name__=='__main__': calc('--year' in sys.argv)
