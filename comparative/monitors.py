"""See monitors-plan.md. Python 3.10+, PyMuPDF.

    python3 -B comparative/monitors.py .research --reread my-cache \
        --counts /tmp/monitors.tsv --pairs /tmp/monitor-pairs.tsv

The date test has no dependency on the external page. Optionally pass --letter
with the file cited in monitors.md and --vision to check supplementary readings.
"""
import argparse
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path

from omega_pairs import output
from returns import HERE, INDEX, ledger, links
from tone import collect, digest, letters, printed, read_tsv, spans, tokens

REPLIES = HERE.parent / 'evidence' / 'replies.tsv'
REPLIES_SHA = 'ae7765cc9b411ef17e6f5e4a1fd3683b4e578f1076c4b27e589defe50a052283'
LETTER_SHA = 'bca4672c268cafddd9c9b63cc5190a0d3f9a16f20e210f4ec2c396279ac85750'
MODES = ('union', 'first', 'second', 'both')


def checked(folder, cache):
    texts = printed(folder, cache)
    fn = 'reread.inputs.tsv' if cache else 'tone.inputs.tsv'
    original = {r['sheet']: r['sha256'] for r in read_tsv(HERE / fn)}
    assert original.keys() == texts.keys()
    changed = [k for k, v in texts.items() if digest(' '.join(v).encode()) != original[k]]
    if changed:
        print('Input differs from', fn, *changed)
    return texts


def headings(path, archives, dates):
    if digest(path.read_bytes()) != REPLIES_SHA:
        print('Use evidence/replies.tsv at e79bf12 for published figures')
    groups = defaultdict(set)
    for r in read_tsv(path):
        if r['entry'] in archives and r['target'].isdigit() and int(r['target']) in dates:
            groups[r['entry']].add(int(r['target']))
    print('Distinct main targets per archive record',
          dict(Counter(len(groups.get(a, set())) for a in archives)))
    return {a: next(iter(grp)) for a, grp in groups.items() if len(grp) == 1}


def index(texts, k):
    # A repeated word sequence within one document contributes just its first location.
    out = defaultdict(dict)
    for doc, words in texts.items():
        for i, phrase in spans(words, k):
            out[phrase].setdefault(doc, i+1)
    return out


def match(archive, first, second):
    """For each mode keep exactly one document on each side, not one occurrence."""
    out = {s: defaultdict(set) for s in MODES}
    for words, hits in archive.items():
        if len(hits) != 1:
            continue
        a, i = next(iter(hits.items()))
        left, right = first.get(words, {}), second.get(words, {})
        if not left and not right:
            continue
        either = left.keys() | right.keys()
        for mode, keys in [('first', left), ('second', right), ('union', either),
                           ('both', either if left and right else ())]:
            if len(keys) == 1:
                b = next(iter(keys))
                out[mode][a, int(b.split('.')[0])].add((i,b,left.get(b,0),right.get(b,0)))
    return out


def join(vals):
    return ' '.join(str(j) for j in sorted(vals)) or '-'


def compare(matches, modes, k, form, incoming, outgoing, rows, details):
    for mode in modes:
        pairs = matches[mode]
        size = Counter(a for a, _ in pairs)
        with_target = {(a,i) for a,i in pairs if a in form}
        for only in [False,True]:
            eligible = sorted((a,i) for a,i in with_target if not only or size[a] == 1)
            repeated = sum(i == form[a] for a,i in eligible)
            later, extras, both_1989 = 0, Counter(), 0
            for a, i in eligible:
                t = form[a]
                if t == i:
                    continue
                meet = incoming[t] & incoming[i]
                more = {u for j in meet for u in outgoing[j]} - {i,t}
                later += bool(meet)
                extras.update(more)
                both_1989 += 25 in more
                if not only and mode == 'union':
                    positions = sorted(pairs[a,i])
                    w, s, p, q = positions[0]
                    details.append([k, a, t, i, size[a], len(positions), w, s, p, q,
                                    join(meet), join(j for j in meet
                                        if 25 not in (i,t) and 25 in outgoing[j]), join(more)])
                if k == 5 and not only and mode == 'union' and meet:
                    print('5 words', a, t, i, join(meet), 'third options', join(more))
            assert both_1989 == extras[25]
            rows.append([k,mode,int(only),len(pairs),len(eligible),repeated,
                         len(eligible)-repeated,later,both_1989,
                         sum(1 for v in extras.values() if v > both_1989),
                         ' '.join(f'{t}:{v}' for t,v in sorted(extras.items())) or '-'])


