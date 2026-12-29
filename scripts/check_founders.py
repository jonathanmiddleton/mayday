"""Test two readings of the six figures in the second panel of June 2021.

Run at the root. The binary arithmetic needs only the standard library.
--mail uses the local text files described in screen_participation.py.
--memento path checks a raw replay of the 2007-10-24 copy of freaks187.html
against the published inventory. --print-ocr checks one fallible local pass.
No networking. No reproduction of the correspondence.
"""
import argparse
import csv
import hashlib
from itertools import combinations
from pathlib import Path
from check_turn import tokens


def rows():
    # Transcription in ordinary reading order. All three diagonals pass
    # through zeros. Treat them as zero irrespective of the stroke color.
    upper, lower = "001", "011"
    result = tuple(int(x, 2) for x in (upper, lower))
    assert result == (1, 3)
    assert int(upper + lower, 2) == 11
    assert int((upper + lower)[::-1], 2) == 52
    print("two rows", result, "joined", 11, "reversed", 52)
    options = ["".join("1" if j in pos else "0" for j in range(6))
               for pos in combinations(range(6), 3)]
    assert len(options) == 20
    for target in (result, result[::-1]):
        cases = [s for s in options if (int(s[:3], 2), int(s[3:], 2)) == target]
        print(target, cases)
        assert len(cases) == 1
    sums = [s for s in options if int(s[:3], 2) + int(s[3:], 2) == 4]
    assert sums == ["011001", "001011"]
    # The sum and joined number are consequences of the same two values.
    # The 20 arrangements are NOT equiprobable trials of an author's intent.
    print("ways to sum to four", len(sums), "of", len(options))


def hits(corpus, phrase):
    return sorted(k for k, t in corpus.items() if f" {phrase} " in t)


def mail():
    from screen_participation import body, read
    corpus = {k: " " + tokens(body(row)) + " " for k, row in read().items()
              if row["source"].lower().endswith((".txt", ".htm", ".html")) or k == "W395"}
    print(len(corpus), "readable files")
    assert len(corpus) == 420
    for phrase, expect in [
            ("triune god", "W146 W251 W309"),
            ("grace of the triune god", "W251"),
            ("both one", "W251"),
            ("and yet three", "W251"),
            ("kierkegaard", "W116 W177 W242 W251 W399"),
            ("either or", "W251")]:
        found = hits(corpus, phrase)
        assert found == expect.split(), (phrase, found)
        print(phrase, found)
    letter = corpus["W251"]
    sequence = ["grace of the triune god", "both one and and yet three",
                "luke 11 23", "kierkegaard", "either or", "live to 100"]
    pos = [letter.index(phrase) for phrase in sequence]
    assert pos == sorted(pos)
    print("order in W251 confirmed")


def ocr():
    files = list(Path(".research/print").glob("*.txt"))
    corpus = {int(p.stem[:3]): " " + tokens(p.read_text()) + " " for p in files}
    assert len(files) == len(corpus) == 129
    for phrase, expect in [("triune god", [111]), ("grace of the triune god", [111]),
                           ("founders", [60, 69, 111, 112])]:
        found = hits(corpus, phrase)
        assert found == expect, (phrase, found)
        print("OCR text only", phrase, found)


def verify(path):
    with open("prior/witnesses.tsv", encoding="utf8") as source:
        item = next(row for row in csv.reader(source, delimiter="\t") if row[0] == "W251")
    raw = path.read_bytes()
    assert len(raw) == int(item[5]) == 1755
    assert hashlib.sha256(raw).hexdigest() == item[6]
    print("matches W251", len(raw), "bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mail", action="store_true")
    parser.add_argument("--print-ocr", action="store_true")
    parser.add_argument("--memento", type=Path)
    a = parser.parse_args()
    rows()
    if a.mail:
        mail()
    if a.print_ocr:
        ocr()
    if a.memento:
        verify(a.memento)
