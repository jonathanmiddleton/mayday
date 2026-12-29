"""Romans 4–5 and 8 on the May 1996 page. Compare the underlying Greek.

From the repository root, run python scripts/check_heirs.py [--file PATH].
Use the MorphGNT/SBLGNT Romans data by James Tauber and contributors.
https://github.com/morphgnt/sblgnt/tree/aaed91e57c8e4a8dc9a2383e129ca5e75fe6393d
The program uses lemma annotations, CC BY-SA, and distributes no edition.
Chapter/verse pairs below are written as integers (8:17 -> 817).
"""
import argparse
from collections import defaultdict, Counter
import hashlib
from pathlib import Path
from urllib.request import urlopen

SHA = 'aaed91e57c8e4a8dc9a2383e129ca5e75fe6393d'
NAME = '66-Ro-morphgnt.txt'
URL = 'https://raw.githubusercontent.com/morphgnt/sblgnt/' + SHA + '/' + NAME
DIGEST = '364b3b57c70e731920c7fa8a61f09ecd53eed858f7f3590596066484d0638cc6'


def load(path):
    if not path.exists():
        with urlopen(URL, timeout=40) as stream:
            data = stream.read()
        assert hashlib.sha256(data).hexdigest() == DIGEST
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == DIGEST
    text, occurrences = defaultdict(list), defaultdict(set)
    for line in data.decode('utf-8').splitlines():
        address, *_, lemma = line.split()
        assert address.startswith('06')
        verse = int(address[2:])
        text[verse].append(lemma)
        occurrences[lemma].add(verse)
    assert len(text) == 430 and len(occurrences) == 1054
    return text, occurrences


def test(text, occurrences):
    # These are ranges of the underlying passages, including covered words.
    upper = {v for v in text if 406 <= v <= 505}
    lower = {v for v in text if 817 <= v <= 821 or 826 <= v <= 836}
    assert len(upper) == 25 and len(lower) == 16
    shared = {w: hits for w, hits in occurrences.items() if hits & upper and hits & lower}
    exclusive = {w for w, hits in shared.items() if hits <= upper | lower}
    assert len(shared) == 47
    assert exclusive == {'κληρονόμος'}
    # The ad exposes only the opening of verse 21.
    shorter = lower - {821}
    assert {w for w, hits in shared.items()
            if hits & shorter and hits <= upper | shorter} == exclusive
    extended = lower | {815, 816}
    assert {w for w, hits in occurrences.items()
            if hits & extended and hits & upper and hits <= upper | extended} == exclusive
    assert occurrences['κληρονόμος'] == {413, 414, 817}
    assert occurrences['ζῳοποιέω'] == {417, 811} and 811 not in lower
    hope = {v for v, row in text.items()
            if ('ἐπί', 'ἐλπίς') in zip(row, row[1:])}
    assert hope == {418, 502, 820}
    print('Shared lemmas', len(shared), 'confined to these passages', exclusive)
    print('Contiguous on/in + hope (lemmas)', sorted(hope))

    # Hold both Tibetan ranges fixed. Move the other window one *attested*
    # verse at a time and require that the whole window is outside ch. 8.
    candidates = [hits for hits in occurrences.values() if hits & lower]
    counts = Counter()
    spans = []
    order = sorted(text)
    for pos in range(len(order) - len(upper) + 1):
        other = set(order[pos:pos+len(upper)])
        if any(800 < v < 900 for v in other):
            continue
        score = sum(bool(hits & other) and hits <= other | lower for hits in candidates)
        counts[score] += 1
        spans.append((score, min(other), max(other)))
    print('Windows by score', sorted(counts.items()))
    print('Best score and endpoints', max(spans))
    assert (1, 406, 505) in spans
    assert len(spans) == 343 and counts[0] == 115 and counts[1] == 143
    assert max(spans) == (5, 117, 209)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--file', type=Path, default=Path('.research/ext') / NAME)
    test(*load(parser.parse_args().file))
