"""Cache public May Day Mystery pages for source checking. Use HTTP because that is the public archive's protocol."""
import csv, re, time, pathlib, sys, requests, urllib.parse as up
from bs4 import BeautifulSoup
cache=pathlib.Path('.research')
base='http://www.maydaymystery.org/mayday/'
sess=requests.Session()
sess.headers['User-Agent']='MaydaySourceReview/1.0 (historical research; local read-only cache)'
def local(url):
    p=up.urlsplit(url)
    if p.hostname not in ['www.maydaymystery.org','maydaymystery.org'] or not p.path.startswith('/mayday/') or p.query:return None
    key=up.unquote(p.path.removeprefix('/mayday/'))
    if '..' in key.split('/') or key.startswith('/') or key.endswith('/'):return None
    return key
def get(key):
    path=cache/key
    if path.exists(): return path
    if local(up.urljoin(base,key))!=key: raise ValueError(key)
    try:
        time.sleep(0.5)
        r=sess.get(up.urljoin(base, key),timeout=28)
        r.raise_for_status()
        if b'404 not found - 404 no encuentra' in r.content[:100].lower():raise ValueError('no such file')
        path.parent.mkdir(exist_ok=True,parents=True)
        path.write_bytes(r.content)
        print(key,len(r.content),flush=True)
        return path
    except Exception as e:
        print('failed', key,e,flush=True)
def soup(key):
    p=get(key)
    return BeautifulSoup(p.read_bytes() if p else b'','lxml')
def links(key,tags=('a',)):
    for x in soup(key).find_all(tags):
        url=up.urljoin(base+key,(x.get('href') or x.get('src') or '').strip())
        k=local(url)
        if k and k!=key: yield k, ' '.join(x.stripped_strings)
def ad_pages():
    entries=[(k,t) for k,t in links('texts/index.html') if re.match(r'texts/\d\d-',k)]
    if 'texts/26-jun22.html' not in [k for k,t in entries]:
        entries.insert(-1,('texts/26-jun22.html','June 2026 (recent index)'))
    return entries
def recent():
    return list(dict.fromkeys((k,t) for k,t in links('recent.html') if re.search(r'\.(?:html?|txt)$',k,re.I)))
def media(key):
    return list(dict.fromkeys(k for k,v in links(key, ('img','a','embed','iframe')) if re.search(r'\.(?:gif|jpe?g|png|pdf)$',k,re.I) and not k.startswith(('images/','img/','icons/'))))
def image_list():
    for k,t in ad_pages():
        print(k,' '.join(media(k)),flush=True)
if __name__=='__main__':
    for task in sys.argv[1:]:
        if task=='pages':
            for k,t in ad_pages():get(k)
        elif task=='recent':
            for k,t in recent():get(k)
        elif task=='list':image_list()
        else:get(task)
