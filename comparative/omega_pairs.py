"""Retrospective test in omega-plan.md, Python 3.10+.

    python3 -B comparative/omega_pairs.py .research --reread local-reread \
        --out /tmp/omega-hits.tsv --digest /tmp/omega-pages.tsv

Uses the same read-only caches and Tesseract options as tone.py. Emits no
comment text. The input starting line, lengths and offsets identify the hits.
"""

from argparse import ArgumentParser
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from itertools import permutations
from math import factorial
from pathlib import Path
import re

import pymupdf

from omega import GRID as GRID_HASH
from returns import HERE, INDEX, ledger, links
from tone import digest, local, printed, read_tsv, text, tokens
from triangle import GRID, X, Y

# Each target is reassigned as a group across all the cells naming that date.
# Include both halves of the box that spans two columns on the left of row 8.
# The month in "5/01/03" and "5/1/03" is the same. May 1972 has no notice.
DATES = {
    25: [(6, 5), (6, 6), (10, 7)],
    29: [(3, 5)],
    34: [(5, 7)],
    36: [(5, 5)],
    48: [(1, 5)],
    54: [(12, 7)],
    56: [(7, 2)],
    59: [(7, 3)],
    69: [(7, 2), (8, 1), (8, 2), (9, 3)],
}
TARGETS = tuple(DATES)
L = len(TARGETS)
MARKS = re.compile(rb"<(pre|/pre|hr)\b[^>]*>", re.I)


def grid_text(path):
    if sha256(path.read_bytes()).hexdigest() != GRID_HASH:
        raise ValueError("Use the newspaper PDF at /mayday/texts/04_may1.pdf")
    result = {}
    with pymupdf.open(path) as pdf:
        page = pdf[0]
        for r, c in sorted(GRID):
            box = pymupdf.Rect(X[c-1], Y[r-1], X[c], Y[r])
            words = page.get_text(clip=box)
            # Join single hyphens at line ends, leaving dashes between phrases.
            result[(r, c)] = tokens(re.sub(r"(?<=[A-Za-z])-[ \t]*\n\s*(?=[A-Za-z])", "", words))
    print("grid", len(result), "with any a-z", sum(map(bool, result.values())))
    assert result[(6, 3)] == tokens("the unavoidable propaedeutic for the main event")
    return result


def sections(blob):
    marks = list(MARKS.finditer(blob))
    for i, match in enumerate(marks):
        if match[1].lower() == b"pre":
            end = marks[i+1].start() if i+1 < len(marks) else len(blob)
            yield blob.count(b"\n", 0, match.start()) + 1, tokens(text(blob[match.end():end]))


def conversations(folder, dest):
    sources = {r["discussion"]: r["entry"] for r in read_tsv(INDEX)}
    assert len(sources) == 133 and len(set(sources.values())) == 133
    pages, blocks, checks = {}, {}, []
    for url, entry in sources.items():
        raw = local(folder, url).read_bytes()
        pages[entry, 0, 1] = tokens(text(raw))
        chunks = list(sections(raw))
        for i, (line, words) in enumerate(chunks, 1):
            blocks[entry, i, line] = words
        checks.append([entry, len(chunks), len(pages[entry, 0, 1]), digest(raw), url])
    if dest:
        output(dest, ("entry", "blocks", "page_tokens", "sha256", "url"), checks)
    print("blocks", len(blocks), "nonempty", sum(map(bool, blocks.values())), "pages", len(pages))
    return blocks, pages


def target_reading(folder, cache):
    pages = printed(folder, cache)
    record = "reread.inputs.tsv" if cache else "tone.inputs.tsv"
    old = {r["sheet"]: r["sha256"] for r in read_tsv(HERE / record)}
    assert old.keys() == pages.keys()
    changed = [k for k, v in pages.items() if digest(" ".join(v).encode()) != old[k]]
    if changed:
        print("Different reads from", record, *changed)
    return {k: v for k, v in pages.items() if int(k.split(".")[0]) in TARGETS}


