"""Calendar, color and file checks for the 2022 packet. See blue.md.

No network or output files. Use Python 3.10+. With --cache, add Pillow and use
a local archive mirror whose offsite/ subdirectory includes letter12032022.
"""
import argparse
from collections import Counter
import csv
from datetime import date
from hashlib import sha256
from math import dist
from pathlib import Path
import re
from statistics import median

HERE = Path(__file__).resolve().parent
DIGESTS = {
    21: "9b153b16dbd8bea99657ee928d521acaee77dbbd6404bbb1e90ca10ec6126942",
    22: "cc80dabe9ef06ee14b8f4034ec05e32011cb49dc4a70affd58dfa4452bb72990",
    23: "bdc571cd1fb77980f85869f367e364cfbb87730b0ecd6821b680a7cd7c7a34c2",
}


def dates():
    with (HERE / "observations.tsv").open(encoding="utf-8") as f:
        dec = [(r["entry"], date.fromisoformat(r["date"])) for r in csv.DictReader(f, delimiter="\t")
               if r["part"] == "1" and r["date"][5:7] == "12"]
    print(len(dec), "main December labels", sorted(Counter(d.day for _, d in dec).items()))
    print("Dec 2", [(e, d.isoformat(), d.strftime("%a")) for e, d in dec if d.day == 2])
    print("First week", sum(d.day <= 7 for _, d in dec))
    print("First Wednesday", sum(d.day <= 7 and d.weekday() == 2 for _, d in dec))
    print("First Wednesday through 2015", sum(d.day <= 7 and d.weekday() == 2
                                              for _, d in dec if d.year <= 2015),
          "of", sum(d.year <= 2015 for _, d in dec))
    reported = date(2022, 12, 2)
    print("Reported send date", reported, reported.strftime("%A"), "years since",
          reported.year - 1942)


def rgb(image, box, step=1):
    x0, y0, x1, y1 = box
    px = image.load()
    triples = [px[x, y] for x in range(x0, x1, step) for y in range(y0, y1, step)]
    return tuple(median(channel) for channel in zip(*triples))


def palette(cache):
    from PIL import Image
    folder = cache / "offsite" / "letter12032022"
    sheets, created = {}, []
    for n in range(1, 27):
        p = folder / f"{n:03d}.JPG"
        data = p.read_bytes()
        m = re.search(rb"<xmp:CreateDate>([^<]+)", data)
        if not m:
            raise ValueError(f"Missing creation field in {p}")
        created.append(m[1].decode("ascii"))
        if n in DIGESTS:
            if sha256(data).hexdigest() != DIGESTS[n]:
                raise ValueError(f"Different color source at {p}")
            with Image.open(p) as im:
                sheets[n] = im.convert("RGB")
    print("XMP CreateDate", created[0], created[-1], len(created),
          "in order", created == sorted(created), "days", Counter(t[:10] for t in created))
    # Read to the left of the overprinted label. Coordinates in unscaled images.
    grid = {}
    for col in range(5):
        x = 25 + col * 152
        for row in range(28):
            top, bottom = [round(35 + j * 535 / 28) for j in (row, row + 1)]
            grid[col + 1, row + 1] = rgb(sheets[21], (x + 11, top + 5, x + 39, bottom - 5))
    print("Grid maxima", tuple(map(max, zip(*grid.values()))))
    print("Marked pair", grid[4, 8], grid[4, 9], "also", grid[5, 2])
    # Two adjacent tints in an Office palette. A comparison, not file provenance.
    office = {22: (189, 215, 238), 23: (221, 235, 247)}
    for n in (22, 23):
        im = sheets[n]
        sample = rgb(im, (20, 26, im.width - 40, im.height - 30), 4)
        patches = [rgb(im, (x, y, x + 54, y + 45))
                   for x in (30, 520) for y in (40, 270, 435, 635)]
        print(n, sample, "office", round(dist(office[n], sample), 2))
        print("Patch ranges", [(min(c), max(c)) for c in zip(*patches)])
        for coord in sorted(grid, key=lambda k: dist(sample, grid[k]))[:5]:
            print(coord, grid[coord], round(dist(sample, grid[coord]), 2))
        for i in (8, 9):
            print(f"4,{i} favored over all but", sum(dist(sample, g) < dist(sample, grid[4, i])
                                                      for g in grid.values()), "strictly closer")
        winners = Counter(min(grid, key=lambda k: dist(patch, grid[k])) for patch in patches)
        print("Local bests, first wins ties", winners)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    dates()
    if args.cache:
        palette(args.cache)
