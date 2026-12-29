"""Direct combinatorial checks of the June 2025 drawing.

B and R refer to the blue and red nodes already numbered in the public image.
Only the named graph's elementary edge-colouring property is tested here.
"""
import csv
from pathlib import Path
from collections import Counter

# Transcription in visual order around the printed diamond, clockwise from top.
outer = 'B5 R5 R3 B3 B2 R2 R4 B4'.split()
def cycle(xs):
    return list(zip(xs,xs[1:]+xs[:1]))
def undirected(edges):
    return {tuple(sorted(edge)) for edge in edges}
seen = cycle(outer)+[('B4','B3'),('R2','R5'),('B5','B1'),('B1','B2'),('R4','R1'),('R1','R3')]
spokes = [(f'B{i}',f'R{i}') for i in range(1,6)]
pentagon = cycle('B1 B2 B3 B4 B5'.split())
pentagram = cycle('R1 R3 R5 R2 R4'.split())
petersen = pentagon+pentagram+spokes
assert undirected(seen+[('B1','R1')])==undirected(petersen)

def replace(edge,changes):
    return tuple(changes.get(u,u) for u in edge)
joined = [replace(e,{'B1':'X','R1':'X'}) for e in seen]
cases = {'two 1s with connecting edge':petersen,
         'two 1s without connecting edge':seen,
         'one shared central point':joined,
         'dotted arc omitted, centers linked':[e for e in petersen if set(e)!={'R2','R5'}],
         'dotted arc omitted, centers separate':[e for e in seen if set(e)!={'R2','R5'}]}

def count_colors(edges,k):
    used=Counter()
    assigned=[0]*len(edges)
    state=[0,None]
    def search(left):
        if not left:
            state[0]+=1
            if state[1] is None:state[1]=assigned.copy()
            return
        # Pick a most-constrained edge. Colours are labelled, so do not
        # eliminate solutions related by colour permutations.
        i=max(left,key=lambda j:(used[edges[j][0]]|used[edges[j][1]]).bit_count())
        a,b=edges[i]
        rest=left-{i}
        for colour in range(1,k+1):
            bit=1<<colour
            if (used[a]|used[b])&bit:continue
            used[a]|=bit
            used[b]|=bit
            assigned[i]=colour
            search(rest)
            used[a]^=bit
            used[b]^=bit
    search(set(range(len(edges))))
    return state

def matchings(edges):
    if not edges:
        yield []
        return
    a=edges[0][0]
    for e in edges:
        if a in e:
            rest=[edge for edge in edges if set(e).isdisjoint(edge)]
            # Reject branches which leave an isolated unmatched vertex.
            if len(set(sum(rest,())))!=len(set(sum(edges,())))-2:continue
            for m in matchings(rest):
                yield [e]+m

def remaining_cycles(edges,matching):
    work=set(edges)-set(matching)
    lengths=[]
    while work:
        start,v=work.pop()
        length=1
        while v!=start:
            edge=next(e for e in work if v in e)
            v=next(x for x in edge if x!=v)
            work.remove(edge)
            length+=1
        lengths.append(length)
    return sorted(lengths)

def run():
    d=Path('evidence')
    d.mkdir(exist_ok=True)
    pm=list(matchings(petersen))
    assert len(pm)==6
    with (d/'graph-matchings.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['perfect_matching','remaining_cycle_lengths'])
        for m in pm:
            lens=remaining_cycles(petersen,m)
            assert lens==[5,5]
            w.writerow([' '.join('-'.join(edge) for edge in m),' '.join(map(str,lens))])
    with (d/'graph.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['reading','nodes','edges','max_degree','using_palette_of_3','using_palette_of_4','class','example_when_four_colors_available'])
        for label,es in cases.items():
            deg=Counter(sum(es,()))
            dmax=max(deg.values())
            a,_=count_colors(es,3)
            b,choice=count_colors(es,4)
            assert b>0
            chart=' '.join('%s-%s=%s'%(*e,c) for e,c in zip(es,choice))
            assert all(len({c for c,e in zip(choice,es) if u in e})==deg[u] for u in deg)
            row=[label,len(deg),len(es),dmax,a,b,1 if (3 if a else 4)==dmax else 2]
            print(*row)
            w.writerow(row+[chart])
if __name__=='__main__':run()
