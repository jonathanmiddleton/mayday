"""Project the 2008 print into the 2024 photograph. Python 3.10+, Pillow, NumPy.

    python3 comparative/glass.py 08-may1_2.jpg mm007.JPG
    python3 comparative/glass.py 08-may1_2.jpg mm007.JPG --diagram glass.svg

The drawing is a schematic. No source images are embedded. Coordinates are
zero-based pixels from the top left and reflect the archive's particular scans.
"""
import argparse
from hashlib import sha256
from itertools import product
from pathlib import Path

import numpy as np
from PIL import Image

AD = "10ae98a0329510a1e774e89977e9fcf863ece90b2c25f07da787732c3450e40d"
PHOTO = "8c9e611f18b3c9d37207b7f2f3fe3454d9ed6e37a83d4b13480e998b4b347e23"
# Outer ink frame of the art (inside the dates, verses and margins).
PAPER = np.array([[39.5, 207.5], [1155.5, 207.5], [1155.5, 1697.5], [39.5, 1697.5]])
PRINT = np.array([[191, 186], [454, 191], [455, 557], [181, 556]], dtype=float)
# Independent visual estimates, not used in the fit.
CHECKS = {"A": ((427, 681), (281, 303)), "E": ((321, 1124), (254, 410)),
          "L": ((897, 1531), (393, 515)), "center": ((599, 953), (322, 369)),
          "inset NW": ((717, 1086), (350, 402)), "inset SW": ((717, 1366), (350, 472))}


def projection(source, target):
    """Linear equations for a projective transform, fixing bottom right to 1."""
    rows = []
    for (x, y), (u, v) in zip(source, target):
        rows.extend(((x, y, 1, 0, 0, 0, -x*u, -y*u),
                     (0, 0, 0, x, y, 1, -x*v, -y*v)))
    return np.append(np.linalg.solve(rows, target.ravel()), 1).reshape(3, 3)


def project(h, points):
    points = np.asarray(points).reshape(-1, 2)
    out = np.column_stack((points, np.ones(len(points)))) @ h.T
    return out[:, :2] / out[:, 2, None]


def runs(row, bridge=0):
    series = []
    for j in np.flatnonzero(row):
        if not series or j - series[-1][1] > bridge + 1:
            series.append([int(j), int(j)])
        else:
            series[-1][1] = int(j)
    return series


def get_scan(path, checksum):
    if sha256(path.read_bytes()).hexdigest() != checksum:
        raise ValueError(f"Different scan: {path}")
    return np.array(Image.open(path).convert("L"))


def measure(src, pic):
    mat = projection(PAPER, PRINT)
    for label, (xy, target) in CHECKS.items():
        point = project(mat, [xy])[0]
        print(f"{label:10} projected {point.round(1)}, observed {target},",
              f"error {np.linalg.norm(point - target):.2f} px")
    # Ignore borders. A vertical gap of at least one blank row separates lines.
    block = src[1094:1358, 725:997] < 120
    lines = [(a + 1094, b + 1094) for a, b in runs(block.any(axis=1))]
    if len(lines) != 14:
        raise ValueError("Check line segmentation")
    a, b = lines[6]
    spans = [(x + 725, y + 725) for x, y in
             runs((src[a:b+1, 725:997] < 120).any(axis=0), 3)]
    print("Line 7 of", len(lines), (a, b), spans)
    for label, (x, y) in zip(("Jams", "&", "Jellies"), spans[2:5]):
        corners = [[x, a], [y, a], [y, b], [x, b]]
        print(label, project(mat, corners).round(1).tolist())
    # Compare the whole box for the three elements to perturbed frames.
    u, v = spans[2][0], spans[4][1]
    box = [[u, a], [v, a], [v, b], [u, b]]
    base = project(mat, box)
    trial = np.array([project(projection(PAPER, PRINT + np.reshape(e, (4, 2))), box)
                      for e in product((-2, 2), repeat=8)])
    print("Largest absolute shift in x and y across 256 corner choices",
          np.abs(trial - base).max(axis=(0, 1)).round(2))
    # Brightest panes. Use multiple rows to reduce the effect of the print.
    for lo, hi in [(401, 456), (399, 487)]:
        avg = pic[lo:hi].mean(axis=0)
        for threshold in (190, 200):
            bands = [(x + 352, y + 352) for x, y in runs(avg[352:440] > threshold, 2)
                     if y - x >= 5]
            print("rows", lo, hi - 1, "mean >", threshold, bands)
    return mat, lines, spans


