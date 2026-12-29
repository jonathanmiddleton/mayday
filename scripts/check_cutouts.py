"""Recheck the November 2008 clippings and measure three wavy pages from 2009–11.

Run python scripts/check_cutouts.py from the repo root with mpmath, Pillow, numpy,
requests and beautifulsoup4. Use --numbers to run the offline arithmetic alone.
No pictures are written to the repository.
"""
from pathlib import Path
import csv
from math import exp, sqrt, pi, erf
import re
import sys

import mpmath as mp

out = Path("evidence")


def numbers():
    with mp.workdps(100050):
        digits = str(mp.pi)[2:100002]
    assert len(digits) == 100000

    def offsets(s):
        return [m.start() + 1 for m in re.finditer(f"(?={s})", digits)]

    # The first and last checks for each piece also fix the stride.
    trials = [
        ("angle", "8850774608", 90636), ("angle", "8725453246", 91836),
        ("arch", "3404568902", 92226), ("arch", "3766399606", 92306),
        ("arch", "5159700490", 92386), ("arch", "9538394434", 93081),
        ("arch", "572781032783461", 93131),
    ]
    for paper, s, pos in trials:
        assert offsets(s) == [pos]
    stride = (91836 - 90636) // 15
    assert stride == 92306 - 92226 == 92386 - 92306 == 80
    # Zero-based row and column among groups on each piece, including groups
    # cut off the arch to the left. x=0 is the column headed by 95383 there.
    with (out / "paper-pi.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["piece", "row0", "column0", "group", "all_starts_through_100000",
                    "left", "right", "start_from_neighbors", "kind"])
        for paper, origin, i, j, a, b, c, kind in [
            ("angle", 90636, 3, 2, "13100", "96567", "86314", "circled"),
            ("arch", 92121, 4, 8, "00721", "38543", "72346", "circled"),
            ("arch", 92121, 7, 3, "80779", "17463", "60924", "circled"),
            ("arch", 92121, 12, 2, "94434", "53827", "70608", "cut away"),
        ]:
            p = origin + i * stride + j * 5
            assert offsets(a + b + c) == [p - 5]
            w.writerow([paper, i, j, b, " ".join(map(str, offsets(b))), a, c, p, kind])
            print(paper, b, offsets(b), "with context", p)
    # 13 groups wide at the base of the arch, 6 at the top of the angle.
    # List possible starts on a common 16-group grid. The fresh line of a
    # reprint could of course have a different starting position.
    possible = []
    for left in range(16 - 13 + 1):
        x = (left + (90636 - 92121) // 5) % 16
        if x + 6 <= 16:
            assert (92121 - 5*left - (90636 - 5*x)) % stride == 0
            dy = (92121 - 5*left - (90636 - 5*x)) // stride
            possible.append((x - left, dy))
    print("angle right and above arch, in five-digit columns and rows", possible)
    assert possible and set(possible) == {(7, 19)}

    seen = [
        "77174333", "82526296 84310283", "83836778 84273605 84271160",
        "84161922 84270304 84270083 84270066",
        "84243051 84270093 84270079 84270079 84270079"
    ]
    r = []
    for k in range(len(seen)):
        n = 2**k
        z = sum((1 if i in (0, n) else 2)*exp(-(i/n)**2)
                for i in range(n + 1)) / (n*sqrt(pi))
        row = [z]
        for j in range(1, k + 1):
            row.append((4**j * row[j-1] - r[k-1][j-1]) / (4**j - 1))
        assert [f"{x:.8f}" for x in row] == ["0." + s for s in seen[k].split()]
        r.append(row)
    print("15 Romberg values agree at eight decimal places", r[-1][-1], erf(1))


def curves():
    import numpy as np
    from PIL import Image
    from collect import get

    def test(k, xa, xb, lo, hi):
        im = np.asarray(Image.open(get("offsite/" + k)).convert("RGB"), float)
        red, green, blue = im.transpose(2, 0, 1)
        if k.startswith("letter"):
            mask = (red - blue < 70) & (blue > 95)
        elif "2010" in k:
            mask = im.mean(-1) < 235
        else:
            mask = (green - blue > 45) & (red > 135)
        mask[:lo] = False
        mask[hi:] = False
        x = np.arange(xa, xb + 1)
        y1 = mask.argmax(axis=0)[x]
        y2 = (len(mask) - 1 - mask[::-1].argmax(axis=0))[x]
        # Estimate the midline from the whole profile. Report absolute
        # residuals for reflection across this line, allowing for its tilt.
        slope, c = np.polyfit(x, (y1 + y2)/2, 1)
        t = (slope*x - y1 + c)/(slope**2 + 1)
        xp, yp = x - 2*slope*t, y1 + 2*t
        d = abs(yp - np.interp(xp, x, y2))
        ids = (xp >= xa) & (xp <= xb)
        med, p95 = np.quantile(d[ids], [0.50, 0.95])
        print(k, "N", ids.sum(), "line", slope, c, "residuals", med, p95,
              "per 1000 px", med*1000/(xb-xa), p95*1000/(xb-xa))
        return x, y1, y2, slope, c, d

    x, y1, y2, slope, c, d = test("delivery12092010/003.jpg", 35, 755, 18, 552)
    test("letter01122009/scan2.jpg", 88, 845, 15, 617)
    test("delivery02082011/envelope_and_cutout.jpg", 170, 1594, 20, 758)
    with (out / "paper-fold.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["x", "top_px", "bottom_px", "mid_y_px", "predicted_mid_y_px"])
        for a, b, z in zip(x[::10], y1[::10], y2[::10]):
            w.writerow([a, b, z, (b+z)/2, f"{slope*a+c:.2f}"])
    assert np.median(d) < 2


if __name__ == "__main__":
    numbers()
    if "--numbers" not in sys.argv:
        curves()
