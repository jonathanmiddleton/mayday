"""Check the transcription and reproduce the post-test date study. Python 3.10+."""
from collections import Counter
from datetime import date
from itertools import combinations
from statistics import median
import re

from score import HERE, load, occasion, pairs, read_tsv

INDEX = HERE.parent / "evidence" / "sources.tsv"
FIRST = (20, 25, 29, 36, 40)     # Spring, 1988 through 1992
SECOND = (44, 46, 48, 50, 52)   # Spring, 1993 through 1997
MAIN = ("index", "occasion", "variant")
WRITTEN = {
    "November 22, 1983": "1983-11-22",
    "June 25, 1992": "1992-06-25",
    "JUN 27 1991": "1991-06-27",
    "25 Desember, 1993": "1993-12-25",
    "May 2, 2000": "2000-05-02",
    "NOV 23 1988": "1988-11-23",
    "August 30th, 1969": "1969-08-30",
    "June 25th, 2023": "2023-06-25",
    "8/8+9/69": "1969-08-08/1969-08-09",
    "8/15-18/69": "1969-08-15/1969-08-18",
}


def normalize(value):
    if value in WRITTEN:
        return WRITTEN[value]
    if value.startswith("May Day, "):
        return value[-4:] + "-05-01"
    m, d, y = map(int, re.split(r"[, /-]+", value))
    if y < 100:
        y += 1900 if y >= 69 else 2000
    return date(y, m, d).isoformat()


def resolve(day, dates):
    """Look only for an index date or one of the stated alternatives."""
    for i, d in dates.items():
        if d == day:
            return str(i), "index"
    if (day.month, day.day) in ((5, 1), (6, 25)):
        near = [i for i, d in dates.items() if abs((day - d).days) <= 7]
        if len(near) == 1:
            return str(near[0]), "occasion"
    return {
        "1992-09-01": ("41", "variant"),
        "1992-12-01": ("42", "variant"),
        "1988-02-02": ("17", "disputed"),
        "2022-12-02": ("S2", "dispatch"),
    }.get(day.isoformat(), ("-", "before" if day.year < 1981 else "open"))


def direction(row):
    if row["basis"] not in MAIN:
        return row["basis"]
    i, j = int(row["entry"]), int(row["candidate"])
    return "earlier" if i > j else "later" if i < j else "self"


def ledger():
    dates, marks = load(HERE / "observations.tsv", INDEX)
    sheets = {(r["entry"], r["part"]): r for r in read_tsv(INDEX)}
    data = read_tsv(HERE / "references.tsv")
    seen = set()
    for n, r in enumerate(data, 2):
        sheet = r["entry"], r["part"]
        original = sheets[sheet]
        day = normalize(r["printed"])
        to, basis = resolve(date.fromisoformat(day[:10]), dates)
        # 41.1 is only a masthead. For multi-sheet candidates the link
        # normally goes to the first sheet. It is not a page identification.
        dest = sheets[to, "2" if to == "41" else "1"]["link"] if to != "-" else "-"
        if (original["status"] != "main" or original["link"] != r["source"]
                or r["iso"] != day or r["candidate"] != to or r["basis"] != basis
                or r["candidate_source"] != dest or not r["locator"]
                or r["role"] not in set("ACKE") or (sheet, day) in seen):
            raise ValueError(f"Check references.tsv line {n}")
        seen.add((sheet, day))
    here = {int(r["entry"]) for r in data if r["iso"] == "1989-05-01"}
    if here != {i for i in dates if "T" in marks[i]}:
        raise ValueError("Check the 1989 citations against the earlier reading")
    return dates, data


def links(data, roles="ACK", bases=MAIN):
    """A distinct source notice and earlier candidate count once."""
    return {(int(r["entry"]), int(r["candidate"])) for r in data
            if r["role"] in roles and r["basis"] in bases and direction(r) == "earlier"}


def elapsed(a, b):
    """Completed years, a is later."""
    return a.year - b.year - ((a.month, a.day) < (b.month, b.day))


