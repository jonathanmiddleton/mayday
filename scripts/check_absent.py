"""Compare printed illustrations using grayscale correlation. All measurements on original files.
Fit a change in x and y scale plus position on a central region, then
measure other patches. No artwork is redistributed.
"""
from pathlib import Path
import csv
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.optimize import minimize
from PIL import Image
import requests
from collect import base,get
from check_picture import objective

boat='https://upload.wikimedia.org/wikipedia/commons/7/7a/Mayflower_in_Plymouth_Harbor%2C_by_William_Halsall.jpg'
nasa='https://assets.science.nasa.gov/dynamicimage/assets/science/cds/apod/apod/2012/january/bluemarbleearth_npp_8000.jpg?w=1280&h=1280&fit=clip'
def gray(url,blur=0.):
    if url.startswith(base):
        f=get(url[len(base):])
    else:
        f=Path('.research/ext')/url.split('/')[-1].split('?')[0]
        if not f.exists():
            f.parent.mkdir(parents=True,exist_ok=True)
            r=requests.get(url,timeout=48,headers={'User-Agent':'MaydaySourceComparison/1.0 (historic art references)'})
            r.raise_for_status()
            f.write_bytes(r.content)
    with Image.open(f)as im:
        a=np.array(im.convert('L')).astype(float)
    return gaussian_filter(a,blur) if blur else a
def test(w,src,key,p0,box,check,blur):
    a=gray(base+'offsite/'+key,blur[0])
    b=gray(src,blur[1])
    p=np.array(p0)
    for name,(x1,x2,y1,y2) in [('fit',box),('check',check)]:
        y,x=np.mgrid[y1:y2,x1:x2]
        loss=objective(a,b,x.ravel(),y.ravel())
        if name=='fit':
            for delta in [[.01,3,.01,3],[.005,2,.005,2],[.001,.3,.001,.3]]:
                p=minimize(loss,p,method='Nelder-Mead',options={'maxiter':420,'initial_simplex':np.vstack([p,p+np.diag(delta)])}).x
        r=-loss(p)
        print(name,src.split('/')[-1][:12],np.round(p,3),round(r,4))
        w.writerow([name,base+'offsite/'+key,src,*blur,x1,x2,y1,y2,*np.round(p,6),round(r,5)])
def run():
    Path('evidence').mkdir(exist_ok=True)
    with open('evidence/absent.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['use','clipping','comparison','smoothing_sigma_clipping','smoothing_sigma_comparison','xmin','xmax_exclusive','ymin','ymax_exclusive','sx','x0','sy','y0','r'])
        test(w,boat,'mayday05012024/003.JPG',[3.51,-217,3.51,-490],(130,400,155,415),(410,603,155,415),(.5,1.4))
        test(w,nasa,'mayday05012024/004.JPG',[2.29,-165,2.29,-150],(231,503,166,414),(219,481,423,512),(.5,1.0))
        test(w,base+'offsite/05-april29_big.jpg','mayday2023/001.PNG',[.66,391,.66,883],(293,474,514,642),(314,445,655,713),(1.8,1.2))
if __name__=='__main__':run()
