"""Recheck the dated 114 exchange and the competing calendar explanations.

Run after check_receipt.py from the project root. --signatures adds two
comparisons restricted by signatures on locally held form pages, using
the copies in prior/witnesses.tsv. No author identity is inferred.
"""
import argparse
import csv
from collections import Counter, defaultdict
from datetime import date, timedelta
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import re

from check_receipt import read, positive_divisors, means

SQUARES = {i*i for i in range(1,20)}
CUBES = {i**3 for i in range(1,8)}
POWERS = SQUARES | CUBES
T = timedelta
DAY = date.fromisoformat


def dates(cached):
    """Use calendar days as given. Count a day at most once for each set."""
    all_dates = defaultdict(set)
    days = defaultdict(set)
    for row in read("prior/witnesses.tsv"):
        stamp = set(map(DAY, row["header_dates"].split()))
        for d in stamp:
            all_dates[d].add(row["entry"])
            days["All"].add(d)
        if not stamp or not re.fullmatch(r"freaks\d+", row["label"]):
            continue
        days["Numbered"].update(stamp)
        if not cached:
            continue
        raw = (Path(".research/texts") / (row["label"] + ".html")).read_bytes()
        assert sha256(raw).hexdigest() == row["sha256"], row['entry']
        body = raw.decode("latin1")
        labels = {" ".join(label.lower().split()) for label in
                  re.findall(r"(?im)^\s*name\s*[:=]\s*([^<\n]{1,29})", body)}
        # Repeated names in the same file qualify only for matching,
        # unambiguous signatures. No guesses from content or style.
        if labels == {"you bud"}:
            days["You"].update(stamp)
        if labels in ({"you bud"}, {"u bud"}):
            days["Either"].update(stamp)
    return all_dates, days


def controls(group, window, minimum, rows):
    """Count all possible triples of days in a given one-year span.

    The two intervals both start on the first day. Count all and also
    require the two later dates to be consecutive within the group.
    """
    ordered = sorted(window)
    sums = [Counter(), Counter()]
    for i, x in enumerate(ordered):
        here = [(d-x).days for d in ordered[i+1:] if (d-x).days <= 365]
        keep = [d for d in here if d >= minimum]
        sq, cu = SQUARES.intersection(keep), CUBES.intersection(keep)
        hits = Counter()
        for a,b in combinations(keep,2):
            q = Counter(triples=1, powers=int(a in POWERS and b in POWERS),
                        earlier_cube_later_square=int(a in cu and b in sq))
            sums[0].update(q)
            hits.update(q)
            if here.index(b) == here.index(a)+1:
                sums[1].update(q)
        if minimum == 1:
            rows.append([group, x, len(keep), hits["triples"], hits["powers"],
                         hits["earlier_cube_later_square"], " ".join(map(str,sorted(sq))),
                         " ".join(map(str,sorted(cu)))])
    print(group, len(ordered), "days", minimum,
          "minimum, all | adjacent (triples, both powers, cube then square)",
          *[tuple(t[k] for k in ["triples","powers","earlier_cube_later_square"])
            for t in sums])


def comments_now(anchors):
    """Mechanical second screen of the surviving site, not a complete calendar.

    Only a label on the same source line as an opening bold tag. Native dates,
    tags and writing habits vary. Check positive matches individually.
    """
    by_date = defaultdict(set)
    for record in read('evidence/calendar.tsv'):
        if record['status']!='main':
            continue
        name = record['discussion'].split('/mayday/')[-1]
        source = Path('.research') / name
        for line in source.read_text('latin1').splitlines():
            if not re.match(r'(?i)\s*<b>', line):
                continue
            m = re.search(r'(?<!\d)(\d{1,2})[./](\d{1,2})[./](\d{4}|\d\d)(?!\d)', line)
            if not m:
                continue
            month,day,year = map(int,m.groups())
            if year < 100:
                year += 2000 if year<=26 else 1900
            try:
                d = date(year,month,day)
            except ValueError:
                continue
            by_date[d].add(record['entry'])
    print(len(by_date), 'candidate comment dates')
    for x in sorted(anchors):
        if x+T(361) in anchors and x+T(121) in by_date:
            print('Both matches', x, x+T(121), sorted(by_date[x+T(121)]), x+T(361))


