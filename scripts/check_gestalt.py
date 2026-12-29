"""Recheck Jessica's 63 rows against two Bibles and an outside set of cross references.

Original work plans and provenance in evidence/gestalt-plan.md and chapters/gestalt.md.
Works offline. Python 3.10+, xlrd 2.0.2 only to verify the workbook itself.
OpenBible.info, Bible Cross References, 2026-12-28, CC BY 4.0. We derive the
undirected, different-book graphs below. No quotation text is republished.
"""
import argparse
import csv
import gzip
import hashlib
import itertools
import random
import re
import statistics
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / '.research' / 'ext'
OUT = ROOT / 'evidence'
SOURCES = OUT / 'sources'
# The English editions use the same order and verse indices for the 66 books.
BOOKS = ('Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra '
         'Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad '
         'Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom 1Cor '
         '2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas '
         '1Pet 2Pet 1John 2John 3John Jude Rev').split()
TAGS = ('GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB '
        'PSA PRO ECC SOL ISA JER LAM EZE DAN HOS JOE AMO OBA JON MIC NAH HAB ZEP '
        'HAG ZEC MAL MAT MAR LUK JOH ACT ROM 1CO 2CO GAL EPH PHI COL 1TH 2TH 1TI '
        '2TI TIT PHM HEB JAM 1PE 2PE 1JO 2JO 3JO JUD REV').split()
CONVERT = dict(zip(TAGS, BOOKS, strict=True))

# Each group represents a sheet row, in order starting at row 2.
# Where one row quotes two verses we include both endpoints and no filler.
REFS = """
Gen.12.1 Gen.29.20 Gen.41.7 Exod.7.7 Exod.8.2 Deut.4.24
Judg.16.28+Judg.16.30 1Kgs.14.10+1Kgs.14.11 1Kgs.19.18 2Kgs.6.16
2Kgs.10.25+2Kgs.10.27 Ezra.3.13 Ps.39.12 Ps.76.10 Ps.118.22 Isa.61.3
Jer.12.12 Dan.7.25 Dan.12.7 Joel.2.31 Hab.2.3 Hab.2.4
Matt.7.8 Matt.9.27 Matt.12.40 Matt.14.28 Mark.6.20 Mark.8.4
Luke.5.5 Luke.5.5 Luke.7.35 Luke.8.15 Luke.10.19 Luke.12.48 Luke.20.38
John.3.10 Acts.2.20 Acts.12.10 Rom.3.19 Rom.8.29 Rom.11.15 Rom.11.29
1Cor.1.28 1Cor.4.2 1Cor.4.20 1Cor.4.20 2Cor.2.16 2Cor.2.16 Eph.1.7
Col.4.5 2Tim.1.12 Heb.3.12 Heb.9.11 Heb.11.6 Heb.11.33
Rev.3.7 Rev.4.1 Rev.6.16 Rev.12.14 Rev.17.5 Rev.20.8 Rev.21.5 Rev.21.21
""".split()
ROW = {k:tuple(v.split('+')) for k,v in enumerate(REFS, 2)}
HINT = ['Matt.13.13','Jer.5.21']

NOTICED = ['Luke.8.15', 'Matt.9.27', 'Mark.8.4', '2Kgs.6.16', 'Rev.3.7', 'Rev.4.1']
CHECK_ROWS = {8:'vv.28 and 30',9:'vv.10–11',10:'v.18',11:'v.16',12:'vv.25 and 27',
              47:'as row 46',50:'1:7 from wording, sheet also names chapter 2',
              52:'1:12 from wording'}
SEED = 20011031
VISUAL = set('see seeing seen seest seeth saw sawest sight sights eye eyes eyesight'.split())
AURAL = set('ear ears hear heard heardest hearest heareth hearing hearer hearers'.split())
RADII = (0, 2, 5, 15, 'chapter')


def write(name, header, rows, folder=OUT):
    with (folder / (name+'.tsv')).open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(header)
        writer.writerows(rows)


