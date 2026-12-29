"""Check the stamp comparison and calendar counts in chapters/dunes.md.

Python 3.9+ with the standard library. The optional --images run requires
OpenCV (SIFT) and NumPy. Pass a directory containing stamps.jpg, 01.jpg,
02.jpg, ... 10.jpg for a local run. Pass --images without a directory to
read only those eleven public files in memory. Use --urls to list them.

The ten principal subjects are the named Scott singles. Each has one
number on the USPS key. The catalogue suffixes, photo identifications
and postmarks are observations for the arithmetic, not fitted parameters.
The totals count options under stated rules. They are not p-values.
"""
import argparse
import csv
from datetime import date, timedelta
from itertools import combinations, permutations, product
from math import atan2, degrees, prod
from pathlib import Path
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
# Scott 4352a..j in order. First entry is padding for one-based indexing.
SUBJECT = ("", "Vesper sparrow", "red fox", "piping plover",
           "eastern hognose snake", "common mergansers", "spotted sandpiper",
           "tiger beetle", "white-footed mouse", "piping plover nestlings",
           "red admiral butterfly")
KEY = (0, 3, 9, 14, 12, 19, 23, 5, 11, 21, 26)
LANDSCAPE = {1, 3, 4, 5, 9}
POSITIONS = ("left", "right", "top", "bottom")
OBS = (1, 3, 7, 4)  # Same order as POSITIONS, keeping the stamps upright.
ALL = range(1, 11)
# The corresponding postal cards are UX539..548, in a different order.
CARDS = (1, 3, 4, 5, 9, 2, 7, 8, 6, 10)
# Left to right by rectangle center on the issued sheet, grouped by shape.
WIDE_ORDER = (1, 4, 3, 5, 9)
TALL_ORDER = (7, 2, 8, 10, 6)
LUCAS = (2, 1, 3, 4, 7, 11)
SOURCE = "http://www.maydaymystery.org/mayday/offsite/letter01122009/stamps.jpg"
BARDO = ("https://www.bardostamps.com/_thumb.asp?"
         "dw=500&dh=500&filename=general%2F2008%2F4352%2D{:03}%2Ejpg")
URLS = {"stamps.jpg": SOURCE, **{f"{i:02}.jpg": BARDO.format(i*10) for i in ALL}}


def values(slots):
    return tuple(KEY[i] for i in slots)


def shape(slots):
    return tuple(i in LANDSCAPE for i in slots)


def additive(slots):
    a, b, c, d = sorted(slots)
    return a+b == c and b+c == d


