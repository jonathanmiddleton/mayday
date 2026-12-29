"""Recreate way.tsv with the input specified in way-plan.md and treasury-methods.md.
Python 3.10+. Run separately with --greek for the two eBible.org verse archives.

    python3 -B comparative/way.py TSK.zip > way.tsv
    python3 -B comparative/way.py TSK.zip --details
    python3 -B comparative/way.py --german deu1912_vpl.zip freaks205.html
    python3 -B comparative/way.py --greek grcsbl_vpl.zip grcbyz_vpl.zip
"""
import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path
from zipfile import ZipFile

from rings import BYZ, GRC, read
from treasury import CH, INDEX, KEYS, OB, load

WISDOM = "1Cor.2.7"
CHART = "Jas.1.17"
ROMANS = "Rom.11.33"
FELLOWSHIP = "Eph.3.9"
GLASS = "1Cor.13.12"
COMMAND = "Deut.7.2"
SOURCES = (WISDOM, CHART, ROMANS, FELLOWSHIP, GLASS, COMMAND)
LENGTH = 17
STARTS = [i for i in range(len(KEYS) - LENGTH + 1)
          if CH[KEYS[i]] == CH[KEYS[i + LENGTH - 1]]]
OT_END = INDEX["Matt.1.1"]
JOB = INDEX["Job.28.12"]
LETTER = tuple(KEYS[JOB:JOB + LENGTH])


def german(edition, html):
    for file, expected in [(edition, "076e9866b93308f96066b4fe92c1d72f223a383a3837e1a37c2e349e6090acc4"),
                           (html, "198d5e88df4a81ad425c52c5f5af9ad4146cfa2f51f0a328eb61b876cb3ad0ac")]:
        if hashlib.sha256(file.read_bytes()).hexdigest() != expected:
            print("Archive changed, check version of", file.name, file=sys.stderr)
    with ZipFile(edition) as archive:
        data = archive.read("deu1912_vpl.txt").decode("utf-8-sig").splitlines()
    lines = [s.split(" ", 2)[2] for s in data if re.match(r"JOB 28:(1[2-9]|2[0-8]) ", s)]
    mail = html.read_text(encoding="latin-1")
    fragment = mail[mail.index("Wo will man"):].split("</pre>", 1)[0]
    tokens = re.compile("[a-zäöüß]+")
    a = tokens.findall(" ".join(lines).lower())
    b = tokens.findall(fragment.lower())
    print("Job verses", len(lines), "tokens in 1912 and email", len(a), len(b), "identical", a == b)
    assert len(lines) == 17 and len(a) == 241 and a == b


def check_text(archive, name, sha):
    words = read(archive, name, sha)
    for roots in (("ανεξερευν", "ανεξεραυν"), ("ανεξιχνιαστ",), ("αετ",),
                  ("εζησε",), ("ανεζησε",), ("φρεατ",),
                  ("εσοπτρ",), ("κατοπτριζ",)):
        hits = [(v, w) for v, parts in words.items() for w in parts if w.startswith(roots)]
        print("/".join(roots), len(hits), *(f"{v} {w}" for v, w in hits))
    print("exact εζησεν", *(v for v, parts in words.items() if "εζησεν" in parts))

    # Surface prefixes in the same recorded verse, not a lemmatized search.
    for roots in (("μυστηρι", "αποκεκρυμ", "αιων"), ("σοφι", "πλουτ"),
                  ("σοφι", "γνωσε"), ("εσοπτρ", "προσωπ"), ("ανεξιχνιαστ", "πλουτ")):
        hits = [k for k, parts in words.items()
                if all(any(w.startswith(r) for w in parts) for r in roots)]
        print("+".join(roots), len(hits), ", ".join(hits))


def labels(ids):
    return " ".join(sorted(ids, key=INDEX.get)) or "-"


