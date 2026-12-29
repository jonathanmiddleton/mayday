"""Check the two legacy workbooks locally (optional dependency xlrd 2).

From the project root, run
    python scripts/collect.py texts/Jessica_MayDay.xls texts/Scriptures.xls
    python scripts/check_jessica.py
This reads typed cell values. It never opens Excel or executes macros.
"""
from pathlib import Path
from datetime import date
from collections import Counter
import csv
import xlrd

folder = Path('.research/texts')
file = xlrd.open_workbook(folder/'Jessica_MayDay.xls')
appearances, birth, categories = file.sheets()
names = {}
pairs = set()
counts = Counter()
for i in range(2, appearances.nrows):
    name, count, number = appearances.row_values(i)[:3]
    s = str(int(number))
    if len(s) == 6:
        s = '19' + s
    d = date.fromisoformat(f'{s[:4]}-{s[4:6]}-{s[6:]}')
    counts[d] += 1
    label = name.lstrip('*').strip()
    if label in ('Ridley','Latimer'):
        names.setdefault(label, set()).add(d)
        pairs.add((label,d))
        assert len(names[label]) == count
assert len(pairs)==26 and len(counts)==46 and sum(counts.values())==571
assert names['Ridley'] == names['Latimer']
print('First sheet, rows, dates and paired dates',sum(counts.values()),len(counts),len(pairs)//2)
for i in (152,153,314,328,569,570):
    print('First sheet',i,appearances.row_values(i-1)[:3])
print('Second sheet with name and nonblank date text respectively',
      *(sum(bool(x) for x in birth.col_values(k,2)) for k in (0,1)))
for i in (46,48,52,66):
    print('Second sheet',i,birth.row_values(i-1)[:2])
classes = [[s.strip() for s in categories.col_values(c,2) if s.strip()] for c in range(6)]
print('Third sheet, column counts, placements, unique strings',
      list(map(len,classes)),sum(map(len,classes)),len(set().union(*classes)))
with open('evidence/cast.tsv',encoding='utf-8') as f:
    rows = list(csv.DictReader(f,delimiter='\t'))
for name,dates in names.items():
    current = {date.fromisoformat(row['date']) for row in rows if row['status']=='main' and
               any(name in row[k].split(' | ') for k in ('action','citation_or_picture','opposition'))}
    # Her 990501 is entry 56. The index also gives April 29 for this ad.
    dates={date(1999,4,29) if d==date(1999,5,1) else d for d in dates}
    print(name,len(current),'new dates',*(d.isoformat() for d in sorted(current-dates)))
    assert dates.issubset(current) and max(dates)==date(2000,9,20)
print('Matched both sets in this register')
q=xlrd.open_workbook(folder/'Scriptures.xls').sheet_by_name('Quotes')
print('Scripture rows',sum(bool(x) for x in q.col_values(0,1)))
for i in (22,23,36,42,46,52,56,58):
    print('Quotes',i,q.row_values(i-1)[1:])