def configurations():
    print("In envelope order, using the principal subjects")
    for p, i in zip(POSITIONS, OBS):
        print(f"  {p:6} 4352{chr(96+i)} {i:2} {SUBJECT[i]:24} {KEY[i]:2}")
    x, y, z, w = values(OBS)
    assert (x, y, z, w) == (3, 14, 5, 12)
    assert x+y == z+w == 17 and x*y == 42 and z*w == 60
    print("\nPairs from the printed key, order ignored")
    for title, labels in [
        ("ten principal subjects", KEY[1:]),
        ("all animal entries", [3, 5, 7, 8, 9, 11, 12, 14, 15, 16, 18,
                               19, 21, 22, 23, 25, 26]),
        ("all numbered entries", range(1, 28)),
    ]:
        pairs = list(combinations(sorted(labels), 2))
        print(title)
        print("  sum 17    ", [p for p in pairs if sum(p) == 17])
        print("  product 42", [p for p in pairs if prod(p) == 42])
    tests = {
        "no arithmetic": lambda a, b, c, d: True,
        "same sum": lambda a, b, c, d: a+b == c+d,
        "both sums 17": lambda a, b, c, d: a+b == c+d == 17,
        "horizontal product 42": lambda a, b, c, d: a*b == 42,
        "above and both sums 17": lambda a, b, c, d: a*b == 42 and a+b == c+d == 17,
        "3/14 across": lambda a, b, c, d: (a, b) == (3, 14),
        "above and same sum": lambda a, b, c, d: (a, b) == (3, 14) and a+b == c+d,
        "3/14 across, 5/12 down": lambda a, b, c, d: (a, b, c, d) == (3, 14, 5, 12),
    }
    all_ways = list(permutations(ALL, 4))
    fixed = [s for s in all_ways if shape(s) == shape(OBS)]
    print("\nCounts by labels                 any layout     fixed shapes")
    print("                                 sets ways      sets ways")
    for label, rule in tests.items():
        counts = []
        for candidates in (all_ways, fixed):
            hits = [s for s in candidates if rule(*values(s))]
            assert OBS in hits
            count = len({tuple(sorted(s)) for s in hits})
            counts.append(f"{count:4} {len(hits):4}")
        print(f"{label:30}   " + "      ".join(counts))
    assert [s for s in fixed if tests["above and same sum"](*values(s))] == [OBS]
    # A placement rule needing neither the key nor the Greek letters.
    # Read the three selected landscape designs from left to right.
    left, bottom, right = WIDE_ORDER[:3]
    top = TALL_ORDER[0]
    assert (left, right, top, bottom) == OBS
    conditional = [q for q in fixed if set(q) == set(OBS)]
    print("\nTaken from the left of the pane after fixing the shapes")
    print("  set", sorted(OBS), "arrangements", len(conditional))
    for q in sorted(conditional):
        print(" ", q, values(q), "sums", sum(values(q)[:2]), sum(values(q)[2:]))
    print("\nCatalogue and postal-card controls")
    additive_sets = [s for s in combinations(ALL, 4) if additive(s)]
    print("  additive sets", additive_sets)
    for label, ways in [("any layout", all_ways), ("fixed shapes", fixed)]:
        equal = [s for s in ways if tests["same sum"](*values(s))]
        add = {tuple(sorted(s)) for s in ways if additive(s)}
        sums = {tuple(sorted(s)) for s in equal}
        print(f"  {label}, additive", sorted(add), "also equal sums", sorted(add & sums))
    for size, target in [(4, 84), (4, 168), (5, 168)]:
        hits = [s for s in combinations(ALL, size) if prod(s) == target]
        print("  size", size, "product", target, hits)
    assert tuple(sorted(OBS)) == LUCAS[1:5]
    assert prod(OBS) == 84 and prod(OBS)*LUCAS[0] == 168
    print("  UX539..548 positions", [CARDS.index(i)+1 for i in OBS])
    print("  card product", prod(CARDS.index(i)+1 for i in OBS))
    print("  five main subjects of the Lucas extension", values(LUCAS[:5]))

    # A different pane on W287. The sixth stamp is from Pollination.
    star = (4, 7, 10, 11, 12)  # Scott 4143d,g,j,k,l.
    choices = list(combinations(range(1, 16), 5))
    print("\nW287 Star Wars. Observed", star, "of", len(choices), "choices")
    for n in (5, 4, 3):
        runs = [set(LUCAS[i:i+n]) for i in range(len(LUCAS)+1-n)]
        hits = [s for s in choices if any(r <= set(s) for r in runs)]
        print("  includes", n, "consecutive Lucas terms", len(hits), "observed", star in hits)
    print("  includes 4,7,11", sum({4, 7, 11} <= set(s) for s in choices))


def dates_in(first, last):
    return tuple(first + timedelta(days=n) for n in range((last-first).days+1))


def gaps(seq):
    return tuple((b-a).days for a, b in zip(seq, seq[1:]))


def equal_triples(timeline):
    # Order the dates irrespective of the order of the log.
    out = []
    for triple in combinations(timeline, 3):
        a, b, c = sorted(triple, key=timeline.get)
        gap, next_gap = gaps([timeline[k] for k in (a, b, c)])
        if gap == next_gap and gap > 0:
            out.append(((a, b, c), gap))
    return out


def read_dates():
    with (ROOT / "prior/witnesses.tsv").open(encoding="utf-8") as f:
        rows = {r["entry"]: r for r in csv.DictReader(f, delimiter="\t")}

    def indexed(n):
        m, d, y = map(int, rows[f"W{n}"]["index_labels"].split("."))
        return date(y, m, d)

    with (ROOT / "evidence/cast.tsv").open(encoding="utf-8") as f:
        notices = {int(r["entry"]): date.fromisoformat(r["date"])
                   for r in csv.DictReader(f, delimiter="\t") if r["status"] == "main"}
    return indexed, notices


