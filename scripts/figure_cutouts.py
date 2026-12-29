"""Two tests of the cutouts. Run check_cutouts.py first."""
from pathlib import Path
from html import escape
import csv

ink, navy, rust = "#16303c", "#156974", "#ad402b"
shade, pale, ivory = "#adbdbe", "#dce8e6", "#faf8f1"
g = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 692" width="1100" height="692" role="img" aria-labelledby="title desc">',
     '<title id="title">Where do the paper pieces fit?</title>',
     '<desc id="desc">An angle of digits sits above an arch on a pi grid. A different sheet has top and bottom edges which match almost perfectly when folded.</desc>']


def box(x, y, w, h, col):
    g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>')


def word(x, y, s, size=17, col=ink, bold=False, anchor="start"):
    t = escape(s)
    wt = 700 if bold else 400
    g.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Arial, sans-serif" font-size="{size}" fill="{col}" font-weight="{wt}">{t}</text>')


def line(points, col, thick=1, dash="none"):
    p = " ".join(f"{x:.2f},{y:.2f}" for x,y in points)
    g.append(f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{thick}" stroke-dasharray="{dash}"/>')


box(0, 0, 1100, 692, ivory)
box(530, 28, 1, 634, shade)
word(34, 43, "01    Reposition the digits", 23, ink, True)
word(34, 71, "November 2008   /   80 decimal places per line", 16, navy)
word(564, 43, "02    Fold the red sheet", 23, ink, True)
word(564, 71, "December 2010   /   two measured edges", 16, navy)
# An approximate mask in whole/partial group units. Columns are measured
# from the leftmost visible five-digit group at the foot of the arch.
x0, y0, dx, dy = 66, 102, 27, 15
for i in range(33):
    for j in range(13):
        box(x0+j*dx, y0+i*dy, dx-2, dy-2, "#e9e8e2")
for i in range(16):
    for j in range(7, 13 if i < 5 else 9):
        box(x0+j*dx, y0+i*dy, dx-2, dy-2, navy)
rows = [[6],[5,6,7],[4,5,6,7,8],range(4,10),range(3,10),range(3,11),range(3,12),
        [2,3,4,7,8,9,10,11],[2,3,8,9,10,11,12],[1,2,8,9,10,11,12],
        [0,1,2,9,10,11,12],[0,1,10,11,12],[0,1,10,11,12]]
for i, row in enumerate(rows):
    for j in row:
        box(x0+j*dx, y0+(19+i)*dy, dx-2, dy-2, navy)
for i, j, v, end, offset in [(3,9,"96567",437,-8), (23,8,"38543",437,-17), (26,3,"17463",51,-15)]:
    x, y = x0+j*dx, y0+i*dy
    box(x, y, dx-2, dy-2, rust)
    line([(x+12,y+6), (end, y+offset)], rust, 2)
    word(end, y+offset-4, v, 18, rust, True, "start" if end>200 else "middle")
word(80, 215, "Read up 19 rows", 16, ink, True)
word(80, 237, "and right 7 groups", 16, ink, True)
word(80, 259, "from the arch.", 16)
line([(66,381),(66,101),(249,101)], ink, 1.5, "3 4")
line([(240,95),(249,101),(240,107)], ink, 1.5)
word(34, 632, "Each tile holds five digits. The rust tiles are circled", 16)
word(34, 655, "in the scan. Torn and partial groups are schematic.", 16)

a = list(csv.DictReader(open("evidence/paper-fold.csv")))
x = [float(r['x']) for r in a]
top = [float(r["top_px"]) for r in a]
bot = [float(r["bottom_px"]) for r in a]
mid = [float(r["predicted_mid_y_px"]) for r in a]
X = [565+(n-35)*.66 for n in x]
Y = lambda y: 105 + y*.43
line([(u,Y(y)) for u,y in zip(X,top)], rust, 3)
line([(u,Y(y)) for u,y in zip(X,bot)], navy, 3)
line([(u,Y(y)) for u,y in zip(X,mid)], ink, 1.5, "5 5")
word(564, 215, "estimated fold", 15)
word(564, 381, "Top reflected onto bottom", 18, ink, True)
word(564, 403, "The pale meter label makes one edge hard to see.", 16)
Y2 = lambda y: 426 + (y-455)*1.23
line([(u,Y2(y)) for u,y in zip(X,bot)], navy, 5)
# Same-column prediction for clarity. Check script performs full tilted reflection.
line([(u,Y2(2*m-y)) for u,m,y in zip(X,mid,top)], rust, 2.3, "6 4")
line([(565,579),(600,579)], navy, 5)
word(610,584,"bottom",16)
line([(710,579),(750,579)],rust,2.5,"6 4")
word(760,584,"reflected top",16)
word(564, 632, "Measured at 716 columns with tilt correction,", 16)
word(564, 655, "the median vertical discrepancy is 0.61 pixels.", 16)
g.append('</svg>')
Path("figures/cutouts.svg").write_text("\n".join(g)+"\n")
