"""Track the changing Smithsonian catalog number using dated page captures.
Quotes none of the article. Checks the identifier in the visible HTML text.
"""
from pathlib import Path
import csv, time, requests, re
from bs4 import BeautifulSoup
source='https://americanart.si.edu/artwork/throne-third-heaven-nations-millennium-general-assembly-9897'
timestamps=['20240117085143','20240515125853','20240707132741','20240913070740','20240913201155','20240914141437','20240928040146','20241006041716','20241124151717','20241201234832','20250114154514']
def run():
    root=Path('.research/ext/hampton')
    root.mkdir(exist_ok=True,parents=True)
    rows=[]
    texts={}
    for t in timestamps:
        loc=root/(t+'.html')
        url=f'https://web.archive.org/web/{t}id_/{source}'
        if not loc.exists():
            time.sleep(1.7)
            try:
                r=requests.get(url,timeout=50)
                r.raise_for_status()
                if t not in r.url: raise ValueError('wrong timestamp')
                loc.write_bytes(r.content)
            except Exception as ex:
                print(t,ex,flush=True)
                continue
        s=' '.join(BeautifulSoup(loc.read_bytes(),'lxml').stripped_strings)
        texts[t]=s
        names=set(re.findall(r'1970\.353\.1-\.\d{3}',s))
        assert len(names)==1 and 'James Hampton' in s
        ident=next(iter(names))
        print(t,ident,flush=True)
        rows.append((t,ident,url))
    assert len(rows)==len(timestamps) and rows[0][1].endswith('116') and rows[-1][1].endswith('134')
    before=texts['20240913070740']
    after=texts['20240913201155']
    assert before.count('1970.353.1-.116')==4
    assert before.replace('1970.353.1-.116','1970.353.1-.134')==after
    print('Four replacements account for all changes to visible text.')
    Path('evidence').mkdir(exist_ok=True)
    with Path('evidence/hampton.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['capture UTC','accession','original snapshot'])
        w.writerows(rows)
if __name__=='__main__':run()
