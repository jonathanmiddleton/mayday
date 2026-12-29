"""May 2017. Read only the 37 numbers in the newspaper as givens.
Find all completions, 1..81 once, where the rows and columns have
both equal sums and equal sums of squares. No other assumptions.
"""
from itertools import combinations,product
from collections import defaultdict
from pathlib import Path
from csv import writer
A=range(9)
given=[
[0,5,21,0,0,0,49,38,0],
[42,0,0,9,0,11,0,0,59],
[65,0,0,32,0,43,0,0,1],
[0,51,37,0,18,0,68,57,0],
[0,0,0,52,41,30,0,0,0],
[0,25,14,0,64,0,45,31,0],
[81,0,0,39,0,50,0,0,17],
[23,0,0,71,0,73,0,0,40],
[0,44,33,0,0,0,61,77,0]]
# Posted alternative signed "nobody" on Hance's page. For comparison only.
other=[
[4,5,21,67,46,69,49,38,70],
[42,72,24,9,63,11,27,62,59],
[65,60,76,32,29,43,47,16,1],
[80,51,37,7,18,3,68,57,48],
[28,26,74,52,41,30,8,56,54],
[34,25,14,79,64,75,45,31,2],
[81,66,35,39,53,50,6,22,17],
[23,20,55,71,19,73,58,10,40],
[12,44,33,13,36,15,61,77,78]]
allnums=set(range(1,82))
printed=set(sum(given,[]))-{0}
assert len(printed)==37 and sum(bool(t) for t in sum(given,[]))==37
unused=sorted(allnums-printed)
def totals(row):return sum(row),sum(i*i for i in row)
s,q=(k//9 for k in totals(allnums))
assert (s,q)==(369,20049)
# A sorted k-set of unused numbers splits uniquely into its first k//2 and last ceil(k/2) members.
lookup={}
for n in (2,3):
    lookup[n]=defaultdict(list)
    for c in combinations(unused,n):lookup[n][totals(c)].append(c)
def options(line):
    k=line.count(0)
    assert 4<=k<=6
    i=k//2
    a,b=totals(line)
    for (m,r),left in lookup[i].items():
        right=lookup[k-i].get((s-a-m,q-b-r),())
        for f in left:
            for h in right:
                if f[-1]<h[0]: yield frozenset(f+h)
def partitions(bins):
    """Disjoint choices of sets, one per row (then independently per column)."""
    slots=[None]*9
    def visit(available,used):
        if not available:
            assert len(used)==44
            yield tuple(slots)
            return
        feasible={i:[c for c in bins[i] if not (used&c)] for i in available}
        i=min(available,key=lambda j:len(feasible[j]))
        for c in feasible[i]:
            slots[i]=c
            yield from visit(available-{i},used|c)
    yield from visit(set(A),frozenset())
def completions():
    choices=[]
    for name,lines in zip(['rows','columns'],[given,zip(*given)]):
        bins=[list(options(row)) for row in lines]
        ps=list(partitions(bins))
        print(name,[len(b) for b in bins],len(ps),'disjoint partitions')
        choices.append(ps)
    for rows,cols in product(*choices):
        common=[[a&b for b in cols] for a in rows]
        if all(len(common[i][j])==(not given[i][j]) for i,j in product(A,repeat=2)):
            yield [[given[i][j] or next(iter(common[i][j])) for j in A]for i in A]
def units(m):
    yield from m
    yield from zip(*m)
    for r,c in product((0,3,6),repeat=2):
        yield [m[r+i][c+j] for i in range(3) for j in range(3)]
    yield [m[i][i] for i in A]
    yield [m[i][8-i] for i in A]
def run():
    boards=list(completions())
    print(len(boards),'completions')
    assert len(boards)==1
    m=boards[0]
    small=[[1+(n-1)%9 for n in row]for row in m]
    large=[[1+(n-1)//9 for n in row]for row in m]
    for b in (m,other):
        assert set(sum(b,[]))==allnums
        assert all((not given[i][j] or given[i][j]==b[i][j]) and b[i][j]+b[8-i][8-j]==82 for i,j in product(A,repeat=2))
        assert all(sum(u)==s for u in units(b))
    assert all(totals(u)==(s,q) for u in units(m))
    assert totals(other[0])==(s,20593)
    assert all(set(u)==set(range(1,10)) for b in (small,large) for u in units(b))
    assert all(9*(large[i][j]-1)+small[i][j]==m[i][j] for i,j in product(A,repeat=2))
    for row in m:print(*row)
    with Path('evidence/may2017.csv').open('w',newline='') as f:
        w=writer(f)
        w.writerow(['row','column','printed','solution','ones 1..9','nines 1..9','alternative without square sums'])
        for i,j in product(A,repeat=2):w.writerow([i+1,j+1,given[i][j] or '',m[i][j],small[i][j],large[i][j],other[i][j]])
if __name__=='__main__':run()
