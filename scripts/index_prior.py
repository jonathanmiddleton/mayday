"""Build the prior-work index, per-notice pages, solved-only export and offline browser.

Run after editing prior/{early,middle,late}.tsv. No extra Python packages,
network calls or private scans are needed. --check verifies existing outputs.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
import csv
import html
import io
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from check_prior import FIELDS, PRINT, ROOT, STATES, print_index, validate

KINDS = {'main': 'Main notice', 'duplicate': 'Second copy', 'disputed': 'Disputed',
         'supplement': 'Supplement'}
GROUPS = {'solved': 'Solved', 'partial': 'Partial', 'proposed': 'Proposed',
          'refuted': 'Refuted', 'none': 'No claim found'}


def filename(k):
    return (k.zfill(3) if k.isdecimal() else k) + '.md'


def prose(s):
    """Preserve literal formulas, names and bracketed readings in Markdown."""
    return re.sub(r'([\\*_' + chr(96) + r'\[\]~$])', r'\\\1', html.escape(s, quote=False))


def reference(label, url):
    return '[' + prose(label) + '](<' + url.replace('>', '%3E').replace('<', '%3C') + '>)'


def annotated(s):
    chunks = []
    for part in re.split(r'(https?://[^\s]+)', s):
        if part.startswith(('http://', 'https://')):
            url = part.rstrip('.,;')
            if url.count(')') > url.count('('):
                url = url[:-1]
            name = urlsplit(url).netloc.removeprefix('www.')
            chunks.append(reference(name, url) + prose(part[len(url):]))
        else:
            chunks.append(prose(part))
    return ''.join(chunks)


def entry_page(k, meta, items, prev, after, group):
    by_status = defaultdict(list)
    for r in items:
        by_status[r['standing']].append(r)
    buttons = [f'[{GROUPS[s]} · {len(by_status[s])}](#{GROUPS[s].lower().replace(" ", "-")})'
               for s in STATES if by_status[s]]
    pages = meta['pages'].split(' | ')
    links = [reference('Discussion', meta['discussion'])]
    links += [reference('Original' if len(pages) == 1 else f'{i}', p) for i, p in enumerate(pages, 1)]
    nav = ['[All notices](../index.md)', f'[{group.capitalize()} notes](../{group}-notes.md)']
    if prev:
        nav.insert(0, f'[← {prev}]({filename(prev)})')
    if after:
        nav.append(f'[{after} →]({filename(after)})')
    lines = [
        f"# {meta['date']} · {KINDS[meta['status']]} {k}",
        '', ' · '.join(nav), '', ' · '.join(links), '',
        ' · '.join(buttons), '',
        'The heading gives the archive date. The credit line gives the date of the reported answer where known. '
        'A credit can predate this notice when the same clue appeared earlier. '
        '[How the register works](../README.md)', '',
    ]
    for s in STATES:
        if not by_status[s]:
            continue
        lines.extend(['## ' + GROUPS[s], ''])
        for r in by_status[s]:
            lines.extend([f'<a id="q-{r["item"]}"></a>', '',
                          '### ' + prose(r['clue']), '', annotated(r['result']), ''])
            if r['note']:
                lines.extend([annotated(r['note']), ''])
            line = reference(r['credit'], r['source']) + ' · ' + prose(r['when'])
            check = r['check']
            if re.fullmatch(r'https?://\S+', check):
                line += ' · ' + reference('Check', check)
            else:
                lines.extend(['**Check**', '', annotated(check), ''])
            lines.extend([line, ''])
    lines.append(' · '.join(nav))
    return '\n'.join(lines) + '\n'


def summary(index, by_id, solved):
    total = Counter(r['standing'] for group in by_id.values() for r in group)
    lines = [
        '# Prior answers by publication', '',
        f'**{solved:,} solved items** across {len(index)} publication records. '
        'Choose a date to see each question, answer, credit and check. The dates below identify '
        'the notices. The linked pages also give the reported dates of the answers. '
        'Repeated clues can have the same source. A solved component can leave the rest of an advertisement open.',
        '', '[Scope and definitions](README.md) · [All solved items](../evidence/prior-answers.tsv) · '
        '[Offline search](../explore/readers.html) · [Calendar](../chapters/calendar.md)', '',
        '| Source date | Entry | Kind | Solved | Partial | Proposed | Refuted |',
        '| --- | --- | --- | ---: | ---: | ---: | ---: |',
    ]
    for k, meta in index.items():
        c = Counter(r['standing'] for r in by_id[k])
        n = ' | '.join(str(c[s]) for s in STATES[:4])
        lines.append(f"| [{meta['date']}](by-notice/{filename(k)}) | {k} | {KINDS[meta['status']]} | {n} |")
    lines.append('| **Total** | | | ' + ' | '.join(f'**{total[s]:,}**' for s in STATES[:4]) + ' |')
    return '\n'.join(lines) + '\n'


def products():
    files = [ROOT / 'prior' / f'{part}.tsv' for part in PRINT]
    index = print_index()
    rows = validate(files, all_print=True)
    by_id = defaultdict(list)
    origins = {}
    for path in files:
        with path.open(encoding='utf8') as f:
            for line in list(f)[1:]:
                origins[line.partition('\t')[0]] = path.stem
    for r in rows:
        by_id[r['entry']].append(r)
    out = io.StringIO(newline='')
    writer = csv.writer(out, delimiter='\t', quoting=csv.QUOTE_NONE, quotechar=None, lineterminator='\n')
    writer.writerow(['source_date', 'kind', *FIELDS])
    count = 0
    order = list(index)
    catalogue, data = {}, []
    for n, (k, meta) in enumerate(index.items()):
        group = by_id[k]
        prev = order[n - 1] if n else ''
        after = order[n + 1] if n + 1 < len(order) else ''
        yield 'prior/by-notice/' + filename(k), entry_page(k, meta, group, prev, after, origins[k])
        catalogue[k] = dict(date=meta['date'], kind=meta['status'], page=meta['discussion'],
                            first=meta['pages'].split(' | ')[0], file=filename(k))
        for r in group:
            if r['standing'] == 'solved':
                writer.writerow([meta['date'], meta['status'], *(r[key] for key in FIELDS)])
                count += 1
            data.append([r[field] for field in FIELDS])
    yield 'prior/index.md', summary(index, by_id, count)
    yield 'evidence/prior-answers.tsv', out.getvalue()
    # All display text is created as DOM text nodes. Keep HTML out of script tags as well.
    def pack(obj):
        return json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    template = (ROOT / 'scripts/readers.template.html').read_text(encoding='utf8')
    assert template.count('@@DATA@@') == 1
    text = '{"order":' + pack(order) + ',"meta":' + pack(catalogue) + ',"rows":[\n'
    text += ',\n'.join(pack(row) for row in data) + ']}'
    yield 'explore/readers.html', template.replace('@@DATA@@', text)


def build(check=False):
    changes = []
    n = 0
    for path, body in products():
        n += 1
        f = ROOT / path
        if not f.exists() or f.read_text(encoding='utf8') != body:
            changes.append(path)
            if not check:
                f.parent.mkdir(exist_ok=True, parents=True)
                f.write_text(body, encoding='utf8')
    if check and changes:
        raise SystemExit('Stale register outputs\n' + '\n'.join(changes))
    print(f'{n} files checked, {len(changes)} updated')


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('--check', action='store_true')
    build(cli.parse_args().check)
