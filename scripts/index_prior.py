"""Build the prior-work index, per-notice pages, solved-only export and offline browser.

Run after editing either set of registers under prior/. No extra Python packages,
network calls or private scans are needed. --check verifies existing outputs.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
import csv
import html
import io
import json
from pathlib import Path
from datetime import datetime
import re
from urllib.parse import urlsplit

from check_prior import (CREDIT_FIELDS, FIELDS, ROLES, ROOT, STATES, SUPPLEMENTS,
                         credits, print_index, read_tsv, registers, validate)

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


def witness_links(s):
    return re.sub(r'\bW\d{3}\b', lambda m: f'[{m[0]}]({filename(m[0])})', s)


def annotated(s, mail=False):
    chunks = []
    for part in re.split(r'(https?://[^\s]+)', s):
        if part.startswith(('http://', 'https://')):
            url = part.rstrip('.,;')
            if url.count(')') > url.count('('):
                url = url[:-1]
            name = urlsplit(url).netloc.removeprefix('www.')
            chunks.append(reference(name, url) + prose(part[len(url):]))
        else:
            chunks.append(witness_links(prose(part)) if mail else prose(part))
    return ''.join(chunks)


def entry_page(k, meta, items, prev, after, group):
    mail = meta.get('status') == 'mail'
    by_status = defaultdict(list)
    for r in items:
        by_status[r['standing']].append(r)
    buttons = [f'[{GROUPS[s]} · {len(by_status[s])}](#{GROUPS[s].lower().replace(" ", "-")})'
               for s in STATES if by_status[s]]
    if meta.get('status') == 'mail':
        nav = ['[All letters and sources](../mail.md)',
               f'[{group.removeprefix("mail-").capitalize()} mail notes](../{group}-notes.md)']
    else:
        nav = ['[All notices](../index.md)', f'[{group.capitalize()} notes](../{group}-notes.md)']
    if prev:
        nav.insert(0, f'[← {prev}]({filename(prev)})')
    if after:
        nav.append(f'[{after} →]({filename(after)})')
    if meta.get('status') == 'mail':
        dates = ('Index labels **' + (meta['index_labels'] or '—') + '** · Mail headers **'
                 + (meta['header_dates'] or '—') + '**')
        lines = [
            f"# {k} · {prose(meta['label'])}", '', ' · '.join(nav), '',
            reference('Archive source', meta['source']) + ' · [How to read the dates](../witnesses.md#how-to-read-the-dates)',
            '', dates, '', ' · '.join(buttons), '',
            '**Reading note** · ' + witness_links(prose(meta['note'])) + ' [Participation study](../../evidence/participation.md)',
            '', 'The credits below refer to earlier answers. The reading note is part of the present investigation. '
            '[How the register works](../README.md)', '',
        ]
    else:
        pages = meta['pages'].split(' | ')
        links = [reference('Discussion', meta['discussion'])]
        links += [reference('Original' if len(pages) == 1 else f'{i}', p) for i, p in enumerate(pages, 1)]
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
                          '### ' + prose(r['clue']), '', annotated(r['result'], mail), ''])
            if r['note']:
                lines.extend([annotated(r['note'], mail), ''])
            line = reference(r['credit'], r['source']) + ' · ' + prose(r['when'])
            check = r['check']
            if re.fullmatch(r'https?://\S+', check):
                line += ' · ' + reference('Check', check)
            else:
                lines.extend(['**Check**', '', annotated(check, mail), ''])
            if r.get('survey'):
                line += ' · [Further research](../' + r['survey'] + '.md)'
            lines.extend([line, ''])
            for item in r.get('references', ()):
                role = ROLES[item['relationship']]
                source = reference(item['credit'], item['source'])
                lines.extend([f"**{role}** · {source} · {prose(item['when'])}", '',
                              annotated(item['note'], mail), ''])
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
        '', '[Letters and other sources](mail.md) · [Scope and definitions](README.md) · [Solved items](../evidence/prior-answers.tsv) · '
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


def single_date(record):
    """Keep a sort date only when all available index/header days agree."""
    days = set(record['header_dates'].split())
    # W075 prints "23 Mar 100". Keep the literal parse in the manifest,
    # but do not lead an index of twentieth-century mail with year 100.
    if any(day < '1900-01-01' for day in days):
        return ''
    for label in record['index_labels'].split():
        try:
            day = datetime.strptime(label, '%m.%d.%Y' if len(label.split('.')[-1]) == 4
                                    else '%m.%d.%y').date()
        except ValueError:
            return ''
        days.add(day.isoformat())
    return days.pop() if len(days) == 1 else ''


def mail_index():
    index = {w['entry']: w for w in read_tsv(ROOT / 'prior/witnesses.tsv')}
    notes = {w['entry']: w for w in read_tsv(ROOT / 'evidence/participation.tsv')}
    assert index.keys() == notes.keys()
    for key, row in index.items():
        row.update(notes[key], date=single_date(row), status='mail')
    return index


def mail_summary(index, by_id, solved):
    totals = Counter(r['standing'] for group in by_id.values() for r in group)
    at_least_one = sum(any(r['standing'] == 'solved' for r in rows) for rows in by_id.values())
    archival_dates = sum(bool(m['date']) for m in index.values())
    sources = len({r['source'] for rows in by_id.values() for r in rows})
    lines = [
        '# Earlier answers in the correspondence and other sources', '',
        f'**{solved:,} supported earlier answers** on {at_least_one} of {len(index)} files. '
        f'The review uses {sources} public source URLs. Each W number opens the questions, credits, '
        'checks and a link to the original file. Some documents contain several messages or reader comments. '
        'Others are photographs or working notes. One finding may apply to several items.', '',
        '[Newspaper and supplements](index.md) · [Scope](README.md) · [Solved items](../evidence/prior-mail.tsv) · '
        '[Offline search](../explore/readers.html) · [How to read the dates](witnesses.md#how-to-read-the-dates)', '',
        '**Start with a question**', '',
        '* [How was the game explained?](by-witness/W019.md) · [What were readers asked to do together?](by-witness/W394.md)',
        '* [What is the Dutch letter missing?](by-witness/W006.md) · [What did Jessica put on her list?](by-witness/W145.md)',
        '* [Why two colors of dollar coins?](by-witness/W159.md) · [What day does the wheel describe?](by-witness/W209.md)',
        '* [What did a letter to Carlos bring back?](by-witness/W351.md) · [How do the arrows in the diagram work?](by-witness/W368.md)', '',
        'For new findings and the basis of the checks see the [early](mail-early-notes.md), '
        '[middle](mail-middle-notes.md) and [late](mail-late-notes.md) research notes. '
        '[The participation study](../evidence/participation.md) adds a separate reading note to each page.', '',
        f'For sorting, {archival_dates} files have one usable day in the combined index labels and mail headers. '
        'A dash marks an absent, ambiguous or multiple date. Each page preserves the two fields separately. '
        'A recorded date can be wrong. File numbers are stable identifiers and sometimes run out of time order. '
        'The dates of answers are given with the individual credits.', '',
        '| File | Recorded date | Archive name | Solved | Partial | Proposed | Refuted | None |',
        '| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |',
    ]
    for k, meta in index.items():
        c = Counter(r['standing'] for r in by_id[k])
        numbers = ' | '.join(str(c[s]) for s in STATES)
        date = meta['date'] or '—'
        lines.append(f"| [{k}](by-witness/{filename(k)}) | {date} | {prose(meta['label'])} | {numbers} |")
    lines.append('| **Total** | | | ' + ' | '.join(f'**{totals[s]:,}**' for s in STATES) + ' |')
    return '\n'.join(lines) + '\n'


def products():
    catalogue, data, order = {}, [], []
    paths = registers()
    records = validate(paths, all_print=True, all_mail=True)
    secondary = defaultdict(list)
    for credit in credits(records):
        secondary[credit['entry'] + '/' + credit['item']].append(credit)
    # Keep the original reading guide for each entry. Later inventories can
    # include individual questions from any period and either source type.
    origins = {}
    additions = {}
    for path in paths:
        for r in read_tsv(path):
            k = r['entry']
            if path.stem in SUPPLEMENTS:
                additions[k + '/' + r['item']] = path.stem
            elif origins.setdefault(k, path.stem) != path.stem:
                raise ValueError('Entry in multiple base registers ' + k)
    by_id = defaultdict(list)
    for row in records:
        k = row['entry']
        parent = k + '/' + row['item']
        row['references'] = secondary.get(parent, ())
        extra = additions.get(parent)
        if extra:
            row['survey'] = extra
        by_id[k].append(row)
    for prefix, index, subdir, contents, export, overview in (
        ('', print_index(), 'by-notice', 'index', 'prior-answers', summary),
        ('mail-', mail_index(), 'by-witness', 'mail', 'prior-mail', mail_summary),
    ):
        keys = list(index)
        groups = {k: by_id[k] for k in keys}
        if any(any(r['standing'] == 'none' for r in group) and len(group) > 1
               for group in groups.values()):
            raise ValueError("Remove the no-claim placeholder when an answer is found")
        order.extend(keys)
        solved = []
        for n, (k, meta) in enumerate(index.items()):
            group = by_id[k]
            prev = keys[n - 1] if n else ''
            after = keys[n + 1] if n + 1 < len(keys) else ''
            yield 'prior/' + subdir + '/' + filename(k), entry_page(k, meta, group, prev, after, origins[k])
            detail = dict(date=meta['date'], kind=meta['status'], file=filename(k))
            if prefix:
                detail.update(page=meta['source'], label=meta['label'], context=meta['note'],
                              focus=meta['focus'], index=meta['index_labels'], headers=meta['header_dates'])
            else:
                detail.update(page=meta['discussion'])
            catalogue[k] = detail
            for r in group:
                if r['standing'] == 'solved':
                    solved.append([meta['date'], meta['status'], *(r[key] for key in FIELDS)])
                data.append([r[field] for field in FIELDS])
        # Retain source order where two dates tie. Uncertain and undated mail follows the dated files.
        solved.sort(key=lambda r: r[0] or '9999')
        out = io.StringIO(newline='')
        writer = csv.writer(out, delimiter='\t', quoting=csv.QUOTE_NONE, quotechar=None, lineterminator='\n')
        writer.writerow(['source_date', 'kind', *FIELDS])
        writer.writerows(solved)
        yield f'prior/{contents}.md', overview(index, groups, len(solved))
        yield f'evidence/{export}.tsv', out.getvalue()
    # All display text is created as DOM text nodes. Keep HTML out of script tags as well.
    def pack(obj):
        return json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    template = (ROOT / 'scripts/readers.template.html').read_text(encoding='utf8')
    assert template.count('@@DATA@@') == 1
    text = '{"order":' + pack(order) + ',"meta":' + pack(catalogue)
    refs = {k: [[r[f] for f in CREDIT_FIELDS[2:]] for r in group] for k, group in secondary.items()}
    text += ',"additions":' + pack(additions) + ',"roles":' + pack(ROLES)
    text += ',"refs":' + pack(refs) + ',"rows":[\n'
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
