"""Compare a typesetting accident and count the colored fragments in May 2023.

Use --preprint, --journal, --scan, or --branson. See grid.md for URLs.
PDF inputs require pypdfium2. The image checks use numpy and opencv-python.
The lecture PDF comparison also uses PyMuPDF.
All input is local. Coordinates are zero based. No images or files written.
"""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path

PREPRINTS = {
    "bd680fa3b2a18511dd30e2324e83fe627f5b434f18d506a1e52e814fd0712a6b",
    "c8c16dcb8bd02a22896a496183532bdbb14349e19a28c254862a4645a1a054f3",
}
JOURNAL = "dfd31b21e9aa0e17004529ea4d0e0515d037df3cc315475e8077c1877c555e54"
SCAN = "bcf5499e7508036047dbd7bf880d9a9e720f71d9b948fda4913414bf734b6b25"
# The ink doesn't distinguish code points for a raised hat or a minus sign.
# Spaces separate the small blocks. There is a comma before the next E.
BLOCKS = ("Eˆ", "β = exp", "−", "Xm", "j=1", "βjnˆj", ",")


def check_pdf(path, journal=False):
    import pypdfium2 as pf
    pdf = pf.PdfDocument(str(path))
    page = pdf[5 if journal else 4]
    text = page.get_textpage().get_text_bounded()
    start = text.index("form", text.index("m-mode envelope")) + 4
    raw = text[start:text.index("(23)", start)].strip()
    digest = sha256(path.read_bytes()).hexdigest()
    print(path, digest)
    print("raw", repr(raw))
    print("Private-use code points", [f"U+{ord(c):04X}" for c in raw
                                       if 0xE000 <= ord(c) <= 0xF8FF])
    clean = "".join(c for c in raw if not 0xE000 <= ord(c) <= 0xF8FF)
    lines = tuple(line.strip() for line in clean.splitlines() if line.strip())
    print("Fragments", lines, "match", lines == BLOCKS)
    if digest not in ({JOURNAL} if journal else PREPRINTS):
        print("Different PDF bytes. Check the page and version.")
    if (lines == BLOCKS) == journal:
        raise ValueError("Unexpected result. Report PDF version and text reader.")


def count(path):
    import cv2
    import numpy as np
    if sha256(path.read_bytes()).hexdigest() != SCAN:
        raise ValueError("Expected Hance's 776 x 862 PNG, 004.PNG")
    # Red and blue both have green=0. Exclude the yellow interruption and footer.
    ink = 255 - cv2.imread(str(path), cv2.IMREAD_COLOR)[:, :, 1]
    for label, x, end, expected in (
        ("E", 74, 86, (37, 77)), ("exp", 114, 142, (37, 77)),
        ("Xm", 163, 186, (36, 77)), ("j=1", 188, 212, (36, 77)),
        ("βjnˆj", 215, 239, (36, 76))
    ):
        template = ink[5:19, x:end]
        score = cv2.matchTemplate(ink, template, cv2.TM_CCOEFF_NORMED)
        peaks = score == cv2.dilate(score, np.ones((9, 9), np.uint8))
        peaks[230:390] = False
        peaks[830:] = False
        for cutoff in (0.70, 0.75):
            ys, _ = np.where(peaks & (score >= cutoff))
            blue = Counter(int(y) for y in ys if y < 230)
            red = Counter(int(y) for y in ys if y >= 390)
            observed = (sum(blue.values()), sum(red.values()))
            if cutoff == 0.75:
                print(label, "blue/red", observed, "per line", *(
                    "".join(str(group[i]) for i in sorted(group)) for group in (blue, red)))
            if observed != expected:
                raise ValueError((label, cutoff, observed, expected))


def geometry(template, target):
    import cv2
    import numpy as np
    y, x = np.where(template < 140)
    cut = template[y.min():y.max()+1, x.min():x.max()+1]
    fits = []
    for width in range(500, 510):
        for height in range(84, 92):
            resized = cv2.resize(cut, (width, height), interpolation=cv2.INTER_LINEAR)
            scores = cv2.matchTemplate(target, resized, cv2.TM_CCOEFF_NORMED)
            _, r, _, (x0, y0) = cv2.minMaxLoc(scores)
            fits.append((round(r, 5), width, height, x0, y0))
    return max(fits)


def branson(ad, graphic, pdf, *controls):
    import cv2
    import numpy as np
    import pymupdf
    if sha256(ad.read_bytes()).hexdigest() != "5eb66eeca874733061fb9565b7c755483e073e4a80b9f4cb83360d3e475eb7bc":
        raise ValueError("Expected Hance's June 2022 002.JPG")
    notice = cv2.imread(str(ad), cv2.IMREAD_GRAYSCALE)
    template = cv2.imread(str(graphic), cv2.IMREAD_GRAYSCALE)
    resized = cv2.resize(template, (505, 109), interpolation=cv2.INTER_LINEAR)
    fit = cv2.matchTemplate(notice, resized, cv2.TM_CCOEFF_NORMED)
    _, r, _, loc = cv2.minMaxLoc(fit)
    print("Full graphic", round(r, 5), loc)
    # Common experiment on the ink boxes, including other displays if provided.
    region = notice[169:280]
    print("r, width, height, x, y minus 169")
    for path in [graphic, *controls]:
        print(path, geometry(cv2.imread(str(path), cv2.IMREAD_GRAYSCALE), region))
    with pymupdf.open(pdf) as doc:
        page = doc[107]
        for scale in (2, 2.5, 3, 4, 5):
            pix = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale),
                                  clip=pymupdf.Rect(180, 170, 433, 219),
                                  colorspace=pymupdf.csGRAY)
            ink = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
            print(pdf, scale, geometry(ink, region))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preprint", type=Path, action="append", default=[])
    parser.add_argument("--journal", type=Path)
    parser.add_argument("--scan", type=Path)
    parser.add_argument("--branson", type=Path, nargs="+",
                        help="June 2022 JPG, display PNG, course PDF, optional control PNGs")
    args = parser.parse_args()
    if not (args.preprint or args.journal or args.scan or args.branson):
        parser.error("Supply at least one file. See grid.md.")
    for file in args.preprint:
        check_pdf(file)
    if args.journal:
        check_pdf(args.journal, journal=True)
    if args.scan:
        count(args.scan)
    if args.branson:
        if len(args.branson) < 3:
            parser.error("--branson needs the notice, display PNG and course PDF")
        branson(*args.branson)
