"""A second solution of the 2017 ad, using Sudoku units and no equal-sum assumptions.
Compare the result with check_square.py only after solving both components.
"""
import csv
from itertools import product
from pathlib import Path
from check_square import A, given, printed, units, completions
from check_spheres import front
digits=set(range(1,10))
def sudoku(board,diag=True):
    numbers=sum(board,[])
    groups=[list(g) for g in units([list(range(9*i,9*i+9))for i in A])]
    if not diag:groups=groups[:-2]
    scope=[[u for u,row in enumerate(groups) if i in row] for i in range(81)]
    remaining=[digits-{numbers[i]for i in group} for group in groups]
    assert all(len(values)==sum(numbers[p]==0 for p in group)for values,group in zip(remaining,groups))
    def fill(holes):
        if not holes:
            yield tuple(numbers)
            return
        choices,p=min([(set.intersection(*(remaining[u]for u in scope[i])),i) for i in holes],key=lambda q:len(q[0]))
        for n in sorted(choices):
            for u in scope[p]:remaining[u].remove(n)
            numbers[p]=n
            yield from fill(holes-{p})
            for u in scope[p]:remaining[u].add(n)
    return list(fill({p for p,v in enumerate(numbers) if not v}))
def singles(board):
    """Within each row, column, box, or main diagonal find digits with only one possible spot.
    Record consequences in simultaneous batches for an independently checkable pencil proof.
    """
    x=sum(board,[])
    names=[s+str(i+1) for s in ['row ','column ','box ']for i in A]+['main diagonal','other diagonal']
    groups=list(units([list(range(9*i,9*i+9))for i in A]))
    proof=[]
    steps=[0]*81
    while 0 in x:
        legal={i:digits-{x[p] for g in groups if i in g for p in g} for i,n in enumerate(x) if n==0}
        forced={}
        for name,g in zip(names,groups):
            for v in range(1,10):
                places=[i for i in g if i in legal and v in legal[i]]
                if len(places)==1:
                    i=places[0]
                    if i in forced:assert forced[i][0]==v
                    else:forced[i]=(v,name)
        if not forced:break
        k=max(steps)+1
        for i,(v,name) in sorted(forced.items()):
            proof.append([k,i//9+1,i%9+1,v,name])
            x[i]=v
            steps[i]=k
    return tuple(x),proof,steps
def first(v):return 1+(v-1)//9
def second(v):return 1+(v-1)%9
def split(tray):
    return [[[f(n) if n else 0 for n in row] for row in tray]for f in (first,second)]
def test():
    # Cross with two diagonals in the NATURAL number chart.
    core={9*i+j+1 for i,j in product(A,repeat=2)if i==4 or j==4 or i==j or i+j==8}
    assert len(core)==33 and printed==core|{18,30,52,64}
    assert {given[i][j] for i,j in product(A,repeat=2)if abs(i-4)+abs(j-4)==1}==printed-core
    # Relation between reflected pairs. The map uses only printed data.
    a,b=split(given)
    mirror={(a[i][8-j],b[i][j]) for i,j in product(A,repeat=2) if b[i][j]}
    assert len(mirror)==9 and set(dict(mirror))==digits
    rule=[dict(mirror)[n]for n in range(1,10)]
    print('Mirror, by ascending group of nine',rule)
    assert rule==[n for col in zip(*front)for n in col]
    for grid in [given,[[v if v in core else 0 for v in row]for row in given]]:
        left,right=split(grid)
        sa,sb=sudoku(left),sudoku(right)
        assert len(sa)==len(sb)==1
        solution=[9*(m-1)+n for m,n in zip(sa[0],sb[0])]
        assert all(rule[sa[0][9*i+8-j]-1]==sb[0][9*i+j] for i,j in product(A,repeat=2))
        print(sum(bool(v)for v in sum(grid,[])),'givens. Diagonal Sudoku unique. First row',solution[:9])
        if grid==given:
            oa,ob=sudoku(a,False),sudoku(b,False)
            allowed=[tuple(9*(m-1)+n for m,n in zip(ta,tb)) for ta,tb in product(oa,ob)if len(set(zip(ta,tb)))==81]
            magic=[p for p in allowed if all(sum(u)==369 for u in units([list(p[i:i+9])for i in range(0,81,9)]))]
            assert tuple(map(len,[oa,ob,allowed,magic]))==(7,7,7,3)
            print("Without diagonals",len(oa),len(ob),len(allowed),len(magic))
            with Path('evidence/may2017-steps.csv').open('w',newline='')as f:
                wr=csv.writer(f);wr.writerow(['puzzle','round','row','column','digit','only remaining place for that digit in'])
                for name,tray,solved in [('A',a,sa[0]),('B',b,sb[0])]:
                    result,proof,steps=singles(tray)
                    assert result==solved and [steps.count(k) for k in range(4)]==[37,12,12,20]
                    print('Pencil proof',name,[steps.count(k) for k in range(4)])
                    wr.writerows([[name,*row]for row in proof])
                ra,rb=singles(a)[2],singles(b)[2]
                assert all(ra[9*i+j]==rb[9*i+8-j] for i,j in product(A,repeat=2))
    assert next(completions())==[solution[i:i+9]for i in range(0,81,9)]
    return solution,ra,rb
if __name__=='__main__':test()
