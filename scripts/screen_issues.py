"""Review a defined sample of public newspaper pages already on disk.

Python 3 with opencv-python-headless, numpy and the Tesseract CLI (eng).
Read evidence/newspaper-sample.tsv. For each row, cache local JPEGs in
.research/ext/issues as <cache_key>.<digital page>.jpg from the listed edition.
Digital pages start at one. The local text cache, if absent, is created there.
Only page IDs, matches and scores are printed. No newspaper text is exported.
"""
import csv
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2 as cv
import numpy as np

ROOT = Path('.research/ext/issues')
# Digital pages and pixel locations of six examples of the little face.
REFS = [
    ('may0119.13',305,1230,202,140), ('may0415.5',174,1044,54,31),
    ('dec0711.12',561,121,65,39), ('apr2916.18',1250,1360,50,35),
    ('mar2610.3',539,1323,72,34), ('may0117.3',557,1326,96,70)
]
WORDS = re.compile(
    r'\b(?:[s5][rR][iI/|!l]?[Cc][Ll1]|Leitmo|Pelagian|orphanage|Confessio|Gustav[iu]s|'
    r'ADOLPHUS|DIXWELL|Winthrop|Cromwell|Kierkegaard|Luther(?:\b|:)|arbella|Bradwardine|'
    r'Jenny Geddes|Augu[sz]ta[nm]a|May ?Day(?! [EP])|anniversary of (?:the )?[a-z]{0,6}\s*'
    r'Refor|vats of|u[nm][ -]?reconstructed|[a-z]{1,7}[ -]?plenary|Fuzzy Furry|'
    r'Full Doctrine|:\s*Leit|[o0]phanage|Ri[gd]ley [a-z&]+ Lat[ie])',re.I)

def read(key):
    p = ROOT/(key+'.jpg')
    image = cv.imread(str(p),cv.IMREAD_GRAYSCALE)
    if image is None:
        raise FileNotFoundError(p)
    return image

def norm(rectangle):
    a = cv.resize(255-rectangle,(23,16),interpolation=cv.INTER_AREA).astype('float32').ravel()
    a -= a.mean()
    return a/(np.linalg.norm(a)+.001)

def visual(image,refs):
    """Return the best correlation among plausible separately inked blobs."""
    best = (0.,'')
    for threshold in (128,167,214,105,190,228):
        boxes = cv.connectedComponentsWithStats((image<threshold).astype('uint8'))[2][1:]
        _,_,w,h,mass = boxes.T
        plausible = ((w>=22)&(w<=375)&(h>=13)&(h<=255)&(w>1.12*h)&
                     (w<2.65*h)&(mass>.065*w*h)&(mass<.58*w*h))
        for x,y,width,height,_ in boxes[plausible]:
            scores = refs @ norm(image[y:y+height,x:x+width])
            best = max(best,(float(scores.max()),f'{x},{y},{width},{height}'))
    return best

def count_words(key):
    p = ROOT/'ocr'/(key+'.txt')
    if not p.is_file():
        p.parent.mkdir(exist_ok=True)
        out = subprocess.run(['tesseract',str(ROOT/(key+'.jpg')),'stdout','--psm','3'],
                             stdout=subprocess.PIPE,env={**os.environ,'OMP_THREAD_LIMIT':'1'},check=True)
        p.write_bytes(out.stdout)
    return len(WORDS.findall(' '.join(p.read_text(encoding='utf-8').split())))

def run():
    cv.setNumThreads(1)
    with open('evidence/newspaper-sample.tsv',encoding='utf-8') as f:
        rows = list(csv.DictReader(f,delimiter='\t'))
    targets = {r['cache_key']+'.'+r['matched_page']:r['matched_entry'] for r in rows if r['matched_entry']!='-'}
    pages = [r['cache_key']+'.'+str(i) for r in rows for i in range(1,1+int(r['pages']))]
    refs = np.stack([norm(read(k)[y:y+h,x:x+w]) for k,x,y,w,h in REFS])
    def test(k):
        score,loc = visual(read(k),refs)
        return k,score,loc,count_words(k)
    with ThreadPoolExecutor(max_workers=4) as pool:
        hits = list(pool.map(test,pages))
    detected = {k for k,s,_,_ in hits if s>=.46}
    words = {k for k,_,_,n in hits if n}
    seeds = {v[0] for v in REFS}
    for k,s,loc,n in hits:
        if k in words|detected|set(targets):
            print(k,targets.get(k,'-'),f'{s:.4f}',loc,n)
    print(len(pages),'pages,',len(targets),'known positive pages,',len(seeds),'used for templates.')
    for label,items in [('face',detected),('terms',words),('either',words|detected)]:
        print(label,'known pages found',len(items&set(targets)),'non-seed hits',len((items&set(targets))-seeds),
              'extra pages to inspect',sorted(items-set(targets)))
    # The boundary was chosen on this sample. Never infer the absence of an ad
    # from either the score or the OCR, even for a complete digital edition.

if __name__=='__main__':
    run()
