"""Replicate the two controls in liberation.md.

Usage: python3 comparative/whole.py /path/to/volume11.pdf
The scan is the 928-PDF-page copy at
https://jungiancenter.org/wp-content/uploads/2023/09/vol-11-psychology-and-religion-west-and-east.pdf
Only short locators and counts are returned. Requires Python 3.10+ and PyMuPDF.
"""
import csv
import hashlib
from pathlib import Path
import re
import sys

import pymupdf


def sections(file):
    print("sha256", hashlib.sha256(file.read_bytes()).hexdigest())
    with pymupdf.open(file) as doc:
        # Stop before the bibliography. Only the numbered text, so the final
        # endnotes (including Joyce) and the subject index are excluded.
        raw = " ".join(" ".join(p.get_text().split()) for p in doc.pages(0, 605))
    for bare in ("519 It is easy for the doctor", "529 Granted such tendencies"):
        assert raw.count(bare) == 1, bare
        raw = raw.replace(bare, "[" + bare[:3] + "]" + bare[3:])
    parts = re.split(r"\[(\d{1,4})\] ", raw)
    indices = list(map(int, parts[1::2]))
    assert indices == list(range(1, 1019))
    return dict(zip(indices, parts[2::2]))


def report(seq):
    print(len(seq), "numbered units")
    for words in ("totaliter aliter", "kierkegaard", "inside", "outside",
                  "inside outside", "mindfulness", "joyce", "wholly other"):
        matches = [
            i for i, t in seq.items()
            if all(re.search(r"\b" + w + r"\b", t, re.I) for w in words.split())
        ]
        print(words, len(matches), matches if len(matches) <= 20 else "")
    print("consecutive Latin phrase",
          [i for i, t in seq.items() if "totaliter aliter" in t.lower()])


def dates():
    with Path(__file__).with_name("references.tsv").open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file, delimiter="\t"))
    may = {int(r["entry"]) for r in rows if r["iso"] == "1989-05-01"}
    june = {int(r["entry"]) for r in rows if r["iso"].endswith("-06-25")}
    print("May 1989", len(may), "June 25", len(june), "both", sorted(may & june))
    for r in rows:
        if int(r["entry"]) in may & june:
            if r["iso"] == "1989-05-01" or r["iso"].endswith("-06-25"):
                print(r["entry"], r["part"], r["printed"], r["locator"])


if __name__ == "__main__":
    dates()
    text = sections(Path(sys.argv[1]))
    report({i: text[i] for i in range(759, 831)})
    report(text)
