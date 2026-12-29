"""Compare the October 2000 chart with two COMPTEL histograms.

Python 3.10+, standard library only. See enclosures.md for sources, scales,
and how to check the readings. Integers below are approximate pixel rows,
top down. They are my readings of the steps, not original photon counts.
"""
import argparse
from math import sqrt
from pathlib import Path
from statistics import fmean

ENERGY = range(740, 1881, 20)

# Hance, letters102000, letter 3, whole 600 x 554 JPEG.
LETTER = (
    212, 208, 214, 164, 226, 144, 194, 182, 187, 180,
    226, 158, 192, 170, 166, 186, 169, 133, 108,  77,
     62,  88, 112,  86, 147, 196, 202, 194, 206, 174,
    132, 198, 245, 129, 186, 184, 169, 190, 234, 188,
    212, 176, 199, 200, 172, 200, 166, 160, 201, 174,
    202, 166, 205, 163, 204, 172, 223, 230,
)

# Diehl and Timmes (1998), p. 647, Fig. 7, phases 1–5.
# The 3228 x 1804 bitmap at the upper left, without the caption.
ALL_FIVE = (
    1168, 1142, 1182,  890, 1254,  766, 1062,  988, 1022,  984,
    1250,  850, 1044,  924,  895, 1018,  914,  702,  556,  371,
     288,  436,  574,  423,  782, 1072, 1104, 1060, 1128,  942,
     690, 1078, 1356,  676, 1008, 1003,  910, 1034, 1295, 1026,
    1160,  952, 1086, 1090,  930, 1094,  892,  855, 1094,  936,
    1104,  894, 1117,  871, 1108,  923, 1222, 1262,
)

# Iyudin et al. (1997), p. 40, Fig. 6, phases 3–5.
# Pixel rows start at y = 1027 of the 4800 x 6632 scanned page.
LAST_THREE = (
    604, 570, 664, 516, 612, 436, 678, 532, 646, 568,
    624, 464, 656, 594, 492, 547, 422, 378, 321, 274,
    316, 419, 350, 416, 610, 596, 646, 684, 605, 552,
    451, 596, 770, 428, 584, 540, 648, 602, 651, 570,
    566, 513, 475, 468, 592, 534, 572, 390, 730, 526,
    534, 500, 651, 638, 686, 520, 718, 704,
)


def counts(rows, left, right, scale):
    # Straight line through the two estimates of y(0) at 720 and 1900 keV.
    return [(left + (right - left) * (e - 720) / 1180 - y) / scale
            for e, y in zip(ENERGY, rows, strict=True)]


def describe(a, b):
    center_a, center_b = fmean(a), fmean(b)
    dx, dy = [x - center_a for x in a], [y - center_b for y in b]
    dot = sum(x * y for x, y in zip(dx, dy, strict=True))
    corr = dot / sqrt(sum(x*x for x in dx) * sum(y*y for y in dy))
    diff = [abs(x - y) for x, y in zip(a, b, strict=True)]
    return f"{len(a):2}   {corr:+.5f}   {fmean(diff):6.2f}  {max(diff):6.2f}"


def draw(path, mail, five, three):
    """The charts show the read-off steps with and without the full exposure."""
    ink, muted = "#18293b", "#465a69"
    blue, red, ochre = "#126486", "#ac3d10", "#777140"
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="616" '
        'viewBox="0 0 1060 616" role="img" aria-labelledby="cas-title cas-desc">',
        '<title id="cas-title">Matching the October 2000 chart to Cassiopeia A</title>',
        '<desc id="cas-desc">All 58 points closely follow the five-phase spectrum, '
        'even outside the shaded region. The last three phases alone fit much worse, '
        'especially near 1700 keV.</desc>',
        '<rect width="1060" height="616" fill="white"/>',
        '<g font-family="Arial, Helvetica, sans-serif">',
    ]

    def label(x, y, size, txt, color=ink, bold=False, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                   f'font-weight="{700 if bold else 400}" text-anchor="{anchor}">{txt}</text>')

    def x(e):
        return round(75 + (e - 730) * 960 / 1160, 1)

    label(26, 36, 26, "The same 58 steps in two different publications", bold=True)
    label(26, 64, 16, "Circles show the October 2000 enclosure. Lines show two COMPTEL spectra of Cassiopeia A.", muted)
    for idx, (series, color, labeltext) in enumerate([
            (five, blue, "All five observing phases"),
            (three, ochre, "Only phases 3, 4 and 5")]):
        y0 = 244 + 227 * idx

        def y(v):
            return round(y0 - 0.51 * v, 1)

        out.append(f'<rect x="{x(990)}" y="{y(240)}" width="{x(1310)-x(990):.1f}" '
                   'height="168.3" fill="#f2eee6"/>')
        label(75, y0-137, 19, labeltext, color, True)
        label(1035, y0-137, 16, "Mean absolute difference  "
              f"{fmean(abs(a-b) for a, b in zip(series, mail)):.1f} counts",
              ink, False, "end")
        for tick in (0, 100, 200, -50):
            out.append(f'<path d="M75 {y(tick)}h960" stroke="'
                       f'{"#95a9b2" if tick == 0 else "#d9e1e3"}" stroke-width="1"/>')
            label(61, y(tick)+5, 14, str(tick), muted, anchor="end")
        coords = [f"{x(e+i)},{y(v)}" for e, v in zip(ENERGY, series) for i in (-10, 10)]
        out.append(f'<polyline points="{" ".join(coords)}" fill="none" '
                   f'stroke="{color}" stroke-width="2.1"/>')
        for e, v in zip(ENERGY, mail):
            out.append(f'<circle cx="{x(e)}" cy="{y(v)}" r="3.6" fill="white" '
                       f'stroke="{red}" stroke-width="2"/>')
    for e in range(800, 1801, 100):
        label(x(e), 540, 14, f"{e:,}", muted, anchor="middle")
    label(555, 566, 16, "Energy (keV)", bold=True, anchor="middle")
    label(26, 598, 15, "Vertical scales show counts per bin. For a second check, omit the 16 points between 1,000 and 1,300 keV inclusive.", muted)
    out.append("</g></svg>")
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", type=Path, help="Also write an SVG to this path")
    args = parser.parse_args()
    mail = counts(LETTER, 200, 202, 0.624)
    five = counts(ALL_FIVE, 1093, 1092, 3.64)
    three = counts(LAST_THREE, 619, 613, 3.07)
    if args.plot:
        draw(args.plot, mail, five, three)
    print("keV  Letter    I–V   III–V")
    for e, x, y, z in zip(ENERGY, mail, five, three, strict=True):
        print(f"{e:4} {x:6.1f}  {y:6.1f}  {z:6.1f}")

    print("\nComparison with letter     n    Pearson r  mean|d|  max|d|")
    for label, ref in (("I–V", five), ("III–V", three)):
        for name, low, high in (("all", 0, 0), ("omit middle", 1000, 1300)):
            keep = [i for i, e in enumerate(ENERGY) if not low <= e <= high]
            print(f"{label + ' ' + name:26}",
                  describe([mail[i] for i in keep], [ref[i] for i in keep]))
    print(f"{'I–V shifted by −20 keV':26}", describe(mail[1:], five[:-1]))
    print(f"{'I–V shifted by +20 keV':26}", describe(mail[:-1], five[1:]))


if __name__ == "__main__":
    main()
