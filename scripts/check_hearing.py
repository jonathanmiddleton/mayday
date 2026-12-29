"""How often are sound, hearing and an entrance mentioned in one Hebrew verse?

Credit: Open Scriptures Hebrew Bible Project (https://github.com/openscriptures/morphhb).
WLC text in the public domain. Lemma and morphology data licensed under CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/). Only derived counts and references
are written. We strip vocalization and split the tagging numbers as described below.
"""
from pathlib import Path
from xml.etree import ElementTree as ET
import argparse
import csv
import re
import urllib.request
import zipfile

REV = 'db6c5c9b46b8f39346f10915ddb1a70dcd429901'
A, B = '1Kgs.14.6', '1Kgs.19.13'


def read(p):
    if not p.exists():
        p.parent.mkdir(exist_ok=True, parents=True)
        url = f'https://codeload.github.com/openscriptures/morphhb/zip/{REV}'
        with urllib.request.urlopen(url, timeout=120) as f:
            p.write_bytes(f.read())
    with zipfile.ZipFile(p) as source:
        for name in sorted(source.namelist()):
            if not re.search(r'/wlc/[A-Za-z0-9]+\.xml$', name):
                continue
            for verse in ET.fromstring(source.read(name)).iterfind('.//{*}verse'):
                # Main text only. Ignore notes and alternatives inside them.
                words = verse.findall('{*}w')
                numbers = {int(n) for word in words for n in re.findall(r'\d+', word.get('lemma', ''))}
                if numbers:
                    plain = tuple(re.sub('[^א-ת]', '', ''.join(w.itertext())) for w in words)
                    yield verse.get('osisID'), (plain, numbers)


def checks(data):
    def has(*lemmas):
        wanted = set(lemmas)
        return {k for k, (_, ids) in data.items() if wanted <= ids}

    for label, codes in [
        ('entrance', (6607,)), ('hear', (8085,)), ('sound', (6963,)),
        ('sound and hear', (6963, 8085)), ('entrance and hear', (6607, 8085)),
        ('entrance and sound', (6607, 6963)),
        ('entrance, hear and sound', (6607, 8085, 6963)),
        ('entrance and disguise or recognize', (6607, 5234)),
    ]:
        yield label, has(*codes)

    # Formulaic openings are common. Keep exact spacing between words here.
    opening = data[A][0][:3]
    other = data[B][0][:3]
    assert opening == ('ויהי', 'כשמע', 'אחיהו') and other == ('ויהי', 'כשמע', 'אליהו')
    exact2 = {k for k, (v, _) in data.items() if v[:2] == opening[:2]}
    yield 'begins with the same two words', exact2
    yield 'same two words followed by either of these two names', {
        k for k in exact2 if len(data[k][0]) > 2 and data[k][0][2] in (opening[2], other[2])}
    yield 'same two words and an entrance', exact2 & has(6607)
    yield 'same two words and a sound', exact2 & has(6963)
    for k in (A, B):
        ref = ''.join(data[k][0][:3])
        yield 'within one change in the first 13 letters of ' + k, {
            kk for kk, (v, _) in data.items() if len((s := ''.join(v)[:13])) == len(ref)
            and sum(x != y for x, y in zip(s, ref)) <= 1
        }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source', type=Path, default=Path('.research/ext/morphhb.zip'))
    p.add_argument('--out', type=Path)
    args = p.parse_args()
    data = dict(read(args.source))
    assert len(data) == 23213
    rows = [('criterion', 'verses', 'references_if_under_100')]
    for label, matches in checks(data):
        listing = ', '.join(sorted(matches)) if len(matches) < 100 else '…'
        print(label, len(matches), listing[:175])
        rows.append([label, len(matches), listing])
    if args.out:
        with args.out.open('w', encoding='utf8', newline='') as f:
            csv.writer(f, delimiter='\t', lineterminator='\n').writerows(rows)


if __name__ == '__main__':
    main()
