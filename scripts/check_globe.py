"""Image identifications for May 1, 2026. Exact comparison of p. 6 to a Wolfram
example, plus an independent geometric/phase check of the thumbnail itself.
The camera is re-fitted from the rim, equator and just n=1,2 in the final
calculation. The higher points were seen during exploration. This is a
consistency check, not a prospective prediction. Run at project root.
"""
from pathlib import Path
import csv,io
from urllib.parse import urlsplit
import numpy as np
from scipy.optimize import least_squares
from scipy.special import loggamma
import cv2,pymupdf,requests
from PIL import Image
from collect import get
URI='https://files.wolframcdn.com/pub/www.wolfram.com/language/12/complex-visualization/assets.en/riemann-sphere/smallthumb_16.png'
LEONID='https://upload.wikimedia.org/wikipedia/commons/thumb/3/32/Riemann_sphere1.svg/500px-Riemann_sphere1.svg.png'
FORMULA='https://www.wolfram.com/language/12/complex-visualization/assets.en/riemann-sphere/In_58.txt'
AD='offsite/mayday05012026/MDM_ 5_1_26__ Complete.pdf'
CAVE='https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6b/Jericho_and_Dead_Sea_area_and_River_Jordan._Qumran%2C_caves_where_Dead_Sea_scrolls_were_found._Dead_Sea_in_distance_LOC_matpc.22897_%28cropped_and_level_adjusted%29.jpg/500px-thumbnail.jpg?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail'
BW='https://cdn.loc.gov/service/pnp/matpc/13000/13012v.jpg'
MAURICE='https://upload.wikimedia.org/wikipedia/commons/f/fd/The_Triumphal_Arrival_in_Rotterdam_of_Prince_Maurice_of_Orange-Nassau_after_the_Battle_of_Nieuwpoort%2C_1600.jpg'
def cache(url):
    path=Path('.research/ext')/Path(urlsplit(url).path).name
    if not path.exists():
        path.parent.mkdir(parents=True,exist_ok=True)
        r=requests.get(url,timeout=40,headers={'User-Agent':'MayDaySources/1.0 (historical image research via ChatGPT; https://openai.com/) python-requests'})
        r.raise_for_status()
        path.write_bytes(r.content)
    return path
def image(doc,num,i=0):
    n=doc[num-1].get_images()[i][0]
    return np.array(Image.open(io.BytesIO(doc.extract_image(n)['image'])).convert('RGB'))
# Measured points, paired by distance from the north pole. Coordinates are in the 300x298 source.
points=np.array([[49.5,144.5],[268.5,136],[104.5,90.5],[216.5,86.5],
                 [128.5,59.5],[189,57],[138.2,42],[175,41],
                 [144,32.5],[166.5,32],[146,26],[163,25]])
indices=np.repeat(np.arange(1,7),2)
target=-indices+1j*np.tile([-1,1],6)
def plane(c,p):
    # Perspective unit sphere. Rotate the camera ray intersection, then stereographic projection.
    x,y=np.atleast_2d(p).T
    x0,y0,r,a,D,b=c
    x=(x-x0)/r;y=(y0-y)/r
    d=x*x+y*y
    z=(D*d+(D**2-1)*np.sqrt(np.clip(1-d,0,1)))/(D**2-1+d)
    k=(D-z)/np.sqrt(D**2-1)
    v=(x*k+1j*(z*np.cos(a)-y*k*np.sin(a)))/(1-z*np.sin(a)-y*k*np.cos(a))
    return 1j*v*np.exp(1j*b)
def project(c,w):
    x0,y0,r,a,D,b=c
    v=-1j*np.asarray(w)*np.exp(-1j*b)
    v2=abs(v)**2
    X=2*v.real/(1+v2);Z=(v2-1)/(v2+1);Y=2*v.imag/(1+v2)
    y=Z*np.cos(a)-Y*np.sin(a)
    z=Y*np.cos(a)+Z*np.sin(a)
    k=r*np.sqrt(D**2-1)/(D-z)
    return np.stack([X*k+x0,y0-y*k],axis=-1)
def fit(im):
    y,x=np.where((im.mean(axis=-1)<55)&(np.arange(298)[:,None]>148)&(np.arange(298)[:,None]<217))
    arc=150+69*np.sqrt(np.clip(1-((x-149.5)/147)**2,0,1))
    z=np.c_[x,y][(y<arc+12)&(y>arc-14)]
    def err(c):
        return np.r_[(project(c,target[:4])-points[:4]).ravel(),
                     (abs(plane(c,z[::6]))-1)*5,c[:3]-[149.5,147.8,146.5]]
    return least_squares(err,[149.5,148,146.5,.33,7,.13]).x
