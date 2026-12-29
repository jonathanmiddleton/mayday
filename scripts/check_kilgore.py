"""Compare the Kilgore name against FDIC history code 510.

Run from the repository root with Python 3 and requests. --fetch retrieves
missing public data. --write refreshes the small comparison table only.
"""
from collections import Counter
from pathlib import Path
import argparse
import csv
import json
import requests

BASE = "https://api.fdic.gov/banks/history"
CACHE = Path(".research/confirmation")
TABLE = Path("evidence/kilgore.tsv")


def read(tag, expression, fetch):
    path = CACHE / (tag + ".json")
    if not path.exists() and fetch:
        path.parent.mkdir(exist_ok=True, parents=True)
        params = dict(filters=expression, limit=100, format="json")
        if tag != "fdic":
            params.update(fields="CERT,CHANGECODE,EFFDATE,INSTNAME,FRM_INSTNAME,PSTALP",
                          limit=10000, sort_by="EFFDATE")
        response = requests.get(BASE, params=params, timeout=60)
        response.raise_for_status()
        payload = response.json()
        if payload["meta"]["total"] != len(payload["data"]):
            raise ValueError("Check for truncated response")
        path.write_bytes(response.content)
    raw = json.loads(path.read_bytes())
    assert raw["meta"]["parameters"]["filters"] == expression
    assert len(raw["data"]) == raw["meta"]["total"] > 0
    return [r["data"] for r in raw["data"]]


def compare(fetch):
    single = read("fdic", "CERT:3284", fetch)
    assert all(r["CERT"] == 3284 for r in single)
    move, = [r for r in single if r["CHANGECODE"] == 520]
    assert (move["EFFDATE"][:10], move["FRM_PADDR"], move["PADDR"]) == (
        "1972-04-10", "Main Street", "910 North Kilgore Street")
    rename, = [r for r in single if r["CHANGECODE"] == 510]
    assert rename["FRM_INSTNAME"] == "The Kilgore National Bank"
    assert rename["INSTNAME"] == "Kilgore First National Bank"
    assert rename["EFFDATE"][:10] == "1973-05-01"
    merger, = [r for r in single if r["CHANGECODE"] == 223]
    assert (merger["EFFDATE"][:10], merger["SUR_CERT"]) == ("1998-09-10", 12368)
    print(rename["FRM_INSTNAME"], "→", rename["INSTNAME"],
          rename["EFFDATE"][:10], "merged", merger["EFFDATE"][:10])

    decade = read("dec", "EFFYEAR:[1970 TO 1979] AND CHANGECODE:510", fetch)
    year = read("73", "EFFYEAR:1973 AND CHANGECODE:510", fetch)
    def records(items):
        return Counter((r["CERT"], r["EFFDATE"], r.get("INSTNAME"), r.get("FRM_INSTNAME"))
                       for r in items)
    assert all(r["CHANGECODE"] == 510 for r in decade + year)
    assert records(year) == records(r for r in decade if r["EFFDATE"].startswith("1973-"))
    assert records([rename]) - records(year) == Counter()
    rows = [["years", "area", "records", "certificates", "first_of_month", "May_1",
             *[f"{m:02}-01" for m in range(1, 13)]]]
    for span, data in (("1973", year), ("1970–79", decade)):
        for area in ("US", "TX"):
            portion = [r for r in data if area == "US" or r.get("PSTALP") == area]
            days = Counter(r["EFFDATE"][5:10] for r in portion)
            starts = [days[f"{m:02}-01"] for m in range(1, 13)]
            row = [span, area, len(portion), len({r["CERT"] for r in portion}),
                   sum(starts), starts[4], *starts]
            rows.append(list(map(str, row)))
            print(*row[:6])
    tx_may = [r["CERT"] for r in year if r.get("PSTALP") == "TX"
              and r["EFFDATE"][5:10] == "05-01"]
    assert tx_may == [3284]
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    results = compare(args.fetch)
    if args.write:
        with TABLE.open("w", newline="", encoding="utf-8") as fh:
            csv.writer(fh, delimiter="\t", lineterminator="\n").writerows(results)
    with TABLE.open(encoding="utf-8") as fh:
        assert list(csv.reader(fh, delimiter="\t")) == results
