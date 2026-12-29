"""Check three names on the April 30, 2004 grid. Python 3.10+. See triangle.md.

No dependencies for counts or diagram. --pdf additionally checks the text and
locations in the newspaper PDF with PyMuPDF. The PDF uses several custom fonts.
"""

import argparse
import hashlib
from itertools import combinations, product
from math import comb, hypot
from pathlib import Path

from actors import CAST, get_cast, labels
from score import HERE, read_tsv

# Row, column, one-based, top left. Include both portions of split group names.
AT = {
    "Midget Tag Team": [(1, 5), (5, 5)],
    "Little Orphan Children": [(2, 6), (11, 1), (9, 3)],
    "Gustaf Karlsson Horn": [(3, 1)],
    "Olof Petersson": [(3, 2)],
    "Mistah Kurtz": [(5, 1)],
    "Orphanage": [(5, 1), (10, 2)],
    "Bradwardine": [(5, 2)],
    "Increase Mather": [(6, 6)],
    "Alberich": [(7, 1)],
    "Owsley": [(7, 2)],
    "Chemnitz": [(7, 3)],
    "Fabius Cunctator": [(7, 5)],
    "Eutychus": [(7, 5)],
    "Ireton": [(7, 6)],
    "de Moivre": [(7, 7)],
    "Winthrop": [(7, 7), (8, 3)],
    "Endecott": [(8, 7)],
    "Asylum Choir": [(9, 2), (12, 5)],
    "Captain Morgan": [(9, 7)],
    "Truman Wetmore": [(10, 5)],
    "Melanchthon": [(10, 7)],
    "Loyal Order": [(12, 1), (11, 6)],
    "Jenny Geddes": [(11, 6)],
    "Ridley": [(12, 5)],
    "Latimer": [(12, 5)],
}
GROUPS = {"Orphanage", "Loyal Order", "Little Orphan Children", "Asylum Choir", "Midget Tag Team"}
C, I, J = [AT[name][0] for name in ("Chemnitz", "Ireton", "Jenny Geddes")]
GRID = set(product(range(1, 13), range(1, 8)))
# Approximate grid edges in PDF points from top left. The centre cross is heavier.
X = [68, 171.4, 276.8, 378.7, 484, 588.6, 692.2, 793.1]
Y = [184.9, 268, 350.3, 432.6, 514, 597.3, 679.1, 760.9, 843.7, 925.4, 1006.9, 1088.7, 1171.5]


def centre(rc):
    r, c = rc
    return (X[c-1] + X[c]) / 2, (Y[r-1] + Y[r]) / 2


def check_pdf(path):
    import pymupdf
    if hashlib.sha256(path.read_bytes()).hexdigest() != (
            "71852580f9d9ee7dbb0fce5dac89bb4fdfac25865407a900aab046f4a7415ea4"):
        raise ValueError("Use texts/04_may1.pdf from the Hance site")
    with pymupdf.open(path) as pdf:
        page = pdf[0]
        hits = {C: "Chemnitz", I: "triangulate", J: "Geddes",
                (6, 3): "propaedeutic", (11, 3): "Doubting Castle"}
        for (r, c), word in hits.items():
            box = pymupdf.Rect(X[c-1], Y[r-1], X[c], Y[r])
            text = " ".join(page.get_text(clip=box).split())
            if word not in text:
                raise ValueError(f"Inspect {r},{c} for {word} in the original")
            print((r, c), text)


def matching(points, shape=(3, 4)):
    """Return unordered sets of three points and their unique right angle.

    In the unrestricted case allow any positive integral leg lengths. Always
    take one horizontal and one vertical leg. Each group of three is counted once.
    """
    out = {}
    for r, c in points:
        for col in range(1, 8):
            if col == c or (r, col) not in points:
                continue
            for row in range(1, 13):
                if row == r or (row, c) not in points:
                    continue
                if shape and tuple(sorted((abs(row-r), abs(col-c)))) != shape:
                    continue
                out[frozenset(((r, c), (r, col), (row, c)))] = (r, c)
    return out


