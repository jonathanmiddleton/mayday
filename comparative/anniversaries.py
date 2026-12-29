"""Which later notices fall on an earlier event's calendar day? Python 3.10+.

Uses the existing ledger without modifying the reference categories. Two optional
checks read local files. No downloads. See anniversaries.md for commands.
"""
import argparse
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

from returns import HERE, INDEX, ledger, links
from score import load, occasion, read_tsv


def events(rows):
    result = defaultdict(list)
    for row in rows:
        if row["role"] == "E":
            ends = list(map(date.fromisoformat, row["iso"].split("/")))
            days = 1 + (ends[-1] - ends[0]).days
            result[int(row["entry"])].append(tuple(ends[0] + timedelta(n) for n in range(days)))
    return dict(result)


def calendar(dates, rows):
    earlier = events(rows)
    direct = links(rows)
    outside = {i for i, d in dates.items() if not occasion(d)}
    any_earlier = {(i, j) for i in dates for j in earlier if j < i}
    print(len(dates), "notices,", len(outside), "outside spring, June or December")
    print(len(earlier), "notices containing", sum(map(len, earlier.values())), "event records")
    for label, pairs in (("Ledger links", direct), ("Any earlier event notice", any_earlier)):
        for zone, eligible in (("all", dates), ("outside", outside)):
            selected = [(i, j) for i, j in sorted(pairs) if i in eligible]
            comparisons = [(i, j, span) for i, j in selected for span in earlier.get(j, [])]
            hits = [(i, j, e) for i, j, span in comparisons for e in span
                    if (dates[i].month, dates[i].day) == (e.month, e.day)]
            print(label, zone, "pairs", len(selected), "with events",
                  len({(i, j) for i, j, _ in comparisons}), "comparisons", len(comparisons),
                  "unique notice/day pairs", len({(i, s) for i, _, s in comparisons}),
                  "hits", len(hits))
            for i, j, e in hits:
                years = dates[i].year - e.year
                if label == "Ledger links" or zone == "outside" or years == 20:
                    print(f"  {i} ({dates[i]}) -> {j} ({e}), {years} years")
    # The only day outside the usual seasons explicitly called a ten-year
    # anniversary has a one-day difference from the index. Show all neighbours.
    print("One day either side outside the usual seasons, any distance in years")
    for i, j in sorted(any_earlier):
        if i in outside:
            for span in earlier[j]:
                for e in span:
                    if any((dates[i] + timedelta(n)).timetuple()[1:3] == e.timetuple()[1:3]
                           for n in (-1, 1)):
                        print(f"  {i} ({dates[i]}) -> {j} ({e})")


def metadata(cache):
    load(HERE / "observations.tsv", INDEX, cache)
    for r in read_tsv(INDEX):
        if r["entry"] not in {"108", "109", "112"}:
            continue
        image = cache / unquote(urlsplit(r["link"]).path).removeprefix("/mayday/")
        print(image.name)
        for key, value in re.findall(
            rb'(xmp:(?:CreateDate|ModifyDate|CreatorTool)|stEvt:(?:softwareAgent|when|parameters))="([^"]+)"',
            image.read_bytes()
        ):
            print(" ", key.decode(), value.decode())


def hebrew(path):
    # Same source and rules for main-text words as the project's hearing study.
    if not path.is_file():
        raise FileNotFoundError(path)
    sys.path.insert(0, str(INDEX.resolve().parents[1] / "scripts"))
    from check_hearing import read

    verses = {k: v for k, (v, _) in read(path)}
    assert len(verses) == 23213
    for phrase in ("ויהי בעצם היום הזה", "בעצם היום הזה", "וינצלו את מצרים"):
        words = tuple(phrase.split())
        found = [key for key, v in verses.items()
                 if any(v[i:i + len(words)] == words for i in range(len(v) - len(words) + 1))]
        print(phrase, len(found), *found)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--hebrew", type=Path)
    options = parser.parse_args()
    calendar(*ledger())
    if options.cache:
        metadata(options.cache)
    if options.hebrew:
        hebrew(options.hebrew)
