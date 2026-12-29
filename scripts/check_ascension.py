"""Check Western Easter + 39 days, and dated witnesses. From project root."""
import csv
from datetime import date, timedelta
from pathlib import Path
from dateutil.easter import easter, EASTER_WESTERN
from bs4 import BeautifulSoup

events = {1989:'89-feb8', 1990:'90-mar21', 1991:'91-may1', 1992:'92-may1', 1995:'95-may1', 1999:'99-may1',
          2000:'freaks96', 2003:'03-may1', 2004:'freaks167', 2005:'05-april29',
          2008:'08-may1', 2009:'freaks213'}
def thursday(y):
    return easter(y, method=EASTER_WESTERN) + timedelta(days=39)

# Standard Western calendar. Ascension Thursday is numbered inclusively from Easter Sunday.
hits = [y for y in range(1700,2201) if thursday(y) == date(y,5,1)]
assert hits == [1704,1788,1845,1856,1913,2008,2160]
print('Years when May 1 was the fortieth day, 1700–2200 inclusive', hits)
index=Path('.research/recent.html')
if index.exists():
    html=BeautifulSoup(index.read_bytes(),'html.parser')
    for n,when in [(96,'6/2/00'),(167,'5.21.04'),(213,'05.21.2009')]:
        anchor=html.find('a',href=f'texts/freaks{n}.html')
        # The earliest entries have an omitted opening tr. Search the last 2 siblings via tds.
        t=anchor.find_all_previous('td',limit=4)
        assert any(x.get_text(strip=True)==when for x in t), (n,t)
assert thursday(2000)==date(2000,6,1)
assert thursday(2004)==date(2004,5,20)
assert thursday(2009)==date(2009,5,21)
rows=[]
for y in range(1913,2161):
    day=thursday(y)
    assert day.weekday()==3
    rows.append([y, easter(y), day,(day-date(y,5,1)).days, events.get(y,'')])
with Path('evidence/ascension.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['year','Gregorian Easter','Ascension Thursday','days after May 1','selected comparison (texts/*.html)'])
    w.writerows(rows)
for r in rows:
    if r[-1]:print(*r)
