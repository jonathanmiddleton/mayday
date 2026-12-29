"""Cross-check of the public May 1995 PRIME TIME table. No private records.
Assign each position a date only as a conditional test of the May 2003 clue.
"""
import math,datetime,csv,calendar
from pathlib import Path
table=[[607,613,617,619],[661,673,677,683],[739,743,751,757],[811,821,823,827]]
names=[['Schrödinger','Owsley','Latimer and Ridley','Winthrop'],
       ['Martin Chemnitz','Gerhard','Matthias Flacius Illyricus','Olof Petersson'],
       ['Fabius Cunctator','Ireton','Morphy','Gödel'],
       ['Kitchener Pasha','Cranmer','de Moivre','Capt. Morgan']]
def mdd(p):
    try:return datetime.date(2003,p//100,p%100)
    except ValueError:return None
def run():
    primes=[p for p in range(2,828) if all(p%q for q in range(2,math.isqrt(p)+1))]
    routes=[]
    Path('evidence').mkdir(exist_ok=True)
    with open('evidence/prime-time.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['May 1995 row','column','person or pair','value','rank among primes',
                    'if value is MDD in 2003','if rank is MDD in 2003','if transposed value is MDD in 2003'])
        for i,row in enumerate(table):
            for j,val in enumerate(row):
                rank=primes.index(val)+1
                assert rank==100+10*(i+1)+j+1
                d=mdd(val)
                if d:routes.append(d)
                w.writerow([i+1,j+1,names[i][j],val,rank,d,mdd(rank),mdd(table[j][i])])
                if names[i][j]=='Latimer and Ridley':
                    assert rank==113 and val==617 and d==datetime.date(2003,6,17)
                    assert d.isoweekday()==2
                    assert mdd(table[j][i]) is None and mdd(rank).isoformat()=='2003-01-13'
    assert len(routes)==8
    print('Ranks agree in all 16 cells. Eight values give calendar dates.',routes)
if __name__=='__main__':run()
