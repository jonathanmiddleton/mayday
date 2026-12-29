"""Check whether the Concordia Seminary link recommended on June 14, 2000
changed between the closest distinct captures bracketing the message.
Also record independent page images that identify the 2021 page borders.
"""
import csv, requests, time
from pathlib import Path
from bs4 import BeautifulSoup
def run():
    Path('evidence').mkdir(exist_ok=True)
    out=Path('.research/ext')
    out.mkdir(parents=True,exist_ok=True)
    copies=[]
    with Path('evidence/kairos.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['date_or_page','URL','bytes','check'])
        for t in ['20000306103852','20000618095628']:
            path=out/('Johnson'+t+'.html')
            url=f'https://web.archive.org/web/{t}id_/http://www.csl.edu:80/JFJAddrs.htm'
            if not path.exists():
                r=requests.get(url,timeout=60)
                r.raise_for_status()
                if t not in r.url:raise ValueError(r.url)
                path.write_bytes(r.content)
                time.sleep(2)
            b=path.read_bytes()
            copies.append(b)
            s=' '.join(BeautifulSoup(b,'lxml').get_text(' ').lower().split())
            for phrase in ['johnson','chronos','kairos','length of time','appointed time','favorable opportunity']:
                if phrase not in s:raise ValueError(phrase)
            assert copies[0]==copies[-1]
            w.writerow([t,url,len(b),'text present and byte-for-byte equal to March 6 copy'])
        for n in [727,728]:
            url=f'https://archive.org/download/greekenglishlexi00lidd_0/page/{n}.jpg'
            w.writerow([n,url,'','visual comparison only, 1889 Liddell and Scott'])
    print('Address unchanged, both words and definitions present.')
if __name__=='__main__':run()