def colors(c,im):
    y,x=np.indices(im.shape[:2])
    select=np.hypot(x-c[0],y-c[1])<143
    w=plane(c,np.c_[x[select],y[select]])
    hue,sat,val=cv2.cvtColor(im.astype('float32')/255,cv2.COLOR_RGB2HSV)[select].T
    keep=(sat>.2)&(val>.1)&(abs(w)<6)
    v=w[keep]
    h=np.deg2rad(hue[keep])
    g=(loggamma(v-1j)-loggamma(v+1j)).imag
    for k in [2,1,-2]:
        dif=abs(np.angle(np.exp(1j*(h-g*k))))*180/np.pi
        yield [k,len(g),*np.round(np.percentile(dif,[10,50,90]),3)]
def write(name,cols,rows):
    with (Path('evidence')/name).open('w',newline='') as f:
        w=csv.writer(f);w.writerow(cols);w.writerows(rows)
def sources(doc):
    rows=[]
    for page,name,url in [(2,'Qumran',CAVE),(3,'Riemann sphere',LEONID),
                          (5,'Maurice at Rotterdam',MAURICE),(6,'Wolfram',URI)]:
        a=image(doc,page)
        b=np.array(Image.open(cache(url)).convert('RGB'))
        assert b.shape==a.shape
        corr=np.corrcoef(a.ravel(),b.ravel())[0,1]
        n=np.sum((a==b).all(axis=2))
        rows.append([page,name,a.shape[1],a.shape[0],n,round(corr,9),url])
        print(rows[-1][:-1])
    write('globe-sources.csv',['page','subject','width','height','identical_rgb_pixels','correlation','source'],rows)
    # Compare to a wider, catalogued black-and-white Matson image to recover the cave number.
    im=cv2.cvtColor(image(doc,2),cv2.COLOR_RGB2GRAY)
    bw=cv2.imread(str(cache(BW)),0)
    sift=cv2.SIFT_create(contrastThreshold=.02)
    (a,fa),(b,fb)=[sift.detectAndCompute(i,None) for i in (im,bw)]
    good=[m for m,n in cv2.BFMatcher().knnMatch(fa,fb,k=2) if m.distance<.75*n.distance]
    x=np.array([a[m.queryIdx].pt for m in good])
    y=np.array([b[m.trainIdx].pt for m in good])
    M,inl=cv2.estimateAffinePartial2D(x,y,ransacReprojThreshold=3)
    err=np.linalg.norm(x@M[:,:2].T+M[:,2]-y,axis=1)
    print('Black-and-white, candidates, accepted, median px, matrix',
          len(x),inl.sum(),np.median(err[inl.ravel()>0]),M)
    write('qumran.csv',['ad_x','ad_y','catalog_x','catalog_y','residual_px','inlier'],
          [[*np.round(row,4),int(i)] for row,i in zip(np.c_[x,y,err],inl.ravel())])
def main():
    doc=pymupdf.open(get(AD))
    sources(doc)
    a=image(doc,3);b=image(doc,6)
    src=np.array(Image.open(cache(URI)).convert('RGB'))
    other=np.array(Image.open(cache(LEONID)).convert('RGB'))
    print('Illustration, p.3. RGB correlation with 500 px Wikimedia',np.corrcoef(a.ravel(),other.ravel())[0,1])
    print('Wolfram example',cache(FORMULA).read_text().strip())
    assert src.shape==b.shape==(298,300,3)
    print('p.6. RGB triples exactly equal',np.sum((b==src).all(axis=2)),'/',b.shape[0]*b.shape[1])
    assert np.array_equal(src,b)
    c=fit(b)
    loc=project(c,target)
    assert np.max(abs(plane(c,loc)-target))<1e-8
    errors=np.linalg.norm(points-loc,axis=1)
    print('Largest error for n=3 to 6, pixels',max(errors[4:]))
    rows=[]
    for k,point in enumerate(points):
        rows.append([indices[k],'pole' if k%2 else 'zero','fit' if k<4 else 'check',
                     int(target[k].real),int(target[k].imag),*point,*np.round(loc[k],3),round(errors[k],4)])
    write('globe.csv',['n','kind','use','real','imag','marked_x','marked_y','predicted_x','predicted_y','error_px'],rows)
    col=list(colors(c,b));print('Hue checks',col)
    write('globe-color.csv',['gamma_ratio_exponent','pixels','p10_deg','median_deg','p90_deg'],col)
    write('globe-camera.csv',['center_x','center_y','radius','tilt_rad','distance','offset_rad'],[c])
if __name__=='__main__':main()
