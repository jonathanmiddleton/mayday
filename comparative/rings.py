"""Check the verse indices in under.md, gold.md and winepress.md. Python 3.10+.

    python3 -B comparative/rings.py grcsbl_vpl.zip grcbyz_vpl.zip
    python3 -B comparative/rings.py grcsbl_vpl.zip --cache .research

The second command checks the public texts listed in prior/witnesses.tsv as well.
No images or attached files are searched by the text check.
"""
import argparse
import re
from pathlib import Path
from unicodedata import category, normalize

from whence import GRC, audit, read
from worksheet import INDEX, digest, local, read_tsv, text


BYZ = "55f52c4aad7389451ce20bd6ae18955bfe117a3cf561a1c31b21348ecc459b3d"


def verses(source, name, sha):
    book = read(source, name, sha)
    # Match surface forms as whole words after whence.read normalization. Combine
    # biblos and biblion. These checks test co-occurrence, not grammatical dependency.
    books = set("βιβλοσ βιβλου βιβλω βιβλον βιβλουσ βιβλιον βιβλιω βιβλιου βιβλια βιβλιοισ".split())
    mind = set("νουσ νοοσ νοι νουν".split())
    wisdom = set("σοφια σοφιασ σοφιαν".split())
    anger = set("θυμοσ θυμου θυμον θυμοι".split())
    wrath = set("οργη οργησ οργην".split())
    audit("book + of life (same verse only)", book, books, {"ζωησ"})
    audit("book + of life + foundation", book, books, {"ζωησ"}, {"καταβολησ", "καταβολην"})
    audit("mind + wisdom", book, mind, wisdom)
    audit("called + chosen (plural nominative)", book, {"κλητοι"}, {"εκλεκτοι"})
    press = {"ληνοσ", "ληνου", "ληνον"}
    audit("winepress", book, press)
    audit("thymos, verse 19", {v: w for v, w in book.items() if v.endswith(":19")}, anger)
    audit("orge, verse 5", {v: w for v, w in book.items() if v.endswith(":5")}, wrath)
    print("verses with thymos, with orge", *(sum(not x.isdisjoint(w) for w in book.values())
                                              for x in (anger, wrath)))
    print("repeated orge", ", ".join(v for v, w in book.items()
                                      if sum(x in wrath for x in w) >= 2))
    audit("both anger nouns", book, anger, wrath)
    audit("both genitives", book, {"θυμου"}, {"οργησ"})
    audit("winepress + thymos", book, press, anger)
    audit("both orge forms", book, {"οργην"}, {"οργησ"})
    audit("silver + gold (datives)", book, {"αργυριω"}, {"χρυσιω"})
    for phrase in ("ἑξακόσιοι ἑξήκοντα ἕξ", "τοῦ θυμοῦ τῆς ὀργῆς",
                   "ἔβαλεν εἰς τὴν ληνὸν", "ὀργὴν ἐν ἡμέρᾳ ὀργῆς"):
        needle = "".join(c for c in normalize("NFD", phrase) if category(c) != "Mn").casefold()
        places = [v for v, w in book.items() if f" {needle} " in f" {' '.join(w)} "]
        print(phrase, len(places), ", ".join(places))


def letters(folder):
    entries = read_tsv(INDEX.resolve().parents[1] / "prior" / "witnesses.tsv")
    pages = {}
    for row in entries[:427]:
        path = local(folder, row["source"])
        if path.suffix.lower() not in {".htm", ".html", ".txt"}:
            continue
        raw = path.read_bytes()
        if digest(raw) != row["sha256"]:
            raise ValueError(f"Check edition for {row['entry']}")
        pages[row["entry"]] = " ".join(text(raw).split())
    print("plain text or HTML", len(pages), "of", len(entries[:427]))
    for pattern in (r"\b666\b", "book of life", "gabriel", r"\bluther\b",
                    r"\b(0?5[/.-]19|19[/.-]0?5)\b", r"\b(may|mai|mei)\s+19(th)?\b",
                    r"\b19(th)?\s+(may|mai|mei)\b", r"\b(pentecost|pingst|pinkster\w*|pfingsten)\b"):
        ids = [i for i, t in pages.items() if re.search(pattern, t, re.I)]
        print(pattern, len(ids), ", ".join(ids))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("greek", type=Path)
    parser.add_argument("byzantine", type=Path, nargs="?")
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    verses(args.greek, "grcsbl", GRC)
    if args.byzantine:
        verses(args.byzantine, "grcbyz", BYZ)
    if args.cache:
        letters(args.cache)