def read_sheet():
    """Compare all numbered references with Jessica's book, chapter and verse cells."""
    import xlrd
    sheet = xlrd.open_workbook(ROOT / '.research/texts/Scriptures.xls').sheet_by_name('Quotes')
    assert sheet.nrows == 64
    for i, group in ROW.items():
        text, name, n, ch, vs = sheet.row_values(i-1)
        book = BOOKS[int(n)-1-(19 if n>39 else 0)]
        assert all(v.split('.')[0] == book for v in group) and text.strip(), i
        if i not in CHECK_ROWS:
            assert group == (f'{book}.{int(ch)}.{int(vs)}',), i
        elif i in (47, 52):
            assert not ch and not vs
        elif i == 50:
            assert (ch,vs) == ('1 and 2',7)
        elif i == 9:
            assert (ch,vs) == (14,'10 and 11')
        else:
            assert all(int(v.split('.')[1]) == ch for v in group) and not vs


def data(path, member):
    print(path.name, hashlib.sha256(path.read_bytes()).hexdigest())
    with zipfile.ZipFile(path) as z:
        return z.read(member).decode('utf-8-sig').splitlines()


def read_bible(edition):
    name = 'eng-'+edition
    verses = {}
    for line in data(CACHE / (name+'-vpl.zip'), name+'_vpl.txt'):
        book, ref, *words = line.split()
        if book in CONVERT:
            key = CONVERT[book]+'.'+ref.replace(':','.')
            assert key not in verses
            w = set(re.findall('[a-z]+', ' '.join(words).lower()))
            verses[key] = int(bool(w & VISUAL)) + 2 * bool(w & AURAL)
    assert len(verses) == 31102
    return verses


def census(verify=False, rebuild=False):
    """Use archived word-presence flags or regenerate them from both eBible files."""
    path = SOURCES / 'gestalt-senses.tsv.gz'
    if verify or rebuild:
        kjv, asv = read_bible('kjv'), read_bible('asv')
        assert list(kjv) == list(asv)
        table = 'reference\tkjv\tasv\n'+''.join(f'{k}\t{v}\t{asv[k]}\n' for k,v in kjv.items())
        if rebuild:
            path.write_bytes(gzip.compress(table.encode(), mtime=0))
        assert table == gzip.decompress(path.read_bytes()).decode()
    with gzip.open(path, 'rt', encoding='utf8') as stream:
        versions = {'kjv':{},'asv':{}}
        for row in csv.DictReader(stream, delimiter='\t'):
            for e, data in versions.items():
                data[row['reference']] = int(row[e])
        assert len(versions['kjv']) == 31102
        return versions


def by_book(x):
    return x.split('.')[0]


def by_chapter(x):
    return x.rsplit('.',1)[0]


def windows(verses, no_hints=True):
    """Windows can cross a chapter boundary but never a book boundary."""
    keys = list(verses)
    flags = [0 if no_hints and key in HINT else flag for key,flag in verses.items()]
    groups = {by_book:defaultdict(list), by_chapter:defaultdict(list)}
    for i,key in enumerate(keys):
        for rule,d in groups.items():
            d[rule(key)].append(i)
    masks = {}
    for r in RADII:
        scores = [0]*len(keys)
        rule = by_chapter if r == 'chapter' else by_book
        for arr in groups[rule].values():
            if r == 'chapter':
                f = 0
                for i in arr:
                    f |= flags[i]
                for i in arr:
                    scores[i] = f
            else:
                for idx,i in enumerate(arr):
                    f = 0
                    for j in arr[max(0,idx-r):idx+r+1]:
                        f |= flags[j]
                    scores[i] = f
        masks[r] = scores
    return masks


