"""Optionally compare locally saved full pages with their much smaller archive clippings.

Run python scripts/check_newspaper.py [entry numbers] after saving the pictures.
The original clippings are in .research/offsite/ at their Mayday archive paths.
Save the two 2004 PDFs at .research/texts/04_may1.pdf and .research/offsite/04-dec1.pdf.
Save the other page_or_witness files from the "full page" rows of evidence/issue-pages.tsv
as .research/ext/issues/mmmddyy.N.jpg (for example apr2911.5.jpg). N is the
digital page. It can differ from the printed folio. This test is read-only.
Requires numpy, opencv-python-headless, Pillow and PyMuPDF for 2004. No downloads or output images.
"""
from pathlib import Path
from datetime import date
from urllib.parse import unquote
import csv
import sys

import cv2 as cv
import numpy as np
from PIL import Image

cv.setNumThreads(1)
sift = cv.SIFT_create(contrastThreshold=.05)

def features(im):
    keys,descriptors = sift.detectAndCompute(im,None)
    return np.float32([k.pt for k in keys]),descriptors

def locate(n,clip,page):
    im = np.array(Image.open(clip).convert('L'))
    h,w = im.shape
    sizes = [.25,.5,.7,1] if n in (88,90,91,92,94,95) else [.4,.6,.9,1.3]
    points,features_at_scales = [],[]
    for scale in sizes:
        interp = cv.INTER_AREA if scale<1 else cv.INTER_CUBIC
        xy,desc = features(cv.resize(im,None,fx=scale,fy=scale,interpolation=interp))
        if desc is not None:
            points.extend(xy/scale)
            features_at_scales.extend(desc)
    a = np.float32(points)
    if page.suffix == '.pdf':
        import pymupdf
        with pymupdf.open(page) as pdf:
            assert len(pdf) == 1
            p = pdf[0]
            expected = {71:('Friday, April 30, 2004','32'),74:('Wednesday, December 1, 2004','10')}
            lines = p.get_text().splitlines()
            assert (lines[0],lines[2]) == expected[n]
            assert lines[1] == 'ARIZONA DAILY WILDCAT'
            pix = p.get_pixmap(colorspace=pymupdf.csGRAY)
            raster = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
    else:
        raster = cv.imread(str(page),cv.IMREAD_GRAYSCALE)
    b,full = features(raster)
    cv.setRNGSeed(1)
    nn = cv.FlannBasedMatcher(dict(algorithm=1,trees=4),dict(checks=24))
    nn.add([np.float32(features_at_scales)])
    nn.train()
    pairs = [u for u,v in nn.knnMatch(full,k=2) if u.distance<.8*v.distance]
    start = np.float32([a[p.trainIdx] for p in pairs])
    end = np.float32([b[p.queryIdx] for p in pairs])
    transform,mask = cv.estimateAffinePartial2D(start,end,ransacReprojThreshold=3)
    agree = int(mask.sum())
    # The spring JPEG includes the folio and both JPEGs have a white border.
    # Map the outer rule of each ad, measured in the JPEG, to PDF points.
    edges = {71: [[114,114],[1108,1656]], 74: [[12,11],[792,983]]}
    box = np.float32(edges.get(n, [[0,0],[w,h]])) @ transform[:,:2].T + transform[:,2]
    return agree,np.rint(box).astype(int)

def rows(name):
    with Path('evidence',name+'.tsv').open(encoding='utf-8') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def run(entries):
    cast = {x['entry']:x['pages'].split(' | ')[0] for x in rows('cast')}
    wanted = {int(k) for k in entries}
    missing = set(wanted)
    for row in rows('issue-pages'):
        n = int(row['entry'])
        if row['evidence']!='full page' or (wanted and n not in wanted):
            continue
        missing.discard(n)
        d = date.fromisoformat(row['start'])
        slug = f"{'jan feb mar apr may jun jul aug sep oct nov dec'.split()[d.month-1]}{d:%d%y}"
        page = Path('.research/ext/issues',slug+'.'+row['digital_page']+'.jpg')
        if row['page_or_witness'].endswith('.pdf'):
            page = Path('.research',unquote(row['page_or_witness'].split('/mayday/')[1]))
        clip = Path('.research',unquote(cast[str(n)].split('/mayday/')[1]))
        for path in (clip,page):
            if not path.exists():
                raise FileNotFoundError(f'Save the public page locally first: {path}')
        agree,box = locate(n,clip,page)
        print(n,d,row['folio'],agree,box.ravel().tolist(),flush=True)
        # Check the approximate registered position as well as the number of
        # agreeing points. Matching the newspaper masthead alone will not do.
        recorded = np.array([int(x) for x in row['approx_box'].split(',')])
        assert agree>=15 and max(abs(box.ravel()-recorded))<18,(n,agree,box)
    if missing:
        raise ValueError(f'No full-page reference for {sorted(missing)}')

if __name__=='__main__':
    run(sys.argv[1:])
