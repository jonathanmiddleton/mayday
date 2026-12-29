"""Measure shared and changed parts of the illustrated bottles. Pixel origins at upper left."""
import csv
import numpy as np
from PIL import Image
from scipy.optimize import minimize
from scipy.ndimage import gaussian_filter
from check_picture import objective
from collect import base,get

def run():
    early='offsite/letter12032022/013.JPG'
    later='offsite/mayday06222026/005.png'
    def load(page):
        with Image.open(get(page)) as i:
            return np.array(i.convert('RGB'),dtype=float)
    im1,im2=load(early),load(later)
    a=im1.mean(axis=2)
    b=gaussian_filter(im2.mean(axis=2),.92)
    # Register on the name alone, then on outer silhouette. Withhold the other fields.
    y,x=np.mgrid[391:430,240:382]
    Y,X=np.mgrid[75:585:2,222:403]
    edge= ((X<256)|(X>370)) & ((Y<343)|(Y>429)) & ((Y>233)|(abs(X-312)<52))
    loss=objective(a,b,np.r_[x.ravel(),X[edge]],np.r_[y.ravel(),Y[edge]])
    p=[2.354,5,2.347,-10]
    for scale in [1,.15]:
        ds=scale*np.diag([.025,6,.02,5])
        p=minimize(loss,p,method='Nelder-Mead',options={'initial_simplex':np.vstack([p,p+ds]),'maxiter':385,'xatol':1e-6}).x
    print('Map from 2022 to 2026',p,'r',-loss(p))
    with open('evidence/label.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['first','second','patch','x_min','x_stop','y_min','y_stop','x_scale','x_offset','y_scale','y_offset','gray_r','red_first','red_second'])
        for k,x0,x1,y0,y1 in [('neck star',282,343,167,197),('shoulder',295,329,280,307),('crest',273,350,361,391),('smiling face',284,341,430,463),('ribbon',281,340,475,484),('base',266,363,535,576)]:
            y,x=np.mgrid[y0:y1,x0:x1]
            r=-objective(a,b,x.ravel(),y.ravel())(p)
            def red(c):
                R,G,B=c.transpose(2,0,1)
                return ((R>130)&(G<80)&(B<90)&(R>G+80)).sum()
            f1=red(im1[y,x]);f2=red(im2[np.rint(p[2]*y+p[3]).astype(int),np.rint(p[0]*x+p[1]).astype(int)])
            print(k,round(r,3),f1,f2)
            w.writerow([base+early,base+later,k,x0,x1,y0,y1,*np.round(p,5),round(r,5),f1,f2])
if __name__=='__main__':run()