def study(dates, data):
    ordered = list(dates)
    pos = {i: k for k, i in enumerate(ordered)}
    annual = {p.target: p.annual for p in pairs(dates, ("interleaved", "forward", "initial"))}
    slot = {i: occasion(dates[i]) for i in dates}
    print("Marks per role and direction (one mark per date per sheet)")
    for roles in ("A", "C", "K", "ACK", "E"):
        rs = [r for r in data if r["role"] in roles]
        tally = Counter(direction(r) for r in rs)
        print(roles, len(rs), dict(tally),
              "earlier by basis", dict(Counter(r["basis"] for r in rs if direction(r) == "earlier")))
    print("All rows", len(data), "sheets", len({(r["entry"], r["part"]) for r in data}))
    print("Open", [(r["entry"], r["printed"]) for r in data
                   if r["role"] != "E" and r["basis"] == "open"])
    q = links(data)
    size = Counter(i for i, j in q)
    print("Excluded above 8", sorted((i, k) for i, k in size.items() if k > 8))
    print("Predecessor", sorted((i, j) for i, j in q if pos[i] == pos[j] + 1))
    print("Comparable occasion", sorted((i, j) for i, j in q if j == annual[i]))
    print("Sample      n  from  to prev seas spring median  >=10 >=20 >=30   88–92 93–97")
    for title, subset in (
            ("all", q), ("index", links(data, bases=("index",))),
            ("A", links(data, "A")), ("AC", links(data, "AC")), ("K", links(data, "K")),
            ("<=8", {(i, j) for i, j in q if size[i] <= 8}),
            ("pre-2000", {(i, j) for i, j in q if i < 58}),
            ("2000–09", {(i, j) for i, j in q if 58 <= i <= 87}),
            ("2010–20", {(i, j) for i, j in q if 88 <= i <= 109}),
            ("2021–26", {(i, j) for i, j in q if i >= 110}),
            ("2024–26", {(i, j) for i, j in q if i >= 121})):
        ages = [elapsed(dates[i], dates[j]) for i, j in subset]
        targets = Counter(j for i, j in sorted(subset))
        values = [len(subset), len({i for i, j in subset}), len(targets),
                  sum(pos[i] == pos[j]+1 for i, j in subset),
                  sum(annual[i] == j for i, j in subset),
                  sum(slot[j] == "spring" for i, j in subset), median(ages),
                  *(sum(n >= k for n in ages) for k in (10, 20, 30)),
                  *(sum(targets[j] for j in group) for group in (FIRST, SECOND))]
        print(f"{title:<9}", " ".join(f"{v:5}" for v in values))
        print("    most cited", targets.most_common(10))
    print("\nTwo groups of five spring pages")
    for title, subset in [
            ("all", q),
            *((f"first {k}", {(i, j) for i, j in q if pos[i]-pos[j] <= k})
              for k in (10, 20, 40, 60)),
            ("2000+", {(i, j) for i, j in q if i >= 58}),
            ("2000+, <=8", {(i, j) for i, j in q if i >= 58 and size[i] <= 8}),
            ("2000+, A", {(i, j) for i, j in links(data, "A") if i >= 58}),
            ("2000+, index", {(i, j) for i, j in links(data, bases=("index",)) if i >= 58})]:
        for group in (FIRST, SECOND):
            tally = [sum(j == k for i, j in subset) for k in group]
            print(f"{title:<12}", group[0], tally, "total", sum(tally),
                  "sources", len({i for i, j in subset if j in group}))
    print("\nOccasions of source (rows) and older page (columns)")
    slots = ["spring", "June", "December", None]
    for s in slots:
        row = [(i, j) for i, j in q if slot[i] == s]
        print(s, len(row), [sum(slot[j] == t for i, j in row) for t in slots])

    def matching(group):
        """Observed same-season count vs matching at the two marginal rates."""
        obs = sum(slot[i] is not None and slot[i] == slot[j] for i, j in group)
        expect = sum(sum(slot[i] == s for i, j in group) * sum(slot[j] == s for i, j in group)
                     for s in slots[:-1]) / len(group)
        return len(group), obs, expect

    print("All links, same season, marginal benchmark", matching(q))
    # Require the candidate to predate the start of its source's time bin,
    # so every label in the bin is available to every source.
    for width in (1, 5):
        groups = {}
        for i, j in q:
            start = (dates[i].year // width) * width
            if dates[j].year < start:
                groups.setdefault(start, []).append((i, j))
        print(f"{width}-year bins, eligible links, same, benchmark",
              tuple(map(sum, zip(*(matching(g) for g in groups.values())))))
    for k in FIRST + (84,):
        print("Referring to", k, sorted(i for i, j in q if j == k))
    print("Newer sources")
    for k in ordered:
        if k >= 110:
            print(k, sorted(j for i, j in q if i == k))


def coverage(dates, data):
    """Post-test comparison to the public seven, see other-readings.md."""
    q = links(data)
    print("\nFirst and last source, total links, links to 25 and 84")
    for a, b in [(26, 101), (85, 101), (102, 109), (110, 117), (118, 129)]:
        counts = Counter(j for i, j in q if a <= i <= b)
        print(a, b, sum(counts.values()), counts[25], counts[84])
    seven = {118, 120, 121, 122, 124, 127, 128}
    levels = {i for i, j in q if i >= 118 and j == 25}
    # Each full date here carries a visible Roman numeral.
    if levels != {119, 123, 129}:
        raise ValueError("Recheck which printed dates cite a level")
    portrait = {126}  # visual evidence on sheet three, no full date
    print("Cutoff, test, cases present, misses in same mix, sets with that mix")
    for end in (128, 129):
        pool = {i for i in dates if 118 <= i <= end}

        def mix(ids):
            return Counter(dates[i].month for i in ids)

        same = [s for s in combinations(sorted(pool), len(seven)) if mix(s) == mix(seven)]
        for test, present in [("P21", levels | portrait), ("P22", levels)]:
            hits = pool & present
            print(end, test, sorted(hits), sum(hits.isdisjoint(s) for s in same), len(same))


if __name__ == "__main__":
    records = ledger()
    study(*records)
    coverage(*records)