def compare(out, title, mode, links):
    # Starts in each target's inverse index. A stretch cannot cross a chapter.
    direct = {t: {k for k, refs in links.items() if t in refs} for t in SOURCES}
    windows = {t: {i for i in STARTS if any(k in direct[t] for k in KEYS[i:i + LENGTH])}
               for t in SOURCES}
    all_three = (FELLOWSHIP, CHART, GLASS)
    tests = [(), *((t,) for t in SOURCES), (WISDOM, CHART), (WISDOM, CHART, ROMANS),
             (WISDOM, FELLOWSHIP), (WISDOM, GLASS), all_three, (WISDOM, *all_three),
             (WISDOM, CHART, COMMAND)]
    for targets in tests:
        starts = set.intersection(*(windows[t] for t in targets)) if targets else set(STARTS)
        chapters = {CH[KEYS[i]] for i in starts}
        ot = {CH[KEYS[i]] for i in starts if i < OT_END}
        # Independent check of the selected stretch without working backwards.
        passes = set(targets).issubset(set().union(*(links[k] for k in LETTER)))
        assert passes == (JOB in starts)
        nearby = [i for i in starts if CH[KEYS[i]] == "Job.28"]
        detail = " ".join(dict.fromkeys(CH[KEYS[i]] for i in sorted(starts)))
        if len(chapters) > 30:
            detail = "over 30 chapters"
        verse = targets[0] if len(targets) == 1 else None
        forward = labels(k for k in LETTER if verse in links[k]) if verse else "-"
        reverse = labels(links[verse].intersection(LETTER)) if verse else "-"
        out.writerow([title, mode, " ".join(targets) or "all", len(starts), len(chapters),
                      len(ot), int(passes), len(nearby), forward, reverse, detail or "-"])


def explain(title, mode, links):
    # Explorations beyond the specified windows. Include direction and distances.
    print(title, mode)
    print("individual verse with both", labels(k for k in KEYS
          if {WISDOM, CHART} <= links[k]))
    pairs = {WISDOM, CHART, ROMANS}
    # The pearls in Job 28:18 suggested adding Revelation 21:21 after the tally.
    fourth = "Rev.21.21"
    for required in (pairs, pairs | {fourth}):
        fine = [i for i in STARTS if required <= set().union(*(links[v]
                for v in KEYS[i:i + LENGTH]))]
        print("17 verses", labels(required), len(fine), "starts", labels(KEYS[i] for i in fine))
    # Distinguish chapter context, exact verses and reverse links.
    anchors = {"Isa.40.12", "Isa.40.13", "Isa.40.14"}
    for source in (anchors, {"Isa.40.22"}):
        ends = set().union(*(links[v] for v in source))
        print(labels(source), "to any of the chapters",
              labels(v for v in ends if CH[v] in {"Job.28", "Rom.11", "1Cor.2", "Jas.1"}))
    print("to 21:21 from Job", labels(v for v in LETTER if fourth in links[v]))
    for k in ("1Cor.4.1", "1Cor.4.7", "Col.2.3", "Col.2.12", "Jas.3.17",
              "1Cor.13.12", "Jas.1.23", "2Cor.3.18", "Eph.3.8", "Eph.3.9",
              "Rom.11.33", "Job.28.21", "Rev.8.12", "Rev.8.13", "Luke.17.37",
              "Matt.24.29", "Rev.19.17", "Isa.40.13", "Isa.40.22", "Isa.40.31",
              "Job.28.7", "Job.28.17", "1Cor.2.16", "Rom.11.34", "Rev.6.15",
              "Rev.21.21", "Isa.2.19", "Isa.2.20", "Job.28.18", "Isa.40.12", "Isa.40.14"):
        selected = set(SOURCES) | set(LETTER) | {
            "Jas.1.23", "2Cor.3.18", "Eph.3.8", "Col.2.3", "Rev.8.12", "Rev.8.13",
            "Luke.17.37", "Matt.24.28", "Matt.24.29", "Rev.19.17", "Job.39.30",
            "Joel.2.31", "Acts.2.20", "Rom.11.34", "1Cor.2.16", "Isa.40.13",
            "Isa.2.19", "Isa.2.20", "Rev.6.15", "Rev.21.11", "Rev.21.21", "Rev.4.7",
            "Job.28.7"}
        print(k, "→", labels(links[k] & selected))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("module", type=Path, nargs="?")
    parser.add_argument("--greek", type=Path, nargs=2)
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--german", type=Path, nargs=2)
    args = parser.parse_args()
    if sum(map(bool, (args.greek, args.german, args.module))) != 1:
        parser.error("Choose one of TSK.zip, --greek or --german")
    if args.german:
        german(*args.german)
        return
    if args.greek:
        check_text(args.greek[0], "grcsbl", GRC)
        check_text(args.greek[1], "grcbyz", BYZ)
        return
    assert LETTER[-1] == "Job.28.28"
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    if not args.details:
        out.writerow(["dataset", "targets", "require", "windows", "chapters", "OT_chapters",
                      "Job28_12_28", "Job28_windows", "from_letter", "to_letter", "chapter_list"])
    for title, path in (("TSK", args.module), ("OpenBible", OB)):
        for single in (False, True):
            refs = load(path, title == "TSK", single=single)
            mode = "single" if single else "ranges"
            if args.details:
                explain(title, mode, refs)
            else:
                compare(out, title, mode, refs)


if __name__ == "__main__":
    main()
