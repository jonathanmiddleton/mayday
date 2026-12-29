"""Offline checks for Markdown cross-references. Run with markdown-it-py.
Optionally include --cache to report links missing from the local
maydaymystery.org research cache. An absent cache file may still be online.
"""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote, urlsplit
import argparse
import re
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
MD = MarkdownIt('commonmark').enable('table')


@lru_cache(maxsize=None)
def scan(path):
    anchors = set()
    links = []
    tokens = MD.parse(path.read_text(encoding='utf-8'))
    for i, token in enumerate(tokens):
        if token.type == 'heading_open':
            name = ''.join(t.content for t in tokens[i + 1].children if t.type in ('text', 'code_inline'))
            key = re.sub(r'[^\w\- ]', '', name.lower()).replace(' ', '-')
            s, n = key, 0
            while s in anchors:
                n += 1
                s = f'{key}-{n}'
            anchors.add(s)
        elif token.type == 'inline':
            for t in token.children:
                # The generated prior-work indexes use explicit question anchors.
                if t.type == 'html_inline':
                    anchor = re.fullmatch(r'<a id="([\w.-]+)">', t.content)
                    if anchor:
                        anchors.add(anchor[1])
                if t.type in ('link_open', 'image'):
                    links.append(t.attrGet('src' if t.type == 'image' else 'href'))
    return anchors, links


def check(paths, cache=False):
    missing = defaultdict(list)
    issues = []
    internal = external = 0
    for path in paths:
        rel = path.relative_to(ROOT)
        for url in scan(path)[1]:
            link = urlsplit(url)
            if link.scheme or link.netloc:
                external += 1
                if link.scheme not in ('http', 'https') or not link.netloc:
                    issues.append((rel, url, 'non-web reference'))
                if cache and link.hostname in ('www.maydaymystery.org', 'maydaymystery.org'):
                    p = unquote(link.path.removeprefix('/mayday/'))
                    if p and not (ROOT / '.research' / p).exists():
                        missing[p].append(rel)
                continue
            internal += 1
            dest = (path.parent / unquote(link.path)).resolve() if link.path else path
            if not dest.is_relative_to(ROOT) or not dest.exists():
                issues.append((rel, url, 'missing path'))
            elif link.fragment and dest.suffix == '.md' and unquote(link.fragment) not in scan(dest)[0]:
                issues.append((rel, url, 'missing heading'))
    for rel, url, reason in issues:
        print(f'{rel} -> {url} ({reason})')
    if cache:
        for key in sorted(missing):
            print(f'Uncached: {key} ({missing[key][0]})')
    print(f'{len(paths)} documents, {internal} local links, {external} external links, {len(issues)} issues')
    return issues


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paths', nargs='*')
    parser.add_argument('--cache', action='store_true')
    args = parser.parse_args()
    targets = [Path(p).resolve() for p in args.paths] if args.paths else [
        *sorted(ROOT.glob('*.md')), *sorted((ROOT / 'chapters').glob('*.md')),
        *sorted((ROOT / 'solutions').rglob('*.md')),
        *sorted((ROOT / 'prior').rglob('*.md')),
        *sorted((ROOT / 'evidence').glob('*.md')),
        *sorted((ROOT / 'comparative').glob('*.md'))]
    raise SystemExit(int(bool(check(targets, args.cache))))
