"""Read the shadow in the Dec 2025 notice using a horizontal dial with a polar style.
The hour loops and date engravings calibrate a perspective projection. No date is
fitted during projection calibration. This is for reading a photographed sundial,
not for measuring the date of the photograph to a particular day or year.
Use --subsets for sensitivity checks. Uses Swiss Ephemeris via pyswisseph.
"""
import calendar,csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
import swisseph as swe
from scipy.optimize import minimize,least_squares
from scipy.ndimage import gaussian_filter, map_coordinates
from collect import get

LAT=32+13.935/60
LON=-110-56.87/60
PHI=np.deg2rad(LAT)
OFFSET=LON+105  # correction from MST to local mean solar time in degrees
START=swe.julday(2025,1,1,19.)
def sun(j):
    eq=swe.time_equ(j)*360
    dec=swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0][1]
    return eq,dec
SUN=np.array([sun(START+i) for i in range(365)])
def shadow(h,d):
    # Relative to the foot of the polar wire. East, north, in units
    # of the equinox noon shadow. h is hour angle and d declination.
    h,d=np.deg2rad(h),np.deg2rad(d)
    den=np.cos(h)+np.tan(d)*np.tan(PHI)
    return np.stack((np.sin(PHI)*np.sin(h)/den,np.cos(h)/den),-1)
def inverse(p):
    x,y=p
    h=np.arctan(x/(np.sin(PHI)*y))
    d=np.arctan((1/y-1)*np.cos(h)/np.tan(PHI))
    return np.rad2deg([h,d])
def loop(hr):
    return shadow((hr-12)*15+OFFSET+SUN[:,0],SUN[:,1])
def mat(v):return np.append(v,1).reshape(3,3)
def trans(M,p):
    z=M@np.vstack((np.atleast_2d(p).T,np.ones((1,len(np.atleast_2d(p))))))
    return (z/z[-1])[:2].T
def pixels(p):
    return np.array(p)/2+[296.75,217.75] # display coordinates → ad pixels
def initial():
    # Rough upper and lower ends of the loops and gnomon foot from the image.
    # Unit for these hand estimates is half a pixel, from the frame at (297,218).
    tips=[[10,679,78,822,187],[11,777,87,870,184],[12,857,94,915,180],
          [13,922,90,961,180],[14,991,82,1008,179],[15,1091,71,1067,181],
          [16,1228,47,1140,183],[9,485,52,758,197]]
    q,v=[],[]
    for hr,x,y,xx,yy in tips:
        q.extend(loop(hr)[[354,171]]);v.extend([[x,y],[xx,yy]])
    q.append([0,0]);v.append([1040,342])
    q,v=np.array(q),np.array(v)
    r=least_squares(lambda u:(trans(mat(u),q)-v).ravel(),
            [590,220,1040,5,-145,345,0.09,0.38],loss='soft_l1',f_scale=4)
    return r.x,q
def read_ad():
    im=np.array(Image.open(get('offsite/letter12072025/002.png')).convert('L'),float)
    assert im.shape==(1713,1327)
    # Dark center of the bead shadow, separated from the much thinner wire.
    c=np.clip(105-im[278:286,725:736],0,None)
    y,x=np.indices(c.shape)
    dot=np.array([(c*x).sum(),(c*y).sum()])/c.sum()+[725,278]
    return im,dot
