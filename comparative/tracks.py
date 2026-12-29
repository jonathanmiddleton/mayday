"""Check tracks-plan.md on two machine readings of the same 216 sheets.

Run from the project root after tone.py. Only the locations are published.
A match does not imply a quotation or the same sense of a phrase.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations, product
from pathlib import Path
import argparse

from returns import HERE, ledger, direction
from score import pairs, EXPOSED
from tone import digest, printed, read_tsv, extend, spans

DIVISIONS = (("interleaved", "initial"), ("forward",))
CHECKS = ((3, 2), (4, 2), (5, 2), (3, 127))


@dataclass(frozen=True, order=True)
class Hit:
    left: int        # Sheet number within earlier notice
    start: int       # First word, zero-based
    right: int       # Sheet number within later notice
    other: int       # First word, zero-based
    words: int

    def spaced(self, y):
        def apart(i, j):
            return i + self.words + 4 <= j or j + y.words + 4 <= i
        return ((self.left != y.left or apart(self.start, y.start))
                and (self.right != y.right or apart(self.other, y.other)))

    def fields(self):
        return f"{self.left},{self.start+1},{self.right},{self.other+1},{self.words}"


def index(notices, n):
    """Exact phrases → notices → all (sheet, first word) occurrences."""
    table = defaultdict(lambda: defaultdict(list))
    for (notice, part), words in sorted(notices.items()):
        for start, phrase in spans(words, n):
            table[phrase][notice].append((part, start))
    return table


def compare(notices, n, cap):
    by_pair = defaultdict(lambda: defaultdict(set))
    for phrase, at in index(notices, n).items():
        if len(at) > cap:
            continue
        for a, b in combinations(sorted(at), 2):
            for (i, x), (j, y) in product(at[a], at[b]):
                run = extend(notices[a, i], notices[b, j], x, y, n)
                key = Hit(i, run.archive, j, run.sheet, run.count)
                by_pair[a, b][key].add(phrase)
    both = {}
    for pair, hits in by_pair.items():
        ok = ((x, y) for x, y in combinations(sorted(hits), 2)
              if x.spaced(y) and len(hits[x] | hits[y]) > 1)
        choice = max(ok, key=lambda z: sorted(h.words for h in z), default=None)
        if choice:
            both[pair] = choice
    return set(by_pair), both


def checks():
    def compare_sample(*groups, cap=2):
        data = {(i, j): tuple(words.split()) for i, pages in enumerate(groups, 1)
                for j, words in enumerate(pages, 1)}
        return compare(data, 3, cap)
    a, b = "a b c", "x y z"
    for count in range(7):
        line = a + " p" * count + " " + b
        rev = b + " q" * 4 + " " + a
        one, two = compare_sample([line], [rev])
        assert one == {(1, 2)} and bool(two) == (count >= 4)
    # Two sites in one notice on separate sheets count. One phrase cannot suffice.
    assert compare_sample([a, b], [rev])[1][1, 2] == (Hit(1, 0, 1, 7, 3), Hit(2, 0, 1, 0, 3))
    assert not compare_sample([a, a], [a, a])[1]
    # Frequency counts notices not pages. Keep the first phrase twice.
    assert compare_sample([a, a, b], [a, b])[1]
    assert not compare_sample([a, a, b], [a, b], [b])[1]
    assert compare_sample([a, a, b], [a, b], [b], cap=3)[1]
    # A long exact match from which many seeds extend is still only one.
    assert not compare_sample([rev], [rev])[1]
    # The same seed alone does not suffice, but either of two distinct seeds can work.
    assert compare_sample([a+" d", a], [a+" d", a])[1]
    # Words separated by a page break cannot seed an extra match.
    assert not compare_sample([a, "x", "y z"], [a, b])[1]


def source(folder, reread, name):
    values = printed(folder, reread)
    checksums = read_tsv(HERE / (name + ".inputs.tsv"))
    if {r["sheet"]: (int(r["words"]), r["sha256"]) for r in checksums} != {
            k: (len(v), digest(" ".join(v).encode())) for k, v in values.items()}:
        raise ValueError("Machine text differs for " + name + " — compare inputs.tsv in tone.py")
    return {tuple(map(int, k.split("."))): v for k, v in values.items()}


def summary(dates, trials):
    for blocks in DIVISIONS:
        cases = [p for p in pairs(dates, blocks) if not p.why]
        for exclusion in (set(), EXPOSED):
            active = [p for p in cases if not exclusion.intersection((p.target, p.annual, p.previous))]
            counts = Counter(((p.annual, p.target) in trials, (p.previous, p.target) in trials)
                             for p in active)
            scores = [counts[k] for k in ((1, 0), (0, 1), (1, 1), (0, 0))]
            print("all" if not exclusion else "omit", "/".join(blocks), len(active), *scores)
            assert sum(scores) == len(active)


def main(folder, reread, out):
    checks()
    dates, _ = ledger()
    all_pairs = set(combinations(dates, 2))
    assert len(all_pairs) == 8001
    datasets = [source(folder, None, "tone"), source(folder, reread, "reread")]
    output = ["n\tcap\tearlier\tlater\tfirst_read_1\tfirst_read_2\tsecond_read_1\tsecond_read_2"]
    print("Totals for one, two. Then eligible N, season only, previous only, both, neither")
    for n, cap in CHECKS:
        (a, first), (b, second) = [compare(v, n, cap) for v in datasets]
        assert a | b <= all_pairs
        print("n", n, "cap", cap)
        for label, single, double in (("first", a, set(first)), ("second", b, set(second)),
                                      ("agree", a & b, first.keys() & second.keys())):
            print(label, len(single), len(double))
            summary(dates, double)
        for i, j in sorted(first.keys() | second.keys()):
            row = [str(n), str(cap), str(i), str(j)]
            for data in (first, second):
                row += [v.fields() for v in data[i, j]] if (i, j) in data else ["-", "-"]
            output.append("\t".join(row))
    if out:
        out.write_text("\n".join(output) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path, help="local .research folder")
    parser.add_argument("reread", type=Path, help="second machine reading as in tone.py")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    main(args.folder, args.reread, args.out)
