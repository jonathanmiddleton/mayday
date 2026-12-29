"""Retrospective tone-plan.md comparison. Python 3.10+, PyMuPDF and the local
image text cache from scripts/index_text.py. No execution of content from HTML.
"""
import argparse
import io
import os
import subprocess
from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path
import re
import unicodedata

from worksheet import INDEX, digest, local, read_tsv, text


def tokens(s):
    return tuple(re.findall("[a-z]+", unicodedata.normalize("NFKC", s).casefold()))


def rescan(path, part, destination):
    """One block, English, for all sheets including rendered PDF pages."""
    if destination.is_file():
        return destination.read_text()
    import pymupdf
    from PIL import Image
    if path.suffix.lower() == ".pdf":
        with pymupdf.open(path) as document:
            pixmap = document[part - 1].get_pixmap(dpi=200)
            page = Image.frombytes("RGB", (pixmap.width, pixmap.height), pixmap.samples)
    else:
        with Image.open(path) as source:
            page = source.convert("RGB")
    page = page.convert("L")
    page.info.clear()
    factor = min(3, 3000 / max(page.size))
    if factor > 1:
        page = page.resize([int(d * factor) for d in page.size], Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    page.save(buf, format="PNG")
    ocr = subprocess.run(["tesseract", "stdin", "stdout", "-l", "eng", "--psm", "6"],
                         input=buf.getvalue(), capture_output=True, check=True,
                         env={**os.environ, "OMP_THREAD_LIMIT": "1"})
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(ocr.stdout)
    return ocr.stdout.decode()


def printed(folder, reread=None):
    import pymupdf
    rows = read_tsv(INDEX)
    pages = {}
    for row in rows:
        if row["status"] != "main":
            continue
        source = local(folder, row["link"])
        key = row["entry"] + "." + row["part"]
        if reread:
            source_text = rescan(source, int(row["part"]), reread / (key + ".txt"))
        elif source.suffix.lower() == ".pdf":
            with pymupdf.open(source) as doc:
                source_text = doc[int(row["part"]) - 1].get_text()
        else:
            ocr = (folder / "ocr" / source.relative_to(folder)).with_suffix(".txt")
            source_text = ocr.read_text(errors="replace") if ocr.exists() else ""
        pages[key] = tokens(source_text)
    assert len(pages) == 216
    return pages


def letters(folder):
    rows = read_tsv(INDEX.resolve().parents[1] / "prior" / "witnesses.tsv")
    items = {}
    for row in rows[:427]:
        path = local(folder, row["source"])
        if path.suffix.lower() not in {".htm", ".html", ".txt"}:
            continue
        blob = path.read_bytes()
        if digest(blob) != row["sha256"]:
            raise ValueError("Different version of " + row["entry"])
        items[row["entry"]] = tokens(text(blob))
    assert len(items) == 419
    return items


@dataclass(frozen=True, order=True)
class Run:
    archive: int
    sheet: int
    count: int

    def far(self, other):
        return (self.archive + self.count + 4 <= other.archive
                and (self.sheet + self.count + 4 <= other.sheet
                     or other.sheet + other.count + 4 <= self.sheet))

    def locations(self):
        return f"{self.archive + 1},{self.sheet + 1},{self.count}"


def extend(a, s, i, j, n):
    left = 0
    while i - left > 0 and j - left > 0 and a[i-left-1] == s[j-left-1]:
        left += 1
    while i + n < len(a) and j + n < len(s) and a[i+n] == s[j+n]:
        n += 1
    return Run(i - left, j - left, n + left)


def spans(seq, n):
    for i in range(len(seq) - n + 1):
        yield i, seq[i:i+n]


def collect(archives, sheets, n):
    index = defaultdict(lambda: defaultdict(list))
    for sheet, s in sheets.items():
        for j, words in spans(s, n):
            index[words][sheet].append(j)
    result = defaultdict(dict)
    for archive, a in archives.items():
        for i, words in spans(a, n):
            where = index.get(words)
            if not where:
                continue
            for sheet, positions in where.items():
                hits = result[archive, sheet]
                for j in positions:
                    run = extend(a, sheets[sheet], i, j, n)
                    hits[run] = min(len(where), hits.get(run, len(where)))
    return result


def compare(archives, sheets, n):
    hits = collect(archives, sheets, n)
    for cap in (3, len(sheets)):
        one = set()
        two = {}
        for key, matches in hits.items():
            runs = sorted(r for r, freq in matches.items() if freq <= cap)
            if runs:
                one.add(key)
            candidates = ((x, y) for x, y in combinations(runs, 2) if x.far(y))
            def lengths(pair):
                return sorted(x.count for x in pair)
            best = max(candidates, key=lengths, default=None)
            if best:
                two[key] = best
        yield cap, one, two


def particulars(archives, sheets):
    """Follow-up checks prompted by the close reading, not the specified test."""
    from returns import HERE, links
    network = links(read_tsv(HERE / "references.tsv"))
    print(len(network), "earlier links")
    print("cites May 2003", sorted(i for i, j in network if j == 69))
    print("also cites May 1992", sorted(i for i, j in network if j == 69 and (i, 40) in network))
    targets = (1, 9, 16)
    for start in targets:
        print("cites", start, sorted(i for i, j in network if j == start))
    for a, b in combinations(targets, 2):
        print("cites both", a, b, sorted(i for i, j in network if j == a and (i, b) in network))
    print("short pages", sum(len(words) <= len(archives["W331"]) for words in archives.values()))
    for pattern in (r"adam fell", r"leagues beyond", r"sound of the tone", r"sleep good",
                    r"juneteenth", r"epiphany|ephiphany", r"sergius",
                    r"advanced? proceedings", r"ain t no co in see dents", r"kairotic moment",
                    r"follow the(?:ir)?", r"footsteps", r"make every effort", r"on the spit",
                    r"triangulate", r"feather river", r"pelagian devils", r"stalin", r"killed at"):
        def matches(data):
            regex = re.compile(r"\b(?:" + pattern + r")\b")
            return [key for key, words in data.items() if regex.search(" ".join(words))]
        print(pattern, "print", *matches(sheets), "archive", *matches(archives))


def sergius(sbl, byzantine):
    from rings import BYZ, GRC, read
    for source, name, checksum in ((sbl, "grcsbl", GRC), (byzantine, "grcbyz", BYZ)):
        book = read(source, name, checksum)
        for start in ("σεργι", "χειραγ"):
            print(name, start, [(v, w) for v, terms in book.items() for w in terms if w.startswith(start)])


def checks():
    assert tokens("Foo 8 bar, BAR’s end >") == ("foo", "bar", "bar", "s", "end")
    a, b = "abcd", "efgh"
    for space in range(7):
        first = tuple(a + "." * space + b)
        for second in (tuple(a + "_" * 4 + b), tuple(b + "_" * 4 + a)):
            # Both orders, and an outside sheet with just the second run.
            one = {"X": first}
            two = {"A": second, "B": tuple(b)}
            rare, full = compare(one, two, 4)
            assert len(rare[1]) == 2 and rare[1:] == full[1:]
            assert len(rare[2]) == int(space >= 4)
    # A long passage on a single diagonal cannot qualify twice.
    assert not next(compare({"X": tuple("abcdefghijklm")}, {"A": tuple("abcdefghijklm")}, 4))[2]
    rare, full = compare({"X": tuple("abcd....efgh")}, dict.fromkeys("ABCD", tuple("efgh----abcd")), 4)
    assert not rare[1] and len(full[2]) == 4
    # The first four words are common, the fifth makes the phrase rare.
    data = dict.fromkeys("ABCD", tuple("abcde....fghi"))
    data["E"] = tuple("abcdx....fghj")
    rare, full = compare({"X": tuple("abcdx____fghj")}, data, 4)
    assert rare[2] == {("X", "E"): (Run(0, 0, 5), Run(9, 9, 4))}


def main(folder, out, reread):
    checks()
    sheets, archives = printed(folder, reread), letters(folder)
    for name, data in (("sheets", sheets), ("archive", archives)):
        print(name, len(data), sum(map(len, data.values())), "words")
        print("empty", *(k for k, seq in data.items() if not seq))
        print("1-11", *(k for k, seq in data.items() if 0 < len(seq) < 12))
    particulars(archives, sheets)
    rows = ["length\tmax_sheets\tarchive\tsheet\tfirst\tsecond"]
    for n in (4, 5, 6):
        for cap, one, two in compare(archives, sheets, n):
            print(n, cap, "one+", len(one), "two+", len(two),
                  "archive", len({a for a, s in two}), "sheets", len({s for a, s in two}),
                  "W331/16.1", two.get(("W331", "16.1")))
            for (a, s), (x, y) in sorted(two.items()):
                rows.append(f"{n}\t{cap}\t{a}\t{s}\t{x.locations()}\t{y.locations()}")
    if out:
        out.write_text("\n".join(rows) + "\n")
        print("locations in each run are 1-based archive word, sheet word, length")
        hashes = [f"{key}\t{len(seq)}\t{digest(' '.join(seq).encode())}" for key, seq in sheets.items()]
        out.with_suffix(".inputs.tsv").write_text("sheet\twords\tsha256\n" + "\n".join(hashes) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("folder", type=Path)
    p.add_argument("--out", type=Path)
    p.add_argument("--reread", type=Path, help="output directory for fresh Tesseract reads, reusing existing sheets")
    p.add_argument("--greek", nargs=2, type=Path, help="optional SBL and Byzantine VPL zip files, as for rings.py")
    args = p.parse_args()
    if args.greek:
        sergius(*args.greek)
    main(args.folder, args.out, args.reread)
