"""Compare the March 1993 compass to USGS quadrangles and the 2024 example to an older illustration.
PDF map keys are from https://tnmaccess.nationalmap.gov/api/v1/products
Use the eighth and ninth entries as deliberately anachronistic controls.
No raster is exported. The coordinates of the star below are approximate,
in units where the box (4%,89%) to (76%,99%) of each PDF has width 1100.
"""
import csv,requests
import numpy as np
from pathlib import Path
from PIL import Image
from scipy.optimize import minimize
from scipy.ndimage import gaussian_filter, map_coordinates
import pymupdf
from collect import base,get
root=Path('.research/maps')
usgs='https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/PDF/AZ/24000/'
maps=[
('Tucson',313817,1983,394,41,1983, 2, 12.5),
('Tucson North',313832,1984,380,31,1984, 2, 12.5),
('Tucson SW',313844,1983,380,42,1983, 2, 12.5),
('Tucson East',313825,1983,386,35,1983, 6, 12.5),
('Tucson East',313824,1983,385,40,1983, 6, 12.5),
('Tucson SE',313837,1982,387,45,1982, 6, 12.5),
('Cat Mountain',310765,1968,377,37,1975, -2, 12.5),
('Tucson',313818,1992,387,37,1995,2,11.5),
('Tucson',313819,1996,367,30,2001,2,11.5),
('Tucson',313815,1957,406,42,1971,2,13)]
def read(url,path):
    path.parent.mkdir(parents=True,exist_ok=True)
    if not path.exists():
        r=requests.get(url,timeout=65)
        r.raise_for_status()
        path.write_bytes(r.content)
    return path
def gray(path):
    with Image.open(path) as im:
        return np.asarray(im.convert('L')).astype(float)
def reg(a,b,y,x,start,steps,control):
    def loss(p,filt,select):
        u,v,s,t=p
        z=map_coordinates(filt,[v+t*y[select],u+s*x[select]],order=1,cval=255.)
        return -np.corrcoef(a[select],z)[0,1]
    p=np.array(start)
    for sigma,scale in steps:
        filt=gaussian_filter(b,sigma)
        r=minimize(loss,p,args=(filt,~control),method='Nelder-Mead',options={
            'initial_simplex':np.vstack([p,p+np.diag(scale)]),'maxiter':480})
        p=r.x
    return -r.fun,-loss(p,filt,control),p
def compare_maps():
    a=gray(get('offsite/93-mar10.gif'))[289:387,26:91]
    yy,xx=np.indices(a.shape)
    y=yy+289-295
    x=xx+26-48
    # Fit to star, north labels, lines. Score unseen printed angles and mils separately.
    control=((x < -2)&(y>=37)&(y<62))|((x>=8)&(y>=34)&(y<57))
    with open('evidence/quads.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['quadrangle','declination_year','GN_arcmin_east','GN_mils','MN_degrees_east','MN_mils','r_fit_arrows','r_test_numerical_labels','source','PDF'])
        for name,code,year,X,Y,dy,gn,mn in maps:
            key=f"AZ_{name.replace(' ','%20')}_{code}_{year}_24000_geo.pdf"
            path=read(usgs+key,root/key)
            with pymupdf.open(path) as doc:
                page=doc[0]
                width=page.rect.width
                height=page.rect.height
                d=.72*width/1100
                x0=.04*width+X*d
                y0=.89*height+Y*d
                clip=pymupdf.Rect(x0-36*d,y0-13*d,x0+49*d,y0+89*d)
                mat=pymupdf.Matrix(5/d,5/d)
                im=page.get_pixmap(matrix=mat,clip=clip,colorspace=pymupdf.csGRAY)
                b=np.frombuffer(im.samples,dtype='uint8').reshape(im.height,-1).astype(float)
                u=x0*mat.a-im.x
                v=y0*mat.d-im.y
            fit,test,p=reg(a,b,y,x,[u,v,4.6,4.55],[(6,[5,5,.18,.17]),(3.3,[1,1,.05,.05]),(2.5,[.4,.4,.02,.02])],control)
            print(name,code,round(fit,4),round(test,4),np.round(p,2),flush=True)
            w.writerow([name,dy,gn,round(abs(gn)*6400/21600),mn,round(mn*6400/360),round(fit,5),round(test,5),base+'offsite/93-mar10.gif',usgs+key])
def compare_nav():
    url='https://web.archive.org/web/20240906233336id_/https://www.nauticalalmanac.it/images/Robimg/8_astronavigation_meridian_passage.gif'
    b=gray(read(url,Path('.research/ext/navpic.gif')))
    key='offsite/delivery12072024/mm005.JPG'
    a=gray(get(key))[423:641,171:467]
    y,x=np.indices(a.shape)
    # Never use numeric cells when estimating the location.
    c=(x>155)&(y>119)
    fit,test,p=reg(a,b,y,x,[5,6,1.25,1.25],[(1.5,[2,2,.01,.01]),(.7,[.3,.3,.002,.002])],c)
    print('noon',fit,test,p,flush=True)
    with open('evidence/noon.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['r_fit_titles_borders_labels','r_test_including_numerical_cells','x_shift','y_shift','x_scale','y_scale','notice','prior_illustration'])
        w.writerow([round(fit,6),round(test,6),*np.round(p,6),base+key,url])
    assert test>.91
if __name__=='__main__':
    Path('evidence').mkdir(exist_ok=True)
    compare_nav()
    compare_maps()
