"""Check the dates on the globe in May 2002 against the census of references.

Standard library. Run from any directory. This compares dates and gaps, not
probabilities. The candidate was identified before this comparison was run.
"""
import csv
from collections import Counter, defaultdict
from datetime import date, timedelta
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def rows(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f, delimiter="\t")


def survey(sheets, label):
    pairs = [(key, a, b, (b-a).days) for key, days in sheets.items()
             for a, b in combinations(sorted(days), 2)]
    triples = [(key, (b-a).days, (c-b).days) for key, days in sheets.items()
               for a, b, c in combinations(sorted(days), 3)]
    print(label, "pairs", len(pairs), "triples", len(triples))
    for gap in [56, 77, 133]:
        print(gap, [(k, str(a), str(b)) for k, a, b, dt in pairs if dt == gap])
    patterns = Counter((x, y) for _, x, y in triples)
    weekly = sum(n for (x, y), n in patterns.items() if not (x % 7 or y % 7))
    print("All weekly triples", weekly, "in", sum(x % 7 == y % 7 == 0 for x, y in patterns),
          "ordered gap patterns")
    print("Triples with the 56,77 spacing", patterns[56, 77],
          "triples with one-off spacing", sum(n == 1 for n in patterns.values()))
    return pairs, triples


def main():
    cited = defaultdict(set)
    globe = set()
    all_dates = defaultdict(set)
    for row in rows("comparative/references.tsv"):
        key = row["entry"], row["part"]
        if len(row["iso"]) != 10:   # two date ranges
            continue
        d = date.fromisoformat(row["iso"])
        all_dates[key].add(d)
        if row["candidate"].isdigit():
            cited[key].add(int(row["candidate"]))
        if key == ("66", "1") and row["locator"].startswith("Globe,"):
            globe.add(d)
    print("Dates on the globe", *sorted(globe))
    for targets in [{21}, {23}, {36, 66}, {59, 66}, {36, 59, 54}]:
        print("Refer to", sorted(targets), [k for k, v in cited.items() if targets <= v])
    pairs, triples = survey(all_dates, "Dates printed inside each sheet")
    assert [(key, x, y) for key, x, y in triples if (x, y) == (56, 77)] == [
        (("66", "1"), 56, 77)]

    # A less favorable baseline. Most choices of three days, including
    # many Wednesdays, will have unique spacings. Also try including the
    # archive's heading for each issue in every one of its sheets.
    published = {r["entry"]: date.fromisoformat(r["source_date"])
                 for r in rows("evidence/calendar.tsv") if r["status"] == "main"}
    larger = {k: v | {published[k[0]]} for k, v in all_dates.items()}
    survey(larger, "Adding each issue's date")
    wednesdays = [d for d in published.values() if d.weekday() == 2]
    print("Wednesday issues", len(wednesdays))
    for gap in (56, 77, 133):
        print(gap, "days between any main issue dates",
              sum(abs((a-b).days) == gap for a, b in combinations(published.values(), 2)))

    # Only the endpoints on the drawing are archive dates.
    a, b, c = sorted(globe)
    assert [a, c] == [published["21"], published["23"]]
    assert b == published["22"] - timedelta(weeks=1)
    assert (b-a).days == 56 and (c-b).days == 77
    frank = 3 * 5 * 3 + 4 * 8
    count = 3 * 5 + 4
    postmark = date(2004, 4, 16)
    wheel = date(2004, 1, 30)     # independent of postage, see check_chart209.py
    assert (postmark-wheel).days == frank and (c-a).days == count * 7
    shift = postmark - c
    assert b + shift == wheel
    print("Days forward", shift.days, "translated dates", a+shift, b+shift, c+shift)
    print("If the start were the issue itself", published["70"] + (b-a),
          published["70"] + (c-a))
    # Date labels on comments on the edition of 2004-02-02, before the letter.
    headings = [4, 4, 4, 4, 4, 4, 5, 5, 4, 10, 11, 14, 12, 18]
    print("Dated headings", len(headings), "distinct days", len(set(headings)))
    for day in sorted(set(headings)):
        start = date(2003, 12, day)
        if start.weekday() == postmark.weekday():
            print("Friday alternative", start, start + (b-a), start + (c-a))
    assert a + shift == date(2003, 12, 5)
    print("Gold Reserve Act anniversary", wheel.year - date(1934, 1, 30).year)
    print("To next issue", (published["71"] - postmark).days, "days")


if __name__ == "__main__":
    main()
