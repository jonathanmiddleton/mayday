"""Inspect the surviving 2004 PDFs at the object level. Local copies, PyMuPDF."""
import argparse
from hashlib import sha256
from pathlib import Path

import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    "texts/04_may1.pdf": "71852580f9d9ee7dbb0fce5dac89bb4fdfac25865407a900aab046f4a7415ea4",
    "offsite/04-dec1.pdf": "4c83c75f8c9364ae237e4c1540fc73ef00a0466ddbbc9291938f5faf47aae51a",
}


def pictures(page):
    """One digest per image object in use, omitting masks and vector paths."""
    return {q["xref"]: sha256(page.parent.xref_stream_raw(q["xref"])).hexdigest()
            for q in page.get_image_info(xrefs=True) if q["xref"]}


def strokes(page):
    # Locate every painting of the round head. Sort by grid row, then x.
    q = [r for r in page.get_image_info(xrefs=True) if r["xref"] == 201]
    assert len(q) == 4 and len({r["digest"] for r in q}) == 1
    parts = page.get_drawings()
    counts = []
    for r in sorted(q, key=lambda x: (int(x["bbox"][1] // 20), x["bbox"][0])):
        x, y, right, bottom = r["bbox"]
        paths = [p for p in parts if p["type"] == "s" and p["rect"].x0 >= x
                 and p["rect"].x1 <= right and y-5 <= p["rect"].y0 <= y
                 and y <= p["rect"].y1 <= y + 3]
        assert len(paths) == 1
        p = paths[0]
        assert all(op == "l" for op, *_ in p["items"])
        n = len(p["items"])
        counts.append(n)
        print(f"Image 201 at ({x:.1f}, {y:.1f}) plus {n} line(s), width {p['width']:.2f} pt")
    assert counts == [1, 2, 3, 4]
    print("Next digit", [w[:5] for w in page.get_text("words") if w[4] == "5"])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, default=ROOT / ".research")
    cache = p.parse_args().cache
    tables = []
    for i, (relative, expected) in enumerate(SOURCES.items()):
        data = (cache / relative).read_bytes()
        if sha256(data).hexdigest() != expected:
            raise ValueError("Object numbers require the specified version of " + relative)
        with fitz.open(stream=data, filetype="pdf") as pdf:
            page = pdf[0]
            if not i:
                strokes(page)
            tables.append(pictures(page))
            print(relative, len(tables[-1]), "distinct image objects")
    g, h = tables
    pairs = [(x, y) for x in g for y in h if g[x] == h[y]]
    assert set(pairs) == {(215, 54), (235, 58), (230, 57), (240, 59), (225, 56), (220, 55)}
    for first, second in pairs:
        print(first, second, g[first])


if __name__ == "__main__":
    main()
