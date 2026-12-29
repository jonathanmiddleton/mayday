"""Find places to check for participation in the public correspondence.

This is a convenience index, not a classifier of people. Discussion and
original text share files. Run check_witnesses.py --fetch first if needed.
Uses libwpd's wpd2text for W394. Set WPD2TEXT to its path if necessary.
"""
import argparse
import csv
import hashlib
import os
import re
import subprocess
from collections import Counter
from pathlib import Path
import unicodedata

from bs4 import BeautifulSoup
from check_witnesses import read, cache, local

EXPRESSIONS = {
    'belong': (r"recruit\w*|join(?:s|ing|ed)?|membership\w*|members? of|becom\w* (?:one|1|a member)"
               r"|(?:one|1) (?:a|ah|of|uv) (?:us|uz)|admit(?:s|ted)?|initiat(?:ion|e)\w*"
               r"|probation\w*|enro[l]+\w*|admission\w*|induct\w+|volunteer\w*|oath\w*"
               r"|part of (?:the |our |this )?(?:cause|orphanage|organization|group|brotherhood)"
               r"|fellowship\w*|communi(?:on|o)|member|insider\w*"),
    'work': (r"jobs?|employment|salary|collabo\w+|work(?:s|ed|ing)? (?:for|fer|with|wid) "
             r"(?:(?:the|de|da) )?(?:us|orphan\w+)|pay(?:ing|ment)? (?:you|U)|hir(?:e|ed|ing)"
             r"|retain(?:ed|er)|assign(?:ment\w*|ed)|responsibilit\w*|contribut\w*"
             r"|compensat\w+|stipend|reimburs\w*|paid|payment|payroll|reward\w*|task\w*"),
    'organize': (r"facebook|meet(?:up|ing)s?|co-?operat\w+|contact each|in person|join forces"
                 r"|e-?group|gather\w*|get together|group of|communit\w+|work together"
                 r"|teams?|organis(?:e|ed|ing)|organiz(?:e|ed|ing)|clubs?|conferenc\w*"
                 r"|mailing list|societies|chat ?room\w*|forums?|collective\w*"),
    'publish': (r"publicity|publici[sz]\w*|press release|discretion|confidential\w*"
                r"|newsgroup\w*|post (?:it|this|these|them|that|the|dat|de)"
                r"|(?:share|spread|publish) (?:it|this|these|them|that|the|dat|de)"
                r"|keep (?:it|this|these) (?:secret|private)|preserv\w*"
                r"|keep (?:the |dis |de )?(?:site|work|page|website|data ?base)\b|data ?base\w*"
                r"|back[- ]?up\w*|hand (?:it|this) (?:over|on)|successors?"),
    # Broader follow-up after the first four sets missed a welcome (W004)
    # and a specific mention of participation (W035). Record both passes.
    'extra': (r"members|membah\w*|particip\w*|probati\w*|our cause|the cause|dis cause|association\w*|"
              r"enlist\w*|invitat\w*|invit(?:e|ed|ing)|offer(?:s|ed)?|fund(?:s|ing|ed)?|payment\w+|"
              r"(?:detached|your|our|in|rendered) service|your (?:role|efforts|help|work)|take part|"
              r"registr\w*|newest|sponsors?|welcom\w*|roster\w*|involved|volunt\w+|attend(?:ing|ed|"
              r"ance)?|(?:not|neither) (?:a )?game|pledge\w*|our side|to help us|in touch|in the loop|"
              r"save (?:the|your|this)|lose your|unofficial|share with|print this|"
              r"bring .{0,19}?together|private|unposted|unpublished|plac(?:e|ing) (?:an|the|a) ad|"
              r"permission|public(?:ation|ly)|send (?:to|it to|your)|publish\w*|submit(?:ted)? (?:my|an|"
              r"this|your)|public view|friends of|don.t tell|keep (?:it|this) (?:quiet|up)|call(?:ed|"
              r"ing)? (?:us|you|them|him)|success(?:or|ion)|aid (?:you|him|us)|fundraising|keep (?:up |"
              r"on )?(?:the )?(?:work|investigat\w*|research)|stay(?:ing)? (?:awake|in touch)|"
              r"in good standing|part of (?:us|this|a|the|our)|becoming one|honor (?:roll|the)|"
              r"people who help|fellow [a-z]+|access to|mayday mystery fund"),
}
TERMS = {k:re.compile(r'\b(?:'+s+r')\b', re.I) for k,s in EXPRESSIONS.items()}

def body(record):
    path = cache / local(record['source'])
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != record['sha256']:
        raise ValueError(f"Different version of {record['entry']}")
    if path.suffix.lower() in ('.htm','.html'):
        text = ' '.join(BeautifulSoup(data, 'lxml').stripped_strings)
    elif path.suffix.lower() == '.txt' or record['entry'] == 'W395':
        try:
            text = data.decode('utf8')
        except UnicodeDecodeError:
            text = data.decode('cp1252', errors='replace')
    elif path.suffix.lower() == '.wpd':
        text = subprocess.check_output([os.environ.get('WPD2TEXT','wpd2text'),str(path)]).decode()
    else:
        return None
    return ' '.join(unicodedata.normalize('NFC',text).split())


def census():
    records = read()
    absent = 0
    totals = Counter()
    count = 0
    rows = []
    for ident, row in records.items():
        text = body(row)
        if text is None:
            absent += 1
            rows.append([ident,'image',*['' for _ in TERMS]])
            continue
        hits = {k:len(pattern.findall(text)) for k,pattern in TERMS.items()}
        totals.update(key for key in hits if hits[key])
        count += int(any(hits.values()))
        rows.append([ident,'text',*hits.values()])
    print(f'{len(records)-absent} text resources, {absent} image-only, '
          f'{count} with one or more hits. Files by category {dict(totals)}')
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    output = Path('evidence/participation-screen.tsv')
    lines = [['entry','format',*TERMS],*census()]
    if args.write:
        with output.open('w',encoding='utf8',newline='') as dest:
            csv.writer(dest,delimiter='\t',lineterminator='\n').writerows(lines)
    with output.open(encoding='utf8') as src:
        assert list(csv.reader(src, delimiter='\t')) == [list(map(str,r)) for r in lines]

    # These one-line reading notes are hand work. Check their joins without
    # pretending that word counts can assign or validate the interpretation.
    with Path("evidence/participation.tsv").open(encoding="utf8") as src:
        notes = list(csv.DictReader(src, delimiter="\t"))
    assert [r['entry'] for r in notes] == [r[0] for r in lines[1:]]
    topics = {'incidental', 'prompt', 'reply', 'claim', 'reward', 'welcome', 'theory', 'offer'}
    assert all(set(r)=={'entry','focus','note'} and r['note'].endswith('.')
               and r['focus'] in topics for r in notes)
    for name, flag in (
        ('initial', lambda r: any(r[2:-1])),
        ('added', lambda r: not any(r[2:-1]) and r[-1]),
        ('other text', lambda r: r[1]=='text' and not any(r[2:])),
        ('image', lambda r: r[1]=='image'),
    ):
        c = Counter(n['focus'] for n, screen in zip(notes, lines[1:]) if flag(screen))
        print(f'{name} {sum(c.values())} {dict(c)}')
