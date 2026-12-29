"""Compare the signature drawings. See faces.md and faces-plan.md.

Python 3.10+, OpenCV, NumPy, Pillow, PyMuPDF and SciPy. Uses local files only.
Without --screen, read just the files with boxes in face-boxes.tsv.
"""
import argparse
from collections import Counter
import csv
from hashlib import sha256
import io
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit

import cv2 as cv
import numpy as np
from PIL import Image
import pymupdf
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
CATALOG = HERE.parent / "evidence" / "sources.tsv"
PROBES = ("108.1", "109.1", "110.1", "110.2", "111.1")
CHECKS = (
    ("58.1", "115.6"), ("64.1", "116.9"), ("58.1", "58.1H"),
    ("54.1", "54.1H"), ("52.1", "52.1H"), ("52.1H", "54.1H"),
    ("56.1", "58.1"), ("56.1", "62.1"), ("111.4", "111.1"),
    ("111.4", "110.2"), ("112.3", "111.1"), ("112.3", "111.4"),
)
X, Y = np.meshgrid(np.arange(118), np.arange(71))
CORE = (X >= 30) & (X < 88) & (Y >= 18) & (Y < 62)
RIM = (X <= 24) | (X >= 94) | (Y <= 12) | (Y >= 67)


def table(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def read(cache, url, part, paper=False, expected=None):
    rel = unquote(urlsplit(url).path)
    path = cache / "ext" / "scans" / Path(rel).name if paper else (
        cache / rel.removeprefix("/mayday/"))
    data = path.read_bytes()
    if expected and sha256(data).hexdigest() != expected:
        raise ValueError(f"Different copy of {path.name}")
    if paper:
        with pymupdf.open(stream=data, filetype="pdf") as doc:
            xref = doc[int(part) - 1].get_images()[0][0]
            data = doc.extract_image(xref)["image"]
    elif path.suffix.lower() == ".pdf":
        with pymupdf.open(stream=data, filetype="pdf") as doc:
            pix = doc[int(part) - 1].get_pixmap(dpi=200)
            return np.array(Image.frombytes("RGB", (pix.width, pix.height),
                                            pix.samples).convert("L"))
    with Image.open(io.BytesIO(data)) as src:
        return np.array(src.convert("L" if paper else "RGB").convert("L"))


def boxes(cache):
    frames = {}
    for row in table(HERE / "face-boxes.tsv"):
        if row["x"] == "-":
            continue
        key = row["sheet"]
        img = read(cache, row["source"], row["page"], key.endswith("H"), row["sha256"])
        x, y, w, h = (int(row[j]) for j in ("x", "y", "width", "height"))
        patch = img[y:y + h, x:x + w]
        if patch.shape != (h, w):
            raise ValueError(f"Clipped box on {key}")
        mode = cv.INTER_AREA if w >= 118 else cv.INTER_LINEAR
        frames[key] = cv.resize(patch.astype("float32"), (118, 71), interpolation=mode)
    return frames


def correlation(a, b, region):
    return np.corrcoef(a[region], b[region])[0, 1]


def compare(u, v, sigma):
    a, b = (cv.GaussianBlur(q, (0, 0), sigma) for q in (u, v))

    def warp(p):
        x, y, f, g, r, i = p
        m = np.array([[1 + f/58, r/35, x - f - r],
                      [i/58, 1 + g/35, y - g - i]], "float32")
        return cv.warpAffine(b, m, (118, 71), flags=cv.INTER_LINEAR,
                             borderMode=cv.BORDER_REPLICATE)

    def loss(p):
        return -correlation(a, warp(p), RIM)

    p = minimize(loss, np.zeros(6), bounds=[(-5., 5.)] * 6, method="Powell",
                 options={"xtol": .015, "ftol": .0001}).x
    return (correlation(a, b, RIM), correlation(a, b, CORE),
            -loss(p), correlation(a, warp(p), CORE))


def comparisons(frames):
    older = [k for k in frames if int(k.split(".")[0]) <= 106]
    assert len(older) == 124 and len({k.split(".")[0] for k in older}) == 99
    for i, a in enumerate(PROBES):
        for b in older:
            yield "earlier", a, b
        for b in PROBES[:i]:
            yield "local", a, b
    for a, b in CHECKS:
        yield "check", a, b


def scores(frames, out, sigma, reverse):
    out.writerow(("set", "probe", "other", "outer_raw", "inner_raw", "outer", "inner", "min"))
    hits = Counter()
    for group, a, b in comparisons(frames):
        keys = (b, a) if reverse else (a, b)
        values = compare(frames[keys[0]], frames[keys[1]], sigma)
        weak = min(values[2:])
        out.writerow((group, a, b, *(f"{s:.4f}" for s in values + (weak,))))
        if weak >= .9:
            hits[group, a] += 1
    print("Both >= .9", dict(hits), file=sys.stderr)

def preview(img, width):
    h, w = img.shape
    return cv.resize(img, (width, round(h * width / w)),
                     interpolation=cv.INTER_AREA if w >= width else cv.INTER_LINEAR)


def screen(cache, out):
    """Exploratory search before the face boxes were located. Full sheet per row."""
    index = table(CATALOG)
    r = next(r for r in index if (r["entry"], r["part"]) == ("109", "1"))
    reference = read(cache, r["link"], r["part"])[1041:1114, 644:764]

    def soften(x):
        return cv.GaussianBlur(x.astype("float32"), (0, 0), .90)

    trials = [(w, soften(preview(reference, w))) for w in
              list(range(20, 50, 2)) + list(range(50, 135, 4))]
    out.writerow(("sheet", "maximum", "x", "y", "width"))
    for row in index:
        image = read(cache, row["link"], row["part"])
        z = soften(preview(image, min(500, image.shape[1])))
        best = (-1.,)
        for w, target in trials:
            if z.shape[0] < target.shape[0]:
                continue
            result = cv.matchTemplate(z, target, cv.TM_CCOEFF_NORMED)
            _, v, _, (x, y) = cv.minMaxLoc(result)
            best = max(best, (v, x, y, w))
        v, x, y, w = best
        scale = image.shape[1] / z.shape[1]
        key = row["entry"] + "." + row["part"]
        out.writerow((key, round(v, 5), *(round(i * scale) for i in (x, y, w))))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache", type=Path, default=CATALOG.resolve().parents[1] / ".research")
    ap.add_argument("--screen", action="store_true")
    ap.add_argument("--reverse", action="store_true")
    ap.add_argument("--sigma", type=float, default=1.5)
    opts = ap.parse_args()
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    if opts.screen:
        screen(opts.cache, out)
    else:
        scores(boxes(opts.cache), out, opts.sigma, opts.reverse)


if __name__ == "__main__":
    main()
