"""Compare the two versions of Leonid 2's illustration. Measure the eight
green dots in the vertical section of the source SVG and fit a perspective
view of that section. This file does not reproduce the drawing."""
from pathlib import Path
import cv2,numpy as np
from scipy.optimize import least_squares
from lxml import etree as et
import re,pymupdf
from check_globe import cache,write,get,image,AD
SVG='https://upload.wikimedia.org/wikipedia/commons/3/32/Riemann_sphere1.svg'
def matrix(t):
    if not t:return np.eye(3)
    a=list(map(float,re.split('[, ]+',t.split('(')[1].split(')')[0])))
    if t.startswith('translate'):return np.array([[1,0,a[0]],[0,1,a[1]],[0,0,1]])
    assert t.startswith('matrix')
    return np.array([[a[0],a[2],a[4]],[a[1],a[3],a[5]],[0,0,1]])
def centers(f):
    a=et.parse(f)
    bx,by=map(float,a.getroot().get('viewBox').split()[2:])
    for k in a.xpath("//*[contains(@style,'fill:url(#radialGradient')]"):
        d=k.get('d','')
        M=np.diag([500/bx,400/by,1])
        for g in list(k.iterancestors())[::-1]+[k]:
            M=M@matrix(g.get('transform'))
        x,y=map(float,d.split()[1].split(','))
        # The green circular paths begin at the right edge of the dot.
        if '0.75938' in d:x-=1.374987
        elif '6.97445' in d:x-=6.97445
        else:continue
        yield k.get('id'),(M@[x,y,1])[:2]
def pos(w):
    a,b=w
    return np.array([[0,0],[1,0],[0,1],[0,-1],[a,0],[b,0],
                     [2*a/(1+a*a),(a*a-1)/(1+a*a)],[2*b/(1+b*b),(b*b-1)/(1+b*b)]])
def pred(M,X):
    Y=X@M[:6].reshape(2,3)[:,:2].T+M[[2,5]]
    return Y/(1+X@M[6:8])[:,None]
def compare():
    A=cv2.cvtColor(image(pymupdf.open(get(AD)),3),cv2.COLOR_RGB2GRAY)
    B=cv2.imread(str(get('offsite/letter12032022/007.JPG')),0)
    s=cv2.SIFT_create(contrastThreshold=.02)
    (a,fa),(b,fb)=[s.detectAndCompute(i,None)for i in (A,B)]
    good=[m for m,n in cv2.BFMatcher().knnMatch(fa,fb,k=2) if m.distance<.75*n.distance]
    U=np.array([a[m.queryIdx].pt for m in good]);V=np.array([b[m.trainIdx].pt for m in good])
    M,i=cv2.estimateAffinePartial2D(U,V,ransacReprojThreshold=2.5)
    med=np.median(np.linalg.norm(U@M[:,:2].T+M[:,2]-V,axis=1)[i.ravel()>0])
    print('Candidates, inliers, scale, median error',len(i),i.sum(),np.linalg.norm(M[:,0]),med)
    write('projection-reuse.csv',['candidates','inliers','scale','median_error_px','x_offset_px','y_offset_px'],
          [[len(i),i.sum(),np.linalg.norm(M[:,0]),med,*M[:,2]]])
def run():
    r=dict(centers(str(cache(SVG))))
    codes=(4360,4655,4705,3549,4560,4552,4689,4330)
    names=['0','1','N','S','A','B','alpha','beta']
    P=np.array([r['path'+str(i)] for i in codes])
    def err(M,N):
        x=pos(M[8:] if len(M)>8 else [1.5,-.5])
        return (pred(M,x)-P)[:N].ravel()
    H=np.array([154,-7,198,10,-156,195,-.03,-.032])
    pts=[]
    angles=[]
    for N,X,title in [(6,H,'grid'),(8,np.r_[H,1.5,-.5],'free')]:
        h=least_squares(err,X,args=(N,)).x
        a,b=h[8:] if len(h)>8 else [1.5,-.5]
        t=pos([a,b])
        proj=pred(h,t)
        for j,c in enumerate(codes):
            pts.append([title,names[j],c,'fit' if j<N else 'check',*t[j],*P[j],*proj[j],
                        np.linalg.norm(proj[j]-P[j])])
        for char,z in [('Calvin',a),('Luther',b)]:
            angle=2*np.degrees(np.arctan(abs(z)))-90
            print(title,char,z,angle,'degrees')
            angles.append([title,char,z,angle])
    write('projection.csv',['model','point','svg_path','use','x','height','svg_x_500','svg_y_400','fit_x','fit_y','error_px'],pts)
    write('projection-angles.csv',['model','label','real_coordinate','latitude_deg'],angles)
    compare()
if __name__=='__main__':run()
