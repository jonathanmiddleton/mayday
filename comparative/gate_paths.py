"""Count retrospective returns via one to four different verses of Revelation.

    python3 -B comparative/gate_paths.py TSK.zip grcsbl_vpl.zip grcbyz_vpl.zip

No downloads. See gates-method.md, treasury-methods.md and under.md for inputs.
CrossWire TSK 1.4 is public domain. OpenBible.info derivatives under CC BY 4.0.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from pathlib import Path
import sys

from rings import BYZ, GRC, read
from treasury import BOOK, CH, INDEX, KEYS, OB, SHEET, load

START, FINISH = "Acts.12.10", "Acts.12.11"
ROUTE = ("Rev.3.7", "Rev.21.5", "Rev.19.9", "Rev.22.6")
REV = {k for k in KEYS if BOOK[k] == "Rev"}


def selected(path, name, sha):
    verses = read(path, name, sha)
    write, true, faithful = set(), set(), set()
    for v, row in verses.items():
        if not v.startswith("REV "):
            continue
        k = "Rev." + v.split()[1].replace(":", ".")
        if "γραψον" in row:
            write.add(k)
        if {"αληθινοσ", "αληθινοι", "αληθιναι"}.intersection(row):
            true.add(k)
        if {"πιστοσ", "πιστοι"}.intersection(row):
            faithful.add(k)
    keep = true & (faithful | write)
    print("write + true", sorted(write & true, key=INDEX.get), file=sys.stderr)
    print("faithful + true", sorted(faithful & true, key=INDEX.get), file=sys.stderr)
    assert set(ROUTE) <= keep <= true <= REV
    return keep, true


def between(k, step):
    n = INDEX[k] + step
    if 0 <= n < len(KEYS) and CH[k] == CH[KEYS[n]]:
        return KEYS[n]
    return None


def calc(refs, keep, broader, out):
    # A source outside Revelation cites the first verse of the route, and
    # the last verse cites the source's next (or previous) verse.
    arrival = defaultdict(set)
    returns = defaultdict(set)
    edges = {}
    for a, dest in refs.items():
        if a in REV:
            edges[a] = sorted(dest & REV, key=INDEX.get)
            for step in (1, -1):
                returns[a, step] = {between(y, -step) for y in dest - REV} - {None}
        else:
            for x in dest & REV:
                arrival[x].add(a)
    counts = Counter()
    distinct = defaultdict(set)
    labeled = ("all-Rev", "true", "true-plus")
    modes = (REV, broader, keep)
    details = set()

    def track(path):
        for step in (1, -1):
            hits = arrival[path[0]] & returns[path[-1], step]
            if hits:
                for group, subset in zip(labeled, modes):
                    if all(x in subset for x in path):
                        distinct[group, step, len(path)].update(hits)
                        counts[group, step, len(path)] += len(hits)
                        if group == "true-plus":
                            details.update((step, h, path) for h in hits)
        if len(path) < 4:
            for v in edges[path[-1]]:
                if v not in path:
                    track(path + (v,))

    for x in sorted(REV, key=INDEX.get):
        if arrival[x]:
            track((x,))
    for step in (1, -1):
        eligible = {k for k in KEYS if k not in REV and between(k, step)}
        for group in labeled:
            seen = set()
            total = 0
            for n in (1, 2, 3, 4, 0):
                if n:
                    starts = distinct[group, step, n]
                    routes = counts[group, step, n]
                    seen.update(starts)
                    total += routes
                else:
                    starts, routes = seen, total
                assert starts <= eligible
                out("counts", step, group, n or "1-4", len(eligible), len(eligible & SHEET),
                    len(starts), len(starts & SHEET), routes, int(START in starts), "-", "-", "-")
    for step, h, p in sorted(details):
        out("case", step, "true-plus", len(p), "-", "-", "-", "-", "-", "-",
            h, " ".join(p), between(h, step))
    assert (1, START, ROUTE) in details
    # Serial check of each edge, independent of the enumeration.
    assert all(b in refs[a] for a, b in zip((START,) + ROUTE, ROUTE + (FINISH,)))


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("tsk", type=Path)
    p.add_argument("sbl", type=Path)
    p.add_argument("byz", type=Path)
    p.add_argument("--within-book", action="store_true")
    p.add_argument("--same-chapter", action="store_true",
                   help="sensitivity check retaining links within a chapter")
    args = p.parse_args()
    # whence.read prints a summary. Keep it out of the TSV.
    from contextlib import redirect_stdout
    with redirect_stdout(sys.stderr):
        groups = selected(args.sbl, "grcsbl", GRC)
        assert groups == selected(args.byz, "grcbyz", BYZ)
    print("edition mode type step group length eligible on_sheet starts sheet_starts paths includes_Acts12v10 "
          "start route finish".replace(" ", "\t"))
    for label, path in (("TSK", args.tsk), ("OpenBible", OB)):
        for single in (True, False):
            d = load(path, label == "TSK", single=single, within=args.within_book,
                           same_chapter=args.same_chapter)
            mode = "single" if single else "expand"

            def emit(*row):
                print(label, mode, *row, sep="\t")

            calc(d, *groups, emit)
