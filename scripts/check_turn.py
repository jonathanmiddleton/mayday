"""Check the letters, the helmsman passage, and the adjacent biblical texts.

Run at repository root. Default needs only the published tables.
--mail checks the local 420-file text corpus per screen_participation.py.
--sks ROOT takes the data/v1.9 directory in the Royal Danish Library's SKS_tei
(commit 27a6b110c24e97b381e010595b50f3ca3d4ca8c9).
--bibles needs the four eBible archives in .research/ext per chapters/turn.md.
No network calls and no source text in the output.
"""
import argparse
import csv
from pathlib import Path
import re
import xml.etree.ElementTree as ET


def tokens(text):
    return " ".join(re.findall(r"\w+", text.casefold()))


def check_tables():
    with open("evidence/replies.tsv", encoding="utf-8") as src:
        data = {r["entry"]: r for r in csv.DictReader(src, delimiter="\t") if r["part"] == "1"}
    for key, date, target in [
            ("W246", "2005-12-06", "77"), ("W251", "2006-03-24", ""),
            ("W252", "2006-04-14", "78"), ("W255", "2006-06-03", "79"),
            ("W256", "2006-06-16", "79"), ("W279", "2007-12-06", "82")]:
        assert (data[key]["header"][:10], data[key]["target"]) == (date, target)
        print(key, date, target or data[key]["match"])
    assert data['W251']['match'] == 'conflicting labels'


def check_mail():
    from screen_participation import body, read
    corpus = {k: " " + tokens(body(row)) + " " for k, row in read().items()
              if row["source"].lower().endswith((".txt", ".htm", ".html")) or k == "W395"}
    assert len(corpus) == 420
    for phrase, expected in [
            ("either or", "W251"), ("wait too long", "W251 W255 W256"),
            ("no middle ground", "W098 W255 W279"),
            ("third level", "W251 W252 W255"),
            ("at the right hand of the father", "W140 W214 W215 W255 W302 W319"),
            ("old blind horse", "W140"), ("challenger deep", "W246"),
            ("time is short", "W251 W381")]:
        matches = sorted(k for k, text in corpus.items() if " " + phrase + " " in text)
        assert matches == expected.split(), (phrase, matches)
        print(phrase, matches)


def check_sks(root):
    # Keep separate the author's words and the editors' comments.
    needle = "{http://www.w3.org/XML/1998/namespace}id"
    for work, expected, terms in [
            ("ee1", 0, []),
            ("ee2", 2, [("ee2-586", "161,6"), ("ee2-587", "161,7"),
                        ("ee2-628", "169,33"), ("ee2-629", "170,1")]),
            ("4t43", 0, [("_4t43-108", "138,3"), ("_4t43-202", "149,36"),
                         ("_4t43-402", "170,14"), ("_4t43-285", "172,1")])]:
        main = ET.parse(root / work / "txt.xml").find(".//{*}body")
        notes = ET.parse(root / work / "kom.xml").find(".//{*}body")
        body = " ".join("".join(main.itertext()).split())
        found = re.findall(r"\bStyrmand\b", body, flags=re.I)
        assert len(found) == expected, (work, found)
        refs = {n.get(needle): n for n in main.findall(".//{*}ref")}
        comments = {n.get(needle): n for n in notes.findall(".//{*}note")}
        for name, place in terms:
            assert refs[name].get("target") == "kom.xml#" + name
            assert comments[name].get("n") == place
        print(work, len(found), "occurrences of Styrmand", terms)
        citations = ["".join(n.itertext()).strip() for n in notes.iter() if n.get("type") == "bible"]
        nearby = sorted(set(x for x in citations if re.match(r"^(Matt 12|Luk 11)(?:,|$)", x)))
        print(work, "editors’ named parallels in Matthew 12 or Luke 11", nearby)
        if work.startswith("ee"):
            assert not set(nearby) - {"Matt 12,31", "Matt 12,36"}
        if work == "4t43":
            assert {"Matt 12,30", "1 Kor 4,2", "Jak 1,23-24", "Luk 11,21-22"} <= set(citations)


def check_bibles():
    from check_mirror import verses
    from check_gestalt import CACHE, CONVERT, data
    for ed in ("eng-kjv", "eng-asv"):
        lines = [line for line in data(CACHE / (ed + "-vpl.zip"), ed + "_vpl.txt")
                 if line.split()[0] in CONVERT]
        assert len(lines) == 31102
        wot = [s for s in lines if "wot" in tokens(s).split()]
        both = [" ".join(s.split()[:2]) for s in wot if "choose" in tokens(s).split()]
        print(ed, len(lines), len(wot), both)
        assert (len(wot), both) == ((10, ["PHI 1:22"]) if ed == "eng-kjv" else (0, []))
        burial = [" ".join(s.split()[:2]) for s in lines
                  if "bury" in tokens(s).split() and tokens(s).split().count("dead") >= 2]
        assert burial == ["GEN 23:6", "MAT 8:22", "LUK 9:60"]
        print(ed, "bury with dead twice", burial)
    for ed in ("grcbyz", "grcsbl"):
        rows = verses(ed)
        same = [r for r, words in rows.items() if words == rows["LUK 11:23"]]
        assert same == ["MAT 12:30", "LUK 11:23"]
        departure = [r for r, words in rows.items() if any(w.startswith("αναλυ") for w in words)]
        assert departure == ["LUK 12:36", "PHI 1:23", "2TI 4:6"]
        print(ed, len(rows), same, departure)
        burial = [r for r, words in rows.items()
                  if "νεκρουσ θαψαι τουσ εαυτων νεκρουσ" in " ".join(words)]
        plow = [r for r, words in rows.items() if "αροτρον" in words]
        stem = [r for r, words in rows.items() if any(w.startswith("αροτρ") for w in words)]
        forward = [r for r, words in rows.items() if "τα μεν οπισω" in " ".join(words)]
        assert burial == ["MAT 8:22", "LUK 9:60"] and plow == ["LUK 9:62"]
        assert stem == ["LUK 9:62", "LUK 17:7", "1CO 9:10"]
        assert forward == (["PHI 3:13"] if ed == "grcsbl" else ["PHI 3:14"])
        print(ed, "burial", burial, "plow", plow, "stem", stem, "things behind", forward)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sks", type=Path)
    ap.add_argument("--mail", action="store_true")
    ap.add_argument("--bibles", action="store_true")
    args = ap.parse_args()
    check_tables()
    if args.mail:
        check_mail()
    if args.sks:
        check_sks(args.sks)
    if args.bibles:
        check_bibles()
