"""Recompute the textbook and newspaper angles. Python 3, standard library.

Run from the repository root. See chapters/gamma.md and chapters/sights.md
for the original sources, definitions and distinction between the pictured
angle and a direction on the page. No inferred location of any person.
"""
from csv import writer
from itertools import product
from math import (acos, asin, atan2, cos, degrees, dist, hypot, isclose,
                  pi, radians, sin, sqrt)
from pathlib import Path

OUT = Path('evidence')
# x right and y DOWN from the top-left pixel center. The marks below
# are manual estimates. Use the center of the printed lines at the joints.
# Order: origin M, head and tail of the gamma arc, baseline B2 and B2', B1.
MARKS = [
    ('91-dec4.gif', 255, 1265, (129,1111.6), (215.5,1121.4), (173,1184.75),
     (60,1107.2), (201,1114.3), (95.5,1049)),
    ('envelope/91-dec4.jpg', 448, 1400, (234,1214), (334.5,1224.8), (285,1297.5),
     (155,1209), (318,1217), (197,1143)),
    # Native raster of fig. 12.3-4 in the linked 1977 German PDF, p. 296.
    ('Gellert 12.3-4', 540, 511, (271.25,246.5), (531.7,264.7), (412.5,466.5),
     (58.5,246), (485.5,246), (164,60))
]


def csvfile(name, head, rows):
    with (OUT/name).open('w',encoding='utf-8',newline='') as f:
        w = writer(f, lineterminator='\n')
        w.writerow(head.split())
        for row in rows:
            w.writerow(round(x,8) if isinstance(x,float) else x for x in row)


def clock(pt, center=(0,0), ysign=-1):
    x,y = pt
    x0,y0 = center
    return degrees(atan2(x-x0, ysign*(y-y0)))%360


def perturbed(pt):
    for dx,dy in product((-1,0,1), repeat=2):
        yield (pt[0]+dx,pt[1]+dy)


def measured():
    rows = []
    predicted = degrees(8**.25)
    for name,w,h,m,p,q,left,right,b1 in MARKS:
        a = clock(p,m)
        span = clock(q,m)-a
        tilt = clock(right,left)-90
        # Extremes on a nine-point neighborhood at each of three landmarks.
        tests = [(clock(ap,am), clock(aq,am)-clock(ap,am))
                 for am,ap,aq in product(*map(perturbed,(m,p,q)))]
        heads,arcs = zip(*tests)
        err = dist(p,m)*sin(radians(a-predicted))
        rows.append([name,w,h,*m,*p,*q,*left,*right,*b1,a,clock(q,m),span,
                     min(heads),max(heads),min(arcs),max(arcs),tilt,
                     a-tilt,clock(b1,m)-tilt,err])
        print(name,'head, arc, tilt, corrected head, ray error in px',
              *(round(x,3) for x in [a,span,tilt,a-tilt,err]))
    csvfile('gamma-marks.csv',
            'source width height mx my headx heady tailx taily B2x B2y B2prime_x B2prime_y B1x B1y '
            'clock_head_deg clock_tail_deg arc_deg head_min head_max arc_min arc_max '
            'tilt_deg aligned_head_deg aligned_B1_deg cross_track_px_from_root_ray',rows)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def times(c,p):
    return tuple(c*x for x in p)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cross(a,b):
    x,y,z = a
    u,v,w = b
    return (y*w-z*v,z*u-x*w,x*v-y*u)


def unit(p):
    return times(1/hypot(*p),p)


def triangle():
    # Gellert 12.3-4. From here on, use right handed axes and y UP.
    # Side b joins stations B1 and B2, s1 opposite B1, s2 opposite B2.
    b,beta1,beta2 = map(radians,(60,60,110))
    gamma = acos(-cos(beta1)*cos(beta2)+sin(beta1)*sin(beta2)*cos(b))
    s1 = acos((cos(beta1)+cos(beta2)*cos(gamma))/(sin(beta2)*sin(gamma)))
    s2 = acos((cos(beta2)+cos(beta1)*cos(gamma))/(sin(beta1)*sin(gamma)))
    # Independent vector construction from the bearings alone.
    # Place B2 on the left. B1 is b clockwise from B2.
    B1 = (-cos(b),sin(b),0.)
    B2 = (-1.,0.,0.)
    T1 = (-sin(b)*cos(beta1),-cos(b)*cos(beta1),sin(beta1))
    T2 = (0.,cos(beta2),sin(beta2))
    N1,N2 = cross(B1,T1), cross(B2,T2)
    C = unit(cross(N1,N2))
    if C[2]<0:
        C = times(-1,C)
    # Gamma is between tangents to C -> B1 and C -> B2, in the plane
    # normal to C. The negative of each tangent gives the opposite arc.
    def tangent(p):
        return unit(add(p,times(-dot(p,C),C)))
    D,E = times(-1,tangent(B2)), times(-1,tangent(B1))
    assert isclose(acos(dot(D,E)),gamma,abs_tol=1e-10)
    assert isclose(acos(dot(C,B2)),s1) and isclose(acos(dot(C,B1)),s2)
    # Rotate the great circle normal to C into the page. Projection
    # shortens its in-plane axis parallel to C_xy by C_z. Undo that.
    u = unit(C[:2])
    def flattened(p):
        q = add(p[:2], times((1/C[2]-1)*dot(u,p[:2]),u))
        assert isclose(hypot(*q),1.)
        return q
    d,e = flattened(D),flattened(E)
    ray1,ray2 = (clock(p,ysign=1) for p in (d,e))
    assert isclose(ray2-ray1,degrees(gamma))
    print('gamma, s1, s2, D1, E1', *map(degrees,(gamma,s1,s2)),ray1,ray2)
    rows = []
    for label,p in zip(['B1','B2','C','D','E','D1','E1'],[B1,B2,C,D,E,(*d,0.),(*e,0.)]):
        rows.append((label,*p,clock(p[:2],ysign=1)))
    csvfile('gamma-sphere.csv','point x_right y_up z_toward_viewer clock_direction_deg',rows)
    return gamma,s1,s2,ray1,ray2


