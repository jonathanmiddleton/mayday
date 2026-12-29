"""Validate the displayed decimal expansions, year, coordinates and copy gaps."""
from pathlib import Path
from decimal import Decimal as D,localcontext
import csv
from math import gcd
from functools import reduce

def pi():
    # Machin's identity, arctan via its alternating series. Guard digits left over.
    def atan_recip(r):
        v=D(1)/r
        s=v
        for n in range(1,210):
            v/=-r*r
            s+=v/(2*n+1)
        return s
    return 16*atan_recip(5)-4*atan_recip(239)

with localcontext() as ctx:
    ctx.prec=215
    val=pi()
    full=str(val)
    phi=str((1+D(5).sqrt())/2)
    rounded=f'{val:.40f}'
    e=str(D(1).exp())
print('May 2000, rounded to 40 decimal places',rounded)
# Outer 3/1/4, then 1/5/9/2 in reading order. First character below Horn
# is the repeated 2 from the border. The plus sign follows the last digit.
assert rounded=='3.141592'+'6535897932384626433832795028841972'
p=full.replace('.','')
assert p.startswith(''.join('3 14 159 2653 58 97 93238 46 264 338'.split()))
assert e.startswith('2.718281828459') and phi.startswith('1.6180339887')
# Separate the four groups from the four fields used above. Retain the sign of
# hemisphere and the two printed places after the point in the base coordinate.
out=Path('evidence')
data=list(csv.DictReader((out/'2000-points.csv').open()))
assert len(data)==20
with (out/'coordinate-endings.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['group','row','axis','as_decimal_degrees','before_last_four','ending','index_in_first_38_digits_of_pi_incl_integer_zero_based'])
    for group in ('la','sa','sf','smu'):
        n=0
        for r in data:
            if r['cluster']!=group: continue
            for axis in ('north','east'):
                s=r[axis]
                assert len(s.split('.')[1])==6
                k=p[:38].find(s[-4:])
                w.writerow([r['cluster'],r['row'],axis,s,s[:-4],s[-4:],k if k>=0 else ''])
                n+=k>=0
        print(group,n,'of 10')
        assert n==(8 if group=="sa" else 0)
        assert n==sum(r[axis][-4:] in p[:41] for r in data if r["cluster"]==group for axis in ("north","east"))
# Printed pi on May 2001 page 1 then both long lines on page 2.
seen='3.1415926'+'53589'+'7932384626433832795028841971693993751058209749445923078089986280348253'+'4211706798214808651328230664709384460955058223172535941745028410270193'
assert seen==full[:69]+full[78:147]+full[156:172]
# Handwritten phi on reverse of the 2003 banner. See check_montage.py.
other='1.61803398874989484820458683436563811772030917980576286213544862270502449707207204189391137484754088075386891752126'
assert other==phi[:68]+phi[78:125]
with (out/'copy-gaps.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['date','constant','first_omitted_character_1based','last_omitted_character_1based','last_ten_before','omitted','first_ten_after'])
    ends=[]
    for d,c,s,a,b in [('2001-05','pi',full,69,78),('2001-05','pi',full,147,156),('2003-02','phi',phi,68,78)]:
        ends.append(b)
        row=[d,c,a+1,b,s[a-10:a],s[a:b],s[b:b+10]]
        w.writerow(row);print(*row)
    print('Largest line length with all gaps at right margin:',reduce(gcd,ends))
    assert reduce(gcd,ends)==78
