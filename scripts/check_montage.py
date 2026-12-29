"""Check the provenance of all four pictures and the two lines of phi.
Run with opencv-python-headless, numpy, PyMuPDF, Pillow and requests/BS4/lxml.
The reference images stay in the local cache. No images are generated.
"""
from decimal import Decimal, localcontext
from io import BytesIO
import csv
import math
from pathlib import Path

import cv2 as cv
import numpy as np
from PIL import Image
import pymupdf
from collect import get,base

sources=['letter2_032000/032000pic1.jpg','letter2_032000/032000pic3.jpg',
         'letter1_032000/032000tunnel.jpg','letter2_032000/032000pic2.jpg']
montage='letter06252023/003.JPG'
cd='delivery03012005/cd/032000tunnelpdf.pdf'

def features(key):
    a=cv.imread(str(get('offsite/'+key)),cv.IMREAD_GRAYSCALE)
    p,d=cv.SIFT_create(contrastThreshold=.015).detectAndCompute(a,None)
    return np.array([f.pt for f in p]),d

def match():
    cv.setRNGSeed(1)
    p,d=features(montage)
    Path('evidence').mkdir(exist_ok=True)
    with open('evidence/montage.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['position','original','target','features','pairs','inliers','scale','clockwise_deg','x0','y0','inlier_median_error_px','opencv'])
        for idx,name in enumerate(sources):
            a,b=features(name)
            mm=cv.BFMatcher().knnMatch(b,d,k=2)
            i,j=np.array([(l.queryIdx,l.trainIdx) for l,r in mm if l.distance<.74*r.distance]).T
            x,y=a[i],p[j]
            t,mask=cv.estimateAffinePartial2D(x,y,ransacReprojThreshold=2)
            mult=math.hypot(*t[:,0])
            angle=math.degrees(math.atan2(t[1,0],t[0,0]))
            err=np.linalg.norm(y-x@t[:,:2].T-t[:,2],axis=1)[mask.ravel()==1]
            assert len(err)>200 and abs(angle-(90 if idx==2 else 0))<1 and np.median(err)<1
            row=[['NW','NE','SW','SE'][idx],base+'offsite/'+name,base+'offsite/'+montage,len(mm),len(i),len(err),*[round(v,4) for v in [mult,angle,*t[:,2],np.median(err)]],cv.__version__]
            print(row[0],*row[3:])
            w.writerow(row)
    jpg=get('offsite/'+sources[2])
    with pymupdf.open(get('offsite/'+cd)) as doc:
        xref=max(doc[0].get_images(),key=lambda t:t[2]*t[3])[0]
        data=doc.extract_image(xref)['image']
    a,b=(np.array(Image.open(path).convert('RGB')) for path in (jpg,BytesIO(data)))
    print('CD comparison',a.shape,'same RGB samples',np.array_equal(a,b))
    assert np.array_equal(a,b)

def phi():
    # Hand copy of the long edges of the reverse of delivery02042003/012.jpg.
    # Last two glyphs at right of bottom line less legible than the others.
    top='1.618033988749894848204586834365638117720309179805762862135'
    bottom='44862270502449707207204189391137484754088075386891752126'
    with localcontext() as ctx:
        ctx.prec=160
        v=str((1+Decimal(5).sqrt())/2)
    s=top+bottom
    k=next(i for i in range(len(s)) if v[i]!=s[i])
    skips=[z for z in range(1,40) if v[k+z:].startswith(s[k:])]
    print(v)
    print(s,k-2,skips)
    assert len(skips)==1
    print(f'After decimal {k-2} missing {v[k:k+skips[0]]} before {len(s)-k} further matching digits.')

if __name__=='__main__':
    match()
    phi()