def calendar():
    print("\nDates and postage in cents")
    indexed, notices = read_dates()
    march, may = date(2008, 3, 14), date(2008, 5, 12)
    print("  days from", march, "to", may, (may-march).days)
    assert (may-march).days == 42+17 == 59
    print("  remaining charge on W298", 480-4*42)
    print("  six-ounce flat", 83+5*17, "four-ounce parcel", 117+3*17)

    # These are manual calendar readings. Dates for 287, 301 and 303
    # are provisional examples. Only the other five are held fixed.
    marks = {
        287: date(2008, 5, 13), 291: date(2008, 6, 25),
        296: date(2008, 9, 30), 298: date(2008, 10, 2),
        301: date(2008, 10, 29), 303: date(2008, 11, 12),
        306: date(2009, 1, 9), 310: date(2009, 4, 22),
    }
    log = {n: indexed(n) for n in marks}
    trio = (291, 298, 306)
    issue = date(2008, 10, 2)
    assert issue == marks[298]
    for label, seq in [
        ("postmarks", [marks[n] for n in trio]),
        ("first bells as middle", [marks[n] for n in (291, 296, 306)]),
        ("log dates", [log[n] for n in trio]),
        ("arrival estimates", [date(2008, 6, 30), date(2008, 10, 2), log[306]]),
        ("file dates", [date(2008, 7, 14), date(2008, 10, 16), date(2009, 1, 31)]),
    ]:
        print(f"  {label:22}", " ".join(map(str, seq)), gaps(seq))
    print("  provisional postmarks", equal_triples(marks))
    print("  log triples", equal_triples(log))
    assert (trio, 99) in equal_triples(marks)
    print("  preceding and following dates at 99 days",
          marks[291]-timedelta(days=99), marks[306]+timedelta(days=99))
    print("  days from W306 to W310", (marks[310]-marks[306]).days)

    # Deliberately wide sensitivity ranges rather than inferred dates.
    alternatives = {
        287: dates_in(date(2008, 5, 12), date(2008, 5, 16)),
        301: dates_in(date(2008, 10, 3), date(2008, 11, 9)),
        303: dates_in(date(2008, 11, 1), date(2008, 11, 15)),
    }
    possible, common = set(), set(equal_triples(marks))
    n = 0
    for dates in product(*alternatives.values()):
        varied = dict(marks)
        varied.update(zip(alternatives, dates))
        results = set(equal_triples(varied))
        possible.update(results)
        common.intersection_update(results)
        n += 1
    print("  sensitivity calendars", n, "in all", sorted(common))
    print("  additional triples possible", sorted(possible-common))
    assert common == {(trio, 99)}
    assert {(t, span) for t, span in possible if span == 99} == common
    assert not equal_triples(log)
    print("  shifting one of W291, W298, W306 one day either way")
    for change, sign in product(trio, [-1, 1]):
        seq = [marks[n]+timedelta(days=sign if n == change else 0) for n in trio]
        g1, g2 = gaps(seq)
        print(f"  W{change} {sign:+d}", g1, g2)
        assert g1 != g2

    print("\n42-day checks. Main notice dates", len(notices))
    for multiple in (1, 2, 3, 4, 5, 6):
        days = 42*multiple
        pairs = [(a, b) for a, b in combinations(sorted(notices), 2)
                 if (notices[b]-notices[a]).days == days]
        print(f"  {days:3} days", pairs)
    grid = [notices[83]+timedelta(days=k*42) for k in range(7)]
    print("  grid from notice 83", " ".join(map(str, grid)))
    assert grid[1] == indexed(288)
    assert grid[2] == marks[291] == indexed(292)
    assert grid[5] == indexed(299)
    assert grid[6] == notices[85]
    print("  missing grid dates among these sources",
          [str(t) for t in grid if t not in {*notices.values(), *marks.values(),
                                             *[indexed(k) for k in range(287, 311)]}])


