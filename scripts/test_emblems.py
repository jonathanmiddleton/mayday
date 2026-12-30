"""Compare the offline visual index with both public data files. Playwright + Chromium."""
from itertools import combinations
import os

from playwright.sync_api import sync_playwright

from check_emblems import DATA, INVENTORY, ROOT, direct, measured


def check(browser):
    context = browser.new_context(offline=True, viewport={"width": 1350, "height": 910})
    page = context.new_page()
    page.set_default_timeout(4000)
    requests, errors = [], []
    page.on("request", lambda r: requests.append(r.url) if r.url.startswith("http") else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto((ROOT / "explore" / "emblems.html").as_uri())
    tiles = page.locator(".tile")
    visible = [k for k in INVENTORY if not k.endswith("H") or k == "25.1H"]
    assert page.evaluate("ids") == visible and tiles.count() == 162
    # Check the viewer's unordered lookup, including all absent pairs.
    displayed = page.evaluate("""() => ids.flatMap((a,i) => ids.slice(i+1).flatMap(b => {
        const x=lookup.get(key(a,b));
        return x ? [[a,b,Math.min(x[0],x[1]),Math.min(x[2],x[3])]] : [];
    }))""")
    values = measured(DATA / "emblem-matches.tsv")
    low = measured(DATA / "emblem-matches.tsv", True)
    expected = [[a, b, values[k], low[k]] for a, b in combinations(visible, 2)
                if (k := tuple(sorted((a, b)))) in values]
    assert displayed == expected
    test = direct(values)
    for i, (a, b, *_) in enumerate(page.evaluate("presets")):
        page.locator("#examples").select_option(index=i)
        assert page.locator("#pair h3").all_text_contents() == ["A  ·  " + a, "B  ·  " + b]
        assert page.locator("#guide").inner_text()
        links = page.locator("#pair a").evaluate_all("els=>els.map(e=>e.getAttribute('href'))")
        assert links == [INVENTORY[k]["source"] for mark in (a, b) for k in (mark, mark+"H")
                         if k in INVENTORY]
        assert page.locator("#neighbors button").count() == sum(test(a, k) for k in visible)
        assert page.locator("#score b").inner_text().startswith("The outlines") == test(a, b)
    for width, height in [(1350, 900), (1040, 730), (895, 800), (1024, 630),
                          (795, 870), (550, 870), (390, 844), (320, 640)]:
        page.set_viewport_size({"width": width, "height": height})
        page.evaluate("window.scrollTo(0,0)")
        page.locator("#examples").select_option(index=2)
        assert page.evaluate("document.documentElement.scrollWidth") <= width
        page.locator("#query").fill("2016")
        assert tiles.count() == 6
        page.locator("#hair").select_option("4")
        assert tiles.count() == 2
        tiles.first.click()
        assert page.locator("#pair h3").all_text_contents() == ["A  ·  99.1d", "B  ·  99.1a"]
        page.locator("#kind").select_option("label")
        assert page.locator("#empty").is_visible()
        page.locator("#reset").click()
        assert tiles.count() == 162
        page.locator("#examples").select_option(index=2)
        page.locator("#pair button").first.click()
        page.locator("#neighbors button").last.click()
        if width <= 890 or height <= 700:
            page.evaluate("window.scrollTo(0,document.body.scrollHeight)")
            page.locator("#jump").click()
            page.locator("#jump").wait_for(state="hidden")
    assert not requests and not errors, (requests, errors)
    print(len(visible), "placements,", len(displayed), "scores, all presets, 8 viewports, offline")
    context.close()


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
        check(browser)
        browser.close()
