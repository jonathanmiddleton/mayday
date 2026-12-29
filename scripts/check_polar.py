"""Geometry of the 1999 drawing and two scans of polar paper.

Run from the repository root with numpy, scipy, Pillow and the dependencies
of collect.py. The original scans stay local. Pixel centers use a zero origin.
"""
import csv
from fractions import Fraction
from itertools import combinations
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
from scipy.optimize import minimize
from scipy.signal import find_peaks
from collect import get

SHEETS = [
    ('W053', 'letterjan1200/polar.jpg', 433.4, 531., 494.),
    ('W061', 'grail_2_23_00/bag/page7.jpg', 250.4, 365.5, 338.2)
]
EVIDENCE = Path('evidence')


def write(name, columns, rows):
    with (EVIDENCE/name).open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(columns.split())
        w.writerows(rows)


def sample(im, x, y):
    return map_coordinates(im, [y,x], order=1, mode='constant', cval=0.)


def sheet(key, fname, x0, y0, radius):
    img = Image.open(get('offsite/'+fname))
    # Green lines have good contrast against paper in the red channel.
    im = 255. - np.asarray(img.convert('RGB'), float)[:,:,0]
    angles = np.deg2rad(np.r_[np.linspace(-33,33,120), np.linspace(147,213,120)])

    def rings(p, distances):
        x,y,a,b = p
        s = distances[:,None]
        d = sample(im, x+a*s*np.sin(angles), y-b*s*np.cos(angles))
        return d.mean(1)

    # The side edges are clipped. Use the two vertical sectors.
    seed = [x0,y0,radius,radius]
    spectrum = abs(np.fft.rfft(rings(seed, np.arange(2000)/2000.)))
    freq = spectrum[4:].argmax()+4
    assert freq == 50
    distances = np.arange(1, freq+1) / freq
    bounds = np.array([seed,seed]).T + np.array([[-2,2],[-2,2],[-5,5],[-5,5]])
    q = minimize(lambda p: -rings(p,distances).mean(), seed,
                 method='Powell', bounds=bounds)
    x,y,a,b = q.x
    profile = rings(q.x, np.arange(0,1.02,.0005))
    norm = abs(np.fft.rfft(profile[:2000]))
    assert norm[1:].argmax() + 1 == 50
    peaks,_ = find_peaks(profile, distance=25, prominence=8)
    peak_numbers = np.rint(peaks*50/2000.).astype(int)
    missing = set(range(1,51)) - set(peak_numbers)
    assert missing == (set() if key == 'W053' else {2})

    def spokes(angles, dist):
        s = dist[:,None]
        return sample(im, x+a*s*np.sin(angles), y-b*s*np.cos(angles)).mean(0)

    def align(phi):
        return spokes(np.deg2rad(np.arange(0,360,10)+phi),np.arange(.05,.70,.003)).mean()

    shift = max(np.arange(-3,3,.02), key=align)
    print(key,img.size,img.info.get('dpi'),'x,y,a,b',np.round(q.x,2),'angle',round(shift,2))
    out = []
    for j in range(10):
        # Measure the strongest frequency in a 60-degree unclipped arc.
        arc = np.arange(-30,30,.05)
        dist = (np.arange(50)+.5)/500 + j*.10
        curve = spokes(np.deg2rad(shift+arc), dist)
        peak = abs(np.fft.rfft(curve-curve.mean())).argmax()
        assert peak == [6,12,30,30,60,60,60,60,60,60][j]
        out.append([key, *img.size, img.info['dpi'][0], *np.round(q.x,3), round(shift,2),
                    freq,len(peaks),5*j,5*(j+1),peak,int(60/peak)])
    return out


def chords():
    scan = Image.open(get('offsite/99-dec1.jpg'))
    im = np.asarray(scan.convert('L'), float)
    print('1999',scan.size,scan.info.get('dpi'))
    rows = []
    for phase in (0, .25, .5):
        # Affine fit from the historical review in prior/middle-notes.md.
        t = (np.arange(22)+phase) * np.pi/11
        u,v = np.cos(t),np.sin(t)
        corners = np.array([354.74+199.20*u+3.41*v,293.27-1.97*u+198.06*v]).T
        results = []
        for i,j in combinations(range(22),2):
            d = corners[j] - corners[i]
            normal = d[::-1]*[1,-1] / np.linalg.norm(d)
            seg = corners[i] + np.linspace(.08,.92,331)[:,None] * d
            offsets = np.arange(-4,4.01,.25)
            xy = seg + offsets[:,None,None]*normal
            gray = sample(im,xy[:,:,0],xy[:,:,1]).mean(1)
            gap = min(j-i, 22+i-j)
            results.append((gap, gray.min(),gray[16],abs(offsets[gray.argmin()])))
        arr = np.array(results)
        print('Phase',phase,'matches',sum(arr[:,1]<80),'fixed',sum(arr[:,2]<80),
              'mean gray',round(arr[:,1].mean(),2),'median shift',np.median(arr[:,3]))
        for k in range(1,12):
            a = arr[arr[:,0]==k]
            midpoint = 50 * np.cos(k*np.pi/22)
            rows.append([phase,k,round(midpoint,5),len(a),sum(a[:,1]<80),sum(a[:,2]<80),
                         round(a[:,1].mean(),2),round(a[:,1].max(),2),np.median(a[:,3])])
        if phase == 0:
            assert len(arr)==231 and arr[:,1].max()<80
    write('polar-chords.csv','turn_in_vertex_steps vertex_gap midpoint_if_radius_50 pairs '
          'best_under_80 fixed_under_80 best_mean_gray best_max_gray median_abs_shift_px',rows)


def balance():
    data = np.loadtxt(EVIDENCE/'winter-square.csv', delimiter=',', dtype=int)
    assert data.shape == (12,12) and (data.sum(0)==858).all() and (data.sum(1)==858).all()
    for label in ('full','frame'):
        y,x = np.indices(data.shape)
        total = int(data.sum())
        center = [Fraction(int((data*axis).sum()),total) for axis in (x,y)]
        print(label,total,*(str(v) for v in center))
        data[1:-1,1:-1] = 0


if __name__ == '__main__':
    rows = [row for args in SHEETS for row in sheet(*args)]
    write('polar-paper.csv','witness width height dpi_header center_x center_y radius_x radius_y '
          'clockwise_scan_tilt_deg cycles_per_radius strong_radial_peaks from_ring to_ring '
          'cycles_in_60_deg spoke_step_deg',rows)
    chords()
    balance()
