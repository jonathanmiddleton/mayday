"""Compare the linework of the 22-point drawing, without any labels.

Run from the repo root with numpy, scipy, pymupdf, Pillow and the dependencies
of collect.py. Only the measurements are published. No PDF is needed to read
the results. A local copy of any comparison PDF can be put under .research/ext
using the filenames below.
"""
import csv
from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image
import pymupdf
import requests
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.optimize import minimize

from collect import get


SOURCES = {
    'kapbonus.pdf': ('https://rb-sample-assets.s3.amazonaws.com/ta-24141/'
                     'M2251_SeferYetzirah_BonusPDF.pdf'),
    'kapy.pdf': ('https://leonbahrmanministries.org/wp-content/uploads/2018/01/'
                 'Aryeh-Kaplan-Sefer-Yetzirah2.pdf'),
    'french231.pdf': ('https://web.archive.org/web/20140501190429id_/'
                      'http://www.jefflemat.fr/autres/26_333_le_tserouf_et_les_chemins_de_la_conscience.pdf')
}

# Image coordinates are from the upper left. For the PDF images these refer
# to the underlying raster, before the PDF reader rescales it to the page.
PRINT = [354.74,293.27,199.20,3.41,-1.97,198.06]
EXAMPLES = [
    ('companion18','kapbonus.pdf',38,(960,908),[480,454,475,0,0,452]),
    ('companion19','kapbonus.pdf',38,(1008,1004),[500,496,469,0,0,450]),
    ('revised18','kapy.pdf',129,(575,901),[287.8,236.7,152.7,0,0,154]),
    ('revised19','kapy.pdf',129,(575,901),[287.6,602.5,152.7,0,0,152.5]),
    ('french','french231.pdf',3,(963,963),[481,482,415,-44,44,415])
]


def image_from_pdf(name, page, size):
    path = Path('.research/ext') / name
    if not path.is_file():
        path.parent.mkdir(parents=True,exist_ok=True)
        r = requests.get(SOURCES[name],timeout=60)
        r.raise_for_status()
        if b'%PDF-' not in r.content[:100]:
            raise ValueError(f'Check PDF at {SOURCES[name]}')
        path.write_bytes(r.content)
    with pymupdf.open(path) as doc:
        items = doc[page-1].get_images()
        ref, = [item[0] for item in items if item[2:4]==size]
        data = doc.extract_image(ref)['image']
        return Image.open(BytesIO(data)).convert('L')


def sample(im, p, points):
    x,y = points[...,0],points[...,1]
    return map_coordinates(im,[p[1]+p[4]*x+p[5]*y, p[0]+p[2]*x+p[3]*y],order=1)


def graph(n):
    # Order by clockwise gap. Vertex 0 is at the right, except in the
    # independently oriented French illustration.
    angles = np.arange(22)*np.pi/11
    vertices = np.stack([np.cos(angles),np.sin(angles)],axis=1)
    chords = []
    for k in range(1,12):
        for i in range(11 if k==11 else 22):
            j = (i+k)%22
            chords.append(vertices[j]+np.linspace(.08,.92,n)[:,None]*(vertices[i]-vertices[j]))
    return np.asarray(chords)


def fit(im, p):
    # Optimize independently against a regular drawing, *never* against
    # the other scan. Blur in three decreasing steps for coarse alignment.
    edges = graph(51)
    for blur in [2.25,1.08,.60]:
        plate = gaussian_filter(im,blur*p[2]/200)
        p = minimize(lambda q:-sample(plate,q,edges).mean(),p,method='BFGS',
                     options={'eps':1.e-5,'gtol':1.e-5}).x
    return p


def asymmetry(im,p):
    # 100 angular samples per vertex step. Stay clear of labels and corners.
    theta = np.arange(2200)*np.pi/1100
    direction = np.stack([np.cos(theta),np.sin(theta)],axis=1)
    grid = direction[None,:,:]*np.linspace(.04,.93,220)[:,None,None]
    polar = sample(im,p,grid)
    avg = polar.reshape(-1,22,100).mean(axis=1)
    symmetric = (avg + np.roll(avg[:,::-1],1,axis=1))/2
    return polar - np.tile(symmetric,(1,22))


def offsets(im,p):
    # Displacements in units of a 200-pixel-radius circle, toward the
    # outer margin. No outward direction is defined for a diameter.
    paths = graph(201)[:220]
    mid = paths.mean(1)
    normal = mid/np.linalg.norm(mid,axis=1)[:,None]
    moves = np.arange(-3,3.01,.1)
    grid = paths[None,:,:,:] + normal[None,:,None,:]*moves[:,None,None,None]/200
    ink = sample(im,p,grid).mean(axis=2)
    peaks = moves[ink.argmax(0)].reshape(10,22)
    return peaks - peaks.mean(1)[:,None]


def compare(ref, other):
    # At k=0 the rightmost vertex in the ad is paired to the rightmost
    # vertex of each Kaplan diagram. Positive rotations go clockwise.
    length = np.sqrt((ref**2).sum() * (other**2).sum())
    for mirror,arr in enumerate((other,np.roll(other[:,::-1],1,axis=1))):
        for k in range(22):
            yield mirror,k,float((ref*np.roll(arr,100*k,axis=1)).sum()/length)


def save(name,labels,rows):
    with (Path('evidence')/name).open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(labels.split())
        w.writerows(rows)


def main():
    fits, scores, peaks = [], [], {}
    def prepare(label,img,seed):
        data = 255-np.asarray(img.convert('L'),float)
        p = fit(data,seed)
        fits.append([label,*img.size,*np.round(p,5)])
        peaks[label] = offsets(data,p)
        return asymmetry(data,p)
    reference = prepare('notice',Image.open(get('offsite/99-dec1.jpg')),PRINT)
    for name,file,page,size,p in EXAMPLES:
        other = prepare(name,image_from_pdf(file,page,size),p)
        for band,part in [('all',slice(None)),('inner',slice(0,70)),
                          ('middle',slice(70,145)),('outer',slice(145,None))]:
            matches = list(compare(reference[part],other[part]))
            for mirror,k,value in matches:
                scores.append([name,band,mirror,k,round(value,6)])
            if band=='all':
                ranking = sorted(matches,key=lambda row:-row[-1])
                print(name,'as printed',round(matches[0][2],4),'best other',
                      round(max(v for _,_,v in matches[1:]),4))
                if name!='french':
                    assert ranking[0][:2] == (0,0)
                    assert ranking[0][-1] > ranking[1][-1]+.20
                else:
                    assert ranking[0][-1] < .15
    shifted = [[k+1,i,(i+k+1)%22,*(round(m[k,i],4) for m in peaks.values())]
               for k in range(10) for i in range(22)]
    save('gates-fit.csv','drawing width height x0 y0 x_cos x_sin y_cos y_sin',fits)
    save('gates-test.csv','drawing band reflected clockwise_steps correlation',scores)
    save('gates-strokes.csv','gap start end '+' '.join(peaks),shifted)
    print('Most displaced six-step chord starts at',
          {n:int(np.argmax(m[5])) for n,m in peaks.items()})


if __name__=='__main__':
    main()
