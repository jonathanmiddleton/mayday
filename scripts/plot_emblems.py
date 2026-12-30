"""Draw the comparison charts and replace the data block in explore/emblems.html.

Only measurements leave the cache. Figures plot boundaries of foreground regions
at the common comparison scale. The print and PDF comparisons use grayscale, never
these contours. See chapters/emblem-study.md.
"""
import argparse
import html
import json
from pathlib import Path

import cv2 as cv
import numpy as np

from measure_emblems import load, ROOT, DATA, faces
from check_emblems import CAL, ORDER, drawings, hairs

INK = "#19353b"
RUST = "#aa432d"
TEAL = "#046858"
MUTE = "#50636a"
PAPER = "#faf8ef"
RULE = "#c9d2c9"
COLORS = {"red": "#b53b32", "green": "#187340", "blue": "#355e9b"}


def contour(data):
    # Foreground threshold for illustration only. Interpolate on a grid
    # twice as fine so curves in the plot resolve to half a sample.
    pixels = np.uint8(np.clip(data, 0, 255))
    otsu = cv.threshold(pixels, 0, 255, cv.THRESH_BINARY + cv.THRESH_OTSU)[0]
    dark, light = np.percentile(data, (1, 95))
    level = max(otsu, dark + .62 * (light - dark))
    z = cv.resize(data, (236, 142), interpolation=cv.INTER_LINEAR)
    lines, _ = cv.findContours(np.uint8(z < level), cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE)
    path = []
    for boundary in lines:
        if abs(cv.contourArea(boundary)) < 5:
            continue
        points = cv.approxPolyDP(boundary, .95, True)[:, 0]
        if len(points) >= 3:
            path.append("M" + " ".join(f"{x} {y}" for x, y in points) + "Z")
    return "".join(path)


def dataset(cache):
    frames = load(cache)
    meta = faces.table(DATA / "emblems.tsv")
    rows = {}
    for r in meta:
        k = r["mark"]
        if k.endswith("H") and k != "25.1H":
            rows[k[:-1]]["paper"] = r["source"]
            continue
        rows[k] = {field: r[field] for field in ("date", "hairs", "ink", "use", "source", "note")}
        rows[k]["path"] = contour(frames[k])
    assert len(rows) == 162
    scores = []
    for r in faces.table(DATA / "emblem-matches.tsv"):
        a, b = r["earlier"], r["later"]
        if a not in rows or b not in rows:
            continue
        scores.append([a, b] + [float(r[f]) for f in ("rim", "inside", "sides", "inside_from_sides")])
    return {"marks": rows, "scores": scores}


class Plot:
    def __init__(self, rows, height, title, desc):
        self.rows = rows
        self.lines = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="{height}" '
            f'viewBox="0 0 1120 {height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{html.escape(title)}</title>',
            f'<desc id="desc">{html.escape(desc)}</desc>',
            f'<rect width="1120" height="{height}" fill="{PAPER}"/>',
        ]
        self.text(35, 47, title, 32, serif=True, bold=True)

    def text(self, x, y, s, size=21, fill=INK, serif=False, bold=False, anchor="start"):
        face = "Georgia, Times New Roman, serif" if serif else "Arial, Helvetica, sans-serif"
        self.lines.append(f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" '
                          f'font-family="{face}" font-weight="{700 if bold else 400}" '
                          f'text-anchor="{anchor}">{html.escape(s)}</text>')

    def head(self, key, x, y, w, fill=INK):
        r = self.rows[key]
        self.lines.append(f'<path transform="translate({x-w/2} {y}) scale({w/236:.5f})" '
                          f'fill="{fill}" fill-rule="evenodd" d="{r["path"]}"/>')

    def rule(self, d, stroke=RULE, w=2):
        self.lines.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{w}"/>')

    def write(self, name):
        (ROOT / "figures" / name).write_text("\n".join(self.lines + ["</svg>", ""]), encoding="utf-8")