def index(texts, n):
    idx = defaultdict(list)
    for key, words in texts.items():
        for i in range(len(words) - n + 1):
            idx[words[i:i+n]].append((key, i))
    return idx


def pairs(blocks, grid, sheets, n):
    # The order of the two disjoint stretches in the comment is immaterial.
    grid_idx, sheet_idx = index(grid, n), index(sheets, n)
    for key, words in blocks.items():
        g, s = [], []
        for start in range(len(words) - n + 1):
            span = words[start:start+n]
            g.extend((start, *hit) for hit in grid_idx.get(span, ()))
            s.extend((start, *hit) for hit in sheet_idx.get(span, ()))
        for a, rc, i in g:
            for b, sheet, j in s:
                if abs(a-b) >= n:
                    yield key, rc, int(sheet.split(".")[0]), (sheet, a+1, b+1, i+1, j+1)


def distance(rc, cell):
    return sum(abs(x-y) for x, y in zip(rc, cell))


def permutecount(masks):
    # Each mask records the blocks satisfied when one target occupies one
    # slot. Bitwise union prevents duplicate counts if several placements work.
    score = sum_any(masks[i][i] for i in range(L)).bit_count()
    live = [i for i, row in enumerate(masks) if any(row)]
    counts = Counter()
    for assignment in permutations(range(L), len(live)):
        covered = sum_any(masks[i][j] for i, j in zip(live, assignment))
        counts[covered.bit_count()] += factorial(L-len(live))
    assert sum(counts.values()) == factorial(L) and counts[score] > 0
    return score, sum(v for k, v in counts.items() if k >= score), dict(sorted(counts.items()))


def sum_any(group):
    result = 0
    for n in group:
        result |= n
    return result


def test(blocks, grid, sheets, n, method, unit, details):
    ids, anywhere, close, displayed = {}, set(), set(), set()
    masks = [[0 for _ in TARGETS] for _ in TARGETS]
    for key, rc, target, offsets in pairs(blocks, grid, sheets, n):
        bit = 1 << ids.setdefault(key, len(ids))
        row = masks[TARGETS.index(target)]
        for j, slot in enumerate(TARGETS):
            if any(distance(rc, cell) == 1 for cell in DATES[slot]):
                row[j] |= bit
        for cell in DATES[target]:
            gap = distance(rc, cell)
            if gap == 0:
                continue
            anywhere.add(key)
            if gap == 1:
                close.add(key)
            # One pair of offsets is enough per block and cell combination.
            k = (key, rc, target, cell)
            if k not in displayed:
                details.append([method, unit, n, *key, *rc, target, *cell, gap, *offsets])
                displayed.add(k)
    actual, ge, counts = permutecount(masks)
    assert len(close) == actual
    print(method, unit, n, "any", len(anywhere), "adjacent", actual,
          "at least", ge, "out of", factorial(L), counts)


def output(path, keys, rows):
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, delimiter="\t", lineterminator="\n")
        writer.writerow(keys)
        writer.writerows(rows)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--reread", type=Path, required=True)
    parser.add_argument("--digest", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    assert set(TARGETS) == {j for i, j in links(ledger()[1]) if i == 71}
    grid = grid_text(args.folder / "texts" / "04_may1.pdf")
    blocks, pages = conversations(args.folder, args.digest)
    details = []
    for name, cache in [("first", None), ("second", args.reread)]:
        sheets = target_reading(args.folder, cache)
        for unit, texts in [("block", blocks), ("page", pages)]:
            for n in (5, 3, 4, 6, 7):
                test(texts, grid, sheets, n, name, unit, details)
    if args.out:
        output(args.out, ("read", "unit", "words", "discussion", "block", "line",
                          "quoted_row", "quoted_col", "target", "date_row", "date_col",
                          "steps", "sheet", "in_comment_grid", "in_comment_target",
                          "in_cell", "in_sheet"), details)


if __name__ == "__main__":
    main()
