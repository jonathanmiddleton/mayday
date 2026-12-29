"""Cross-check the printed hands in cards.md, Python 3.10+.

By default use the already transcribed dates and the cast at d3a3a8e.
For the optional image comparison use --scan CACHE, with originals in the
same layout as score.py --cache, including the 38 sheets outside the main
series. Requires NumPy, Pillow, PyMuPDF and OpenCV. No network requests.
"""
import argparse
from pathlib import Path
from urllib.parse import unquote, urlsplit

from actors import CAST, FIELDS, get_cast, labels
from returns import INDEX, ledger, links
from score import read_tsv

HANDS = {70, 71, 74, 79, 87}  # Read by eye. Does not include 115.10 or 56.
BEFORE = 115


def compare(path):
    dates, data = ledger()
    edges = links(data)
    cast = labels(get_cast(path), FIELDS)

    def citing(target):
        return {i for i, to in edges if to == target and i < BEFORE}

    area = {i for i in dates if any("Deep Ellum" in s for s in cast[i])}
    both = citing(25) & citing(40)
    print("Earlier notices with dates for May 1989 and May 1992:", sorted(both))
    print("Also Deep Ellum:", sorted(both & area))
    print("Deep Ellum anywhere in cast:", sorted(area))
    print("Earlier notices with May 1992 and printed ranks AAQ88:", sorted(citing(40) & HANDS))
    print("Both dates and ranks:", sorted(both & HANDS))
    print("Both dates and May 2008:", sorted(both & citing(84)))
    print("All main notices referring back to May 2006:", sorted(i for i, j in edges if j == 79))
    print("All May 1992 pointers prior to 115, check each image for the level")
    for r in data:
        if r["candidate"] == "40" and int(r["entry"]) in citing(40):
            print(r["entry"], r["part"], r["locator"], r["source"])


def gray(folder, row):
    import numpy as np
    from PIL import Image

    path = folder / unquote(urlsplit(row["link"]).path).removeprefix("/mayday/")
    if path.suffix.lower() == ".pdf":
        import pymupdf
        with pymupdf.open(path) as doc:
            raw = doc[int(row["part"])-1].get_pixmap(dpi=200)
            im = Image.frombytes("RGB", (raw.width, raw.height), raw.samples)
    else:
        with Image.open(path) as file:
            im = file.convert("RGB")
    return np.asarray(im.convert("L"))


def locate(cv, im, templates):
    h, w = im.shape
    best = (0, 0, 0, 0, 0)
    for i in range(65):
        width = round(64 * 2**(i/16))
        if width > w:
            break
        factor = 57/width
        a = cv.resize(im, (round(w*57/width), round(h*57/width)), interpolation=cv.INTER_AREA)
        for template in templates:
            if template.shape[0] > a.shape[0]:
                continue
            corr = cv.matchTemplate(a, template, cv.TM_CCOEFF_NORMED)
            _, value, _, (x, y) = cv.minMaxLoc(corr)
            best = max(best, (value, round(x/factor), round(y/factor),
                              width, round(template.shape[0]/factor)))
    return best


def scan(folder):
    import cv2 as cv

    cv.setNumThreads(1)
    rows = {r["entry"]+"."+r["part"]: r for r in read_tsv(INDEX)}
    ranks = gray(folder, rows["70.1"])[1320:1379, 208:485]
    templates = [cv.resize(ranks, (57, h), interpolation=cv.INTER_AREA) for h in (7, 8, 10, 12)]
    results = [(locate(cv, gray(folder, r), templates), key) for key, r in rows.items()]
    print(len(results), "sheets, best upright fits. Widths and positions are approximate.")
    print("Sheet   r        x     y   width height")
    for (r, x, y, w, h), key in sorted(results, reverse=True):
        print(f"{key:<7} {r:.4f} {x:5} {y:5} {w:5} {h:5}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cast", type=Path, default=CAST)
    parser.add_argument("--scan", type=Path, metavar="CACHE")
    args = parser.parse_args()
    compare(args.cast)
    if args.scan:
        scan(args.scan)
