"""Check the alternative readings of Heath, Euclid V.18, p. 171, in W136.

From the root with the files listed in chapters/measure.md, Python 3.10+ and xlrd.
No Bible or letter text is exported. The equivalent references are based on
eBible, CrossWire and OpenBible.info, with shared ancestry (see the chapter).
"""
import argparse
import csv
import io
import re
import sys
from collections import Counter

from check_gestalt import BOOKS, CACHE, CONVERT, ROOT, ROW, data, read_sheet
from check_mirror import verses, words as greek_words
sys.path.insert(0, str(ROOT / "comparative"))
import treasury as ts  # noqa E402

OUTPUT = ROOT / "evidence/order.tsv"
RECORDS = []
SOURCES = [v for v in ts.KEYS if v.endswith(".5.18")]
TARGETS = [v for v in ts.KEYS if v.endswith((".15.22", ".15.23"))]
assert list(dict.fromkeys(ts.BOOK.values())) == BOOKS


def record(source, question, population, observations, show=True):
    obs = list(observations)
    results = ", ".join(map(str, obs)) if show else ""
    RECORDS.append((source, question, population, len(obs), results))


def neighbors(rows):
    for before, after in zip(rows, rows[1:]):
        if before.rsplit(".", 1)[0] == after.rsplit(".", 1)[0]:
            assert int(before.split(".")[2]) + 1 == int(after.split(".")[2])
            yield before, after


def matches(tag, paragraphs, query, pattern):
    regex = re.compile(r"\b" + pattern + r"\b")
    out = [v for v, line in paragraphs.items() if regex.search(line)]
    record(tag, query, len(paragraphs), out, len(out) < 55)


def language(tag):
    source = "eng-" + tag
    texts = {}
    for line in data(CACHE / (source + "-vpl.zip"), source + "_vpl.txt"):
        book, ref, *rest = line.split()
        if book in CONVERT:
            key = CONVERT[book] + "." + ref.replace(":", ".")
            texts[key] = " ".join(re.findall("[a-z]+", " ".join(rest).lower()))
    assert list(texts) == ts.KEYS
    runs = list(neighbors(list(texts)))
    tokens = {r:set(s.split()) for r, s in texts.items()}
    for term in ("adam", "order"):
        record(tag, term, len(texts), (r for r in texts if term in tokens[r]), term == "adam")
    record(tag, "Adam and order within a verse", len(texts),
           (r for r, w in tokens.items() if {"adam", "order"} <= w))
    for a, b in (("adam", "order"), ("order", "adam")):
        record(tag, a + " then " + b, len(runs),
               (r + " " + s for r,s in runs if a in tokens[r] and b in tokens[s]))
    matches(tag, texts, "as … all … even so … all", r"as\b.*\ball\b.*\beven so\b.*\ball")
    matches(tag, texts, "as … all … so … all", r"as\b.*\ball\b.*\bso\b.*\ball")
    matches(tag, texts, "all … all", r"all\b.*\ball")
    matches(tag, texts, "as … even so", r"as\b.*\beven so")
    gospel = {r:s for r,s in texts.items() if ts.BOOK[r] in BOOKS[39:43]}
    matches(tag, gospel, "mercy + son of David",
            r"(?:mercy\b.*\bson of david|son of david\b.*\bmercy)")
    matches(tag, gospel, "have mercy + son of David",
            r"(?:have mercy\b.*\bson of david|son of david\b.*\bhave mercy)")


def greek(tag):
    texts = {r:" ".join(line) for r,line in verses(tag).items()}
    for word in ("ἐγείρεται", "ζωὴ ἐκ νεκρῶν"):
        pattern = re.compile(r"\b" + " ".join(greek_words(word)) + r"\b")
        record(tag, word + " occurrences", "all verse records",
               [r for r, text in texts.items() for _ in pattern.finditer(text)])
    matches(tag, texts, "τάγμα forms", "ταγμα(?:τι|τοσ|τα|των|σιν?)?")
    matches(tag, texts, "τάξις forms", "ταξ(?:ισ|ιν|ει|εωσ|εων|εισ|εσιν?)")
    a = "(?:ωσ|ωσπερ|καθωσ)"
    b = "(?:παντασ|παντεσ)"
    c = "ουτωσ?"
    gap = r"\b.*\b"
    for suffix in (" και", ""):
        matches(tag, texts, "ὡς etc … πάντας or πάντες … οὕτω(ς)" + suffix +
                " … πάντας or πάντες", gap.join([a, b, c + suffix, b]))
    matches(tag, texts, "πάντας or πάντες twice", b + gap + b)
    gospel = {k:v for k,v in texts.items() if k.split()[0] in ("MAT","MAR","LUK","JOH")}
    matches(tag, gospel, "ἐλέησον + υἱός or υἱέ + David",
            r"(?:ελεησον\b.*\bυι(?:οσ|ε) δαυε?ιδ|υι(?:οσ|ε) δαυε?ιδ\b.*\bελεησον)")


def worksheet():
    import xlrd
    read_sheet()
    wb = xlrd.open_workbook(ROOT / ".research/texts/Scriptures.xls", formatting_info=True)
    page = wb.sheet_by_name("Quotes")
    assert page.nrows == 64
    blue = {i for i in ROW if wb.font_list[wb.xf_list[page.cell(i-1,0).xf_index].font_index].colour_index == 12}
    record("xls", "blue rows, header 1", len(ROW), sorted(blue))
    assert {ROW[r][0] for r in (15,22,23)} == {"Ps.76.10", "Hab.2.3", "Hab.2.4"}
    for mod in (False, True):
        starts = range(2, 65 if mod else 57)
        triples = [tuple((i + k - 2) % 63 + 2 for k in (0, 7, 8)) for i in starts]
        label = "circular" if mod else "without wrap"
        hits = [tr for tr in triples if set(tr) <= blue]
        record("xls", "blue triple, " + label, len(triples), hits)
        record("xls", "blue, same chapter for pair, " + label, len(triples),
               (q for q in hits if ts.CH[ROW[q[1]][0]] == ts.CH[ROW[q[2]][0]]))
    record("xls", "blue if first quotation = 1", 3, [r for r in (16,23,24) if r in blue])


