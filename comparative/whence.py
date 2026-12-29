"""List verse addresses only. Use eBible.org latVUC_vpl.zip and grcsbl_vpl.zip.

    python3 comparative/whence.py path/to/latVUC_vpl.zip path/to/grcsbl_vpl.zip

The textual editions are comparators, not proposed physical sources.
"""
import hashlib
import re
import sys
import unicodedata
import zipfile
from pathlib import Path

LAT = "e1fcace2c1a39bd37dfb2d4d413ca0ebda086f9a1aa6f71f2eb58fcede7faeaf"
GRC = "228f736335b5f9fb1de0057e519e68f904737be56e9aa289856990677909055e"
PANIS = set("panis panem pane panibus panum panes pani".split())
ARTOS = set("αρτοσ αρτου αρτω αρτον αρτε αρτοι αρτων αρτοισ αρτουσ".split())


def read(path, name, checksum):
    if hashlib.sha256(path.read_bytes()).hexdigest() != checksum:
        print("Different archive version. Compare results.", file=sys.stderr)
    with zipfile.ZipFile(path) as archive:
        lines = archive.read(name + "_vpl.txt").decode("utf-8-sig").splitlines()
    verses = {}
    for line in lines:
        book, location, *fragment = line.split(maxsplit=2)
        # Normalize accents and final sigma. Match whole words, not stems.
        words = unicodedata.normalize("NFD", fragment[0] if fragment else "")
        words = "".join(c for c in words if unicodedata.category(c) != "Mn").casefold()
        verses[book + " " + location] = re.findall(r"[^\W\d_]+", words)
    print(name, len(lines), "lines,", len(verses), "locations,", len({v.split()[0] for v in verses}), "books")
    return verses


def audit(label, verses, *tests):
    found = [v for v, words in verses.items() if all(not t.isdisjoint(words) for t in tests)]
    print(label, len(found), ", ".join(found))


if __name__ == "__main__":
    latin, greek = map(Path, sys.argv[1:])
    lat = read(latin, "latVUC", LAT)
    grc = read(greek, "grcsbl", GRC)
    audit("unde with bread", lat, {"unde"}, PANIS)
    audit("pothen with bread", grc, {"ποθεν"}, ARTOS)
    john = {v: words for v, words in grc.items() if v.startswith("JOH ")}
    audit("pothen in John", john, {"ποθεν"})
    audit("singular in John", john, {"ηδει"})
    audit("plural in John", john, {"ηδεισαν"})
    audit("both forms in John", john, {"ηδει"}, {"ηδεισαν"})
    audit("pothen and one of these two forms in John", john, {"ποθεν"}, {"ηδει", "ηδεισαν"})