def graphs(keys, archive):
    """Only credit a pair once, ignoring direction. A range includes its endpoints."""
    bins = {k:i for i,k in enumerate(keys)}
    edges = {v:defaultdict(set) for v in ('direct','votes5','ranges')}
    skipped = Counter()
    samples = []
    listed = {r for g in ROW.values() for r in g}
    watch = listed | set(HINT)
    outgoing = defaultdict(lambda:defaultdict(list))
    raw = data(archive, 'cross_references.txt')
    print(raw[0], len(raw)-1)
    for line in raw[1:]:
        source, target, s = line.split('\t')
        a, _, b = target.partition('-')
        if source not in bins or a not in bins or (b and b not in bins):
            skipped['verse out of edition'] += 1
            continue
        if b and (bins[b] < bins[a] or by_book(b)!=by_book(a)):
            skipped['ill-formed range'] += 1
            continue
        if source in watch:
            for j in range(bins[a],bins[b or a]+1):
                outgoing[source][keys[j]].append((target,s))
        if by_book(source)==by_book(a):
            continue
        u = bins[source]
        for v in range(bins[a], bins[b or a]+1):
            for mode, adj in edges.items():
                if mode=='ranges' or (not b and (mode=='direct' or int(s)>=5)):
                    adj[u].add(v)
            if source in watch and keys[v] in watch:
                samples.append([source,keys[v],target,s,'hint' if source in HINT or keys[v] in HINT else 'list'])
    print('Excluded lines', dict(skipped))
    print('Unique directed different-book pairs', {m:sum(map(len,a.values())) for m,a in edges.items()})
    write('gestalt-pairs', ['source','matched_verse','original_target','votes','sample'], samples)
    shared_targets(keys, listed, outgoing)
    # Reverse duplicates must only count once even if two qualifying ranges
    # overlap, or one direction is a range and one an exact verse.
    undirected_edges = {}
    for mode, adj in edges.items():
        compact = defaultdict(set)
        for i, neighbours in adj.items():
            for j in neighbours:
                compact[min(i,j)].add(max(i,j))
        undirected_edges[mode] = compact
    return undirected_edges


def shared_targets(keys, listed, outgoing):
    """Follow-up only. Keep direction and within-book references for this comparison."""
    rank = {k:i for i,k in enumerate(keys)}
    shown = defaultdict(list)
    for n,refs in ROW.items():
        for r in refs:
            if n not in shown[by_chapter(r)]:
                shown[by_chapter(r)].append(n)
    def details(src, target):
        return ' '.join(f'{t}({score})' for t,score in outgoing[src][target])
    def single(src, target):
        return any(t == target for t,score in outgoing[src][target])
    stats = []
    matches = []
    pairs = itertools.combinations(sorted(listed,key=rank.get),2)
    for a,b in itertools.chain([HINT],pairs):
        if by_book(a) == by_book(b):
            continue
        kind = 'hints' if a in HINT else 'list'
        common = set(outgoing[a]) & set(outgoing[b])
        single_common = {r for r in common if single(a,r) and single(b,r)}
        match = {r for r in common if by_chapter(r) in shown}
        stats.append((kind,a,b,len(outgoing[a]),len(outgoing[b]),len(common),
                      len(single_common),len(match),len(common & listed)))
        for r in sorted(common,key=rank.get):
            matches.append((kind,a,b,r,details(a,r),details(b,r),
                            ' '.join(map(str,shown.get(by_chapter(r),[])))))
    write('gestalt-shared',['sample','from1','from2','target','source1_votes',
                            'source2_votes','sheet_rows_in_target_chapter'],matches)
    write('gestalt-overlap',['sample','from1','from2','targets1','targets2','shared',
                             'both_single','listed_chapter','listed_verse'],stats)


def undirected(adj, size):
    result = [set(adj.get(i,())) for i in range(size)]
    for u,vs in adj.items():
        for v in vs:
            result[v].add(u)
    return result


def quantile(sorted_values, q):
    return sorted_values[round(q*(len(sorted_values)-1))]


