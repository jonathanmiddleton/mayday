"""Exercise the offline viewer in Chromium. Requires Playwright and its chromium browser."""
from pathlib import Path
import csv
import html as escaping
import json
import os
from collections import Counter
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / 'explore/readers.html').as_uri()
TSV = ROOT / 'evidence/prior-answers.tsv'
MAIL = ROOT / 'evidence/prior-mail.tsv'


def check_targets():
    html = (ROOT / 'explore/readers.html').read_text(encoding='utf8')
    register = json.loads(html.split('id="register">')[1].split('</script>')[0])
    pages = {k: (ROOT / 'prior' / ('by-witness' if m['kind']=='mail' else 'by-notice')
                 / m['file']).read_text(encoding='utf8')
             for k, m in register['meta'].items()}
    secondary = Counter()
    for k, tag, _, _, _, _, when, source, _, _ in register['rows']:
        block = pages[k].split('<a id="q-' + tag + '"></a>')[1].split('<a id=')[0]
        extra = register['additions'].get(f'{k}/{tag}')
        if extra:
            assert '../' + extra + '.md' in block, (k, tag)
        assert source in block and escaping.escape(when, quote=False) in block, (k, tag)
        for role, who, day, url, note in register['refs'].get(f'{k}/{tag}', []):
            assert url in block and register['roles'][role] in block, (k, tag, url)
            secondary[(k, tag, role, who, day, url, note)] += 1
    raw = Counter()
    for path in (ROOT / 'prior').glob('*-credits.tsv'):
        with path.open(encoding='utf8') as f:
            next(f)
            raw.update(tuple(s.rstrip('\n').split('\t')) for s in f)
    assert raw == secondary, (raw - secondary, secondary - raw)
    print(f'{secondary.total()} additional references attached with exact fields.')
    assert sum(s.count('<a id="q-') for s in pages.values()) == len(register['rows'])
    print(f"{len(register['rows'])} questions linked to the right public credits on {len(pages)} pages.")


