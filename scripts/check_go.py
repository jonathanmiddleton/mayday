"""Cross-check published Go positions, never requiring a running Go engine.
Uses sgfmill for ordinary capture rules. The saved CSV is a compact extract of
position data, without comments, from the cited sources. Use --refresh to
compare with the original archives. For the large archive, download jgdb.tar.gz
from https://www.pjreddie.com/projects/jgdb/ into .research/go/ first.
"""
import csv,json,re,sys,tarfile
from pathlib import Path
from sgfmill import boards
p=Path('evidence/go')
base=Path('.research/go')
patterns=['jgdb/sgf/train/0057/00057384.sgf','jgdb/sgf/train/0348/00348618.sgf']
oza='https://homepages.cwi.nl/~aeb/go/games/games/Oza/57/P15.sgf'
columns='ABCDEFGHJKLMNOPQRST'
def record(raw):
    return [(c,ord(x)-96,ord(y)-96) for c,x,y in re.findall(r';(A?[BW])\[([a-s])([a-s])\]',raw.decode('utf8','ignore'))]
def refresh():
    import requests
    if all((base/k).exists() for k in patterns):
        s={k:(base/k).read_bytes() for k in patterns}
    else:
        s={}
        with tarfile.open(base/'jgdb.tar.gz','r|gz')as archive:
            for m in archive:
                if m.name in patterns:s[m.name]=archive.extractfile(m).read()
                if len(s)==2:break
    a,b=[record(s[k]) for k in patterns]
    assert sorted(a[:4])==sorted(b[:4]) and a[4:54]==b[4:54]
    assert all(c.startswith('A')for c,x,y in a[:4])
    r=requests.get(oza,timeout=25)
    r.raise_for_status()
    assert b'DT[2009-04-02]' in r.content and b'RE[W+2.5]' in r.content
    with (p/'comparison.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('diagram','record','move_no','colour','column_from_left','row_from_top'))
        for i,(c,x,y)in enumerate(a[:54]):
            w.writerow((1998,'JGDB 00057384 and 00348618',max(0,i-3),c[-1],x,y))
        for i,(c,x,y)in enumerate(record(r.content)[123:156],124):
            w.writerow((2009,'57th Oza P15',i,c,x,y))
def spirals(lines):
    # The eight possible inward spirals, including the starting point.
    hits = []
    for col in (0, 18):
        for row in (0, 18):
            for horizontal in (True, False):
                x, y = col, row
                dx = (1 if x == 0 else -1) if horizontal else 0
                dy = 0 if horizontal else (1 if y == 0 else -1)
                clockwise = horizontal == (row == col)
                seen = set()
                for step in range(1, 362):
                    assert (x, y) not in seen and 0 <= x < 19 and 0 <= y < 19
                    seen.add((x, y))
                    if lines[y][x] != '.':
                        last = columns[x] + str(19-y), step
                    if not (0 <= x+dx < 19 and 0 <= y+dy < 19) or (x+dx, y+dy) in seen:
                        dx, dy = (-dy, dx) if clockwise else (dy, -dx)
                    x, y = x+dx, y+dy
                print(columns[col] + str(19-row), 'horizontal' if horizontal else 'vertical', *last)
                if last[0] == 'J10':
                    hits.append((col, row, horizontal, last[1]))
    assert hits == [(0, 0, True, 360), (0, 18, True, 360)]

def check():
    rows=list(csv.DictReader((p/'comparison.csv').open()))
    b=boards.Board(19)
    points=[]
    for r in rows:
        x,y,c=int(r['column_from_left']),int(r['row_from_top']),r['colour']
        if r['diagram']=='1998':
            b.play(19-y,x-1,c.lower())
        else:
            assert c==('B' if int(r['move_no'])%2 else 'W')
            points.append((x,y))
    board=[['.']*19 for _ in range(19)]
    for c,(y,x) in b.list_occupied_points():board[18-y][x]='X'if c=='b' else 'O'
    actual=[''.join(r)for r in board]
    assert actual==(p/'1998.txt').read_text().splitlines()
    print('1998. Same 54 stones, all 361 intersections agree.')
    # Read from printed axes 1..19, top left as origin (1,1).
    # The repetitions below the figure specify 38=24,41=35,44=24,47=35.
    observed=[(3,7),(4,7),(4,8),(2,7),(2,8),(3,6),(18,13),(19,13),(19,14),
              (19,12),(18,14),(3,8),(3,9),(2,10),(3,7),(13,9),(13,10),(3,8),
              (16,10),(17,10),(3,7),(11,7),(14,7),(3,8),(2,5),(2,6),(1,4),
              (8,2),(8,1),(11,18),(2,9),(5,6),(13,19)]
    assert points==observed
    print('2009. All 33 numbered moves agree with 57th Oza P15.')
    for y in ['2006','2025']:
        r=(p/(y+'.txt')).read_text().splitlines()
        assert len(r)==19 and all(len(k)==19 for k in r)
        s=''.join(r)
        print(y,s.count('X'),'black',s.count('O'),'white')
    a,b=[(p/(y+'.txt')).read_text().splitlines()for y in ['1998','2006']]
    spirals(b)
    forms=[]
    for v in (b,list(zip(*b))):
        for h in (v,v[::-1]):
            forms.extend([h,[r[::-1] for r in h]])
    diff=min(sum(x=='X' and y!='X' for u,v in zip(a,d) for x,y in zip(u,v))for d in forms)
    assert diff==23
    print('Black stones missing between 1998 and 2006 in best orientation',diff)
    with (p/'engine.csv').open()as f:
        for d in csv.DictReader(f):
            if d['rank']!='1':continue
            b=boards.Board(19)
            for i,r in enumerate((p/'2025.txt').read_text().splitlines()):
                for j,c in enumerate(r):
                    if c in 'XO':b.play(18-i,j,'b'if c=='X'else'w')
            assert len(b.list_occupied_points())==155
            for i,m in enumerate(d['sequence'].split()):
                x,y=columns.index(m[0]),int(m[1:])-1
                assert b.get(y,x) is None
                b.play(y,x,'bw'[i%2])
                if i==2:
                    assert all(b.get(int(m[1:])-1,columns.index(m[0]))=='w' for m in ('M19','N18'))
                    assert b.get(18,columns.index('N')) is None
                    for m in ('L19','M18','N17','O18'):
                        assert b.get(int(m[1:])-1,columns.index(m[0]))=='b'
                if i==4:
                    assert all(b.get(int(m[1:])-1,columns.index(m[0])) is None for m in ('M19','N18'))
                    assert len(b.list_occupied_points())==(158 if d['rules']=='chinese' else 157)
            print('2025.',d['rules'],d['sequence'],'legal continuation')
if __name__=='__main__':
    if '--refresh' in sys.argv:refresh()
    check()
