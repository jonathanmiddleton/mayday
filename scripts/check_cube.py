"""Compare the 1999 printed decimals to the 1998 MathSoft table and normal order statistics.
Also check the Rubik table in Germany, the May 1995 primes and the outer arithmetic.
No dependence on network apart from optional first retrieval of two public archive pages.
"""
from pathlib import Path
import math,csv,re,datetime,sys
from scipy.integrate import quad
from scipy.special import ndtr
from bs4 import BeautifulSoup
import requests
root=Path('.research/ext')
root.mkdir(exist_ok=True,parents=True)
out=Path('evidence')
out.mkdir(exist_ok=True)
def read(name,url):
    p=root/(name+'.html')
    if not p.exists():
        try:
            r=requests.get(url,timeout=45)
            r.raise_for_status()
            if url.split('/web/')[1][:14]!=r.url.split('/web/')[1][:14]:raise ValueError(r.url)
            p.write_bytes(r.content)
        except Exception as ex:
            print('Web evidence unavailable',ex)
            return None
    return BeautifulSoup(p.read_bytes(),'lxml')
mathsoft='https://web.archive.org/web/19981205102154id_/http://www.mathsoft.com/asolve/constant/table.html'
mannheim='https://web.archive.org/web/19990225140547id_/http://krum.rz.uni-mannheim.de/gap/sem04.html'
records=[('Luther','0.247...',None,None),('Cromwell','0.4159271090',6,'variance'),
         ('Gustavus Adolphus','1.4236003060',8,'mean'),('Calvin','1.2672063606',6,'mean'),
         ('unused row','0.3728971438',8,'variance')]
def moments(n):
    # Max of n independent standard normals has CDF Phi(x)^n.
    def raw(j):
        def density(x):
            return x**j*n*ndtr(x)**(n-1)*math.exp(-x*x/2)/math.sqrt(2*math.pi)
        return quad(density,-14,14,epsabs=1e-13,epsrel=1e-13)[0]
    m=raw(1)
    return {'mean':m,'variance':raw(2)-m*m}
def run(online):
    print('Means and variances')
    s=read('mathsoftTable',mathsoft) if online else None
    rows=[]
    for person,display,n,metric in records:
        if s:
            tags=[t.parent for t in s.find_all('td') if t.get_text(strip=True).startswith(display)]
            assert len(tags)==1
            label=' '.join(tags[0].stripped_strings)
            assert ('extreme value' if n else 'abundant') in label.lower()
        if n:
            val=moments(n)[metric]
            print(person,display,round(val,13))
            if person=='unused row':assert abs(val-float(display))>5e-11
            else:assert f'{val:.10f}'==display
        else:val=None
        rows.append([person,display,n,metric or 'abundant number density',f'{val:.13f}' if n else '',mathsoft])
    # Closed form for the second raw moment in the MathSoft discussion.
    v=moments(6)
    assert abs(v['mean']**2+v['variance']-(1+5*math.sqrt(3)/(4*math.pi)+15*math.sqrt(3)/(2*math.pi**2)*math.asin(1/4)))<1e-13
    with (out/'cube-decimals.csv').open('w',newline='')as f:
        w=csv.writer(f);w.writerow(['label','1998 table digits','normal sample size','what it measures','computed value for normals','source'])
        w.writerows(rows)
    if online:
        g=read('mannheim',mannheim)
        if g:
            table=' '.join(g.stripped_strings)
            assert 'cube cube_ecken cube_kanten 3^7 S(8) 2^11 S(12)' in table
            print('All seven headings from Mannheim in order.')
    # The May 1995 square
    shown=[[607,613,617,619],[661,673,677,683],[739,743,751,757],[811,821,823,827]]
    primes=[k for k in range(2,828) if all(k%d for d in range(2,math.isqrt(k)+1))]
    for i,row in enumerate(shown,1):
        print([primes.index(k)+1 for k in row])
        for j,k in enumerate(row,1):assert primes.index(k)+1==100+10*i+j
    # Counts around December 1999 and May 2000
    edge=[[64,92,81,94,48,77,67,63,50,61,83,78],
          [78,113,118,121,126,69,66,29,26,21,18,73],
          [71,59,54,57,87,74,68,88,85,90,52,73],
          [64,31,24,23,16,75,76,115,116,123,124,71]]
    for e in edge:assert sum(e)==858
    print('All four border sums equal 858.')
    for num in ['2451355.166','2451721.479166']:
        value=datetime.datetime(2000,1,1,12)+datetime.timedelta(days=float(num)-2451545)
        print(num,value,'UT')
        assert (value.month,value.day)==(6,25)
if __name__=='__main__':run('--offline' not in sys.argv)