def check_counts(a):
    if set(AT) != a[71] - {"Matthias"}:
        raise ValueError("Account for the footer and check the 25 names")
    cells = {rc for where in AT.values() for rc in where}
    assert cells <= GRID
    only = set(AT) - GROUPS
    people = {rc for name in only for rc in AT[name]}
    tri = matching(GRID)
    assert tri[frozenset([C, I, J])] == I
    for key, data in (("all", GRID), ("action", cells), ("personal", people)):
        turns = matching(data, None)
        keep = matching(data)
        big = matching(data, (6, 8))
        print(key, len(data), "cells,", comb(len(data), 3), "triples,",
              len(turns), "turns,", len(keep), "3x4,", len(big), "6x8")
        print("3x4 with right angle at Ireton", sorted(sorted(t) for t, v in keep.items() if v == I))
    # A triple of labels may have multiple placements. Count it at most once.
    matches = set()
    for names in combinations(AT, 3):
        if any(frozenset(pts) in tri for pts in product(*(AT[n] for n in names))):
            matches.add(frozenset(names))
    for key, data in (("action", set(AT)), ("personal", only)):
        want = [t for t in matches if t <= data]
        print(key, len(data), "labels,", len(want), "of", comb(len(data), 3))
        print("Complete Chemnitz + Ireton with",
              sorted(n for n in data if frozenset([n, "Chemnitz", "Ireton"]) in matches))
        print("Matches", sorted(sorted(t) for t in want))
    refs = {int(r["entry"]) for r in read_tsv(HERE / "references.tsv")
            if r["candidate"] == "71" and r["role"] != "E"}
    after = {i: a[i] & AT.keys() for i in a if i > 71}
    for key, data in (("action", set(AT)), ("personal", only)):
        eligible = {i: names & data for i, names in after.items() if len(names & data) >= 3}
        yes = [i for i, group in eligible.items() if any(t <= group for t in matches)]
        print(key, "later eligible", len(eligible), "hits", yes)
        for i in yes:
            print(i, sorted(sorted(t) for t in matches if t <= eligible[i]))
        for i in sorted(refs | {69}):
            common = a[i] & data
            print(i, len(common), "shared,", sum(t <= common for t in matches), "triples")
    for u, v in ((C, I), (I, J), (J, C)):
        x, y = centre(u)
        xx, yy = centre(v)
        print(u, v, f"{hypot(x-xx, y-yy):.3f} pt")


