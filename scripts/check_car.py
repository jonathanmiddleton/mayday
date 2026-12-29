"""Measure the same photograph in the 2018 article and 2022 letter.
Fit only on the car. Test the background and a second photo from the article.
Image inputs remain in the local research cache. No images are produced.
"""
from pathlib import Path
import csv
import requests
import numpy as np
from scipy.optimize import minimize
from collect import get,base
from check_picture import objective,gray

clip='offsite/letter12032022/006.JPG'
article='https://www.curbsideclassic.com/cars-of-a-lifetime/coal-1967-plymouth-valiant-100-grandmas-car/'
root='https://i0.wp.com/www.curbsideclassic.com/wp-content/uploads/2018/04/Plymouth-valiant-1967-'
def run():
    loc=Path('.research/ext')
    loc.mkdir(exist_ok=True,parents=True)
    src=gray(get(clip))
    assert src.shape==(825,646)
    refs=[]
    for name,key in [('front','fq'),('rear','v11-rq')]:
        path=loc/f'valiant-{name}.jpg'
        url=root+key+'.jpg?quality=75'
        if not path.exists():
            r=requests.get(url,timeout=30)
            r.raise_for_status()
            path.write_bytes(r.content)
        ref=gray(path)
        assert ref.shape==(600,800)
        refs.append((name,url,ref))
    wdir=Path('evidence')
    wdir.mkdir(exist_ok=True)
    with (wdir/'valiant.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['region','reference','x0','x1_exclusive','y0','y1_exclusive','samples','scale_x','shift_x','scale_y','shift_y','pearson_r','photo','article','letter'])
        rng=np.random.default_rng(20221202)
        p=np.array([800/490,-78*800/490,600/368,-138*600/368])
        for region,x0,x1,y0,y1,N in [('car',114,518,251,454,11000),('background',88,546,144,229,8000),('ground',85,541,465,498,5000)]:
            x=rng.integers(x0,x1,N)
            y=rng.integers(y0,y1,N)
            for name,url,b in refs:
                loss=objective(src,b,x,y)
                if region=='car' and name=='front':
                    for delta in [[.015,4,.015,4],[.005,1,.005,1],[.001,.25,.001,.25]]:
                        opt=minimize(loss,p,method='Nelder-Mead',options={'initial_simplex':np.vstack([p,p+np.diag(delta)])})
                        p=opt.x
                r=-loss(p)
                print(region,name,round(r,4))
                w.writerow([region,name,x0,x1,y0,y1,N,*p,r,url,article,base+clip])
                if name=='front' and region!='ground':assert r>.88
if __name__=='__main__':run()
