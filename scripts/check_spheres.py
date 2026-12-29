"""Direct readings of three published diagrams compared with the ads and the CD.

The printed numbers are labels in these diagrams. No private data are used.
The output file gives the measured paths, totals, counts and one proposed correction.
"""
from pathlib import Path
import csv,math,itertools
from collections import Counter

# Numbered points seen through the front of the Dec 2002 sphere.
front=[[2,7,6],[9,5,1],[4,3,8]]
rim=[[14,10,11],[15,None,12],[16,17,13]]
back=[[19,24,23],[26,22,18],[21,20,25]]
stars=[10,11,12,13,17,16,15,14]
inscription='ICXCNIKA'
dec_rest=[2,7,6,9,5,1,4,3,8,19,24,23]
# Visible lettering at each numbered position on rim.
letters={10:'I',11:'C',12:'X',13:'C',14:'A',15:'K',16:'I',17:'N'}

# Latitudes north to south, from left edge along the near side then round the back.
parallels=[
    [ 2,60,59, 5, 6,56,55, 9,10,52,51,13],
    [14,48,47,17,18,44,43,21,22,40,39,25],
    [26,27,28,29,30,31,37,36,35,34,33,32],
    [20,42,41,23,24,38,49,15,16,46,45,19],
    [ 8,54,53,11,12,50,61, 3, 4,58,57, 7]]
# May 2003 text. Each line is transcribed separately from the ad.
nw=[1,5,17,29,23,11,62]
ne=[1,60,48,27,42,54,62,3,15,36]
se=[58,46,34,40,52,26,27,28,29,30,31,37,36,35,34,33,32]
sw=[1,9,21]  # top to bottom
def read_meridian(k):
    return [1]+[r[k] for r in parallels]+[62]+[r[(k+6)%12] for r in reversed(parallels)]

def sphere26(record):
    # Build the 26 boundary points of a 3x3x3 grid. Projecting outward to equal radius
    # preserves which of the nine planes through (0,0,0) contain each point.
    points={(j-1,1-i,1-d):k for d,grid in enumerate([front,rim,back])
            for i,row in enumerate(grid) for j,k in enumerate(row) if k}
    assert sorted(points.values())==list(range(1,27))
    for v,k in points.items():
        assert k+points[tuple(-x for x in v)]==27
    for grid,t in [(front,15),(back,66)]:
        assert all(sum(r)==t for r in grid+list(zip(*grid)))
        assert all(sum(grid[i][j] for i,j in enumerate(order))==t for order in [(0,1,2),(2,1,0)])
    # A simple angular order within each section.
    normals={(1,0,0):'x = 0',(0,1,0):'y = 0',(0,0,1):'z = 0 (rim)'}
    for x in (1,-1):
        sign='−' if x==1 else ''
        normals.update({(1,x,0):'x = '+sign+'y',(1,0,x):'x = '+sign+'z',(0,1,x):'y = '+sign+'z'})
    for (a,b,c),name in normals.items():
        section=[(x,y,z) for x,y,z in points if a*x+b*y+c*z==0]
        def angle(v):
            x,y,z=v
            return math.atan2(x,y) if c else math.atan2(z,y if a else x)
        path=[points[v] for v in sorted(section,key=angle)]
        while path[0]!=min(path):
            path=path[1:]+path[:1]
        assert len(path)==8 and sum(path)==108
        if c and not a and not b:assert path==stars
        record('Dec 2002',name,path)
    assert inscription==''.join(letters[k] for k in stars)
    assert dec_rest==sum(front,[])+back[0]
    record('Dec 2002','after rim, through the last word',dec_rest)
    return sorted(set(points.values())-set(stars+dec_rest))

def sphere62(record):
    assert sorted(sum(parallels,[]))==list(range(2,62))
    for j,r in enumerate(parallels):
        assert len(r)==12 and sum(r)==378
        assert all(r[i]+parallels[-1-j][(i+6)%12]==63 for i in range(12))
        record('May 2003','parallel '+str(j+1),r)
    circles=[read_meridian(k) for k in range(6)]
    for k,r in enumerate(circles):
        assert len(r)==12 and sum(r)==378
        assert all(r[i]+r[i+6]==63 for i in range(6))
        record('May 2003','pole to pole via '+str(r[1]),r)
    assert nw+se[:5]==circles[3]
    assert parallels[2]==se[5:]
    # The last three unprinted labels necessary to close this circuit must be 21,9,1.
    # Test against the map read in both directions, without dropping any label.
    completion=circles[1]+[1]
    assert completion[:len(ne)]==ne
    assert completion[len(ne):]==sw[::-1] and completion[len(ne):]!=sw
    assert len(set(nw+ne+se+sw))==30
    for name,labels in [('NW + SE through 52',nw+se[:5]),('NE + SW to 9',ne+sw[:0:-1]),('SE from 26',se[5:])]:
        record('May 2003 in print',name,labels)
    return completion[len(ne):]

def sun(record):
    # The five arcs of the upper half, then lower, in order from round to flat.
    # Asterisk is reserved for the second printed 10 in the CD copy, next to 23.
    left=[[2,4,7,11],[2,3,6,10],[3,4,5,9],[5,6,7,8],[8,9,10,11],
          [15,18,'*',21],[14,17,19,21],[13,16,19,'*'],[12,16,17,18],[12,13,14,15]]
    right=[[41,39,36,32],[41,40,37,33],[40,39,38,34],[38,37,36,35],[35,34,33,32],
           [28,25,23,22],[29,26,24,22],[30,27,24,23],[31,27,26,25],[31,30,29,28]]
    def rows(test):
        return [[1]+[test if n=='*' else n for n in a]+b[::-1] for a,b in zip(left,right)]
    trials=[x for x in range(1,42) if len(set(map(sum,rows(x))))==1]
    assert trials==[20]
    fixed=rows(20)
    assert Counter(sum(fixed,[]))==Counter({1:10,**{x:2 for x in range(2,42)}})
    for r in fixed:
        assert sum(r)==173 and all(r[j]+r[-j]==43 for j in range(1,5))
    assert [i for i,r in enumerate(rows(10)) if sum(r)!=173]==[5,7]
    for i,(a,b) in enumerate(zip(rows(10),fixed)):
        label=('upper' if i<5 else 'lower')+' '+str(i%5+1)
        record('June 2003 CD',label,a)
        if a!=b:record('June 2003 with inferred 20',label,b)
    return [sum(r) for r in rows(10)]

if __name__=='__main__':
    Path('evidence').mkdir(exist_ok=True)
    with open('evidence/sphere-paths.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['image','route','number of entries','sum','labels in order'])
        def record(img,group,path):
            w.writerow([img,group,len(path),sum(path),' '.join(map(str,path))])
        print('Dec 2002, nine circles of sum 108. Unused labels',sphere26(record))
        print('May 2003, eleven circles of sum 378. Map labels required to close the route',sphere62(record))
        print('CD as printed',sun(record),'\nOnly 20 restores the common total at the disputed point.')
