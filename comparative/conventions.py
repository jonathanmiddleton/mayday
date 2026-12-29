"""Check the New York comparison in convention.md with Python 3.10+.

Read the supplied table or derive it from ordinary public convention reports.
The input is the minutes of meetings, not scores or recordings. No downloads.
"""
import argparse
import csv
from hashlib import sha256
from html import unescape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
INDEX = "https://fasola.org/minutes/search/"
FIELDS = ("year", "record", "memorial_word", "sick", "retained_items_in_order",
          "last_number", "leipold_named", "leipold_113", "source", "paragraphs_sha256")


def rows(folder):
    index = (folder / "all.html").read_text(encoding="utf8")
    for line in index.splitlines():
        m = re.search(r'<a href="\./\?n=(\d+)">(New York State [^<]*Convention)</a>'
                      r'</td><td class="MinLstDate">Oct [^<]*’(\d\d)<', line)
        if not m:
            continue
        # The 1995 meeting is reported under 1996. Use the event date.
        yy = int(m[3])
        year = (1900 if yy >= 95 else 2000) + yy
        if year > 2019:
            continue
        n = m[1]
        text = (folder / (n + ".html")).read_text(encoding="utf8")
        assert f'MinutesTitle">{m[2]}</h2>' in text
        raw = re.findall(r'<p class="MinutesText">(.*?)</p>', text, re.S)
        body = " ".join(unescape(re.sub(r"<[^>]+>", "", " ".join(raw))).split())
        matched = re.search(r"\b(deceased|remembrance|memory of|departed)\b", body, re.I)
        hits = re.findall(r"\b(62|113|203|36t)\b", body)
        # Last printed two/three-digit numeral is a check on a separate
        # reading of the end of each report. Leaders' numbers can repeat.
        last = re.findall(r"\b[0-9]{2,3}[tb]?\b", body)[-1]
        yield dict(zip(FIELDS, (str(year), n, matched[0].lower() if matched else "-",
                                str(int(bool(re.search(r"\bsick\b", body, re.I)))),
                                ",".join(hits) or "-", last, str(int("Leipold" in body)),
                                str(int("Leipold 113" in body)), INDEX + "?n=" + n,
                                sha256(body.encode("utf8")).hexdigest())))


def report(data):
    assert len(data) == len({r["year"] for r in data}) == 22
    print("Reports", len(data))
    print("Years outside coverage", sorted(set(range(1995,2020)) -
                                          {int(r["year"]) for r in data}))
    assert all(r["source"] == INDEX + "?n=" + r["record"] for r in data)
    for label, test in [
        ("Sick", lambda r: r["sick"] == "1"),
        ("Memory", lambda r: r["memorial_word"] != "-"),
        ("Leipold", lambda r: r["leipold_named"] == "1"),
        ("Closing 62", lambda r: r["last_number"] == "62"),
        ("Other ending", lambda r: r["last_number"] != "62"),
        ("Leipold 113", lambda r: r["leipold_113"] == "1"),
        ("203 then 113 then 62",lambda r: r["retained_items_in_order"] == "203,113,62"),
    ] + [(k, lambda r, v=k: v in r["retained_items_in_order"].split(","))
         for k in ("203","36t","113","62")]:
        out = [r["year"] for r in data if test(r)]
        print(label, len(out), ", ".join(out))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--minutes", type=Path)
    parser.add_argument("--out", type=Path, help="write new table from --minutes")
    args = parser.parse_args()
    if args.minutes:
        table = list(rows(args.minutes))
        if args.out:
            with args.out.open("w", encoding="utf8") as f:
                writer = csv.DictWriter(f, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
                writer.writeheader()
                writer.writerows(table)
    else:
        if args.out:
            parser.error("--out requires --minutes")
        with (ROOT / "conventions.tsv").open(encoding="utf8") as f:
            table = list(csv.DictReader(f, delimiter="\t"))
    report(table)
