"""Read the 30 heavier strokes as undirected lines in the middle of the 1993 ad.
Thinner strokes close triangles DEF and GHK in their own planes. See chapters/order.md.
All coordinates are generated afresh, apart from approximate points read off the scan.
"""
from itertools import combinations
import numpy as np
import csv
from pathlib import Path
alphabet='ABCDEFGHKLMN'
people=('Matthias Flacius','Owsley','Winthrop','Gerhard','Farragut','Schrödinger',
        'Thomas Bradwardine','Kitchener Pasha','Melanchthon','Albrecht','Mistah Kurtz','Latimer and Ridley')
# One reading, from top to bottom.
neighbors={'A':'BCDEK','B':'ACEFG','C':'ABDFH','D':'ACHKN',
           'E':'ABGKL','F':'BCGHM','G':'BEFLM','H':'CDFMN',
           'K':'ADELN','L':'EGKMN','M':'FGHLN','N':'DHKLM'}
# Points on the clipping read at 3x from origin (318,901), 338 x 317 pixel window.
seen=np.array([(266,128),(479,14),(741,117),(419,451),(132,268),(909,274),
               (580,397),(882,571),(111,573),(244,737),(744,709),(525,818)])/3+[318,901]
# All adjacent pairs are equally separated in a regular icosahedron.
def model():
    assert all(x in neighbors[y] for x in alphabet for y in neighbors[x])
    assert set(map(len,neighbors.values()))=={5}
    adj=np.array([[int(b in neighbors[a]) for b in alphabet] for a in alphabet],int)
    assert adj.sum()==60
    # Dot products on unit sphere. Opposites at graph distance 3.
    dot=np.where(adj,1/np.sqrt(5),np.where(adj@adj,-1/np.sqrt(5),-1))
    np.fill_diagonal(dot,1)
    eig,v=np.linalg.eigh(dot)
    assert np.allclose(eig,np.array([0]*9+[4]*3))
    xyz=v[:,-3:]*2
    assert np.allclose(xyz@xyz.T,dot)
    assert all(np.count_nonzero(np.isclose(row,-1))==1 for row in dot)
    # Take the line through the center of the top triangle as the vertical.
    z=xyz[:3].mean(axis=0)
    z/=np.linalg.norm(z)
    x=xyz[2]-xyz[0]
    x/=np.linalg.norm(x)
    y=np.cross(z,x)
    if y@xyz[1]>0:y=-y
    xyz=xyz@np.column_stack((x,y,z))
    levels=np.round(xyz[:,2],9)
    assert len(np.unique(levels))==4 and all(np.ptp(l)==0 for l in np.split(levels,4))
    assert np.all(np.diff(levels[::3])<0)
    return xyz,adj
def run():
    xyz,adj=model()
    # Check that the regular solid's graph has a plausible projection in the scan.
    xy=np.c_[xyz,np.ones(12)]
    fit=xy@np.linalg.lstsq(xy,seen,rcond=None)[0]
    errors=np.linalg.norm(fit-seen,axis=1)
    print('Affine least-squares comparison in pixels',np.round(errors,2),
          'RMS',np.sqrt((errors**2).mean()),'of diameter ~313')
    print('heights',xyz[::3,2])
    faces=[a+b+c for a,b,c in combinations(alphabet,3)
           if b in neighbors[a] and c in neighbors[a] and c in neighbors[b]]
    print(len(faces),'faces',' '.join(faces));assert len(faces)==20
    # Check the interior points too, by verifying that every other vertex is on one side.
    for face in faces:
        pts=[xyz[alphabet.index(s)] for s in face]
        norm=np.cross(pts[1]-pts[0],pts[2]-pts[0])
        d=(xyz-pts[0])@norm
        assert d.min()>-1e-8 or d.max()<1e-8
    with Path('evidence/icosahedron.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['letter','name','band from top','neighbors','opposite','x','y','height','approx column','approx row','fit error pixels'])
        for i,(k,name) in enumerate(zip(alphabet,people)):
            j=np.argmin(xyz@xyz[i])
            w.writerow([k,name,1+i//3,neighbors[k],alphabet[j],*np.round(xyz[i],7),*np.round(seen[i],1),round(errors[i],2)])
if __name__=='__main__':run()