def charts(rows):
    p = Plot(rows, 418, "Two strokes disappear",
             "In May 2012 the smiley has six hairs. In May and June 2014 the two central strokes "
             "are absent. The eyebrows, nose, ears and smile still match.")
    p.text(1084, 43, "2012  /  2014", 17, MUTE, anchor="end", bold=True)
    p.text(35, 82, "Look at the middle of the hairline, then compare the ears and the turn of the nose.", 22, TEAL)
    p.rule("M35 108H1085 M380 132V343 M740 132V343")
    for x, key, title, count in ((200, "93.1", "May 2012", "6 strokes"),
                                  (560, "95.1", "May 2014", "4 strokes"),
                                  (920, "96.1", "June 2014", "4 strokes")):
        p.text(x, 154, title, 24, bold=True, anchor="middle")
        p.head(key, x, 181, 214)
        p.text(x, 344, count, 22, RUST, bold=True, anchor="middle")
    p.rule("M35 366H1085")
    p.text(35, 398, "Ink contours at a common size. The intervening June 2013 notice has a different drawing.", 19, MUTE)
    p.write("emblem-hairs.svg")

    p = Plot(rows, 525, "Two of the four return",
             "Four heads in March 2016, with four, six, four and five hairs from left to right. "
             "The fourth head returns on page two of December 2021, the second on page four.")
    p.text(1084, 43, "2016  /  2021", 17, MUTE, anchor="end", bold=True)
    p.text(35, 83, "Use the outlines as well as the counts. Two faces have four hairs.", 22, TEAL)
    p.rule("M35 108H1085 M35 461H1085")
    p.text(35, 172, "March 2016", 24, bold=True)
    p.text(35, 202, "Left to right", 19, MUTE)
    for x, key, n, c in [(326, "99.1a", 4, MUTE), (540, "99.1b", 6, TEAL),
                          (754, "99.1", 4, MUTE), (968, "99.1d", 5, RUST)]:
        p.head(key, x, 128, 148, c)
        p.text(x, 248, f"{n} strokes", 20, c, anchor="middle", bold=True)
    p.text(35, 370, "December 2021", 23, bold=True)
    p.text(35, 400, "Reading order", 19, MUTE)
    p.rule("M540 263C540 288 849 286 849 315 M842 306L849 315L856 306", TEAL, 3)
    p.rule(f"M968 263C968 290 441 286 441 315", PAPER, 10)
    p.rule("M968 263C968 290 441 286 441 315 M434 306L441 315L448 306", RUST, 3)
    p.head("113.2", 441, 326, 142, RUST)
    p.head("113.4", 849, 326, 142, TEAL)
    p.text(441, 440, "Page 2 · the fourth", 21, RUST, anchor="middle", bold=True)
    p.text(849, 440, "Page 4 · the second", 21, TEAL, anchor="middle", bold=True)
    p.text(35, 500, "The colors trace the matches. All six heads are in dark ink on the original pages.", 20, MUTE)
    p.write("emblem-pair.svg")


def timeline(rows):
    """One column per main notice. Each readable count is shown once."""
    counts = hairs(drawings(paper=False))
    p = Plot(rows, 632, "When the hair count changes",
             "The first eight measurable heads have five, six or seven hairs. "
             "From May 1985 to December 1996 all 34 readable examples have five. "
             "All 18 from May 1997 to May 2003 have six. From December 2003 onward "
             "there are seven different counts. A dash means no usable count.")
    p.text(1084, 43, "127 MAIN NOTICES", 17, MUTE, anchor="end", bold=True)
    p.text(35, 82, "Read across each panel. One column per notice, one dot per distinct count.", 22, TEAL)
    p.rule("M35 102H1085 M35 268H1085 M35 572H1085")
    periods = [
        (ORDER[:ORDER.index(70)], 158, 7, 5,
         {1: "1981", 11: "May 1985", 52: "May 1997", 69: "May 2003"}),
        (ORDER[ORDER.index(70):], 332, 9, 3,
         {70: "Dec 2003", 84: "May 2008", 99: "Mar 2016", 113: "Dec 2021", 129: "Dec 2026"}),
    ]
    for sequence, top, high, low, labels in periods:
        def x(i):
            return round(108 + 14.5 * sequence.index(i), 1)

        def y(c):
            return top + 28 * (high - c)

        for count in range(low, high + 1):
            p.text(70, y(count) + 6, str(count), 20, MUTE, bold=True, anchor="end")
            p.rule(f"M91 {y(count)}H{x(sequence[-1])+10}", "#e1e2d8", 1.5)
        for i, txt in labels.items():
            anchor = "start" if i == sequence[0] else "end" if i == sequence[-1] else "middle"
            p.text(x(i), top - 24, txt, 19, INK, anchor=anchor, bold=True)
            p.rule(f"M{x(i)} {top-15}V{y(low)+12}", RULE, 1.5)
        for i in sequence:
            values = sorted(counts.get(i, []))
            if not values:
                p.rule(f"M{x(i)-4} {y(low)+25}h8", MUTE, 3)
                continue
            if len(values) > 1:
                p.rule(f"M{x(i)} {y(values[-1])}V{y(values[0])}", MUTE, 2.5)
            for n in values:
                ink = TEAL if n == 5 else RUST if n == 6 else INK
                p.lines.append(f'<circle cx="{x(i)}" cy="{y(n)}" r="5.1" fill="{ink}">'
                               f'<title>{CAL[i]["source_date"]} · {n} strokes</title></circle>')
    p.text(35, 608, "A dash marks a missing or unreadable count. A line connects counts on the same notice.", 20, MUTE)
    p.write("emblem-runs.svg")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=ROOT / ".research")
    d = dataset(parser.parse_args().cache)
    charts(d["marks"])
    timeline(d["marks"])
    viewer = ROOT / "explore" / "emblems.html"
    pre, end = '<script type="application/json" id="evidence">', "</script>"
    before, rest = viewer.read_text(encoding="utf-8").split(pre, 1)
    after = rest.split(end, 1)[1]
    js = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    viewer.write_text(before + pre + js + end + after, encoding="utf-8")


if __name__ == "__main__":
    main()