def diagram(path, mat, lines, spans):
    """Show relative positions rather than rendering a supposed recovered text."""
    items = ['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="526" '
             'viewBox="0 0 960 526" role="img" aria-labelledby="t d">',
             '<title id="t">Where the window crosses the bank notice</title>',
             '<desc id="d">A schematic of the framed advertisement and an enlargement '
             'of fourteen lines. Two bright panes overlap most of the invitation, '
             'including the end of Jams and the word Jellies.</desc>',
             '<rect width="960" height="526" rx="14" fill="#f7f5ed"/>',
             '<g font-family="DejaVu Sans, Arial, sans-serif" fill="#172c38">']

    def label(x, y, text, size=15, rest=""):
        items.append(f'<text x="{x}" y="{y}" font-size="{size}" {rest}>{text}</text>')

    def rect(x, y, w, h, attrs):
        items.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" '
                     f'height="{h:.2f}" {attrs}/>')

    label(28, 38, "The frame in 2024", 21, 'font-weight="bold"')
    label(386, 38, "The 2008 invitation in the lower right", 21, 'font-weight="bold"')
    label(28, 63, "Positions in the photograph")
    label(386, 63, "The seventh line is marked in rust.")
    # Left side uses the original pixel scale. Right side enlarges roughly 5x.
    pts = " ".join(f"{x-147},{y-96}" for x, y in PRINT)
    items.append(f'<polygon points="{pts}" stroke="#263a46" stroke-width="2" fill="#fffefa"/>')
    label(180, 116, "Luther", 14, 'text-anchor="middle"')
    label(174, 450, "Calvin", 14, 'text-anchor="middle"')
    rect(203, 306, 69, 71, 'stroke="#b05031" stroke-width="2" fill="#f9e3d5"')
    for k, (_, (x, y)) in CHECKS.items():
        if k.startswith("inset"):
            continue
        items.append(f'<circle cx="{x-147}" cy="{y-96}" r="12" fill="#334d57"/>')
        label(x-147, y-91, k if len(k) == 1 else "+", 15, 'fill="white" text-anchor="middle"')
    for x in (214, 296):
        items.append(f'<path d="M{x} 137 L{x-12} 238" fill="none" stroke="#dddace"/>')
    for x in (120, 225):
        items.append(f'<path d="M{x} 276 h-35" stroke="#c9ccd1"/>')
    for x, w in [(371, 28), (405, 29)]:
        rect(x-147, 301, w, 92, 'fill="#79c7d9" fill-opacity=".6"')
    items.append('<path d="M274 305 L379 91 M274 378 L379 461" '
                 'stroke="#986d5d" stroke-dasharray="5 5" fill="none"/>')
    rect(382, 89, 540, 374, 'fill="#fffefa" stroke="#b05031" stroke-width="1.5"')

    def zx(t):
        return 382 + (t - 349.5) * 7.65

    def zy(t):
        return 89 + (t - 402.1) * 5.3

    for x, w in [(371, 28), (405, 29)]:
        rect(zx(x), 89, min(w*7.65, 922-zx(x)), 374, 'fill="#b7e3eb"')
    for x in (420, 445, 470):
        rect(382, zy(x), 540, 4, 'fill="#7bb2bf" fill-opacity=".65"')
    for i, (a, b) in enumerate(lines):
        y = zy(project(mat, [[843, (a+b)*0.5]])[0, 1])
        label(371, round(y + 4, 2), str(i+1), 12, 'text-anchor="end"')
        if i != 6:
            rect(403, y-3.3, 492 if i != 13 else 412, 6.6, 'fill="#5e737b" opacity=".6" rx="3"')
        else:
            for (u, v), word in zip(spans[2:5], ("Jams", "&amp;", "Jellies")):
                left, right = project(mat, [[u, a], [v, b]])[:, 0]
                width = zx(right) - zx(left)
                label(f"{zx(left):.2f}", round(y + 6, 2), word, 17,
                      f'font-weight="bold" textLength="{width:.2f}" '
                      'lengthAdjust="spacingAndGlyphs" fill="#922f13"')
    label(28, 502, "Schematic only. Blue marks the broad reflected panes. Gray bars stand for other lines of print.", 15)
    items.append("</g></svg>")
    path.write_text("\n".join(items) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ad", type=Path)
    parser.add_argument("photo", type=Path)
    parser.add_argument("--diagram", type=Path)
    args = parser.parse_args()
    results = measure(get_scan(args.ad, AD), get_scan(args.photo, PHOTO))
    if args.diagram:
        diagram(args.diagram, *results)
