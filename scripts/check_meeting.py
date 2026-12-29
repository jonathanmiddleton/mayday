"""Check legacy WordPerfect letters against public transcriptions without publishing either text.

Install libwpd's wpd2text and Python requests, beautifulsoup4, lxml.
Run python scripts/check_meeting.py. Set WPD2TEXT for a nonstandard location.
"""
import csv
import os
import re
import subprocess
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path
from collect import get, base, soup

pairs = [
    ('W003', 'Hance.em.to.rep', 'hance.html', 'spacing restored'),
    ('W004', 'Hance.Thedayyoucansee.wpd', 'hance2.html', 'footnote moved'),
    ('W005', 'Repubgirl.2nd.message.wpd', 'feb1torepub.html', 'to Repubgirl'),
    ('W006', 'Claessen.1st.message.wpd', 'feb1tokoen.html', 'Dutch text'),
    ('W007', 'Hance2nd.wpd', 'Hance2nd.txt', 'plain text'),
    ('W018', 'GreatGame.wpd', 'greatgame.html', 'game letter'),
    ('W019', 'friend12.wpd', 'friend12.html', 'empty binary at review'),
    ('W048', 'Hanceashtonandpepper.wpd', 'friend39.html', 'levels and literal text'),
    ('W079', 'MartinLetter1Deutsch.wpd', 'lettertomartin.html', 'German body'),
    ('W394', 'HanceHowtodothemeeting.wpd', 'lettercoin.html', 'quotation only, reproduced by Ashton')
]


def words(s):
    return re.findall(r'\w+', unicodedata.normalize('NFC', s).lower())


def compare(label, name, other, note):
    original, counterpart = 'texts/' + name, 'texts/' + other
    f = get(original)
    if f is None:
        raise FileNotFoundError(original)
    if other.endswith('.html'):
        raw = ' '.join(soup(counterpart).stripped_strings)
    else:
        raw = get(counterpart).read_text(encoding='utf-8', errors='replace')
    if f.stat().st_size == 0:
        assert label == 'W019'
        return [label, note, 0, '', '', '', '', '', base+original, base+counterpart]
    converted = subprocess.check_output([os.environ.get('WPD2TEXT', 'wpd2text'), str(f)]).decode()
    x, y = words(converted), words(raw)
    # A space-free comparison is particularly important for W003.
    c1, c2 = ''.join(x), ''.join(y)
    assert x and y
    m = SequenceMatcher(None, x, y, autojunk=False)
    a, b, run = m.find_longest_match()
    letters = SequenceMatcher(None, c1, c2, autojunk=False)
    aligned = sum(t.size for t in letters.get_matching_blocks())
    if label == 'W006':
        assert run == len(x)
        english, dutch = raw.split("Originally came in Dutch:")
        assert 'greek and hebrew' in ' '.join(words(english))
        assert all(w not in words(dutch) for w in ('greek', 'hebrew', 'grieks', 'hebreeuws'))
        assert 'getale' in x and 'betekenis' in x
    if label == 'W394':
        assert x[a:a+5] == ['send', 'a', 'picture', 'of', 'the']
        assert run == 31
        assert '12/1/99' in converted and 'Polar Paper' in converted
        assert 'Integrate'.lower() in x and 'anodyne' in x
        meeting = ' '.join(soup('meeting.html').stripped_strings)
        assert 'anodyne' in meeting.lower() and name in meeting
    elif label in ('W007', 'W018', 'W079'):
        assert run == len(x)
    else:
        assert aligned >= len(c1)*.96, label
    return [label, note, f.stat().st_size, len(x), run, len(c1), aligned,
            'yes' if c1 in c2 else 'no', base+original, base+counterpart]


def main():
    rows = [compare(*row) for row in pairs]
    with Path('evidence/meeting.tsv').open('w', encoding='utf-8', newline='') as g:
        w = csv.writer(g, delimiter='\t', lineterminator='\n')
        w.writerow(['witness', 'comparison', 'file_bytes', 'words', 'longest_exact_word_run',
                    'joined_characters', 'matching_characters_in_order', 'complete_joined_match',
                    'wordperfect', 'comparison_source'])
        w.writerows(rows)
    for row in rows:
        print(row[0], *row[2:-2])


if __name__ == '__main__':
    main()
