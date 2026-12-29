"""Post hoc NIV control at the cited verses, using copies of the linked chapters.

Read-only. Pass the directory containing chapter files named in worksheet-niv.tsv.
"""
import argparse
from collections import Counter
from pathlib import Path
import re

from ink import targets
from worksheet import HERE, INDEX, digest, output, read_tsv, text, words, workbook

BASE = "https://web.mit.edu/jywang/www/cef/Bible/NIV/NIV_Bible/"


def extract(raw):
    # Keep verse text, drop raised note numbers and the list of variant readings.
    data = re.findall(rb"<dt>\s*(\d+)\s*<dd>(.*?)(?=<dt>|</dl>|</ol>|<ol>|</body>)", raw, re.I | re.S)
    return {int(v): words(text(re.sub(rb"<sup>.*?</sup>", b"", content, flags=re.I | re.S)))
            for v, content in data}


def comparison(folder, cache):
    where = targets()
    for r in workbook(cache):
        refs = [v.split(".") for v in where[r.number]]
        book, chapter, _ = refs[0]
        assert all(a == book and b == chapter for a, b, _ in refs)
        fname = book.upper() + chapter + ".html"
        url = BASE + book.upper() + "%2B" + chapter + ".html"
        raw = (folder / fname).read_bytes()
        assert b":: NIV" in raw
        verses = extract(raw)
        seq = " ".join(verses[int(v)] for _, _, v in refs)
        hit = r.sentence in " " + seq + " "
        if r.number == 23:
            assert not hit
            assert r.sentence.strip() == seq.removesuffix("faith") + "faithfulness"
            assert "or faithfulness" in words(text(raw))
        yield dict(row=str(r.number), style=r.style, targets=",".join(where[r.number]),
                   exact=str(int(hit)), file=fname, sha256=digest(raw), source=url)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--cache", type=Path, default=INDEX.resolve().parents[1] / ".research")
    parser.add_argument("--write", type=Path, help="optional output file")
    args = parser.parse_args()
    rows = list(comparison(args.folder, args.cache))
    matches = {r["row"] for r in rows if r["exact"] == "1"}
    plain = [r["row"] for r in read_tsv(HERE / "worksheet.tsv")
             if r["discussion_entries"] != "-" and r["kjv"] == r["asv"] == "0"
             and r["row"] not in matches]
    print(len({r["file"] for r in rows}), "chapters", Counter(r["style"] for r in rows if r["row"] in matches))
    print(len(plain), "discussion, no Bible match", " ".join(plain))
    if args.write:
        output(args.write, [rows[0].keys(), *(row.values() for row in rows)])
    else:
        assert list(read_tsv(HERE / "worksheet-niv.tsv")) == rows
        print("Verified")
