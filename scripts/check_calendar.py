"""Write the public chronology without changing the keys on any solution.

Run from the project root. No network access or downloads required.
"""
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path
import csv

folder = Path('evidence')
base = 'http://www.maydaymystery.org/mayday/'

def table(name):
    with (folder/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

# These are readings of the headings. Do not count incidental uses of
# "scheduled", or the photograph of the April 2022 notice in the May packet.
marked = {18,19,31,59,60,62,63,67,72,73,75,83,88,98,109,112,114}
extras = {
    2: ('sports report', '', 'A play on August 23 fits a next-day newspaper. See the discussion of Terry Francona.',
        'https://www.retrosheet.org/boxesetc/1981/B08230ATL1981.htm'),
    3: ('Saturday label', '', 'Only the May Day heading has been established. Check adjacent weekday issues.', ''),
    5: ('conflict', '', 'The image itself reads 1982. This is a different setting from entry 3.', ''),
    8: ('archive', '', 'The image reads 1984. The discussion page has a stale 1982 heading.', ''),
    9: ('annotation', '', 'Handwritten date and a note placing the ad at the foot of page 4.', ''),
    10: ('annotation', '', 'Handwritten March 15, 1985.', ''),
    17: ('disputed', '', 'Hance doubts the listing. Entry 98 later prints the date in its diagram.', 'offsite/15-dec2.jpg'),
    20: ('announced', '1988-04-27', 'January specifies the issue and separately gives May 1 as effective. April 4 repeats both.', 'offsite/88-jan20.gif'),
    26: ('annotation', '', 'A handwritten September 27 appears under the clipping.', ''),
    33: ('duplicate', '', 'Another witness to entry 32, with an instruction addressed to Carlos.', ''),
    37: ('annotation', '', 'The handwritten date above the ad fits the reference to 8/28/91 in May 2001.', 'offsite/01-may1n1.jpg'),
    39: ('annotation', '', 'Handwritten January 22, page 7.', ''),
    42: ('conflict', '', 'Use Dec 2 only as a working key. The index and entry 61 give Dec 1. The page heading gives Dec 2. The text labels Dec 4 a calibration.', 'offsite/00-dec6.jpg'),
    44: ('Saturday label', '', 'May Day heading. No unambiguous publication day found.', ''),
    56: ('reported issue', '1999-04-29', 'Hance reports it ran on April 29, with the Julian dates and the web reference. See also the newspaper issue index.', 'https://web.archive.org/web/19991002203507id_/http://www.azstarnet.com/~bhance/mayday/update.html'),
    60: ('conflict', '2000-10-11', 'The Oct 10 evening message requests Wednesday’s paper. May 2001 uses Oct 10. Both dates had issues.', 'texts/freaks108.html'),
    67: ('announced weekday', '2002-09-26', 'A message asks Hance to pick up Thursday’s paper. Also cited in May 2026.', 'texts/freaks140.html'),
    90: ('reported correction', '2010-12-01', 'The site corrects Dec 8 to Dec 1, corroborated by entries 93 and 121. The old filename persists.', 'offsite/12-may1_v2.jpg'),
    109: ('irregular channels', '', 'The discussion heading still gives June. The index gives August 4.', ''),
    113: ('archive', '', 'December heading followed by what appears to be a copied June date.', ''),
    115: ('web posting', '2022-04-29', 'Hance gives April 29 as posting day for May 1.', ''),
    117: ('web release', '2022-07-04', 'Hance describes the release to the discussion group.', ''),
    128: ('archive', '', 'June 22 on site. June 25 in filename. One year in the heading reads 2206.', ''),
}

def spring(d):
    return (4,25) <= (d.month,d.day) <= (5,1)

def build():
    pages = defaultdict(list)
    for page in table('issue-pages.tsv'):
        n = int(page['entry'])
        start,end = map(date.fromisoformat,[page['start'],page['end_as_printed']])
        assert start <= end <= start + timedelta(days=7)
        if page['evidence']=='full page':
            assert page['folio']
            if n in (71,74):
                assert page['digital_page']=='1' and page['page_or_witness'].endswith('.pdf')
                assert page['issue_url'].startswith('https://wc.arizona.edu/papers/')
            else:
                assert page['page_or_witness'].endswith('/page_'+page['digital_page']+'.jpg')
                assert page['issue_url'].startswith('https://issuu.com/arizonadailywildcat/')
        pages[n].append(page)
    bound = table('bound.tsv')
    printed = {int(p['entry']):p for p in bound if p['printed']}
    assert len(printed) == 13 and len(bound) == 26
    assert {k for k,v in printed.items() if v['printed'] != v['listed_date']} == set()
    assert all(v['printed_folio'] == v['listed_folio'] for v in printed.values())
    rows = []
    for e in table('cast.tsv'):
        k = e['entry']
        n = int(k) if k.isdigit() else k
        d = date.fromisoformat(e['date'])
        # An issue index verifies a newspaper on that date. Leave the ad field blank.
        if n in extras:
            level,day,note,source = extras[n]
            end = ''
        elif n in pages:
            page = pages[n][0]
            level,note = page['evidence'],page['observation']
            day = '' if level=='issue index' else page['start']
            end = page['end_as_printed'] if day and day!=page['end_as_printed'] else ''
            source = page['issue_url'] if page['page_or_witness']=='-' else page['page_or_witness']
            if len(pages[n])>1:
                assert n==97 and pages[n][1]['start']=='2015-05-04'
                note += ' Corrected on May 4, page 5.'
        else:
            day,end,note,source = '','',e['note'],''
            level = ('supplement' if isinstance(n,str) else 'irregular channels' if 107<=n<=112 else 'archive')
        if n in printed:
            record = printed[n]
            assert not day or day == record['printed']
            day, source = record['printed'], record['scan']
            level = 'printed header'
            note = f"Page {record['printed_folio']}. {record['observation']}"
            if n == 20:
                note += ' January and April notices distinguish the May 1 effective date.'
        elif n == 44:
            note += ' The later scan inventory gives Monday, May 3, page 16. Its scan has no issue line.'
        elif n == 54:
            note += ' Library scan shows Friday, May 1, 19… on page 20 above the 1998 heading.'
        elif n == 56:
            note += ' A later scan inventory gives April 30, page 24 without the issue line.'
        if source.startswith(('texts/','offsite/')):
            source = base+source
        rows.append(dict(entry=k,status=e['status'],source_date=d.isoformat(),weekday=d.strftime('%a'),
                         index_label=e['index_label'],spring_window=int(spring(d)),
                         unscheduled_heading=int(n in marked),evidence=level,
                         issue_or_release=day,end_as_printed=end,
                         observation=note,discussion=e['discussion'],witness=source or e['pages'].split(' | ')[0]))
    return rows

def check(rows):
    allmain = {int(r['entry']):date.fromisoformat(r['source_date']) for r in rows if r['status']=='main'}
    assert len(rows)==133 and len(allmain)==127
    assert sum(d.month==5 and d.day==1 for d in allmain.values())==37
    spring_years = Counter(d.year for d in allmain.values() if spring(d))
    assert spring_years==Counter(set(range(1981,2027))-{2013})
    dec = {d.year:d for d in allmain.values() if d.month==12}
    assert len(dec)==sum(d.month==12 for d in allmain.values())==30
    dec_run = [dec[y] for y in range(1989,2012)]
    assert all(d.weekday()==2 for d in dec_run)
    assert [d.year for d in dec_run if d.day>7]==[2008,2009]
    print('Source keys by month',sorted(Counter(d.month for d in allmain.values()).items()))
    print('April 25 to May 1',len(spring_years),'years, absent in 2013')
    for start,end,n,w in [(1981,1987,8,1),(1988,2019,58,53),(2020,2026,16,0)]:
        sample = {k:d for k,d in allmain.items() if start<=d.year<=end and not spring(d)}
        keys = {k for k,d in sample.items() if d.weekday()!=2}
        assert (len(sample),len(sample)-len(keys))==(n,w)
        if start==1988:
            assert keys=={18,19,60,67,88} and keys<=marked
            assert len(marked.intersection(sample))==14
            # Conservative version with both disputed weekdays counted against the pattern.
            old = {**sample,42:date(1992,12,1),60:date(2000,10,10)}
            alt = {**sample,42:date(1992,12,2),60:date(2000,10,11)}
            assert [sum(d.weekday()==2 for d in x.values()) for x in (old,alt)]==[52,54]
        print(f'{start}–{end} outside spring window: {w}/{n} Wed, {len(keys & marked)}/{len(keys)} other days marked unscheduled')
    p = table('issue-pages.tsv')
    hits = [int(a['entry']) for a in p if a['evidence']=='full page']
    assert len(hits)==22 and set(hits)==({71,74}|set(range(87,107)))-{90}
    assert [a['entry'] for a in p if a['evidence']=='adjacent article']==['77']
    assert len([r for r in rows if r['evidence']=='printed header']) == 13
    print('Library scans with complete issue line', 13)
    print('Evidence on 57 dated issue rows',Counter(a['evidence'] for a in p))

if __name__=='__main__':
    result = build()
    check(result)
    with (folder/'calendar.tsv').open('w',encoding='utf-8',newline='') as f:
        w = csv.DictWriter(f,fieldnames=list(result[0]),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(result)
