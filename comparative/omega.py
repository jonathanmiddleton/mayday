"""Measure the underlines in omega.md. PyMuPDF and Pillow, Python 3.10+.

    python3 comparative/omega.py .research/texts/04_may1.pdf .research/offsite/letter06242025/006.JPG

Use the original single-page PDF supplied by Hance and the original JPEG.
Coordinates are relative to the upper left, in points and pixels respectively.
"""
import argparse
from collections import defaultdict
from hashlib import sha256
from itertools import groupby
from pathlib import Path
import re

from PIL import Image
import pymupdf

GRID = "71852580f9d9ee7dbb0fce5dac89bb4fdfac25865407a900aab046f4a7415ea4"
NEW = "b2be145d2b6645c3fc05ab8ec82924f04c39eb710149cac639277f0e1ef4a8cc"


def measure(page, width, drop, verbose=False):
    lines = [d["rect"] for d in page.get_drawings()
             if d["type"] == "s" and d["rect"].height < 0.1 and d["width"] < width]
    used = set()
    counts = defaultdict(int)
    for block in page.get_text("rawdict")["blocks"]:
        for line in block.get("lines", []):
            glyphs = [c for span in line["spans"] for c in span["chars"]]
            words = "".join(g["c"] for g in glyphs)
            marks = []
            for c in glyphs:
                x, y = c["origin"]
                center = (x + c["bbox"][2]) / 2
                indexes = [i for i, r in enumerate(lines)
                           if r.x0 <= center <= r.x1 and 0 < r.y0 - y < drop]
                used.update(indexes)
                marks.append(bool(indexes))
            for m in re.finditer("[A-Za-z]{2,}", words):
                a, b = m.span()
                if not any(marks[a:b]):
                    continue
                kind = "whole" if all(marks[a:b]) else "partial"
                counts[kind] += 1
                if verbose and kind == "partial":
                    x, y = glyphs[a]["origin"]
                    print("partial", round(x, 3), round(y, 3), m[0],
                          "".join(c["c"] for c, flag in zip(glyphs[a:b], marks[a:b]) if flag))
                    print("first three glyphs", [(c["c"], round(c["bbox"][0], 3),
                          round(c["bbox"][2], 3)) for c in glyphs[a:a+3]])
                    print("nearby strokes", [tuple(round(v, 3) for v in r) for r in lines
                                              if abs(x - r.x0) < 2 and 0 < r.y0 - y < drop])
    print("width <", width, "drop <", drop, "strokes", len(lines), "used", len(used),
          "whole runs", counts["whole"], "partial", counts["partial"])


def blue(image, cutoff):
    # On every row of the area containing The unavoidable, take the longest
    # uninterrupted blue run. Report any run longer than one letter.
    pixels = image.convert("RGB").load()
    rows = []
    for y in range(700, 747):
        def marked(x):
            r, _, b = pixels[x, y]
            return r < 160 and b - r > cutoff
        for flag, run in groupby(range(88, 331), key=marked):
            if flag:
                seq = list(run)
                if len(seq) > 24:
                    rows.append((y, seq[0], seq[-1]))
    print("blue - red >", cutoff, "(y, first x, last x)", rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("grid", type=Path)
    ap.add_argument("sheet", type=Path)
    args = ap.parse_args()
    for path, expected in [(args.grid, GRID), (args.sheet, NEW)]:
        if sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Different source file {path}")
    with pymupdf.open(args.grid) as pdf:
        print("PyMuPDF", pymupdf.VersionBind, pdf[0].rect)
        for width, drop in [(0.85, 1.65), (0.6, 1.4), (0.95, 2.0)]:
            measure(pdf[0], width, drop, verbose=True)
    with Image.open(args.sheet) as image:
        print(image.size)
        for cutoff in (40, 80, 120):
            blue(image, cutoff)


if __name__ == "__main__":
    main()