def draw(path):
    """Mark the measured grid. Symbols are explanatory additions, not a facsimile."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="858" '
           'viewBox="0 0 1080 858" role="img" aria-labelledby="t d">',
           '<title id="t">Three names in the 2004 grid</title>',
           '<desc id="d">From Chemnitz at row 7 column 3, go three columns right to Ireton, '
           'then four rows down to Jenny Geddes. The cells are wider than they are tall. '
           'Bunyan appears below Chemnitz on the same row as Geddes.</desc>',
           '<rect width="1080" height="858" fill="#fafaf6"/>',
           '<g font-family="Helvetica, Arial, sans-serif" fill="#202f3c">']
    add = out.append
    blue, green, red, muted = "#21549c", "#126453", "#ae4024", "#526176"
    x0, y0, scale = 64, 139, 0.65

    def loc(x, y):
        return x0 + (x - X[0]) * scale, y0 + (y - Y[0]) * scale

    def pos(rc):
        return loc(*centre(rc))

    def txt(x, y, s, size=19, bold=400, fill="#202f3c", anchor="start"):
        add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{bold}" '
            f'fill="{fill}" text-anchor="{anchor}">{s}</text>')

    def line(x, y, xx, yy, ink, width, dash="none"):
        add(f'<path d="M{x:.1f},{y:.1f} L{xx:.1f},{yy:.1f}" fill="none" '
            f'stroke="{ink}" stroke-width="{width}" stroke-dasharray="{dash}"/>')

    def dot(x, y, size, color):
        add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size}" fill="{color}"/>')

    txt(37, 50, "Three names in the May 2004 grid", 34, 700)
    txt(38, 84, "The June 2025 notice names all three. It locates Chemnitz by cell.", 22)
    cells = {p for ps in AT.values() for p in ps}
    for r, c in sorted(GRID):
        x, y = loc(X[c-1], Y[r-1])
        u, v = loc(X[c], Y[r])
        bg = "#dbe4ea" if 4 in (c, r) else "white"
        if (r, c) in [(6, 3), (11, 3)]:
            bg = "#d3eee2"
        add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{u-x:.1f}" height="{v-y:.1f}" '
            f'fill="{bg}" stroke="#a7b5c0" stroke-width="1"/>')
        if r == 1:
            txt((x+u)/2, y-11, str(c), 19, 600, muted, "middle")
        if c == 1:
            txt(x-23, (y+v)/2+7, str(r), 19, 600, muted, "middle")
        if (r, c) in cells and (r, c) not in (C, I, J):
            dot((x+u)/2, (y+v)/2, 6, "#798e9a")
    x, y = pos(C)
    u, v = pos(J)
    line(x, y, u, y, blue, 4)
    line(u, y, u, v, blue, 4)
    line(x, y, u, v, red, 3, "8 7")
    txt((x+u)/2, y-12, "3 columns", 19, 700, blue, "middle")
    txt(u+9, (y+v)/2-9, "4 rows", 19, 700, blue)
    for cell, label, ink in ((C, "C", blue), (I, "I", blue), (J, "G", blue),
                              ((6, 3), "Ω", green), ((11, 3), "B", green)):
        xx, yy = pos(cell)
        dot(xx, yy, 18, ink)
        txt(xx, yy+7, label, 20, 700, "white", "middle")
    line(567, 134, 567, 782, "#c9d3d7", 1)
    txt(600, 157, "Named on page 6", 24, 700, blue)
    info = [
        ("C", "Chemnitz", "7, 3", "Gamma 2 mentions a third level."),
        ("I", "Ireton", "7, 6", "Four anchors. An order to triangulate."),
        ("G", "Jenny Geddes", "11, 6", "Her cargo is the wine of the dead."),
        ("Ω", "One cell up", "6, 3", "The Main Event. Three stars."),
        ("B", "The open corner", "11, 3", "Bunyan on Doubting Castle. Four stars."),
    ]
    for idx, (initial, label, coord, note) in enumerate(info):
        h = 211 + 86*idx + (66 if idx >= 3 else 0)
        color = green if idx >= 3 else blue
        dot(618, h-7, 17, color)
        txt(618, h, initial, 19, 700, "white", "middle")
        txt(652, h, label, 22, 700)
        txt(1020, h, coord, 20, 600, color, "end")
        txt(652, h+32, note, 19)
    txt(600, 479, "Two other cells to check", 24, 700, green)
    line(601, 667, 1030, 667, "#c9d3d7", 1)
    txt(600, 706, "The diagonal measures five grid units.", 21, 700, red)
    txt(600, 741, "On the paper the legs are nearly equal.", 20)
    txt(600, 769, "They measure about 313 and 328 points.", 20)
    dot(69, 822, 6, "#798e9a")
    txt(89, 828, "Other cells with action labels", 18, 400, muted)
    add('<rect x="377" y="814" width="18" height="15" fill="#dbe4ea"/>')
    txt(406, 828, "Map cross", 18, 400, muted)
    txt(600, 828, "Rows down, columns from the left. Lines added.", 18, 400, muted)
    add("</g></svg>")
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cast", type=Path, default=CAST)
    parser.add_argument("--pdf", type=Path, help="Check the original 04_may1.pdf using PyMuPDF")
    parser.add_argument("--svg", type=Path, help="Write the diagram to this file")
    args = parser.parse_args()
    if args.pdf:
        check_pdf(args.pdf)
    check_counts(labels(get_cast(args.cast)))
    if args.svg:
        draw(args.svg)


if __name__ == "__main__":
    main()
