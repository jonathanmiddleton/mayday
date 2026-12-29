"""Summarize the post-test census and check its links. Python 3.10+, no network."""
import argparse
import csv
from collections import Counter
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
SYMBOLS = {".": "·", "?": "?", "+": "**+**", "-": "—"}
QUOTAS = {"A": 2, "B": 4}


def read(filename):
    with (HERE / filename).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def study():
    sheets = read("observations.tsv")
    first = {int(s["entry"]): s for s in sheets if s["part"] == "1"}
    sources = {f"{s['entry']}.{s['part']}": s["source"] for s in sheets}
    rows = read("continuity.tsv")
    ids = [int(r["entry"]) for r in rows]
    if len(sources) != 216 or len(ids) != 127 or ids != list(first):
        raise ValueError("Expected one row per main entry in the fixed study")
    for row, prior in zip(rows, ["-"] + list(map(str, ids))):
        n = int(row["entry"])
        if row["previous"] != prior or (row["B"] == "-") != (prior == "-"):
            raise ValueError(f"Wrong preceding notice at {n}")
        if (row["A"] == "-" or row["A"] not in SYMBOLS or row["B"] not in SYMBOLS
                or not row["reading"] or "|" in row["reading"]):
            raise ValueError(f"Check codes or prose at {n}")
        row.update({k: first[n][k] for k in ("block", "exposed", "date")})
    # These are the nine judgments already published in results.md.
    if [(int(r["entry"]), r["A"], r["B"]) for r in rows if r["block"] == "forward"] != [
            (i, ".", {124: "?", 127: "+"}.get(i, ".")) for i in range(121, 130)]:
        raise ValueError("Change to the original forward judgments")
    return rows, sources


def review(rows, sources):
    def link(k):
        key = k if "." in k else k + ".1"
        return f"[{key}]({sources[key]})"

    def expand(s):
        return re.sub(r"\{(\d+(?:\.\d+)?)\}", lambda m: link(m[1]), s)

    lines = [
        "# Participation and continuity, notice by notice", "",
        "A [retrospective comparison](calibration.md). The last nine judgments come from "
        "the [original results](results.md). The other rows are later readings, including "
        "all the earlier held-out notices. Dates follow the index. Open the first sheet of each "
        "pair or follow an extra link in the last column.", "",
        "**A** asks for explicit death and participation together. **B** asks for a concrete "
        "change from the immediately preceding main notice. **+** counts, **?** is arguable, "
        "**·** falls short and **—** means there is no comparison. Comments about events "
        "describe the story on the sheets. For most misses only the closer of the two "
        "possibilities needs discussion.", "",
        "See [data](continuity.tsv) and [reproduction](continuity.py).", "",
    ]
    for lower, upper, name in [(1, 31, "1981–90"), (32, 57, "Winter 1990 through 1999"),
                               (58, 87, "2000–09"), (88, 109, "2010–20"),
                               (110, 120, "2021–23"), (121, 129, "2024–26")]:
        lines += [f"## {name}", "",
                  "| Earlier | Arrival | Index date | A | B | What to check |",
                  "|---|---|---|:---:|:---:|---|"]
        for r in rows:
            if lower <= int(r["entry"]) <= upper:
                p = link(r["previous"]) if r["previous"] != "-" else "—"
                lines.append(f"| {p} | {link(r['entry'])} | {r['date']} | "
                             f"{SYMBOLS[r['A']]} | {SYMBOLS[r['B']]} | {expand(r['reading'])} |")
        lines.append("")
    return "\n".join(lines)


def summary(rows):
    def describe(label, subset):
        counts = []
        for k in QUOTAS:
            c = Counter(r[k] for r in subset)
            n = len(subset) - c["-"]
            counts.append(f"{k} {c['+']}+{c['?']}?/{n}")
        print(label, *counts)

    def entries(subset):
        return " ".join(r["entry"] for r in subset)

    before, forward = rows[:-9], rows[-9:]
    describe("All", rows)
    describe("Earlier", before)
    describe("Forward", forward)
    for lo, hi in [(1981, 1990), (1991, 1999), (2000, 2009), (2010, 2020), (2021, 2023)]:
        describe(f"{lo}-{hi}", [r for r in rows if lo <= int(r["date"][:4]) <= hi])
    describe("Previous nine", before[-9:])
    exposed = {r["entry"] for r in before if r["exposed"] == "1"}
    early = [r for r in before if r["block"] == "interleaved"]
    describe("Interleaved", early)
    describe("Interleaved away from exposure", [
        r for r in early if not exposed.intersection([r["entry"], r["previous"]])])
    for k, target in QUOTAS.items():
        print(k, "clear", entries(r for r in rows if r[k] == "+"))
        print(k, "possible", entries(r for r in rows if r[k] == "?"))
        # Use the same windows for both, omitting entry 1, which has no predecessor.
        for take in ["+", "+?"]:
            windows = [(before[j]["entry"], sum(r[k] in take for r in before[j-8:j+1]))
                       for j in range(9, len(before))]
            print(k, take, len(windows), "windows",
                  sorted(Counter(count for _, count in windows).items()))
            passed = [end for end, count in windows if count >= target]
            print(len(passed), "meet quota, end entries", " ".join(passed))
    direct = {(r["entry"], r["candidate"]) for r in read("references.tsv")
              if r["role"] in {"A", "C", "K"}}
    matches = [r for r in rows[1:] if (r["entry"], r["previous"]) in direct]
    describe("Cites predecessor by full date", matches)
    print("Date matches", entries(matches))
    print("Date and clear update", entries(r for r in matches if r["B"] == "+"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate continuity.md")
    args = parser.parse_args()
    ledger, links = study()
    output = review(ledger, links)
    path = HERE / "continuity.md"
    if args.write:
        path.write_text(output, encoding="utf-8")
    elif path.read_text(encoding="utf-8") != output:
        raise SystemExit("continuity.md differs. Run with --write to rebuild.")
    summary(ledger)
