"""Locate the five repetitions independently in ISE Q1 and F1. See senses.md.

Run with Python 3.10+, beautifulsoup4, and a folder containing LrQ1.html and
LrF1.html from https://internetshakespeare.uvic.ca/doc/Lr_{Q1,F1}/complete/.
Use the .line and .speaker editorial markup. No scene boundaries assumed.
"""
import hashlib
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup


def read(data):
    book = BeautifulSoup(data, "html.parser")
    for line in book.select(".line"):
        number = line.find(class_="tln")
        if not number:
            continue
        tln = number["id"].split("-")[-1]
        for element in line.select("a.milestone"):
            element.decompose()
        # Some individual letters have their own tags. Join the type before
        # collapsing all spaces and punctuation.
        text = re.sub("[^a-z]+", "", line.get_text().lower())
        m = re.search("(poore?)?tomsacold", text)
        if not m:
            continue
        cold = line.find(string=lambda x: x and "cold" in x.lower())
        speaker = cold.find_previous(class_="speaker")
        before = speaker.find_previous(class_="speaker")["title"]
        after = cold.find_next(class_="speaker")["title"]
        yield (tln, bool(m[1]), before, speaker["title"], after)


if __name__ == "__main__":
    for version in ("Q1", "F1"):
        data = (Path(sys.argv[1]) / f"Lr{version}.html").read_bytes()
        print(version, hashlib.sha256(data).hexdigest())
        for row in read(data):
            print(*row, sep="\t")