def test(browser, capture=False):
    errors, network = [], []
    p = browser.new_page(viewport={'width': 1200, 'height': 880}, accept_downloads=True)
    p.on('pageerror', lambda exc: errors.append(str(exc)))
    p.on('request', lambda req: network.append(req.url) if req.url.startswith('http') else None)
    p.set_default_timeout(6000)
    p.goto(HTML)
    count = len(TSV.read_text(encoding='utf8').splitlines()) - 1
    letters = len(MAIL.read_text(encoding='utf8').splitlines()) - 1
    assert f'{count+letters:,}' in p.inner_text('#stats')
    assert p.locator('article').count() == 25
    if capture:
        p.screenshot(path=ROOT / 'tmp/readers-desktop.png')
    with p.expect_download() as received:
        p.click('#download')
    combined = received.value.path().read_text(encoding='utf8').splitlines()
    expected = TSV.read_text(encoding='utf8').splitlines() + MAIL.read_text(encoding='utf8').splitlines()[1:]
    assert combined[0] == expected[0]
    assert combined[1:] == sorted(expected[1:], key=lambda s: s.split('\t')[0] or '9999')
    for kind, path in [('print',TSV),('mail',MAIL)]:
        p.select_option('#kind',kind)
        with p.expect_download() as received:
            p.click('#download')
        assert received.value.path().read_bytes() == path.read_bytes()
    p.select_option('#kind', '')
    site = 'mayday-manual.tfcastro.chatgpt.site'
    p.select_option('#site', site)
    p.fill('#q', 'Glaucon')
    p.press('#q', 'Enter')
    p.wait_for_selector('#r-124-glaucon')
    assert 'external-long.md' in p.locator('#r-124-glaucon .links a:has-text("Survey")').get_attribute('href')
    p.reload()
    assert p.input_value('#site') == site
    p.fill('#q', '')
    p.press('#q', 'Enter')
    with p.expect_download() as manual:
        p.click('#download')
    lines = manual.value.path().read_text(encoding='utf8').splitlines()
    with p.expect_download() as received:
        p.click('#references')
    with received.value.path().open(encoding='utf8') as f:
        refs = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    matched = {(r['entry'], r['item']) for r in refs if urlsplit(r['source']).hostname==site}
    assert len(matched) == len(lines)-1
    assert lines[1:] == [row for row in combined[1:] if tuple(row.split('\t')[2:4]) in matched]
    assert any(urlsplit(row.split('\t')[9]).hostname != site for row in lines[1:])
    assert len(lines)-1 == sum(r['relationship']=='primary' for r in refs)
    p.click('#states button:has-text("Reset")')
    p.select_option('#entry', '1')
    p.fill('#who','Persiguiendo Azafatas')
    p.press('#who','Enter')
    p.select_option('#site', 'persiguiendoazafatas.wordpress.com')
    link = p.locator('#r-1-chinese-slogan .references .match a').first
    assert link.is_visible() and link.inner_text() == 'Persiguiendo Azafatas'
    if capture:
        p.screenshot(path=ROOT / 'tmp/readers-credits.png')
    p.fill('#who','ashton')
    p.press('#who','Enter')
    assert p.locator('#r-1-chinese-slogan').count() == 0
    p.click('#states button:has-text("Reset")')
    p.select_option('#entry','48')
    p.fill('#q','signature block')
    p.press('#q','Enter')
    assert 'Correction' in p.inner_text('#r-48-romans .references')
    p.click('#states button:has-text("Reset")')
    assert not p.input_value('#site')
    p.select_option('#kind','mail')
    p.select_option('#entry','W159')
    assert '05.14.02' in p.inner_text('#reading') and 'May 14' in p.inner_text('#reading')
    assert p.locator('article').first.locator('.links a').last.get_attribute('href').split('#')[0].endswith('/by-witness/W159.md')
    p.select_option('#entry','W198')
    assert '1.16(17?).04' in p.inner_text('#reading')
    p.select_option('#entry','yunresolved')
    p.click('#states button:has-text("All")')
    with p.expect_download() as received:
        p.click('#download')
    with received.value.path().open(encoding='utf8') as h:
        unresolved = list(csv.DictReader(h, delimiter='\t', quoting=csv.QUOTE_NONE))
    assert all(not r['source_date'] for r in unresolved)
    assert {'W019', 'W075', 'W198', 'W334'} <= {r['entry'] for r in unresolved}
    p.click('[data-example=W019]')
    assert p.input_value('#entry') == 'W019' and p.locator('#reading').is_visible()
    p.reload()
    assert 'W019' in p.inner_text('#reading')
    if capture:
        p.screenshot(path=ROOT / 'tmp/readers-letter.png')
    p.click('#reading a:has-text("W122")')
    p.wait_for_selector('#r-W122-task')
    assert p.input_value('#entry') == 'W122'
    assert p.input_value('#kind') == ''
    p.go_back()
    p.wait_for_selector('#r-W019-period')
    assert p.input_value('#entry') == 'W019'
    p.click('#states button:has-text("Reset")')
    p.click('#states button:has-text("No claim")')
    assert p.locator('#r-W002-inventory').count()==1
    assert p.locator('article .tag:not(.none)').count() == 0
    p.click('#states button:has-text("Reset")')
    p.select_option('#kind', 'main')
    assert '127 records' in p.inner_text('#stats')
    p.click('#next')
    assert p.inner_text('#stats').startswith('26')
    p.click('#prev')
    assert p.locator('#entry option[value="33"]').count() == 0
    p.select_option('#kind', '')
    for k in ['32', '33']:
        p.select_option('#entry', k)
        assert p.locator('article').count() > 0
        assert all(row.startswith('r-' + k + '-') for row in p.locator('article').evaluate_all('a=>a.map(x=>x.id)'))
    p.click('[data-example=K90370625A]')
    p.fill('#who', 'SJWK')
    p.press('#who', 'Enter')
    p.wait_for_function('location.hash.includes("who=SJWK")')
    p.wait_for_selector('#r-14-dollar')
    assert '2003-09-09' in p.inner_text('#r-14-dollar')
    link = p.locator('#r-14-dollar .links a').last.get_attribute('href')
    assert link.endswith('/014.md#q-dollar') and 'id="q-dollar"' in (ROOT / 'prior/by-notice/014.md').read_text(encoding='utf8')
    p.reload()
    assert p.input_value('#who') == 'SJWK' and p.input_value('#q') == 'K90370625A'
    p.set_viewport_size({'width': 390, 'height': 864})
    if capture:
        p.screenshot(path=ROOT / 'tmp/readers-phone.png')
    for width in (320, 390, 610, 768, 902, 1240):
        p.set_viewport_size({'width': width, 'height': 925})
        assert p.evaluate('document.documentElement.scrollWidth') <= width, width
    p.click('[data-example=Romans]')
    assert p.locator('article').count() > 0
    p.select_option('#sort', 'contrib')
    p.click('button:has-text("Proposed")')
    assert p.locator('article').count() > 0
    assert p.locator('article .tag:not(.proposed)').count() == 0
    p.fill('#q', 'absent_matching_result')
    p.wait_for_selector('#empty')
    assert p.is_disabled('#download') and p.is_disabled('#references')
    p.click('#empty .reset')
    assert f'{count+letters:,}' in p.inner_text('#stats')
    p.select_option('#entry', 'y1990')
    p.click('#states button:has-text("All")')
    with p.expect_download() as received:
        p.click('#download')
    with received.value.path().open(encoding='utf8') as f:
        subset = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    assert len(subset) > 25 and all(r['source_date'].startswith('1990') for r in subset)
    assert {'32', '33'} <= {r['entry'] for r in subset}
    assert not network and not errors, (network, errors)
    print(f'{count} publication and {letters} mail answers. Export matched exactly. Filters, navigation, links, reload and offline operation passed.')
    p.close()


if __name__ == '__main__':
    import sys
    check_targets()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'))
        test(browser, '--capture' in sys.argv)
        browser.close()
