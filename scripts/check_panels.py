"""Match the May Day 2025 list to public bibliographic metadata for BA 3584.
The printed values are transcribed in hundredths of an arcminute.
"""
from pathlib import Path
import csv,re,requests
from bs4 import BeautifulSoup
url='https://www.mdnautical.com/i1-sumatera-malacca-strait-cocos-or-keeling-is-to-christmas-i/9139-british-admiralty-nautical-chart-3584-ports-on-the-north-east-coast-of-sumatera.html'
source='http://www.maydaymystery.org/mayday/offsite/mayday05012025/003.JPG'
printed=[[(3,3022),(99,3387),(3,2050),(99,2305)],
         [(3,5550),(98,4800),(3,4715),(98,4032)],
         [(3,4800),(98,4325),(3,4600),(98,4000)]]
def run():
    f=Path('.research/ext/3584.html')
    if not f.exists():
        f.parent.mkdir(parents=True,exist_ok=True)
        r=requests.get(url,timeout=35)
        r.raise_for_status()
        f.write_bytes(r.content)
    soup=BeautifulSoup(f.read_bytes(),'lxml')
    parts=' '.join(' '.join(soup.stripped_strings).split()).split('Panel Name ')[1:4]
    assert len(parts)==3
    rows=[]
    for i,(item,vs) in enumerate(zip(parts,printed),1):
        name,scale=re.match(r'(.+?) Natural Scale (\d+)',item).groups()
        fields=re.findall(r"(North|East|South|West) Limit (\d+) (\d+)'\.(\d\d)([NE])",item)
        assert [(int(a),int(b+c))for k,a,b,c,d in fields]==vs
        assert [k[0]for k in fields]==['North','East','South','West']
        assert ''.join(d for k,a,b,c,d in fields)=='NENE'
        print(i,name,'1 /',scale,'all four limits match')
        for (k,a,b,c,d),(degree,mins) in zip(fields,vs):
            rows.append([i,k,degree,'%.2f'%(mins/100),d,name,scale,a,b+'.'+c,source,url])
    assert len(rows)==12
    Path('evidence').mkdir(exist_ok=True)
    with open('evidence/sumatra.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['group','edge','printed_deg','printed_min','hemisphere','panel','scale_denominator','catalogue_deg','catalogue_min','notice','catalogue'])
        w.writerows(rows)
if __name__=='__main__':run()