def vision_check(folder, seq):
    root = folder / 'vision'
    hits = defaultdict(list)
    for r in read_tsv(INDEX):
        name = r['entry'].zfill(3) if r['entry'].isdigit() else r['entry']
        sheet = f"{name}.{r['part']}"
        for turn in range(4):
            path = root / f'{sheet}.{turn}.json'
            lines = json.loads(path.read_bytes())['lines']
            words = tokens(' '.join(z['text'] for z in lines))
            if any(span == seq for i, span in spans(words, len(seq))):
                hits[sheet].append(turn)
    print('Supplemental vision check', sorted(hits.items()))


def letter_check(path, folder, archives, first, second, vision):
    import pymupdf
    import subprocess
    with pymupdf.open(folder / 'texts/04_may1.pdf') as pdf:
        # This part of the paper uses a font without a usable text map.
        # Verify just the original box on the rendered newspaper independently.
        box = pymupdf.Rect(68,514,171.4,597.3)
        image = pdf[0].get_pixmap(matrix=pymupdf.Matrix(6,6), clip=box)
        raw = subprocess.run(['tesseract','stdin','stdout','-l','eng','--psm','6'],
                             input=image.tobytes('png'), capture_output=True, check=True)
        kurtz = tokens(raw.stdout.decode())
    if digest(path.read_bytes()) != LETTER_SHA:
        raise ValueError('Use the original reader-hosted PDF')
    with pymupdf.open(path) as doc:
        words = tokens(doc[0].get_text())
    assert len(words) == 36
    assert kurtz[:2] == ('mistah', 'kurtz') and words[2:7] == kurtz[2:7]
    for name, data in [('first',first), ('second',second), ('archive',archives)]:
        results = collect({'external': words}, data, 3)
        longest = defaultdict(list)
        for (_, key), pieces in sorted(results.items()):
            for p in pieces:
                longest[p.archive+1,p.count].append(key)
        for (start, length), keys in sorted(longest.items()):
            print(name, 'external token', start, 'length', length, join(set(keys)))
        for n in (4,5):
            print(name, 'command length', n, join(index(data,n).get(words[2:2+n], {})))
        for cue in ('derivatives', 'credit default swap', 'the orphanage directly instructs',
                    'business on the great waters', 'winthrop and thomas bradwardine'):
            phrase = tokens(cue)
            print(name, cue, join(index(data,len(phrase)).get(phrase, {})))
    if vision:
        vision_check(folder, words[2:7])


def checks():
    # Same word run read twice on one sheet is still one match. A duplicate
    # on another sheet of the same notice prevents the combined match.
    a = {('a',):{'W':1}, ('b',):{'W':1,'T':1}}
    x = {('a',):{'1.1':9}, ('b',):{'1.2':1}}
    assert all(set(v) == {('W',1)} for v in match(a,x,x).values())
    assert not match(a,x,{('a',):{'1.2':3}})['union']
    assert not match(a,x,{})['both']


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('folder', type=Path)
    cli.add_argument('--reread', type=Path, required=True)
    cli.add_argument('--replies', type=Path, default=REPLIES)
    cli.add_argument('--counts', type=Path)
    cli.add_argument('--pairs', type=Path)
    cli.add_argument('--letter', type=Path)
    cli.add_argument('--vision', action='store_true')
    args = cli.parse_args()
    checks()
    dates, data = ledger()
    first = checked(args.folder, None)
    second = checked(args.folder, args.reread)
    archives = letters(args.folder)
    targets = headings(args.replies, archives, dates)
    incoming, outgoing = defaultdict(set), defaultdict(set)
    for j,i in links(data):
        incoming[i].add(j)
        outgoing[j].add(i)
    assert sum(map(len, outgoing.values())) == 380
    print('Dates 1989, 2004', join(incoming[25] & incoming[71]))
    print('Citing the 2014 posting', join(incoming[96]))
    print('Citing the grid', join(incoming[71]))
    print('Number of earlier pairs', sum(bool(incoming[i] & incoming[j])
                                          for i,j in combinations(dates,2)))
    rows, details = [], []
    for k in range(3,8):
        matches = match(index(archives,k),index(first,k),index(second,k))
        compare(matches, MODES, k, targets, incoming, outgoing, rows, details)
    for row in rows:
        print(*row[:-1])
    if args.counts:
        output(args.counts, ('words','reading','single_match_only','all_pairs','with_heading',
                             'same','other','later_both','also_1989','higher_count',
                             'by_extra_notice'), rows)
    if args.pairs:
        output(args.pairs, ('words','archive','heading','match','matching_notices',
                            'distinct_phrases','archive_word','sheet','first_word','second_word',
                            'both','also_1989','other_dates'), details)
    if args.letter:
        letter_check(args.letter, args.folder, archives, first, second, args.vision)


if __name__ == '__main__':
    main()