def compare_images(local):
    import cv2 as cv
    import numpy as np

    cv.setNumThreads(1)
    cv.setRNGSeed(0)
    sift = cv.SIFT_create(contrastThreshold=.02)
    matcher = cv.BFMatcher()

    def load(name):
        if local:
            data = (Path(local) / name).read_bytes()
        else:
            req = Request(URLS[name], headers={"User-Agent": "Mayday-Public-Research/1.0"})
            with urlopen(req, timeout=45) as response:
                data = response.read()
        image = cv.imdecode(np.frombuffer(data, dtype=np.uint8), cv.IMREAD_GRAYSCALE)
        if image is None:
            raise ValueError(f"Cannot read {name}. Check the image source.")
        return image

    def nearest(a, b):
        return {(m.queryIdx, m.trainIdx) for m, n in matcher.knnMatch(a, b, k=2)
                if m.distance < .8 * n.distance}

    scan = load("stamps.jpg")
    if scan.shape != (632, 800):
        raise ValueError("The comparison needs the original 800 by 632 stamp scan.")
    bk, bd = sift.detectAndCompute(scan, None)
    winners = {}
    sizes = {}
    print("\nPhotographs. OpenCV", cv.__version__)
    print("id pairs inliers median error    center x, y       tilt    scale")
    for i in ALL:
        a = load(f"{i:02}.jpg")
        h, w = a.shape
        if max(w, h) != 500 or (w > h) != (i in LANDSCAPE):
            raise ValueError(f"Unexpected dimensions for stamp {i}")
        sizes[i] = np.array([w, h])
        ak, ad = sift.detectAndCompute(a, None)
        pairs = sorted(nearest(ad, bd) & {(q, p) for p, q in nearest(bd, ad)})
        label = f"{i:2}{len(pairs):6}"
        if len(pairs) < 4:
            print(label, "   skipped")
            continue
        p = np.array([ak[x].pt for x, _ in pairs])
        q = np.array([bk[y].pt for _, y in pairs])
        m, use = cv.estimateAffinePartial2D(p, q, method=cv.RANSAC,
                                            ransacReprojThreshold=2, maxIters=1000)
        if m is None or use.sum() < 10:
            print(label, f"{0 if m is None else use.sum():7}")
            continue
        diffs = np.linalg.norm(p @ m[:, :2].T + m[:, 2] - q, axis=1)[use.ravel() == 1]
        center = m @ np.array([w/2, h/2, 1])
        scale = np.linalg.norm(m[:, 0])
        angle = degrees(atan2(m[1, 0], m[0, 0]))
        print(label, f"{len(diffs):7} {np.median(diffs):8.2f}",
              f"   {center[0]:7.1f} {center[1]:7.1f} {angle:8.2f} {scale:8.4f}")
        winners[i] = (center, m, scale)
    if len(winners) != 4:
        raise ValueError("Expected four unambiguous photographs")
    by_x = sorted(winners, key=lambda i: winners[i][0][0])
    by_y = sorted(winners, key=lambda i: winners[i][0][1])
    ordered = by_x[0], by_x[-1], by_y[0], by_y[-1]
    assert ordered == OBS

    # Intersect the two lines through opposite stamp centers. Estimate
    # the free spans on a horizontal and vertical through that point,
    # using the nominal rectangular edges. The perforations add uncertainty.
    left, right, top, bottom = [winners[i][0] for i in ordered]
    u, _ = np.linalg.solve(np.column_stack((right-left, top-bottom)), top-left)
    center = left + u*(right-left)

    def edge(i, dimension, high):
        m = winners[i][1]
        r = dimension
        s = 1-r
        x = sizes[i][r] if high else 0
        y = (center[s] - m[s, 2] - m[s, r]*x) / m[s, s]
        assert 0 <= y <= sizes[i][s]
        return m[r, 2] + m[r, r]*x + m[r, s]*y

    l, r, t, b = ordered
    width = edge(r, 0, False) - edge(l, 0, True)
    height = edge(b, 1, False) - edge(t, 1, True)
    print("  center", center.round(1), "free spans", round(width, 1), round(height, 1))
    print("  nominal red fox size", (sizes[2]*np.median([v[2] for v in winners.values()])).round(1))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--images", nargs="?", const="", metavar="DIR",
                       help="check the images from DIR, or from the public sites if DIR omitted")
    group.add_argument("--urls", action="store_true", help="list the image sources and exit")
    args = parser.parse_args()
    if args.urls:
        for name, url in URLS.items():
            print(name, url)
        return
    configurations()
    calendar()
    if args.images is not None:
        compare_images(args.images)


if __name__ == "__main__":
    main()
