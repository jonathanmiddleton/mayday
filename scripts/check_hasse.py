"""Read the March and May 1993 drawings as order relations, then check the 2015 one.

All edges transcribed by hand. In March an edge represents an arrow or two
successive dots on the same horizontal line. In May and 2015 read upwards.
See chapters/order.md for image links, orientation and limitations.
"""
from itertools import permutations,combinations,product
from pathlib import Path
from csv import writer

march=[('11','41'),('11','42'),('41','31'),('31','12'),('31','21'),('42','22'),
       ('11','12'),('21','22'),('41','42')]
may=[('11','41'),('41','31'),('31','21'),('21','22'),('41','42'),('42','22'),('31','12')]
past=set(['11','41','42'])
d={'A':'2/2/88','B':'5/1/91','C':'4/19/83','D':'5/1/2004','E':'6/25/14','F':'6/19/13','G':'5/1/89'}
dec=[tuple(d[s] for s in edge) for edge in 'AB BC AD DE EF FG CG BF DF'.split()]
def closure(edges):
    r=set(edges)
    while True:
        t=r|{(i,k) for (i,j) in r for (l,k) in r if j==l}
        if t==r:return t
        r=t
def redundant(edges):
    return {(a,b) for a,b in edges if (a,b) in closure(set(edges)-{(a,b)})}
def orders(edges):
    nodes=sorted(set(sum(list(edges),())))
    return [p for p in permutations(nodes) if all(p.index(a)<p.index(b) for a,b in edges)]
def tests():
    assert redundant(march)=={('11','12'),('11','42')}
    assert set(march)-redundant(march)==set(may)
    assert closure(march)==closure(may)
    assert {n for p in orders(march) for n in p}==set('11 12 21 22 31 41 42'.split())
    assert all(a in past for a,b in closure(march) if b in past)
    assert any(set(p[:3])==past for p in orders(march))
    assert redundant(dec)=={(d['D'],d['F'])}
    assert closure(dec)==closure(set(dec)-redundant(dec))
    assert orders(dec)
    triangle=list(combinations([d[a] for a in 'DEF'],2))
    for bits in product([False,True],repeat=3):
        rel=[(i,j) if forward else (j,i) for (i,j),forward in zip(triangle,bits)]
        # Any orientation of a triangle is cyclic or contains a redundant link.
        assert not orders(rel) or redundant(rel)
    # Restrict reachability to the six outer dates. Compare to x divides y.
    div={d[x]:n for x,n in zip('ABCEFG',[1,2,4,3,6,12])}
    assert {(div[x],div[y]) for x,y in closure(dec) if d['D'] not in (x,y)}=={(a,b) for a,b in permutations(div.values(),2) if b%a==0}
def export():
    out=Path('evidence')
    out.mkdir(exist_ok=True)
    with (out/'orders.csv').open('w',newline='') as f:
        w=writer(f)
        w.writerow(['drawing','before','after','relation','intermediates'])
        for label,edges in [('March 1993',march),('May 1993',may),('December 2015',dec)]:
            c=closure(edges)
            print(label,len(edges),'links',len(c),'ordered pairs',len(orders(edges)),'compatible sequences',redundant(edges))
            for a,b in sorted(c):
                mids=sorted(m for x,m in c if x==a and (m,b) in c)
                w.writerow([label,a,b,'implied' if (a,b) not in edges else 'redundant link' if mids else 'cover',' '.join(mids)])
if __name__=='__main__':
    tests()
    export()
