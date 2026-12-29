"""Produce a reverse index and plot from references.tsv. Python 3.10+."""
from collections import defaultdict

from returns import FIRST, SECOND, HERE, direction, ledger, links

PAPER = "#147064"
LABEL = "#2f475f"
LIGHT = "#556a7e"


def reverse(data):
    by_target = defaultdict(lambda: defaultdict(list))
    for r in data:
        if r["role"] != "E" and direction(r) == "earlier":
            by_target[int(r["candidate"])][int(r["entry"])].append(r)
    return by_target


def directory(dates, lookup):
    lines = [
        "# Where does that page return?",
        "",
        "Each row starts at a candidate earlier notice. Follow the numbers on the right "
        "to the later sheets that print its date. Each later notice counts once, even if "
        "two sheets refer to the earlier notice. The links open scans, or PDFs at the "
        "indicated page. For a multi-sheet destination I link the first sheet except for "
        "41, where the advertisement is on the second.",
        "",
        "Bold means an explicit newspaper reference. An asterisk after a link marks an "
        "occasion or date variant. Consult the [ledger](references.tsv) for printed dates, "
        "selectors, unresolved cases and events, and [the study](dates.md) for limits.",
        "",
        "| Earlier notice | Index date | Later notices | Sheets carrying the date |",
        "|---|---|---:|---|",
    ]
    for j, when in dates.items():
        if j not in lookup:
            continue
        sources = lookup[j]
        items = []
        for i in sorted(sources):
            for r in sources[i]:
                label = f"{i}.{r['part']}"
                link = f"[{label}]({r['source']})"
                if r["role"] == "A":
                    link = f"**{link}**"
                items.append(link + ("∗" if r["basis"] != "index" else ""))
        dest = next(iter(sources.values()))[0]["candidate_source"]
        lines.append(f"| [{j}]({dest}) | {when} | {len(sources)} | {' · '.join(items)} |")
    return "\n".join(lines) + "\n"


def chart(dates, lookup):
    shown = FIRST + SECOND + (84,)
    xorder = [i for i in dates if i > FIRST[0]]
    xpos = {i: 173 + k*8 for k, i in enumerate(xorder)}
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1150 545" '
           'width="1150" height="545" role="img" aria-labelledby="t d">',
           '<title id="t">Returns to eleven spring pages</title>',
           '<desc id="d">Five spring notices in 1988–92 attract more references than the '
           'next five. A series of citations to 2008 begins in 2021.</desc>',
           '<rect width="1150" height="545" fill="#fafbf9"/>',
           '<g font-family="Helvetica,Arial,sans-serif" fill="#182d42">']

    def text(x, y, value, size=16, color=LABEL, weight=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
                   f'font-weight="{weight}" text-anchor="{anchor}">{value}</text>')

    def line(x, y, xx, yy, color):
        svg.append(f'<path d="M{x} {y} L{xx} {yy}" stroke="{color}"/>')

    text(28, 40, "When later notices point back to a spring page", 26, "#172f40", 700)
    text(28, 71, "One column per later notice, in index order. Each year label marks that year’s first entry.", 17)
    text(28, 116, "YEAR  ·  ID", 14, LIGHT, 700)
    text(1120, 116, "TOTAL", 14, LIGHT, 700, "end")
    for year in (1989, 1992, 1995, 2000, 2005, 2010, 2015, 2021, 2026):
        i = next(i for i in xorder if dates[i].year == year)
        x = xpos[i]-4
        text(x, 116, year, 15, LIGHT, 500, "middle")
        line(x, 126, x, 467, "#d4dddf")
    for k, j in enumerate(shown):
        y = 143 + 29*k + 11*(k//5)
        text(28, y+5, f"{dates[j].year}   ·   {j}", 17, LABEL, 600)
        text(1120, y+5, len(lookup[j]), 17, LABEL, 600, "end")
        x = xpos.get(j, 165)+4
        line(x, y, max(xpos.values())+4, y, "#dbe1e3")
        for i, records in sorted(lookup[j].items()):
            x = xpos[i]
            paper = any(r["role"] == "A" for r in records)
            if paper:
                svg.append(f'<rect x="{x-2.8}" y="{y-8}" width="5.6" height="16" rx="1.4" fill="{PAPER}"/>')
            else:
                svg.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="{LABEL}"/>')
    for y in (279, 435):
        line(28, y, 1120, y, "#c4d0d2")
    svg.append(f'<rect x="30" y="492" width="6" height="16" rx="1" fill="{PAPER}"/>')
    text(46, 506, "Explicit newspaper reference", 16)
    svg.append(f'<circle cx="302" cy="500" r="3.5" fill="{LABEL}"/>')
    text(315, 506, "Other pointer or label", 16)
    text(1120, 506, "Events and embedded reprints excluded", 16, LIGHT, 400, "end")
    return "\n".join(svg + ["</g>", "</svg>", ""])


if __name__ == "__main__":
    days, rows = ledger()
    lookup = reverse(rows)
    if {(i, j) for j in lookup for i in lookup[j]} != links(rows):
        raise ValueError("Check the reverse index")
    (HERE / "directory.md").write_text(directory(days, lookup), encoding="utf-8")
    (HERE / "returns.svg").write_text(chart(days, lookup), encoding="utf-8")
