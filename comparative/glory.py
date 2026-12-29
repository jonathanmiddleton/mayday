"""Compare lines of Romans 8 on the May 1996 notice. See glory.md.

No files written or downloaded. Python 3.10+. Optional --tov1 needs PyMuPDF.
Optional --gif needs Pillow, NumPy and OpenCV. Units in the two sources differ.
"""
import argparse
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import re

# Measured in the reset Tibetan Old Version, printed page 856. Verse numbers
# included. A Tibetan syllable here is a nonempty group between separators.
WIDTH = dict(enumerate([309.6, 262.3, 399.2, 412.5, 255.7, 359.4, 260.8,
                        153.4, 507.0, 464.6, 450.0, 341.4, 441.1, 206.9], 18))
SYLLABLES = dict(enumerate([20, 17, 27, 29, 19, 28, 24, 13, 36, 31, 30, 24, 28, 16], 18))
PDF_SHA = "6be46dd9891e39041bae75c11cfbf7fb3f3b93e76928f18cbf0d3e8cdd8e8c62"
GIF_SHA = "6caa6817af40c8c99a91da61db40f880742b7a3abef9663374a77b580cd77a2d"


def check_pdf(path):
    import pymupdf
    data = path.read_bytes()
    if sha256(data).hexdigest() != PDF_SHA:
        raise ValueError("Different TOV1. See glory.md for the PDF used here.")
    with pymupdf.open(stream=data, filetype="pdf") as doc:
        blocks = doc[864].get_text("rawdict")["blocks"]
    group = defaultdict(list)
    verse = None
    for b in blocks:
        for line in b.get("lines", []):
            # First column, except for the running header.
            if line["bbox"][0] > 246 or line["bbox"][1] < 31:
                continue
            for span in line["spans"]:
                s = "".join(c["c"] for c in span["chars"])
                if re.fullmatch("[༠-༩]+", s):
                    verse = int("".join(str(ord(d) - ord("༠")) for d in s))
                if verse in WIDTH:
                    group[verse].extend(span["chars"])
    for v in WIDTH:
        s = "".join(c["c"] for c in group[v])
        count = len([a for a in re.split("[་།༎]+", s) if a])
        width = sum(c["bbox"][2] - c["bbox"][0] for c in group[v])
        print(v, count, round(width, 1))
        if count != SYLLABLES[v] or abs(width - WIDTH[v]) > 0.15:
            raise ValueError(f"Check verse {v} with this version of PyMuPDF")


def span(start, stop, amounts=WIDTH):
    return sum(amounts[n] for n in range(start, stop))


def geometry():
    # Each marker by eye. The first three are starts of numbers, the fourth
    # is a text end. Use the entire shift, including partial lines.
    positions = (("27", 868, 0), ("29", 873, 6), ("30?", 927, 8), ("end", 875, 11))
    for w in (230, 260, 300):
        print(f"Column width {w} px")
        def u(i):
            return positions[i][1] + w * positions[i][2]
        for j, (a, b) in enumerate(((27, 29), (29, 30), (30, 31))):
            length = u(j + 1) - u(j)
            print(positions[j][0], "to", positions[j + 1][0], "syllables/line",
                  round(span(a, b, SYLLABLES) * w / length, 2), "px/point",
                  round(length / span(a, b), 2))
        scale = (u(1) - u(0)) / span(27, 29)
        for verse, rows in ((28, 3), (30, 8), (31, 11)):
            x = positions[0][1] + scale * span(27, verse) - rows * w
            print(verse if verse < 31 else "end of 30", "estimated x", round(x, 1),
                  "on line", rows)
        print("If read as 22 to 30 instead of 29 to 30, syllables/line",
              round(span(22, 30, SYLLABLES) * w / (u(2) - u(1)), 2))
        # Even if the 30 label is uncertain, try fitting 22 through 30
        # all the way down to the next unambiguous 31. Count the gap too.
        print("Minimum if 22 to 31, including blank lines",
              round(span(22, 31, SYLLABLES) * w / (11 * w + 832 - 873), 2))
        print("31 to 32 observed", round(SYLLABLES[31] * w / (w + 979 - 832), 2))


def strips(path):
    import cv2
    import numpy as np
    from PIL import Image
    if sha256(path.read_bytes()).hexdigest() != GIF_SHA:
        raise ValueError("Use the original 1031 by 1510 GIF.")
    with Image.open(path) as im:
        background = (np.array(im.convert("L")) == 239).astype(np.float32)
    # Use material adjacent to the box. The extreme right of the GIF is
    # covered by the vertical Mao quotation. Keep the same width throughout.
    sources = [(895, 802), (940, 1210), (794, 1187)]
    for sigma in (0.75, 1, 1.25):
        g = cv2.GaussianBlur(background, (7, 7), sigma)
        windows = [g[y - 3:y + 22, x:x + 64] for x, y in sources]
        for left in (925, 927, 929):
            table = []
            for y in range(786, 1075, 24):
                sample = g[y - 9:y + 10, left:951]
                scores = [float(cv2.matchTemplate(patch, sample, cv2.TM_CCOEFF_NORMED).max())
                          for patch in windows]
                table.append((y, scores))
            # y=810 is part of the first template itself. Exclude that row.
            winners = [max((s[k], y) for y, s in table if y != 810) for k in range(3)]
            print("sigma", sigma, "x", left, "best y", [t[1] for t in winners])
            if sigma == 1 and left == 929:
                print("y, best fit to 27, 31, possible heading (asterisk includes self)")
                for y, scores in table:
                    print(y, *[f"{s:.3f}" for s in scores], "*" if y == 810 else "")
                # Specificity check. Use the starts of the other exposed
                # lines on this side of the page as distractors.
                print("Alternative centers at x=795, best y, r, and r at 906")
                for center in (810, 834, 858, 954, 978, 1074, 1245):
                    alt = g[center - 12:center + 13, 795:859]
                    other = {y: float(cv2.matchTemplate(
                        alt, g[y - 9:y + 10, left:951], cv2.TM_CCOEFF_NORMED).max())
                             for y, scores in table if y != 810}
                    winner = max(other, key=other.get)
                    print(center, winner, round(other[winner], 3), round(other[906], 3))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gif", type=Path)
    parser.add_argument("--tov1", type=Path)
    args = parser.parse_args()
    if args.tov1:
        check_pdf(args.tov1)
    geometry()
    if args.gif:
        strips(args.gif)
