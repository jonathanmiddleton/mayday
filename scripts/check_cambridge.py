"""Geometry check on the 2013 Old Burying Ground and the 2020 reading
suggested by McGravin. Uses OSM shapes included in evidence/wharves.csv.
Enumerate the literal decimal parse and all ways to supply one missing
fractional digit with the degree part fixed, preserving the latitude.
"""
import csv
from pathlib import Path
from check_wharves import calculate,G
base=(42.3751833,-71.1196733)
def inside(x,y,vertices):
    return bool(sum((x>a)!=(x>b) and y<(n-m)*(x-a)/(b-a)+m
            for (a,m),(b,n) in zip(vertices,vertices[1:]))%2)
def run():
    source=list(csv.DictReader(open('evidence/wharves.csv')))
    vertices=[(float(row['lat']),float(row['lon']))for row in source if row['site']=='Old Burying Ground']
    assert vertices[0]==vertices[-1]
    s='196840'
    variants=sorted({s[:i]+str(d)+s[i:]for i in range(7)for d in range(10)})
    points=[('June 2013',*base),('June 2020',42.3751,-71.1186),('May 2020 decimal only',42.375293,-71.196840)]
    points.extend(('May 2020 plus one digit',42.375293,float('-71.'+v)) for v in variants)
    rows=[]
    for k,a,b in points:
        rows.append((k,a,b,round(G.Inverse(*base,a,b)['s12'],3),inside(a,b,vertices),round(calculate(a,b,vertices),3)))
    rows.sort(key=lambda r:r[3])
    with Path('evidence/cambridge.csv').open('w',newline='')as f:
        writer=csv.writer(f)
        writer.writerow(['reading','latitude','longitude','metres_from_2013','inside_polygon','metres_to_boundary'])
        writer.writerows(rows)
    assert rows[0][4] and rows[1][2]==-71.119684
    print(len(variants),'distinct restorations')
    for row in rows[:4]+[r for r in rows if 'only' in r[0]]:print(row)
if __name__=='__main__':run()
