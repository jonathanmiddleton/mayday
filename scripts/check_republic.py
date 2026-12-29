"""Where in Plato's Republic does Socrates mention both eyes and ears?

Greek text: Burnet, ed., via Perseus Digital Library, tlg0059.tlg030.perseus-grc2.
https://creativecommons.org/licenses/by-sa/4.0/
Derived concordance in evidence/republic.tsv under the same license.
No translation or markup of the dialogue is reproduced.
"""
import csv
import hashlib
import re
import unicodedata as ud
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
URL = ('https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/'
       '7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg030/'
       'tlg0059.tlg030.perseus-grc2.xml')
SHA = '407923d0bef74751f44a624276b9fb8d617e710fcf25ef12e829b04b2c20b40e'
PATH = ROOT/'.research/ext/republic2.xml'


def words(text):
    return re.findall(r'[^\W\d_]+', ud.normalize('NFC',text.lower()))


def plain(s):
    return ''.join(c for c in ud.normalize('NFD',s) if not ud.combining(c))


def sections(el):
    tag = el.tag.split('}')[-1]
    if tag in ('bibl','del'):
        return
    if tag=='milestone' and el.get('unit')=='section':
        yield el.get('n'),None
    if el.text:
        yield None, el.text
    for child in el:
        yield from sections(child)
        if child.tail:
            yield None,child.tail


def parse():
    if not PATH.exists():
        PATH.parent.mkdir(parents=True, exist_ok=True)
        PATH.write_bytes(urlopen(URL,timeout=45).read())
    assert hashlib.sha256(PATH.read_bytes()).hexdigest()==SHA
    body = ET.parse(PATH).find('.//{*}body')
    books = []
    for div in body.findall('.//{*}div[@subtype="book"]'):
        fragments = {'':[]}
        key = ''
        for loc,text in sections(div):
            if loc:
                assert loc not in fragments
                key = loc
                fragments[key] = []
            else:
                fragments[key].append(text)
        assert not words(''.join(fragments.pop('')))
        books.append({k: words(''.join(v)) for k,v in fragments.items()})
    return books

def organ(word):
    # Inflections in this edition checked using all οφθαλμ-, ομμα-,
    # ους, ωτ- and ωσι(ν). ὦσι and ὦσιν are verbs. ὀφθαλμίαν is a disease.
    if word in ('οὖς', 'ὦτα', 'ὤτων', 'ὠτός', 'ὠτὸς', 'ὠτί', 'ὠτὶ', 'ὠσίν', 'ὠσὶν', 'ὠσί', 'ὠσὶ'):
        return 'ear'
    if re.fullmatch('οφθαλμ(ος|ου|ω|ον|ε|οι|ων|οις|οισιν?|ους)|ομμα(τ(ος|ι|α|ων|ʼ)|σιν?)?',
                    plain(word)):
        return 'eye'
    return None


def scan(books):
    rows = []
    targets = {'352d': 'οντινα τροπον χρη ζην', '531c':'δαιμονιον γαρ εφη πραγμα λεγεις'}
    print('Distance counts use subdivisions within each book.')
    totals = Counter()
    for number,sections in enumerate(books,1):
        labs = list(sections)
        samples = [(i,token) for i,v in enumerate(sections.values()) for token in v]
        found = defaultdict(lambda:defaultdict(list))
        for n,(i,token) in enumerate(samples):
            if kind:=organ(token):
                found[kind][i].append((n,token))
                totals[kind] += 1
        both = set(found['eye']) & set(found['ear'])
        nearby = set()
        for i,xs in found['eye'].items():
            for j,ys in found['ear'].items():
                if any(abs(x-y)<=50 for x,_ in xs for y,_ in ys):
                    nearby.update((i,j))
        for mode,group in [('both',both),('within50',nearby)]:
            for d in [0,1,4]:
                totals[mode+str(d)] += sum(any(abs(i-j)<=d for j in group) for i in range(len(labs)))
        for i in sorted(set(found['eye'])|set(found['ear'])):
            def terms(key):
                return ' '.join(f'{w}@{n+1}' for n,w in found[key].get(i,[]))
            rows.append([number,labs[i],terms('eye'),terms('ear'),int(i in both),int(i in nearby)])
        for name,phrase in targets.items():
            if name in sections:
                assert phrase in plain(' '.join(sections[name])).replace('ʼ','')
                at = labs.index(name)
                print(name, 'nearest paired subdivision', min((abs(i-at),labs[i]) for i in both))
        totals['total'] += len(labs)
        totals['words'] += len(samples)
        print(number,len(labs),[labs[i] for i in sorted(both)])
    print(totals)
    return rows


if __name__=='__main__':
    with (ROOT/'evidence/republic.tsv').open('w',encoding='utf-8',newline='') as f:
        w = csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(['book','section','eye_and_position','ear_and_position','both','pair_within_50'])
        w.writerows(scan(parse()))
