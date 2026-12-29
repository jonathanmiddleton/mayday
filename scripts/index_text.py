"""Local research index only. Treat OCR and reader comments as search aids, not as evidence."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from bs4 import BeautifulSoup
import pymupdf as pdf
import io,json,os,subprocess,re
root=Path('.research')
def read(file):
    dest=root/'ocr'/str(file.relative_to(root).with_suffix('.txt'))
    if not file.exists() or (dest.is_file() and dest.stat().st_size>25):return
    dest.parent.mkdir(parents=True,exist_ok=True)
    if file.suffix.lower()=='.pdf':
        d=pdf.open(file)
        content='\n'.join(p.get_text() for p in d).replace('\u200b','')
    else:
        try:
            im=Image.open(file).convert('L')
            im.info.clear()
            if max(im.size)<2400:
                fac=min(3,2400/max(im.size))
                im=im.resize(tuple(int(k*fac) for k in im.size),Image.Resampling.LANCZOS)
            b=io.BytesIO(); im.save(b,format='PNG')
            x=subprocess.run(['tesseract','stdin','stdout','--psm','6' if file.suffix.lower()=='.gif' else '3'],input=b.getvalue(),capture_output=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'},timeout=70)
            content=x.stdout.decode()
        except Exception as ex:
            print('failure',file,ex,flush=True)
            return
    dest.write_text(content)
    print(file,len(content),flush=True)
def safe_search(page):
    raw=page.read_bytes()
    if page.suffix=='.txt':text=raw.decode('utf8','replace')
    else:
        soup=BeautifulSoup(raw,'lxml')
        text='\n'.join(soup.stripped_strings)
    return re.sub(r'\s+',' ',text)
def build():
    ads=json.loads((root/'ads.json').read_text())
    for name in ('comments','messages','print'):
        (root/name).mkdir(exist_ok=True)
    for file in sorted((root/'texts').glob('*')):
        if file.suffix.lower() not in ['.html','.htm','.txt']:continue
        dest=root/('comments' if file.stem in [x['id'] for x in ads] else 'messages')/file.with_suffix('.txt').name
        if not dest.exists():dest.write_text(safe_search(file))
    files=[root/f for x in ads for f in x['files']]
    files.extend(sorted(f for f in (root/'offsite').rglob('*') if f.is_file() and f not in files))
    with ThreadPoolExecutor(max_workers=3) as pool: list(pool.map(read,files))
    for item in ads:
        captures=[root/'ocr'/Path(s).with_suffix('.txt') for s in item['files']]
        (root/'print'/('%03d-'%item['n']+item['id']+'.txt')).write_text('\n\n'.join(f.read_text() for f in captures if f.is_file()))
if __name__=='__main__':build()
