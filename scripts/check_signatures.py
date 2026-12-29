"""Check historical signatures and transmitted dates in the public correspondence.

This is an explicit list of selected Name fields, not inferred identities.
Read public dates only. Do not save email addresses or network information.
The --offline pass checks the saved transcription without opening any page.
"""
from datetime import date, datetime
from pathlib import Path
from collections import Counter
import csv
import re
import sys

names = {
    'Melanchthon': ('1560-04-19', 'https://en.wikipedia.org/wiki/Philipp_Melanchthon'),
    'Ridley & Latimer': ('1555-10-16', 'https://www.oxfordhistory.org.uk/broad/buildings/martyrs.html'),
    'Ireton': ('1651-11-26', 'https://en.wikipedia.org/wiki/Henry_Ireton'),
    'Chemnitz': ('1586-04-08', 'https://en.wikipedia.org/wiki/Martin_Chemnitz'),
    'N. Bohr': ('1962-11-18', 'https://www.nobelprize.org/uploads/sites/2/2025/05/Bohr-1922-Atommodellen.pdf#page=1'),
    'Thomas Bradwardine': ('1349-08-26', 'https://mathshistory.st-andrews.ac.uk/Biographies/Bradwardine/'),
    'Jenny Geddes': ('', 'https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/Geddes,_Jenny'),
    'Anne Bradstreet': ('1672-09-16', 'https://en.wikipedia.org/wiki/Anne_Bradstreet'),
    'Endecott': ('1665-03-15', 'https://en.wikipedia.org/wiki/John_Endecott'),
    'Gustaf Karlsson Horn': ('1657-05-10', 'https://en.wikipedia.org/wiki/Gustav_Horn'),
    'Richard Baxter': ('1691-12-08', 'https://gemms.usask.ca/node/778571'),
    'lorenzo dow': ('1834-02-02', 'https://en.wikipedia.org/wiki/Lorenzo_Dow'),
    'J.A. Komensky': ('1670-11-15', 'https://en.wikipedia.org/wiki/John_Amos_Comenius'),
    'Mistah Kurtz': ('', 'fiction'),
    'Alberich': ('', 'legend')
}
key = 'http://www.maydaymystery.org/mayday/texts/'
out = Path('evidence/signatures.tsv')


def check(rows):
    groups = {}
    for r in rows:
        sig = r['signature']
        death, reference = names[sig]
        assert r['death_date'] == death and r['authority'] == reference
        t = r['submission_date'] or r['index_date']
        assert str(date.fromisoformat(t)) == t and r['used_date'] == t
        match = ('yes' if t[5:] == death[5:] else 'no') if death else ''
        assert r['same_month_and_day'] == match
        if death:
            groups[(t, sig)] = match
    print(len(rows), 'rows,', len(groups), 'date/signature pairs with known day',
          Counter(groups.values()))
    assert len({r['witness'] for r in rows}) == len(rows)
    print('Number of dated historical signatures', len({sig for _,sig in groups}))
    assert [(d,s) for (d,s),m in groups.items() if m == 'yes'] == [('2010-12-08','Richard Baxter')]
    # Keep conflicting and missing index dates visible. No Julian-to-Gregorian
    # shift is made for a death in England before calendar reform.
    for r in rows:
        if r['submission_date'] and r['index_date'] and r['submission_date'] != r['index_date']:
            print('Conflict:', r['witness'], r['submission_date'], r['index_date'])
    with_headers = {(r['submission_date'],r['signature']) for r in rows
                    if r['submission_date'] and r['death_date']}
    print('Pairs independently dated by a Date field', len(with_headers))


if __name__ == '__main__':
    with out.open(encoding='utf8') as f:
        records = list(csv.DictReader(f, delimiter='\t'))
    check(records)
    if '--offline' not in sys.argv:
        from collect import get
        for r in records:
            assert r['page'].startswith(key)
            doc = get('texts/' + r['page'][len(key):]).read_bytes().decode('latin-1')
            name = re.search(r'(?im)^\s*name\s*[:=]\s*([^<@\r\n]{2,35})', doc)
            assert name and ' '.join(name[1].split()) == r['signature'], r['witness']
            sent = re.search(r'(?im)^\s*Date:\s*(?:\w{3},\s*)?(\d\d?\s+\w{3}\s+\d{4})', doc)
            day = datetime.strptime(sent[1], '%d %b %Y').date().isoformat() if sent else ''
            assert day == r['submission_date'], r['witness']
        print('All sampled names and Date fields checked')