def ladder():
    names = ['de Moivre','Schrödinger','Chemnitz','Mistah Kurtz','Owsley','Gerhard','Winthrop','next']
    rows = []
    for n,name in enumerate(names):
        power = 2.**(5-n)
        v = 8**power
        rows.append([name,power,format(v,'.12g'),format(2**power,'.12g'),format(v,'.10g')])
        if n:
            assert isclose(previous, v*v)
        previous = v
    csvfile('gamma-ladder.csv','name power_of_8 volume cube_side ten_significant_digits', rows)
    print('next',v, degrees(v),'radians read as degrees clockwise')
    print('degrees for 8 radians, mod 360',degrees(8)%360)
    v = 5.559032425e99
    for i in range(1,10):
        v = sqrt(v)
        if i>=6:
            print('separate bottom quantity, root',i,v)
    assert not isclose(v,pi/2,abs_tol=1e-3)


def ship():
    # Gellert 12.3-11 example 2, decimal degrees, hours, nautical miles.
    # Use 6371 km as a representative spherical radius.
    a = radians(-67.5)
    arc = 15.2*1.852/6371
    h1,d1,h2,d2 = map(radians,(21.7,-10.15,35,-10.21))
    p2 = pi/2+d2-h2    # body to the south at the second, meridian, sight
    # sin(p2) = sin(p1)cos(arc)+cos(p1)sin(arc)cos(course)
    u,v = cos(arc),sin(arc)*cos(a)
    p1 = asin(sin(p2)/hypot(u,v))-atan2(v,u)
    dl = atan2(sin(a)*sin(arc)*cos(p1),cos(arc)-sin(p1)*sin(p2))
    hangle = -acos((sin(h1)-sin(p1)*sin(d1))/(cos(p1)*cos(d1)))
    # local apparent solar time = local mean solar time + equation of time
    ut = 18+50/60
    eot = (15*60+3)/3600
    lon1 = 15*(12+degrees(hangle)/15-eot-ut)
    lon2 = lon1+degrees(dl)
    # Check the predictions in the forward direction.
    assert isclose(asin(u*sin(p1)+v*cos(p1)),p2)
    assert isclose(acos(sin(p1)*sin(p2)+cos(p1)*cos(p2)*cos(dl)),arc)
    assert isclose(sin(h1),sin(d1)*sin(p1)+cos(d1)*cos(p1)*cos(radians(15*(ut+eot-12)+lon1)))
    print('North Pacific', degrees(p1),lon1,degrees(p2),lon2)
    csvfile('sights-ship.csv','stage h_deg dec_deg textbook_N textbook_E calculated_N calculated_E',
            [('first',degrees(h1),degrees(d1),44.7,-151.41,degrees(p1),lon1),
             ('culmination',degrees(h2),degrees(d2),44.79,-151.74,degrees(p2),lon2)])
    # Same day's motion for S1 -> S2, with rounded numbers.
    print('first hour angle, longitude change',degrees(hangle),degrees(dl))


def star():
    # Miaplacidus example, Bowditch 1977 p.433. Work in tenths of minutes.
    h = (27*600+540+10-69-18)
    assert h==27*600+463
    # Nautical Almanac, 1992 p.90. Southern declination is negative.
    dec = -(69*600+415)
    northern = dec+90*600-h
    southern = -180*600-(dec-(90*600-h))
    assert southern==-(48*600+48) and northern==-(7*600+278)
    print('latitude limits S to N',southern/600,northern/600)
    rows = []
    for name,p in [('south limit',southern/600),('north limit',northern/600),
                   ('42.30 N',42+30/60),('42.15 N',42+15/60),('37.52 N',37+52/60),
                   ('51.53 N',51+53/60),('equator',0),('illustrative 30 S',-30),
                   ('South Pole',-90)]:
        low = abs(p+dec/600)-90
        high = 90-abs(p-dec/600)
        good = (low-1e-8<=h/600<=high+1e-8)
        assert good == (southern<=round(600*p)<=northern)
        rows.append((name,p,dec/600,h/600,low,high,int(good)))
    csvfile('sights-star.csv','comparison latitude_deg declination_deg altitude_deg daily_min_deg daily_max_deg possible',rows)


if __name__=='__main__':
    ladder()
    measured()
    triangle()
    ship()
    star()
