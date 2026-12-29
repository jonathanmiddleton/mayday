"""Locate the chart and the printing covered by the airmail label.

From the repository root run python scripts/check_alaska.py (about 115 MB
for the three central editions before caching). --wide adds five controls.
Uses numpy, opencv-python, requests, beautifulsoup4 and lxml. No output images.
The original publications are linked in chapters/probation.md. Historical
comparison only. Never use old charts to navigate.
"""
import argparse
import csv
from math import cos, dist, radians, sin, sqrt
from pathlib import Path

import cv2
import numpy as np
import requests

from collect import get, cache

CHARTS = ['8551-12-1968','16700-9-1974','16700-1-1983','16700-7-1987',
          '16700-1-1992','16700-9-1996','16700-9-1998','16700-03-2002']
ARCHIVE = 'https://historicalcharts.noaa.gov/includes/downloadsingle.php'
CASE = '16700-9-1996'
STICKER = np.float64([[65,686],[190,686],[190,741],[65,741],[127.5,713.5]])
# y_min, y_max, x_min, x_max in 600x795 scan, half open
PATCHES = [(68,205,166,307),(341,486,501,579)]
# Nearby marks, estimated manually in the 14357 x 18321 NOAA scan, to
# compare to the sticker. These are never used to estimate alignment.
MARKS = [('22',3606,4260),('69',3620,4331),('47',3638,4389),
         ('55',3632,4467),('87',3587,4523),('24',4129,4375),
         ('49',4245,4447),('fork',4001,4340),('Passage-final-e',3730,4290)]


def chart(ref):
    target = cache / 'ext' / 'alaska' / (ref + '.jpg')
    if not target.exists():
        target.parent.mkdir(parents=True,exist_ok=True)
        r = requests.get(ARCHIVE,params={'filename':ref,'fileExt':'.jpg'},timeout=150)
        r.raise_for_status()
        assert r.content[:2] == b'\xff\xd8'
        target.write_bytes(r.content)
    small = cv2.imread(str(target),cv2.IMREAD_REDUCED_COLOR_4)
    h,w = small.shape[:2]
    left = int(w*.184)
    return cv2.cvtColor(small[:int(h*.26),left:int(w*.5)],cv2.COLOR_BGR2GRAY), left


def describe(im,mask=None):
    kp,d = cv2.SIFT_create(contrastThreshold=.02).detectAndCompute(im,mask)
    return np.float32([k.pt for k in kp]), np.sqrt(d/d.sum(axis=1,keepdims=True))


def transform(M,pts):
    return pts @ M[:,:2].T + M[:,2]


def lines(im):
    # Local contrast against the immediate neighborhood, in intensity units.
    f = im.astype(np.float32)
    return f - cv2.GaussianBlur(f,(0,0),3.)


def test(key):
    h,w = scan.shape
    reference, left = chart(key)
    t,td = describe(reference)
    candidates = cv2.BFMatcher().knnMatch(sd,td,k=2)
    # Each descriptor in the copy must be appreciably closer to the first
    # match in the chart than to the runner-up. Count each chart point once.
    best = {}
    for a,b in candidates:
        if a.distance < .83*b.distance:
            old = best.get(a.trainIdx)
            if old is None or old.distance > a.distance:
                best[a.trainIdx] = a
    matches = list(best.values())
    x = s[[a.queryIdx for a in matches]]
    y = t[[a.trainIdx for a in matches]]
    M,ok = cv2.estimateAffine2D(x,y,ransacReprojThreshold=3,maxIters=12000)
    within = ok.ravel().astype(bool)
    # Look at how well matched landmarks agree on a single alignment.
    err = np.linalg.norm(transform(cv2.invertAffineTransform(M),y)-x,axis=1)
    # Check pixels at the glacier and the printed warning. Both were left
    # out of the fit, including a margin around the small test rectangles.
    corr = []
    for top,bottom,l,r in PATCHES:
        yp,xp = np.mgrid[top:bottom,l:r]
        pts = np.stack((xp,yp),axis=-1)
        uv = transform(M,pts).astype(np.float32)
        a = cv2.remap(reference,uv,None,cv2.INTER_LINEAR)
        b = scan[top:bottom,l:r]
        corr.append(float(np.corrcoef(lines(a).ravel(),lines(b).ravel())[0,1]))
    row=[key,len(matches),int(within.sum()),float(np.median(err[within])),*corr]
    print(key, *[round(v,4) for v in row[1:]])
    # Convert quarter-resolution landmark centers to the full chart.
    full = M*4
    full[:,2] += np.array([4*left+1.5,1.5])
    return row+[ARCHIVE+'?filename='+key+'&fileExt=.jpg'], full


def write(name, header, rows):
    with (Path('evidence')/name).open('w',encoding='utf8',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        for row in rows:
            w.writerow([round(x,5) if isinstance(x,(float,np.floating)) else x for x in row])


def dimensions(pts):
    # 148 W and 147°20' W at x=162 and 893 on the north edge of the
    # quarter-size 1996 detail. Mercator uses this spacing at every latitude.
    # The chart specifies 1:200,000 at 60 N. Use WGS 84 in metres.
    phi, a, f = radians(60), 6378137., 1/298.257223563
    r = a*cos(phi)/sqrt(1-f*(2-f)*sin(phi)**2)
    mm = r*radians(40/60)*1000/200000
    pitch = mm/(4*(893-162))
    w,h = pitch*dist(pts[0],pts[1]),pitch*dist(pts[0],pts[3])
    print('span on paper, width, height, mm per pixel on copy',
          mm,w,h,w/125,h/55)
    assert 45 < w < 46 and 19 < h < 21


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--wide',action='store_true',help='include all eight reference images')
    wide = parser.parse_args().wide
    cv2.setNumThreads(1)
    scan = cv2.imread(str(get('offsite/letter/mapfront.jpg')),cv2.IMREAD_GRAYSCALE)
    assert scan.shape == (795,600)
    mask = np.zeros(scan.shape,np.uint8)
    mask[42:778,13:572] = 255
    mask[656:765,34:219] = 0
    for a,b,c,d in PATCHES:
        mask[a-20:b+20,c-20:d+20] = 0
    s,sd = describe(scan,mask)
    results = {}
    for key in (CHARTS if wide else CHARTS[4:7]):
        results[key] = test(key)
    score = [v[0] for v in results.values()]
    assert max(score,key=lambda r:r[2])[0]==CASE
    M = results[CASE][1]
    print('full coordinates',M)
    pred = transform(M, STICKER)
    dimensions(pred)
    rows = [[lab,*pt,*out] for lab,pt,out in zip(['NW','NE','SE','SW','center'],STICKER,pred)]
    for name,x,y in MARKS:
        pts = transform(cv2.invertAffineTransform(M),np.array([x,y]))
        rows.append([name,*pts,x,y])
    for lab,*v in rows:
        print(lab,*np.round(v,2))
    assert np.linalg.norm(pred[-1]-[3925,4357])<12
    write('alaska-label.csv','mark copy_x copy_y chart_x chart_y',rows)
    if wide:
        write('alaska-charts.csv',
              'chart candidates inliers median_error_copy_px ice_r caution_r source',score)
