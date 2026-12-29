"""Recompute the reserved comparisons in first-reading.md, using Python 3.10+.

No network requests or dependencies. The inputs are human readings, not OCR.
Use --cache ../.research from comparative/ to verify local source files as well.
"""
import argparse
import csv
import hashlib
import re
from collections import Counter
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from pathlib import Path
from urllib.parse import unquote, urlsplit

HERE = Path(__file__).resolve().parent
CODES = "FAHBOLCYDRPMWSVGNT"
FRAME = set("FAHB")
EXPOSED = {58, 72, 73, 84}
BLOCKS = ("interleaved", "forward")


def block(day):
    if day.year > 2023:
        return "forward"
    return "interleaved" if day.year % 4 == 0 else "initial"


def occasion(day):
    if day.month == 5 or (day.month == 4 and day.day >= 24):
        return "spring"
    return {6: "June", 12: "December"}.get(day.month)


def read_tsv(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def load(inputs, index, cache=None):
    """Check the sheet ledger against the original index. Preserve index order."""
    sources = [r for r in read_tsv(index) if r["status"] == "main"]
    sheets = read_tsv(inputs)
    if len(sources) != 216 or len(sheets) != len(sources):
        raise ValueError("Expected the 216 main sheets from the study snapshot")
    dates, by_id, hashes = {}, {}, {}
    parts = Counter()
    for r, src in zip(sheets, sources):
        i = int(r["entry"])
        day = date.fromisoformat(r["date"])
        if (any(r[k] != src[k] for k in ("entry", "part", "date"))
                or r["source"] != src["link"] or r["block"] != block(day)
                or r["exposed"] != str(int(i in EXPOSED))):
            raise ValueError(f"Metadata or split mismatch for {i}.{r['part']}")
        parts[i] += 1
        if int(r["part"]) != parts[i] or dates.setdefault(i, day) != day:
            raise ValueError(f"Sheet sequence or date mismatch for {i}")
        codes = r["codes"]
        if codes != "-" and (not codes or codes != "".join(c for c in CODES if c in codes)):
            raise ValueError(f"Check codes for {i}.{r['part']}")
        by_id.setdefault(i, set()).update(set(codes) - {"-"})
        url = r["source"].partition("#")[0]
        digest = r["file_sha256"]
        if not re.fullmatch("[a-f0-9]{64}", digest) or hashes.setdefault(url, digest) != digest:
            raise ValueError(f"Check digest for {url}")
    if len(hashes) != 203 or list(dates) != [i for i in range(1, 130) if i not in (17, 33)]:
        raise ValueError("Archive files or entry sequence differ from the study snapshot")
    if cache:
        for url, digest in hashes.items():
            path = unquote(urlsplit(url).path)
            local = (cache / path.removeprefix("/mayday/")).resolve()
            if not local.is_relative_to(cache.resolve()) or hashlib.sha256(local.read_bytes()).hexdigest() != digest:
                raise ValueError(f"Check cached file for {url}")
    return dates, by_id


@dataclass(frozen=True)
class Pair:
    target: int
    annual: int | None
    previous: int | None
    why: str = ""

    def scores(self, marks, drop=(), omit=EXPOSED):
        if self.why:
            return self.why
        if omit.intersection((self.target, self.annual, self.previous)):
            return "exposed"
        target, a, b = (marks[k].difference(drop)
                        for k in (self.target, self.annual, self.previous))
        if not (target | a) or not (target | b):
            return "empty union"
        return (Fraction(len(target & a), len(target | a)),
                Fraction(len(target & b), len(target | b)))


def pairs(dates, blocks=BLOCKS):
    prior = []
    for i, day in dates.items():
        if block(day) in blocks:
            slot = occasion(day)
            year_ago = next((j for j in reversed(prior)
                             if dates[j].year < day.year and occasion(dates[j]) == slot), None) if slot else None
            last = prior[-1] if prior else None
            why = ""
            if slot is None:
                why = "other date"
            elif year_ago is None or last is None:
                why = "no predecessor"
            elif year_ago == last:
                why = "same source"
            yield Pair(i, year_ago, last, why)
        prior.append(i)


def summary(scores):
    usable = [s for s in scores if not isinstance(s, str)]
    n = len(usable)
    if not n:
        return "no scored cases"
    a, b = (sum(col) / n for col in zip(*usable))
    wins = sum(x > y for x, y in usable)
    losses = sum(x < y for x, y in usable)
    return (f"{n:2}   {wins:2} {losses:2} {n - wins - losses:2}    "
            f"{float(a):.6f} {float(b):.6f} {float(a-b):+.6f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=HERE / "observations.tsv")
    parser.add_argument("--index", type=Path, default=HERE.parent / "evidence" / "sources.tsv")
    parser.add_argument("--cache", type=Path, help="Also check the 203 original files")
    args = parser.parse_args()
    dates, marks = load(args.inputs, args.index, args.cache)
    cases = list(pairs(dates))
    print("ID   Date         A   B  A and B scores       Without FAHB        Exposed if included")

    def show(result):
        if isinstance(result, str):
            return result
        x, y = result
        return f"{str(x):>5} {str(y):>5}  {'A' if x > y else 'B' if x < y else '='}"

    for p in cases:
        full = p.scores(marks)
        extra = show(p.scores(marks, omit=set())) if full == "exposed" else ""
        print(f"{p.target:3}  {dates[p.target]} {p.annual or '-':>3} {p.previous or '-':>3}  "
              f"{show(full):20} {show(p.scores(marks, FRAME)):19} {extra}".rstrip())

    print("\nExposure   Codes Block         n    A  B  =    mean A   mean B   A minus B")
    for omit in (EXPOSED, set()):
        for drop in (set(), FRAME):
            for group in (*BLOCKS, "all"):
                scores = [p.scores(marks, drop, omit) for p in cases
                          if group == "all" or block(dates[p.target]) == group]
                print(f"{'excluded' if omit else 'included':10} {18 - len(drop):5} "
                      f"{group:13} {summary(scores)}")


if __name__ == "__main__":
    main()
