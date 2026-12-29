"""Check the source of the illustrated 2022 clipping by comparing intensities.
This reads three published JPEGs. It writes numbers only, no image outputs.
"""
from pathlib import Path
import csv
import numpy as np
from PIL import Image
import requests
from scipy.optimize import minimize
from collect import get,base

article={'2016 figure 2':'https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d96b/4785073/72c0638ee515/nihms746171f2.jpg',
         '2007 figure 1':'https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d864/2117903/dc8b30638419/nihms33547f1a.jpg'}
clipping='offsite/letter06252022/005.JPG'

def read(url):
    path=Path('.research/ext')/url.split('/')[-1]
    if not path.exists():
        path.parent.mkdir(exist_ok=True,parents=True)
        r=requests.get(url,timeout=35)
        r.raise_for_status()
        path.write_bytes(r.content)
    return path

def gray(path):
    with Image.open(path) as im:
        return np.asarray(im).mean(axis=2)

def objective(a,b,x,y):
    # x and y are coordinates in the clipping, X and Y in a published figure.
    orig=a[y,x]
    orig=orig-orig.mean()
    orig=orig/np.linalg.norm(orig)
    def loss(p,off=0):
        X=p[0]*x+p[1]
        Y=p[2]*y+p[3]+off
        k=np.floor(X).astype(int)
        l=np.floor(Y).astype(int)
        if k.max()>=b.shape[1]-1 or k.min()<0 or l.min()<0 or l.max()>=len(b)-1:
            return 0.
        c=X-k
        d=Y-l
        z=b[l,k]*(1-c)*(1-d)+b[l,k+1]*c*(1-d)+b[l+1,k]*(1-c)*d+b[l+1,k+1]*c*d
        z-=z.mean()
        return -float(np.sum(z*orig)/np.linalg.norm(z))
    return loss

def run():
    a=gray(get(clipping))
    assert a.shape==(638,703)
    out=Path('evidence/picture.csv')
    out.parent.mkdir(exist_ok=True)
    with out.open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['reference','region','points','x_start','x_stop_exclusive','y_start','y_stop_exclusive','horizontal_scale','x_offset','vertical_scale','y_offset','panel_shift','pearson_r','clipping','published_figure'])
        for ref,url in article.items():
            b=gray(read(url))
            rng=np.random.default_rng(225)
            # Coordinates are zero-based. Seed the registration approximately by eye.
            p=np.array([1.27,-59,1.24,-230])
            for region,x1,x2,y1,y2,n in [('fit',120,575,255,501,8500),('top',84,637,205,252,5000),('bottom',85,626,510,566,5000),('overall',85,625,210,563,5000)]:
                loss=objective(a,b,rng.integers(x1,x2,n),rng.integers(y1,y2,n))
                if region=='fit':
                    for delta in [[.012,4,.012,4],[.004,2,.004,2],[.001,.3,.001,.3]]:
                        r=minimize(loss,p,method='Nelder-Mead',options={'initial_simplex':np.vstack([p,p+np.diag(delta)])})
                        p=r.x
                for shift in ([0,571] if ref.startswith('2007') else [0]):
                    r=-loss(p,shift)
                    print(ref,region,shift,'%.5f'%r)
                    w.writerow([ref,region,n,x1,x2,y1,y2,*np.round(p,7),shift,round(r,7),base+clipping,url])
if __name__=='__main__': run()
