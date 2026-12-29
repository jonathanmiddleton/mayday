"""June 25 2023, sheet six. Read colors at the nine points in the original diagram.
Tests a specified visual rule: do adjacent dots usually have different colors?
Brute force is small (3^12 total). No coordinate rotation or date conversions.
"""
from pathlib import Path
import csv,itertools,collections
from xml.etree import ElementTree
import requests
from PIL import Image
import numpy as np
from collect import get
from check_icosahedron import model

ref='https://upload.wikimedia.org/wikipedia/commons/9/9c/Icosahedron-golden-rectangles.svg'
dots='ABCDEFGHIJKL'
seen=np.array([[227,97],[467,56],[610,261],[522,493],[275,513],[117,321],
               [260,148],[539,268],[295,449]])
data=['6/25/22 I','5/1/89 IV','8/24/90 II','5/1/94 III','5/1/00 IV','8/25/17 I']+['']*6
phi=(1+5**.5)/2
xyz=np.array([[-phi,-1,0],[0,-phi,1],[1,0,phi],[phi,1,0],[0,phi,-1],[-1,0,-phi],
              [0,-phi,-1],[phi,-1,0],[1,0,-phi],[0,phi,1],[-phi,1,0],[-1,0,phi]])
adj=np.isclose(xyz@xyz.T,phi)
edges=[(i,j)for i,j in itertools.combinations(range(12),2)if adj[i,j]]
front=[(i,j)for i,j in edges if j<9]
def defect(seq):
    return [dots[i]+dots[j] for i,j in (front if len(seq)==9 else edges) if seq[i]==seq[j]]
def read():
    path=Path('.research/ext/icobase.svg')
    if not path.exists():
        path.parent.mkdir(parents=True,exist_ok=True)
        r=requests.get(ref,headers={'User-Agent':'MayDaySources/1.0 (historical image research via ChatGPT; https://openai.com/) python-requests'},timeout=35)
        r.raise_for_status()
        path.write_bytes(r.content)
    svg=ElementTree.parse(path)
    circles=np.array([[float(c.get('cx')),float(c.get('cy'))]for c in svg.iter() if c.tag.endswith('}circle')])
    assert len(circles)==9
    # Identify the corresponding white centers by nearest position under a rough visual alignment.
    inds=np.argmin(np.linalg.norm(circles[None,:,:]*1.125+[81,26]-seen[:,None,:],axis=2),axis=1)
    assert len(set(inds))==9
    circles=circles[inds]
    # Fit only to the six outer points.
    fit=np.full_like(circles,0.)
    for k in range(2):
        fit[:,k]=np.polyval(np.polyfit(circles[:6,k],seen[:6,k],1),circles[:,k])
    residual=np.linalg.norm(fit-seen,axis=1)
    im=np.asarray(Image.open(get('offsite/letter06252023/006.JPG')).convert('RGB'))
    colors=[]
    for x,y in seen:
        r,g,b=np.median(im[y-4:y+5,x-4:x+5],axis=(0,1))
        assert (r>175 and b<90) or (b>155 and r<90 and g<90)
        colors.append('B' if b>155 else 'Y' if g>130 else 'R')
    print('circle registration error, pixels',np.round(residual,2))
    print('colors',''.join(colors))
    assert ''.join(colors)=='RBYBRBYRY'
    return ''.join(colors),residual,circles
def run():
    Path('evidence').mkdir(exist_ok=True)
    s,res,circles=read()
    assert len(front)==18 and len(edges)==30
    assert all(np.sum(adj,axis=1)==5)
    # Test the graph against the independently drawn 1993 adjacency matrix.
    _,other=model()
    import networkx as nx
    G=nx.from_numpy_array(adj)
    H=nx.from_numpy_array(other)
    isos=list(nx.isomorphism.GraphMatcher(G,H).isomorphisms_iter())
    print('1993 correspondences',len(isos))
    assert len(isos)==120
    # Opposite dates would have levels summing to five if the 1993 band numbers carried over directly.
    bands=[1,4,2,3,4,1]
    print('Best number of six outside labels matching the four 1993 horizontal bands',
          max(sum(t[i]//3+1==b for i,b in enumerate(bands)) for t in isos))
    with Path('evidence/riddle-points.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['label','printed_date_and_level','observed_color','adjacent','opposite','x','y','z','column','row','source_cx','source_cy','error_px'])
        for i,(label,vector) in enumerate(zip(dots,xyz)):
            j=np.argmin(xyz@vector)
            w.writerow([label,data[i],s[i] if i<9 else 'hidden',''.join(dots[k] for k in np.where(adj[i])[0]),dots[j],
                      *vector,*([*seen[i],*circles[i],round(res[i],3)] if i<9 else ['']*5)])
    # Compare all colorings and conditional counts.
    with Path('evidence/riddle.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['vertices','palette','fixed_prefix','remainder','same_color_count','matching_edges'])
        for size,palette,fix in [(9,'RBY',s[:6]),(12,'RBY',s[:6]),(9,'RBYW',s[:6]),(12,'RBYW',s[:6])]:
            opts=[]
            for rest in itertools.product(palette,repeat=size-len(fix)):
                rem=''.join(rest)
                same=defect(fix+rem)
                w.writerow([size,palette,fix,rem,len(same),' '.join(same)])
                opts.append((len(same),rem))
            minval=min(opts)[0]
            select=sorted(suffix for k,suffix in opts if k==minval)
            print(size,palette,len(opts),'best',minval,len(select),select[:4])
            assert (minval,select)=={(9,3):(1,['YRY']),(12,3):(3,['YRYBYR','YRYRYB']),
              (9,4):(0,['WRY','YRW']),(12,4):(1,select)}[(size,len(palette))]
    with Path('evidence/riddle-counts.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['vertices','same_color_edges','labeled_colorings','equal_numbers_of_each_color'])
        for size in (9,12):
            count=collections.Counter()
            balance=collections.Counter()
            for arr in itertools.product('RBY',repeat=size):
                edges_same=len(defect(arr))
                count[edges_same]+=1
                if arr.count('R')==arr.count('Y')==size//3:balance[edges_same]+=1
            print(size,sum(count.values()),min(count),count[min(count)],balance[min(count)],sum(balance.values()))
            assert (min(count),count[min(count)])==({9:(1,18),12:(3,120)}[size])
            for k in sorted(count):w.writerow([size,k,count[k],balance[k]])
    # Verify both three-edge solutions realize the elementary lower bound.
    for tail in ('BYR','RYB'):
        centers=[]
        covered=[]
        for i,j in edges:
            if (s+tail)[i]!=(s+tail)[j]:continue
            centers.append((xyz[i]+xyz[j])/2)
            common=np.where(adj[i]&adj[j])[0]
            assert len(common)==2
            covered.extend([i,j,*common])
        assert sorted(covered)==list(range(12))
        mids=np.array(centers)
        assert np.allclose(mids.sum(axis=0),0)
        assert np.allclose(mids@mids.T,(3*np.eye(3)-1)*phi**2/2)
    print('The three edge midpoints form an equilateral triangle through the center.')
if __name__=='__main__':run()
