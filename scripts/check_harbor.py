"""Geometric test of the 2008 enclosure. No copies or derivatives are distributed.
Coordinate origin at upper left of each file. Requires numpy, requests, opencv-python.
Run from the project root with .research cache or public network connectivity.
"""
import csv
from pathlib import Path

import cv2 as cv
import numpy as np
import requests

from collect import get

def source(fname,url):
    path=Path('.research/ext')/fname
    path.parent.mkdir(exist_ok=True,parents=True)
    if not path.exists():
        r=requests.get(url,timeout=60)
        r.raise_for_status()
        path.write_bytes(r.content)
    return cv.imread(str(path),cv.IMREAD_GRAYSCALE)

def features(a,enhance):
    if enhance:
        a=cv.createCLAHE(clipLimit=3).apply(a)
    return cv.SIFT_create(contrastThreshold=0.014).detectAndCompute(a,None)

def match(a,b,r,enhance):
    ka,da=features(a,enhance)
    kb,db=features(b,enhance)
    m=cv.BFMatcher().knnMatch(da,db,k=2)
    left,right=np.array([(x.queryIdx,x.trainIdx) for x,y in m if x.distance<r*y.distance]).T
    return np.array([ka[i].pt for i in left]),np.array([kb[i].pt for i in right])

def fit(x,y,epsilon):
    h,m=cv.findHomography(x,y,cv.USAC_MAGSAC,epsilon,maxIters=50000)
    mask=m.ravel()==1
    e=np.linalg.norm(transform(h,x[mask])-y[mask],axis=1)
    print(f'Pairs {len(x)}, retained {sum(mask)}, median error {np.median(e):.3f} px')
    assert np.median(e)<1.25
    return h,mask,e

def transform(h,xy):
    return cv.perspectiveTransform(xy[None,:,:],h)[0]

def affine(x,y,z):
    def basis(x):return np.column_stack((x,np.ones(len(x))))
    return basis(z)@np.linalg.lstsq(basis(x),y,rcond=None)[0]

def main():
    print('OpenCV',cv.__version__)
    large=source('moulinposter.jpg','https://i.ebayimg.com/images/g/MIAAAOSw60th5lMR/s-l1600.jpg')
    small=source('gg6377.jpg','https://web.archive.org/web/20041112120335id_/http://www.sfmuseum.com/treasure/images/gg-6377l.jpg')
    scan=cv.imread(str(get('offsite/letter06252008/photo_front.jpg')),cv.IMREAD_GRAYSCALE)
    assert (large.shape,small.shape,scan.shape)==((1286,1538),(239,300),(825,1221))
    # Fit from the larger print to the museum thumbnail. Try nearest neighbors from the smaller set.
    b,a=match(small,large,0.73,False)
    _,ok,_=fit(a,b,2)
    assert sum(ok)>100 and a[ok,0].min()<390 and a[ok,0].max()>1000
    # New comparison. Use only details in the ship area. Fit maps the larger print to the enclosure.
    a,b=match(large,scan,0.74,True)
    ok=(a[:,0]>728)&(a[:,0]<1060)&(b[:,0]>330)&(b[:,0]<940)
    a,b=a[ok],b[ok]
    h,ok,e=fit(a,b,4)
    assert sum(ok)>130
    a,b=a[ok],b[ok]
    ae=np.linalg.norm(affine(a,b,a)-b,axis=1)
    print('Affine error on same retained matches',np.median(ae))
    # Selected approximate landmarks read directly off the two files, all outside the fitting area.
    names=['tower crown','crane base on truss','tip of platform','little boat']
    x=np.array([[388,534],[522,761],[570,779],[665,890]],float)
    y=np.array([[64,181],[138,486],[177,513],[267,718]],float)
    p=transform(h,x)
    q=affine(a,b,x)
    err=np.linalg.norm(p-y,axis=1)
    aerr=np.linalg.norm(q-y,axis=1)
    assert max(err)<30 and min(aerr)>75
    print('Hold-out errors',err,aerr)
    root=Path('evidence')
    root.mkdir(exist_ok=True)
    for fn,header,records in [
        ('harbor-holdout',['feature','poster X','poster Y','mail X','mail Y','perspective X','perspective Y','error px','affine X','affine Y','affine error px'],
          ([name,*np.round(np.r_[xx,yy,pp,v,qq,w],3)] for name,xx,yy,pp,v,qq,w in zip(names,x,y,p,err,q,aerr))),
        ('harbor-matches',['poster X','poster Y','mail X','mail Y','perspective error px','affine error px'],np.round(np.column_stack((a,b,e,ae)),4))]:
        with (root/(fn+'.csv')).open('w',newline='') as f:
            wr=csv.writer(f)
            wr.writerow(header)
            wr.writerows(records)
    print(h)

if __name__=='__main__':main()