def references(use_ts, single):
    tag = ("TSK" if use_ts else "OB") + (" single" if single else " expanded")
    edges = ts.load(CACHE / "TSK.zip" if use_ts else ts.OB, use_ts,
                    same_chapter=True, single=single)

    def pairs(sources, targets):
        match = set(targets)
        return [a + " to " + b for a in sources for b in sorted(edges[a] & match, key=ts.INDEX.get)]
    for a,b,question in [(SOURCES, TARGETS, "5:18 to 15:22 or 23"),
                         (TARGETS, SOURCES, "15:22 or 23 to 5:18"),
                         (["Matt.9.27"], ["Matt.15.22", "Matt.15.23"], "mercy out"),
                         (["Matt.15.22","Matt.15.23"], ["Matt.9.27"], "mercy back"),
                         (["Ps.76.10"], ts.SHEET, "Psalm to worksheet")]:
        record(tag, question, len(a) * len(b), pairs(a,b))
    for v in ("Rom.5.18", "1Cor.15.22", "1Cor.15.23", "Matt.15.22", "Matt.15.33"):
        record(tag, v + " to worksheet", len(ts.SHEET), pairs([v],ts.SHEET))
    points = ["Matt.9.27", "Matt.9.29", "Matt.14.31", "Matt.15.22", "Matt.15.28",
              "Matt.15.33", "Mark.6.52", "Mark.7.18", "Mark.8.4", "Mark.8.17", "Mark.8.18"]
    for v in ("Matt.15.16", "Matt.15.22", "Matt.15.28", "Matt.15.33"):
        record(tag, v + " to selected Gospel verses", len(points), pairs([v],points))
    prev = {b:a for a,b in zip(BOOKS,BOOKS[1:])}
    for dest in TARGETS:
        if not dest.endswith(".22") or ts.BOOK[dest] not in prev:
            continue
        verses_before = [a for a in ts.KEYS if ts.BOOK[a] == prev[ts.BOOK[dest]]]
        record(tag, "previous book to " + dest, len(verses_before), pairs(verses_before,[dest]))
    # Loosen each coordinate. Apply the same criterion to every book.
    for prefix in ("5.18", "5.*", "*.18", "*.*"):
        allowed = [r for r in ts.KEYS if all(x == "*" or x == a
                   for x,a in zip(prefix.split("."), r.split(".")[1:]))]
        record(tag, prefix + " to 15:22 or 23", len(allowed)*len(TARGETS),
               pairs(allowed,TARGETS), False)
    # Later, exploratory controls. De Morgan's adjacent example (1849, p. 15).
    for c,v in ((17,23),(17,40)):
        dest = [k for k in ts.KEYS if k.endswith((f".{c}.{v}", f".{c}.{v+1}"))]
        record(tag, f"5:18 to {c}:{v} or {v+1}", len(SOURCES)*len(dest),
               pairs(SOURCES,dest))
    before = [k for k in ts.KEYS if k.endswith(".5.17")]
    record(tag, "5:17 to 15:22 or 23", len(before)*len(TARGETS), pairs(before,TARGETS))
    # Keep 5:18. Vary the first number from ten to twenty and second from 20 to 30.
    all_numbers = Counter(tuple(map(int, k.split(".")[1:])) for k in ts.KEYS)
    hits = Counter(tuple(map(int,k.split(".")[1:])) for s in SOURCES for k in edges[s])
    counts = Counter(hits[c,v]+hits[c,v+1] for c in range(10,21) for v in range(20,31)
                     if all_numbers[c,v] and all_numbers[c,v+1])
    for k in sorted(counts):
        record(tag, f"5:18 to c:v or v+1, 10..20 and 20..30, {k} link(s)",
               sum(counts.values()), range(counts[k]), False)
    # Count every edge from 5:18 to a verse in the next book.

    n = Counter(ts.BOOK[a] for a in ts.KEYS)
    across = [(a,b) for a in SOURCES for b in edges[a] if prev.get(ts.BOOK[b]) == ts.BOOK[a]]
    possible = sum(n[BOOKS[BOOKS.index(ts.BOOK[a])+1]] for a in SOURCES
                   if ts.BOOK[a] != BOOKS[-1])
    record(tag, "5:18 to any verse in next book", possible,
           sorted(a + " to " + b for a,b in across), len(across)<35)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    worksheet()
    record("KJV", "books with 5:18", len(BOOKS), SOURCES)
    for verse in ("22","23"):
        record("KJV", "books with 15:" + verse, len(BOOKS),
               [r for r in TARGETS if r.endswith("." + verse)])
    for tag in ("kjv","asv"):
        language(tag)
    for tag in ("grcsbl","grcbyz"):
        greek(tag)
    for single in (False, True):
        for tsk in (True, False):
            references(tsk, single)
    body = io.StringIO()
    out = csv.writer(body, delimiter="\t", lineterminator="\n")
    out.writerow(["edition", "test", "population", "count", "matches_when_short"])
    out.writerows(RECORDS)
    if args.check:
        assert OUTPUT.read_text() == body.getvalue()
    else:
        OUTPUT.write_text(body.getvalue())
    print(len(RECORDS), "results", OUTPUT)


if __name__ == "__main__":
    main()
