"""Dates and byte comparisons for the Russian bells and the Neva bridges."""
from pathlib import Path
import csv
from urllib.parse import urljoin
from bs4 import BeautifulSoup
import requests

def run():
    cache = Path('.research/ext')
    cache.mkdir(parents=True, exist_ok=True)
    live = Path('.research/offsite')
    live.mkdir(parents=True,exist_ok=True)
    Path('evidence').mkdir(exist_ok=True)
    def fetch(url, path):
        if not path.is_file():
            r=requests.get(url, timeout=85)
            r.raise_for_status()
            if 'archive.org/web/' in url and url.split('/web/')[1][:14] not in r.url:
                raise ValueError('Different capture returned '+r.url)
            path.write_bytes(r.content)
        return path.read_bytes()
    with Path('evidence/bells.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['capture','item','bytes','result','URL'])
        for name,date,subpath in [
                ('early1986img','20021107185106','offsite/86-may1.gif'),
                ('earlybellimg','20160523064928','offsite/15_may1.jpg'),
                ('earlybell','20161024204822','texts/15-may1.html'),
                ('latebell','20210616162535','texts/21-may01.html'),
                ('latebellimg','20220819025110','offsite/20-may01_002.JPG')]:
            host = ('www.' if name=='earlybell' else '')+'maydaymystery.org'
            u=f'https://web.archive.org/web/{date}id_/http://{host}/mayday/{subpath}'
            data=fetch(u,cache/(name+'.html'))
            if name.endswith('img'):
                assert data==fetch('http://www.maydaymystery.org/mayday/'+subpath,live/Path(subpath).name)
                check='Archive and live image identical'
            else:
                page=BeautifulSoup(data, 'lxml')
                content=' '.join(page.get_text(' ').split())
                if name=='earlybell':
                    for word in ('emin', '06/17/2015','first bell','third bell','train leaves'):
                        assert word in content
                    check='Discussion includes the train reading and a third bell'
                else:
                    assert '2021' in content and any('20-may01_002.JPG' in i.get('src','') for i in page.find_all('img'))
                    check='Page says 2021 and links second image'
            w.writerow([date,subpath,len(data),check,u])
    print('Five archive checks passed')
if __name__=='__main__':run()
