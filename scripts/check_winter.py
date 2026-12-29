"""Two different ways to recover the same 12 by 12 magic square.
The 2001 test uses SEVEN interior entries and no part of the 1999 border.
Pure Python. All printed row and column numbers in the input start at 1.
"""
import csv
from itertools import combinations, product
from math import factorial
from pathlib import Path

N = 12
H = 6
L = 143
# December 1, 1999. Sides read top to bottom. Last row read left to right.
top = [64,92,81,94,48,77,67,63,50,61,83,78]
left = [64,31,24,23,16,75,76,115,116,123,124,71]
right = [78,113,118,121,126,69,66,29,26,21,18,73]
bottom = [71,59,54,57,87,74,68,88,85,90,52,73]
# December 5, 2001. Skip the P.O. box, ZIP code and longitude. Delay the slashed-zero question.
printed = [(1,1,64),(1,12,78),(3,3,41),(3,6,117),(4,5,39),(4,12,121),
           (6,2,55),(6,5,91),(7,1,76),(7,5,60),(8,1,115),(8,4,13),
           (8,7,112),(9,1,116),(9,5,100),(9,9,102),(9,12,26),(10,3,106),
           (10,8,36),(10,11,104),(11,3,141),(11,7,127),(12,1,71),(12,12,73)]
clues = [(3,6,117),(6,2,55),(7,5,60),(8,4,13),(10,3,106),(11,7,127),(3,3,41)]
inner = [e for e in printed if 1<e[0]<12 and 1<e[1]<12]
assert set(clues)<=set(inner) and len(inner)==15 and len(printed)==24
assert sum(n for i,j,n in printed)==1984

def from_edges():
    m = [top[:]]
    for y in left[1:]:
        r = [y]
        for j in range(1,N):
            r.append(2*L-m[-1][j-1]-m[-1][j]-r[-1])
        m.append(r)
    assert [r[-1] for r in m]==right and m[-1]==bottom
    return m

def split(a=(0,),b=(0,),taken=frozenset((0,))):
    """A and B distinct roles. Add the smallest missing sum to exactly one set.
    The least missing sum m cannot be a new x + y with x,y positive:
    x and y are smaller than m, so at least one already covered sum
    would be duplicated by the new x + 0 or 0 + y.
    """
    if len(taken)==N*N:
        assert len(a)==len(b)==N
        yield a,b
        return
    m = next(i for i in range(N*N) if i not in taken)
    if len(a)<N and m+b[-1]<=L:
        plus = {m+t for t in b}
        if not taken.intersection(plus):
            yield from split(a+(m,),b,taken|plus)
    if len(b)<N and m+a[-1]<=L:
        plus = {m+t for t in a}
        if not taken.intersection(plus):
            yield from split(a,b+(m,),taken|plus)

def inverse(pair):
    a,b = pair
    r = [2*i-max(a) for i in a]
    c = [2*j-max(b) for j in b]
    assert r==[-v for v in reversed(r)] and c==[-v for v in reversed(c)]
    assert max(a)+max(b)==L and not (0 in r or 0 in c)
    # Keys are normalized sums a+b (0 through 143). Values are the centered components.
    f = {(x+y+L)//2:(x,y) for x,y in product(r,c)}
    assert set(f)==set(range(144))
    return f

def pin(f,entries):
    r,c={},{}
    for i,j,v in entries:
        x,y=f[v if (i+j)%2==0 else L-v]
        if i>H: x,i=-x,i-H
        if j>H: y,j=-y,j-H
        if r.setdefault(i,x)!=x or c.setdefault(j,y)!=y:
            return None
    if len({abs(i) for i in r.values()})<len(r) or len({abs(j) for j in c.values()})<len(c):
        return None
    return r,c

def choices(n):
    return factorial(n)*2**n

def remaining(forms,entries):
    count=0
    for f in forms:
        t=pin(f,entries)
        if t:
            r,c=t
            count+=choices(H-len(r))*choices(H-len(c))
    return count

def full(forms,entries):
    """For sets of givens that already touch all six row and column pairs."""
    for f in forms:
        state=pin(f,entries)
        if not state: continue
        r,c=state
        assert len(r)==len(c)==H
        x,y=[[d[i] for i in range(1,H+1)] for d in (r,c)]
        u,v=[t+[-z for z in t] for t in (x,y)]
        m=[[(L+(-1)**(i+j)*(u[i]+v[j]))//2 for j in range(N)] for i in range(N)]
        verify(m)
        assert all(m[i-1][j-1]==n for i,j,n in entries)
        yield m,x,y

def verify(m):
    assert sorted(sum(m,[]))==list(range(N*N))
    assert all(sum(r)==858 for r in m+list(zip(*m)))
    for i in range(N):
        for d in [-1,1]:
            assert sum(m[j][(i+d*j)%N] for j in range(N))==858
        for j in range(N):
            assert m[i][j]+m[(i+6)%N][(j+6)%N]==143
            assert sum(m[(i+di)%N][(j+dj)%N] for di,dj in product(range(2),repeat=2))==286

def check():
    forms = [inverse(p) for p in split()]
    assert len(forms)==84
    counts=[remaining(forms,clues[:k]) for k in range(8)]
    assert counts==[178362777600,1238630400,12091392,96768,1664,16,2,1]
    # OEIS A051235 for n=3, up to rotations/reflections
    assert counts[0]==8*22295347200
    two=list(full(forms,clues[:6]))
    assert len(two)==2
    [(m,x,y)]=list(full(forms,clues))
    assert m==from_edges()
    assert all(m[i-1][j-1]==v for i,j,v in printed)
    assert m[4][4]==0 and m[10][7]==3
    assert remaining(forms, [t for t in printed if t[2] not in (104,141,127,71)])==2
    assert remaining(forms, [t for t in printed if t[2] not in (104,141,127,71)]+[(5,5,0)])==1
    other=next(s for s,_,_ in two if s!=m)
    assert sum(m[i][j]==other[i][j] for i in range(N) for j in range(N))==12
    assert sum(m[i][j]==other[i][j] for i,j in product(range(N),repeat=2) if {i,j} & {0,11})==4
    return m,other,x,y,counts,forms

if __name__=='__main__':
    m,other,x,y,counts,forms=check()
    print('row components',x,'column components',y)
    print('counts',counts,'r3c3 alternatives',m[2][2],other[2][2])
    for k in (6,7):
        # An unused pair of rows or columns would allow a swap, hence no uniqueness.
        covers=[t for t in combinations(inner,k) if len({i%H for i,j,n in t})==len({j%H for i,j,n in t})==H]
        passing=sum(remaining(forms,t)==1 for t in covers)
        print(k,'covers',len(covers),'unique',passing)
        assert (len(covers),passing)=={6:(1,0),7:(27,27)}[k]
    out=Path('evidence')
    out.mkdir(exist_ok=True)
    for fname,rows in [('winter-square.csv',m),('winter-alternative.csv',other),
                       ('winter-steps.csv',[['row','column','observed','remaining'],['','','',counts[0]]]+[[*t,c] for t,c in zip(clues,counts[1:])])]:
        with (out/fname).open('w',newline='') as f:csv.writer(f).writerows(rows)