def draw():
    # A diagram of the arithmetic. No claim that the parcel had this layout.
    fg = '#163342'
    muted = '#416067'
    slate, ochre, sage = '#9ebdca', '#f0bd61', '#78bca0'
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="992" height="510" '
             'viewBox="0 0 992 510" role="img" aria-labelledby="title desc">',
             '<title id="title">From a square of 361 days to a rectangle of 240</title>',
             '<desc id="desc">Within 19 rows of 19 cells, set aside a corner of 11 by 11. '
             'What remains is 19 times 8 and 11 times 8. Placed side by side these make '
             '30 times 8, the mean times the number of divisors.</desc>',
             '<rect width="992" height="510" fill="#fcf9f2" rx="10"/>',
             '<g font-family="Helvetica,Arial,sans-serif">']
    def label(x,y,t,size=19,weight=400,shade=fg,align="start"):
        parts.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" '
                     f'font-weight="{weight}" fill="{shade}">{t}</text>')
    def tiles(x,y,w,h,c):
        for row in range(h):
            for col in range(w):
                parts.append(f'<rect x="{x+17*col}" y="{y+17*row}" '
                             f'width="16" height="16" fill="{c}"/>')
    def tag(x,y,t):
        parts.append(f'<rect x="{x-48}" y="{y-21}" width="96" height="33" rx="5" '
                     'fill="#fffdf8" fill-opacity="0.97"/>')
        label(x,y+3,t,20,700,fg,"middle")
    label(40,40,'22 MAY 2001    /    DAY ZERO',16,700,muted)
    label(40,81,'19² days to the follow-up',26,700)
    tiles(40,107,11,11,slate)
    tiles(227,107,8,11,ochre)
    tiles(40,294,19,8,sage)
    tag(133,205,'11 × 11')
    tag(294,205,'8 × 11')
    tag(201,367,'19 × 8')
    label(40,471,'One cell represents one day.',19,400,muted)
    label(441,40,'20 SEPTEMBER 2001    /    DAY 121',16,700,muted)
    label(441,81,'Set aside the 11² days to Bobby.',25,700)
    label(441,121,'The two strips left over fit together.',21)
    tiles(441,151,19,8,sage)
    tiles(764,151,11,8,ochre)
    tag(602,223,'19 × 8')
    tag(857,223,'11 × 8')
    label(441,332,'30 × 8 = 240 days',27,700)
    label(441,365,'Mean of the divisors × number of divisors',20,400,muted)
    parts.append('<path d="M441 390H950" stroke="#bed0c8" stroke-width="2"/>')
    label(441,428,'18 MAY 2002    /    DAY 361',16,700,muted)
    label(441,471,'The sender asks about the coins.',24,700)
    Path('figures/intervals.svg').write_text('\n'.join(parts+['</g></svg>','']),encoding='utf8')


def inspect(cache):
    draw()
    by_day, groups = dates(cache)
    by_name = {code:d for d, codes in by_day.items() for code in codes}
    t = by_name["W140"]
    assert t == DAY("2001-05-22")
    counts = read("evidence/receipt.tsv")
    comments = {DAY(r["comment_date"]):r for r in counts}
    num = 114
    div = positive_divisors(num)
    m,h = means(num)
    x,y = (m-len(div))/2, (m+len(div))/2
    assert (x,y)==(11,19) and y==h.numerator
    a,b = int(x*x), int(y*y)
    assert b-a == sum(div) == 240
    assert comments[t+T(a)]["same_day_in_2000"] == "59"
    assert t+T(b) == by_name["W160"]
    assert t+T(7**3) == by_name["W158"] and t+T(14**2) == by_name["W148"]
    equal = [n for n in range(1,241) if len(positive_divisors(n))==len(div)
             and sum(positive_divisors(n))==sum(div)]
    print("Same divisor count and sum", [(n,str(means(n)[1])) for n in equal])
    print("All positive square differences of 240 in one year")
    for v in sorted(SQUARES):
        u = v-240
        if u in SQUARES:
            print(u,v,t+T(u),t+T(u) in comments,t+T(v),sorted(by_day.get(t+T(v),{})))
    print("Comments with square offsets", [(str(d),(d-t).days) for d in comments
                                           if (d-t).days in SQUARES])
    # Force the later date to be the day of the acknowledgement.
    for endpoint in ("W148","W158","W160"):
        z = by_name[endpoint]
        print(endpoint, "dated origins within 365 days on a square or cube",
              [(str(d),(z-d).days) for d in sorted(by_day) if (z-d).days in POWERS])
    print("19² and 11², allowing any dated message as an origin",
          [(str(d),str(d+T(a)),str(d+T(b))) for d in sorted(by_day)
           if d+T(a) in comments and d+T(b) in by_day])
    print("For the Tuesday announcements, all shared previous origins on powers",
          [(str(by_name['W148']-T(d)), d,d+147)
           for d in sorted(POWERS) if d+147 in POWERS])
    print("Offsets of the other messages", [(str(d),(d-t).days) for d in sorted(by_day)
                                           if 0<(d-t).days<=365])
    for k,anchors in groups.items():
        print(k, "pairs 361 apart",sum(d+T(361) in anchors for d in anchors),
              "with another header at 121",
              [str(d) for d in sorted(anchors) if d+T(121) in anchors and d+T(361) in anchors])
    if cache:
        comments_now(by_day)
    rows = []
    for group, group_dates in groups.items():
        for minimum in (1,7):
            controls(group, group_dates, minimum, rows)
    print("At least two different squares and a separate cube, all messages")
    for origin in sorted(by_day):
        elapsed = {(d-origin).days for d in by_day}
        s,c = SQUARES & elapsed, CUBES & elapsed
        if len(s)>=2 and c and len(s|c)>=3:
            print(origin, sorted(s), sorted(c))
    # One table for anyone with just the repository. Subgroups based on
    # locally held forms are reported to stdout only.
    with Path("evidence/intervals.tsv").open("w",encoding="utf8",newline="") as f:
        table = csv.writer(f,delimiter="\t",lineterminator="\n")
        table.writerow(["series","start","later_dates","pairs","two_powers",
                        "cube_then_square","square_offsets","cube_offsets"])
        table.writerows(row for row in rows if row[0] in {"All","Numbered"})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--signatures", action="store_true")
    inspect(parser.parse_args().signatures)
