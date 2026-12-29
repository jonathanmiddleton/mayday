"""Check the graph viewer with Playwright and Chromium, without network access."""
import os
from playwright.sync_api import sync_playwright
from render_joins import ROOT, reading, build
from check_joins import paths, switch


def test(browser, rows):
    requests, errors = [], []
    ctx = browser.new_context(viewport={'width':1190,'height':975},offline=True)
    p = ctx.new_page()
    p.on('pageerror', lambda err: errors.append(str(err)))
    p.on('request', lambda req: requests.append(req.url) if req.url.startswith('http') else None)
    p.set_default_timeout(4000)
    p.goto((ROOT / 'explore' / 'joins.html').as_uri())
    def inks():
        return p.locator('#lines .key text').all_text_contents()
    want = []
    for row in rows:
        groups=paths(row)
        c = {k:switch(row,groups[k]) if k in groups else None for k in ('14','23')}
        want.append([row, c['14'], c['23']])
    # Exercise both directions of every legal switch on every starting row.
    results = p.evaluate("""() => {
      const out=[];
      function inked(){
         const reads = ['lines','page'].map(id=>Array.from(
          document.querySelectorAll('#'+id+' .key text'),el=>el.textContent).join(''));
         if(reads[0]!==reads[1]) throw new Error('Layout mismatch');
         return reads[0];
      }
      for(let i=0;i<120;++i){
        const before=inked(), reading=[before];
        for(const id of ['upper','lower']){
          const btn=document.getElementById(id);
          if(btn.disabled){reading.push(null);continue;}
          btn.click();reading.push(inked());btn.click();
          if(before!==inked()) throw new Error('Failed to restore');
        }
        out.push(reading);
        document.getElementById('next').click();
      }
      return out;
    }""")
    assert results == want
    assert ''.join(inks())==rows[0]
    for selection,count in [('top',16),('bottom',16),('both',8),('even',6),('best',1),('all',120)]:
        p.select_option('#subset',selection)
        assert p.inner_text('#position') == f'1 of {count}'
        assert p.is_disabled('#next') == (count==1)
        if count>1:
            p.click('#prev')
            assert p.inner_text('#position') == f'{count} of {count}'
            p.click('#next')
        p.click('#reset')
    p.click('#upper')
    assert ''.join(inks()[:4])=='BBRR'
    p.click('#lower')
    assert ''.join(inks()[:4])=='BRBR'
    p.click('#upper')
    assert ''.join(inks()[:4])=='RRBB'
    p.click('#diamond')
    p.click('#letters')
    assert p.is_visible('#page') and not p.is_visible('#lines')
    assert not p.locator('#page .key').first.is_visible()
    p.click('#letters')
    assert p.locator('#page .key').first.is_visible()
    p.click('#reset')
    p.locator('summary').last.click()
    for width in (1440,1100,840,720,500,390,320):
        p.set_viewport_size({'width':width,'height':870})
        for display in ('flat','diamond'):
            p.click('#'+display)
            assert p.evaluate('document.documentElement.scrollWidth <= innerWidth'),(width,display)
    assert not errors and not requests, (errors,requests)
    print('Browser matches the 120 rows and all 32 switches. Six filters, both layouts,')
    print('letter markers, reset, wrap, offline mode and 320 to 1440 pixels checked.')
    ctx.close()


if __name__ == '__main__':
    for dest, expected in build().items():
        assert dest.read_text(encoding='utf8') == expected
    rows = reading()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'))
        test(browser,rows)
        browser.close()
