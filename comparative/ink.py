"""Compare the workbook with early mail. Python 3.10+ and xlrd 2.x.

The original early-mail register was still a draft. Its 3-field screen is
optional so the two primary-source comparisons can be run independently.
"""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import re

from worksheet import HERE, INDEX, digest, local, output, read_tsv, text, words, workbook

NUMBER = {*range(1, 138), *range(391, 395), *range(399, 409), 416, 420, 421, 427}
EARLY = "ea6a7236ab7878c9dcb00d0b7c83e38b4727852ad3e4519d2806cf9e1b257931"
BOOKS = dict(
    Gen="Gen Genesis Gn", Exod="Ex Exo Exod Exodus", Deut="Deut Deuteronomy Dt",
    Judg="Judg Judges Jdg", Ezra="Ezra Ezr", Ps="Psa Ps Psalm Psalms Pss",
    Isa="Isa Isaiah Is", Jer="Jer Jeremiah", Dan="Dan Daniel Dn", Joel="Joel Jl",
    Hab="Hab Habakkuk Habakuk", Matt="Matt Matthew Mt Mat", Mark="Mark Mk Mar",
    Luke="Luke Lk Luk", John="John Jn Jhn", Acts="Acts Ac Act", Rom="Rom Romans",
    Eph="Eph Ephes Ephesians", Col="Col Colossians", Heb="Heb Hebrews",
    Rev="Revelation Revelations Rev Apocalypse Apoc",
)
for k, v in {"Kgs": "Kings Kgs Ki", "Cor": "Cor Corinthians Corin", "Tim": "Tim Timothy"}.items():
    for i in "12":
        BOOKS[i + k] = v


def targets():
    result = defaultdict(list)
    for r in read_tsv(INDEX.parent / "gestalt-list.tsv"):
        result[int(r["row"])].append(r["reference"])
    assert sorted(result) == list(range(2, 65))
    return result


def compile_pointer(ref):
    book, chapter, verse = ref.split(".")
    prefix = {"1": r"(?:I|1|First)\.?\s*", "2": r"(?:II|2|Second)\.?\s*"}.get(book[0], "")
    titles = "|".join(BOOKS[book].split())
    pattern = rf"(?<!\w){prefix}(?:{titles})\.?\s*{chapter}\s*[:.]\s*{verse}(?!\d)"
    return re.compile(pattern, re.I)


def fragments(cache, witnesses):
    present = {}
    for r in read_tsv(witnesses):
        w = r["entry"]
        if int(w[1:]) not in NUMBER:
            continue
        path = local(cache, r["source"])
        if path.suffix.lower() not in {".htm", ".html", ".txt"}:
            continue
        body = path.read_bytes()
        if digest(body) != r["sha256"]:
            raise ValueError(f"Unexpected copy of {w}")
        present[w] = text(body)
    assert len(present) == 151
    return present


def catalog(path):
    if digest(path.read_bytes()) != EARLY:
        print("Comparing a different edition of the mail register with the draft results")
    items = {}
    for r in read_tsv(path):
        if int(r["entry"][1:]) not in NUMBER:
            continue  # New releases can add later dates.
        label = r["entry"] + "." + r["item"]
        assert label not in items
        items[label] = " | ".join(r[f] for f in ("clue", "result", "note"))
    return items


def scan(docs, refs):
    clean = {w: re.sub(r"https?://\S+", " ", body, flags=re.I) for w, body in docs.items()}
    patterns = {x: compile_pointer(x) for v in refs.values() for x in v}
    found = {x: {w for w, page in clean.items() if pat.search(page)} for x, pat in patterns.items()}
    return {n: set.union(*(found[x] for x in group)) for n, group in refs.items()}


def spell(items):
    return ",".join(sorted(items)) or "-"


def checks(rows, refs, docs, items):
    flat = {w: " " + words(page) + " " for w, page in docs.items()}
    pointers = scan(docs, refs)
    register = scan(items, refs) if items is not None else None
    for r in rows:
        n = r.number
        exact = {w for w, body in flat.items() if r.sentence in body}
        idx = spell(register[n]) if register is not None else ""
        yield dict(row=str(n), style=r.style, targets=",".join(refs[n]), exact=spell(exact),
                   pointer=spell(pointers[n]), register=idx)


def table(records):
    yield tuple(records[0])
    for row in records:
        yield tuple(row.values())


def report(data, rows):
    strings = Counter(r.sentence for r in rows)
    places = Counter(t["targets"] for t in data)
    print("Rows with repeated wording or targets:",
          [r.number for r, t in zip(rows, data) if strings[r.sentence] > 1 or places[t["targets"]] > 1])
    for test in ("exact", "pointer", "register"):
        if not data[0][test]:
            continue
        for style in ("blue", "plain", "bold"):
            part = [d for d in data if d["style"] == style]
            hits = [int(d["row"]) for d in part if d[test] != "-"]
            print(test, style, f"{len(hits)}/{len(part)}", hits)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=INDEX.resolve().parents[1] / ".research")
    parser.add_argument("--witnesses", type=Path, default=INDEX.resolve().parents[1] / "prior/witnesses.tsv")
    parser.add_argument("--register", type=Path, help="optional prior/mail-early.tsv")
    parser.add_argument("--write", type=Path, help="destination file, requires --register")
    args = parser.parse_args()
    rows = workbook(args.cache)
    records = list(checks(rows, targets(), fragments(args.cache, args.witnesses),
                          catalog(args.register) if args.register else None))
    report(records, rows)
    if args.write:
        if not args.register:
            parser.error("--write requires --register")
        output(args.write, table(records))
    else:
        original = list(read_tsv(HERE / "ink.tsv"))
        for a, b in zip(original, records, strict=True):
            if not args.register:
                a["register"] = ""
            if a != b:
                raise ValueError(f"Difference at row {a['row']}: {a} vs {b}")
        print("Verified", "all columns" if args.register else "primary evidence columns")
