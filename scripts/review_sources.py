"""Index selected archival clippings, typed pages and letters locally."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from collect import get
from index_text import read
import re,time
with ThreadPoolExecutor(max_workers=2) as pool:
 jobs=[]
 for k in Path('.research/review.txt').read_text().splitlines():
  if not k.startswith('offsite/') or re.search(r'codepage|crypt|cipher|\.pdf$|wallet|purse|credit|visa|plane|envel|social.sec|dox|license|passp|password',k,re.I):continue
  f=get(k)
  if f:jobs.append(pool.submit(read,f))
  time.sleep(.3)
 for j in jobs:j.result()
