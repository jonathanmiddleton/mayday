"""Audit the manually identified newspaper requests. Run with Python 3.9+.

No network needed. --urls lists the 190 public message pages screened.
The inspection of their contents is a human judgment recorded in warnings.tsv.
"""

from collections import Counter
import csv
from datetime import date
from fractions import Fraction
from pathlib import Path
from statistics import median
import sys


HERE = Path(__file__).resolve().parent
REPO = HERE.parent
ADDITIONAL = (
    "10102008", "206point5", "jenny11132008", "02072014", "06242014",
    "09102014", "09172014", "11132014", "02112015", "04302015",
    "05012015", "11192015", "03152016", "06222016", "01272018",
)


def screened():
    for suffix in [str(i) for i in range(60, 236) if i != 150] + list(ADDITIONAL):
        yield f"http://www.maydaymystery.org/mayday/texts/freaks{suffix}.html"


def read(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def check(rows):
    keys = {r["entry"]: r for r in read(REPO / "evidence/calendar.tsv")}
    first = {r["entry"]: r["link"] for r in read(REPO / "evidence/sources.tsv")
             if r["part"] == "1"}
    urls = set(screened())
    assert len(urls) == 190
    assert [int(r["entry"]) for r in rows] == list(range(58, 100))
    for r in rows:
        n = r["entry"]
        assert keys[n]["status"] == "main"
        assert keys[n]["source_date"] == r["index_date"], n
        assert keys[n]["unscheduled_heading"] == r["printed_unscheduled"], n
        assert first[n] == r["artifact"], n
        if r["class"] == "none":
            assert not (r["message"] or r["requested_day"] or r["days_ahead"]), n
            continue
        assert r["message"] in urls, n
        gap = date.fromisoformat(r["requested_day"]) - date.fromisoformat(r["notice_date"])
        assert int(r["days_ahead"]) == gap.days, n
        if r["class"] == "direct":
            assert gap.days > 0 and r["date_basis"] in {
                "date header", "HTML comment header", "within message"
            }, n
        if r["class"] == "reprint":
            assert r["matches_index"] == "reprint"
        else:
            assert (r["requested_day"] == r["index_date"]) == (r["matches_index"] == "yes"), n


def rates(rows, kinds):
    for marker in ("1", "0"):
        group = [r for r in rows if r["printed_unscheduled"] == marker]
        count = sum(r["class"] in kinds and r["matches_index"] == "yes" for r in group)
        yield count, len(group)


def report(rows):
    direct = {"direct"}
    lag = [int(r["days_ahead"]) for r in rows if r["class"] in direct]
    print("Direct calls", len(lag), "median lead", median(lag), "frequencies", sorted(Counter(lag).items()))
    copies = 0
    for r in rows:
        if r["first_message_capture"]:
            assert r["class"] == "direct"
            path, original = r["first_message_capture"].split("id_/")
            assert original == r["message"]
            assert path.rsplit("/", 1)[-1][:8] > r["requested_day"].replace("-", "")
            copies += 1
    print("Direct messages with later captures", copies)
    print("Exact requests, headed Unscheduled then other ads, as (matches, total)")
    print("All", list(rates(rows, direct)))
    print("Through 83", list(rates([r for r in rows if int(r["entry"]) <= 83], direct)))
    print("Including indirect and site dates", list(rates(rows, direct | {"indirect", "site date"})))
    signs = Counter()
    for year in sorted({r["index_date"][:4] for r in rows}):
        a, b = rates([r for r in rows if r["index_date"].startswith(year)], direct)
        if a[1] and b[1]:
            diff = Fraction(*a) - Fraction(*b)
            result = "higher" if diff > 0 else "lower" if diff < 0 else "equal"
            print(year, a, b, result)
            signs[result] += 1
    print("Years with both headings", dict(signs))


if __name__ == "__main__":
    if sys.argv[1:] == ["--urls"]:
        print(*screened(), sep="\n")
    elif len(sys.argv) == 1:
        records = read(HERE / "warnings.tsv")
        check(records)
        report(records)
    else:
        raise SystemExit("Usage: python3 alerts.py [--urls]")