def fit(im,hrs,dates):
    u,q=initial()
    prior=trans(mat(u),q)
    pts=[]
    for hr in hrs:
        a=loop(hr)
        p=trans(mat(u),a)
        ds=np.linalg.norm(p-np.roll(p,1,axis=0),axis=1)
        idx=np.interp(np.linspace(0,ds.sum(),150),ds.cumsum(),np.arange(len(ds))).astype(int)
        pts.extend(a[idx])
    if dates:
        for d in [0,11.5,-11.5,23.44,20.3,-20.3,-23.44]:
            a=shadow(np.linspace(-59,50,150),np.full(150,d))
            p=trans(mat(u),a)
            pts.extend(a[(p[:,0]>270)&(p[:,0]<1400)&(p[:,1]>43)&(p[:,1]<245)])
    pts=np.array(pts)
    response=np.clip(gaussian_filter(im,4)-im,-15,15)
    # Exclude the bead and suppress the wire. Neither needs to be on an hour mark.
    response[276:288,723:738]=0
    for row in range(236,383):
        a=round(730.4+.806*(row-281.5))
        response[row,a-2:a+3]=0
    for sig in [2.8,1.7,1.,.6,.3]:
        curve=gaussian_filter(response,sig)
        def score(v):
            pos=pixels(trans(mat(v),pts))[:,::-1].T
            samples=map_coordinates(curve,pos,order=1)
            dr=trans(mat(v),q)-prior
            foot=trans(mat(v),[0,0])-[1040,342]
            return -np.mean(samples)+.00035*np.mean(np.sum(dr**2,axis=1))+.004*np.sum(foot**2)
        scale=np.array([15.,12.,5.,6.,4.,5.,.01,.006])
        r=minimize(lambda x:score(u+x*scale),np.zeros(8),method='BFGS',options={'gtol':1e-5,'maxiter':200})
        u=u+r.x*scale
    return mat(u)
def when(h,d):
    # Two crossings of the same declination, seasons in order.
    for j in np.where((SUN[1:,1]-d)*(SUN[:-1,1]-d)<=0)[0]:
        j=float(j)
        for _ in range(6):
            e,dec=sun(START+j)
            j+=(d-dec)/(sun(START+j+.01)[1]-dec)*.01
        mst=720+4*(h-OFFSET-e)
        yield swe.revjul(START+round(j))[1:3],mst
def main():
    out=Path('evidence')
    out.mkdir(exist_ok=True)
    im,dot=read_ad()
    print('Shadow center (x, y), pixels',dot)
    selections={'all':range(9,17),'odd':[9,11,13,15],'even':[10,12,14,16],
               'middle':range(10,16),'outer':[9,10,15,16],'near noon':[11,12,13,14]}
    if '--subsets' not in sys.argv: selections={'all':selections['all']}
    rows=[]
    for sel,hrs in selections.items():
        for dates in (True,False):
            M=fit(im,hrs,dates)
            val=trans(np.linalg.inv(M),2*(dot-[296.75,217.75]))[0]
            h,d=inverse(val)
            solutions=list(when(h,d))
            print(sel,'with dates' if dates else 'loops only',np.round([h,d],2),
                  [(md,round(t,1)) for md,t in solutions],flush=True)
            if sel=='all' and dates:
                with (out/'dial-trials.csv').open('w',newline='') as f:
                    w=csv.writer(f)
                    w.writerow(['month','day','MST_hour','pixel_x','pixel_y','residual_pixels'])
                    for month,day,t in [(2,22,12),(10,18,11.5),(12,7,12),(5,1,12),(6,25,12)]:
                        e,dc=sun(swe.julday(2025,month,day,t+7))
                        xy=pixels(trans(M,shadow(OFFSET+e+(t-12)*15,dc)))[0]
                        w.writerow([month,day,t,*np.round(xy,3),round(np.linalg.norm(xy-dot),3)])
                np.savetxt(out/'dial-matrix.csv',M,delimiter=',')
            for (mo,dy),t in solutions:
                rounded=round(t/30)*30
                e,dec=sun(swe.julday(2025,mo,dy,rounded/60+7))
                check=pixels(trans(M,shadow(OFFSET+e+(rounded-720)/4,dec)))[0]
                rows.append([sel,','.join(map(str,hrs)),int(dates),*np.round(dot,2),*np.round(val,4),
                        round(h,3),round(d,3),calendar.month_abbr[mo],dy,round(t,2),
                        f'{rounded//60:02d}:{rounded%60:02d}',round(np.linalg.norm(check-dot),2)])
    dest=out/('dial-sensitivity.csv' if '--subsets' in sys.argv else 'dial.csv')
    with dest.open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['hour subset','hours','use_date_lines','pixel_x','pixel_y','east','north','H_deg','declination_deg',
                   'month_2025','day_2025','MST_min','nearest_half_hour','residual_px_at_rounded_time'])
        w.writerows(rows)
if __name__=='__main__':main()