def compare(case, selected, keys, singles, adjacency, repetitions, groups, measures):
    """Keep the number of unique references fixed within every group."""
    real = set(selected)
    metrics = {s:singles[s] for s in measures if s in singles}
    links = {s:adjacency[s] for s in measures if s in adjacency}
    def score(chosen):
        return [len(chosen & hitset) for hitset in metrics.values()] + [
            sum(len(chosen & adj.get(x, frozenset())) for x in chosen)
            for adj in links.values()]
    observed = score(real)
    for name,rule in groups.items():
        rand = random.Random(SEED)
        count = Counter(rule(i) for i in sorted(real))
        population = {k:[] for k in count}
        for i in range(len(keys)):
            if (k:=rule(i)) in population:
                population[k].append(i)
        plan = [(population[k],n) for k,n in count.items()]
        draws = [[] for _ in observed]
        for _ in range(repetitions):
            chosen = set()
            for pool,n in plan:
                if n==1:
                    chosen.add(rand.choice(pool))
                else:
                    chosen.update(rand.sample(pool,n))
            for seq,x in zip(draws, score(chosen)):
                seq.append(x)
        for label,seq,obs in zip([*metrics,*links], draws, observed):
            seq.sort()
            yield [case,len(real),name,label,obs,f'{statistics.mean(seq):.3f}',
                   *(quantile(seq,q) for q in (.05,.5,.95)), seq.count(obs),
                   sum(x>obs for x in seq),len(seq)]


def run(n, archive, versions):
    keys = list(versions['kjv'])
    assert keys == list(versions['asv'])
    index = {k:i for i,k in enumerate(keys)}
    picked = sorted({index[k] for row in ROW.values() for k in row})
    assert len(ROW)==63 and not set(HINT).intersection(k for row in ROW.values() for k in row)
    graph = graphs(keys,archive)
    full = undirected(graph['direct'],len(keys))
    assert sum(map(len, full)) == 2*sum(map(len, graph['direct'].values()))
    degree = [len(ns) for ns in full]
    groups = {'book':lambda i:by_book(keys[i]), 'chapter':lambda i:by_chapter(keys[i]),
              'book+degree':lambda i:(by_book(keys[i]),degree[i].bit_length())}
    rows = []
    marks = {e:windows(v) for e,v in versions.items()}
    hits = {f'{e}_{r}':{i for i,f in enumerate(flags) if f==3}
            for e,m in marks.items() for r,flags in m.items()}
    for row, refs in ROW.items():
        for ref in refs:
            i = index[ref]
            adjacent = sorted(set(picked) & full[i])
            rows.append([row,ref,CHECK_ROWS.get(row,''),
                         *(m[5][i] for m in marks.values()),degree[i],
                         ' '.join(keys[j] for j in adjacent)])
    write('gestalt-list', ['row','reference','resolution','kjv5','asv5','degree','other_listed_verses'], rows)
    def compare_case(tag, sample, measurements, rules):
        return list(compare(tag,sample,keys,hits,graph,n,rules,measurements))
    table = compare_case('all',picked,[*hits,*graph],groups)
    first = [k for k in hits if k.endswith('_5')]
    short = {g:groups[g] for g in ('book','chapter')}
    reduced = [i for i in picked if keys[i] not in NOTICED]
    table += compare_case('unnoticed',reduced,first,short)
    by = Counter()
    for u in picked:
        by[by_book(keys[u])] += len(set(picked) & full[u])
    print('Incident listed links by book',by)
    for book,d in by.most_common():
        if d<max(by.values()):
            break
        sub = [i for i in picked if by_book(keys[i])!=book]
        table += compare_case('without_'+book,sub,[*graph],groups)
    supplied = {index[v] for r in ROW if r not in CHECK_ROWS for v in ROW[r]}
    table += compare_case('single_numbered',supplied,[*first,'direct'],groups)
    write('gestalt-tests',
          ['case','n','sample_within','measure','observed','mean','p05','median','p95','ties','higher','draws'], table)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--draws', type=int, default=20000)
    cli.add_argument('--references', type=Path, default=SOURCES/'cross-references-2026-12-28.zip')
    cli.add_argument('--verify-texts', action='store_true')
    cli.add_argument('--rebuild-census', action='store_true')
    cli.add_argument('--check-sheet', action='store_true')
    args = cli.parse_args()
    if args.check_sheet:
        read_sheet()
    run(args.draws,args.references,census(args.verify_texts,args.rebuild_census))
