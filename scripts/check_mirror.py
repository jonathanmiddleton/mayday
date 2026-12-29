"""Test three Greek inscriptions as contiguous word strings in two NT editions.

Cache grcsbl_vpl.zip and grcbyz_vpl.zip from https://ebible.org/Scriptures/
in .research/ext/. Runs offline. Does not print or distribute either edition.
The normalized readings correspond to W061, layer 6, pages 21b, 22b and 23.
"""
import csv
import re
import unicodedata
import zipfile
from pathlib import Path


def words(text):
    letters = unicodedata.normalize('NFD', text)
    # The iota subscript is rendered as an iota on casefold. Drop it with accents
    # first, so optional subscripts in the handwritten/photo versions do not matter.
    return re.findall('[α-ω]+', ''.join(c for c in letters if not unicodedata.combining(c)).casefold())


def contains(verse, fragment):
    n = len(fragment)
    return [i + 1 for i in range(len(verse)-n+1) if verse[i:i+n] == fragment]


readings = [
    ('21b', 'Ὁμοία ἐστὶν ἡ βασιλεία τῶν οὐρανῶν θησαυρῷ κεκρυμμένῳ'),
    ('22b', 'γὰρ ἄρτι δι’ ἐσόπτρου ἐν αἰνίγματι'),
    ('23', 'καὶ ἔσεσθε μισούμενοι ὑπὸ πάντων διὰ τὸ ὄνομά μου '
           'ὁ δὲ ὑπομείνας εἰς τέλος οὗτος σωθήσεται'),
]
expected = {'21b':['MAT 13:44'], '22b':['1CO 13:12'], '23':['MAT 10:22','MAR 13:13']}


def verses(edition):
    path = Path('.research/ext') / (edition + '_vpl.zip')
    with zipfile.ZipFile(path) as z:
        lines = z.read(edition + '_vpl.txt').decode('utf-8-sig').splitlines()
    refs = {}
    for line in lines:
        if line.strip():
            parts = line.split(maxsplit=2)
            ref = ' '.join(parts[:2])
            assert ref not in refs
            refs[ref] = words(parts[2]) if len(parts) == 3 else []
    return refs


def check(edition):
    refs = verses(edition)
    for side, sample in readings:
        tokens = words(sample)
        hits = [(ref, start) for ref, verse in refs.items() for start in contains(verse, tokens)]
        assert [ref for ref, index in hits] == expected[side], (edition, side, hits)
        for ref, start in hits:
            yield edition, len(refs), side, len(tokens), ref, start, len(refs[ref])
    assert refs['1CO 13:12'][0] == words('βλέπομεν')[0]
    panel = words(readings[2][1])
    assert panel[:5] + words('τῶν ἐθνῶν') + panel[5:9] == refs['MAT 24:9'][-11:]
    assert refs['MAT 24:13'] == panel[9:]


if __name__ == '__main__':
    with Path('evidence/mirror.csv').open('w', newline='') as file:
        out = csv.writer(file, lineterminator='\n')
        out.writerow(['edition','references','image','strip_words','verse','starts_at_word','verse_words'])
        for tag in ('grcsbl','grcbyz'):
            out.writerows(check(tag))
