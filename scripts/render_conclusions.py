"""Printable reading copy of the two conclusions.

From the project root, use Python 3.10+ with ReportLab 4 and Liberation 2
Serif and Sans (regular, bold, italic, bold italic). Set MAYDAY_FONTS to
their folder if it isn't in a usual installation location. The script reads
the two Markdown essays, handles only their inline conventions, checks
the section boundaries and lays out one shared closing paragraph.
"""
from html import escape
import os
from pathlib import Path
import re
from urllib.parse import urljoin
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

OUT = Path("output/pdf/mayday-mystery.pdf")
PROJECT = "https://github.com/jonathanmiddleton/mayday"
BASE = PROJECT + "/blob/main/"
FONTS = [
    Path(os.getenv("MAYDAY_FONTS", ".")),
    Path("/usr/share/fonts/truetype/liberation2"),
    Path("/usr/share/fonts/truetype/liberation"),
    Path("/usr/share/fonts/liberation"),
    Path("/Library/Fonts"),
    Path.home() / "Library/Fonts",
    *Path.home().glob(".cache/codex-runtimes/*/dependencies/native/"
                      "libreoffice-headless/libreoffice/*.app/Contents/Resources/fonts/truetype")
]
PAGE = 612, 792
X, W = 66, 480
INK, TEAL, RED = "#202A30", "#005F66", "#992E21"
RULE, QUIET = "#B8C6C2", "#495F62"
LINKS = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
DASHES = str.maketrans({c: "-" for c in "‐‑‒–—−"})


def fonts():
    root = next((d for d in FONTS if (d / "LiberationSerif-Regular.ttf").is_file()), None)
    if not root:
        raise RuntimeError("Install Liberation fonts or set MAYDAY_FONTS")
    for family in ("Serif", "Sans"):
        variants = ["Regular", "Bold", "Italic", "BoldItalic"]
        names = [family + ("-" + v if v != "Regular" else "") for v in variants]
        for name, variant in zip(names, variants):
            filename = root / f"Liberation{family}-{variant}.ttf"
            fm.registerFont(TTFont(name, str(filename)))
        fm.registerFontFamily(family, *names)


def blocks(path, counts):
    text = Path(path).read_text(encoding="utf-8").translate(DASHES)
    parts = [a.strip().split("\n\n") for a in re.split(r"(?m)(?=^#)", text) if a.strip()]
    if [len(p) - 1 for p in parts] != counts:
        raise ValueError("Review pagination of " + path)
    assert text.count("](") == len(LINKS.findall(text))
    for part in parts:
        part[0] = part[0].lstrip("# ")
    return parts


def inline(s, folder=""):
    def emphasis(txt):
        txt = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", escape(txt, quote=False))
        txt = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", txt)
        for words in ("total social/theological transformation", "an early look",
                      "reading them together", "who lived long ago",
                      "a personal significance", "as well as their content"):
            txt = txt.replace(words, words.replace(" ", "\u00a0"))
        return txt
    out = []
    end = 0
    for match in LINKS.finditer(s):
        out.append(emphasis(s[end:match.start()]))
        url = urljoin(BASE + folder, match.group(2))
        out.append(f'<link href="{escape(url)}" color="{TEAL}">{emphasis(match.group(1))}</link>')
        end = match.end()
    out.append(emphasis(s[end:]))
    return "".join(out)


class Page:
    def __init__(self, c, number, heading):
        self.c = c
        self.folder = "comparative/" if number > 4 else ""
        self.y = 730
        self.number = number
        name = "Main investigation" if number <= 4 else "Independent comparison"
        mark = f"p{number}"
        c.bookmarkPage(mark)
        c.addOutlineEntry(heading, mark)
        self.word(X, 751, "THE MAYDAY MYSTERY", 9, RED, spacing=1.3)
        self.word(X + W, 751, name.upper(), 8.6, QUIET, right=True, spacing=1)
        self.line(X, 742, X + W, 742)
        self.line(X, 48, X + W, 48)
        self.word(X, 29, "Open the evidence", 9, TEAL)
        c.linkURL(BASE + self.folder + ("conclusion.md" if self.folder else "CONCLUSION.md"),
                  (X, 24, X + 84, 42), relative=0)
        self.word(X + 94, 29, "Text in teal links to sources and further reading.", 9, QUIET,
                  face="Sans")
        self.word(X + W, 28, f"{number}  /  8", 10, INK, right=True)

    def line(self, x1, y1, x2, y2, color=RULE, weight=.6):
        self.c.setStrokeColor(HexColor(color))
        self.c.setLineWidth(weight)
        self.c.line(x1, y1, x2, y2)

    def word(self, x, y, s, size, color=INK, face="Sans-Bold", right=False, spacing=0, center=False):
        length = fm.stringWidth(s, face, size) + (len(s)-1)*spacing
        if right:
            x -= length
        if center:
            x -= length/2
        assert X-1 <= x and x+length <= X+W+1, (s, x, length)
        t = self.c.beginText(x, y)
        t.setFont(face, size)
        t.setCharSpace(spacing)
        t.setFillColor(HexColor(color))
        t.textOut(s)
        t.setCharSpace(0)
        self.c.drawText(t)

    def par(self, s, size=13, lead=17, gap=9, face="Serif", color=INK, width=W, x=X):
        spec = ParagraphStyle("p", fontName=face, fontSize=size, leading=lead,
                              textColor=HexColor(color), splitLongWords=0, embeddedHyphenation=0)
        p = Paragraph(inline(s, self.folder), spec)
        _, h = p.wrap(width, PAGE[1])
        self.y -= h
        p.drawOn(self.c, x, self.y)
        self.y -= gap

    def heading(self, text, size=26, gap=11):
        self.par(text, size, size * 1.12, gap, face="Serif-Bold")

    def end(self):
        print(f"Page {self.number} ends at {self.y:.1f} pt from bottom")
        self.c.showPage()
        return self.y

    def margins(self):
        """Use positions in the 48-link list. Show each of the nine actual choices."""
        self.y -= 4
        y, x = self.y, X+88
        self.line(X, y, X+W, y)
        self.word(X, y-16, "APRIL 2000", 8.8, RED, spacing=.65)
        self.word(x, y-16, "48 links in Hance’s index", 9.5, QUIET, "Sans")
        self.word(X+W, y-16, "Both margins pick 13 and 33", 9.5, RED, right=True)
        right = set(range(1, 34, 4))
        left = set(range(48, 7, -5))
        assert right & left == {13, 33} and len(right) == len(left) == 9
        for i in range(1, 49):
            mx = x+(i-1)*(W-96)/47
            both = i in right & left
            if both:
                self.line(mx, y-35, mx, y-54, RED, 1)
            for yy, picks in [(y-35, right), (y-54, left)]:
                self.c.setFillColor(HexColor(RED if both else TEAL if i in picks else RULE))
                self.c.circle(mx, yy, 3 if i in picks else 1.1, fill=1, stroke=0)
            if both or i in (1, 48):
                self.word(mx, y-71, str(i), 9.2, RED if both else QUIET, center=True)
        self.word(X, y-38, "Right, step 4", 9.7)
        self.word(X, y-57, "Left, step 5", 9.7)
        self.line(X, y-82, X+W, y-82)
        self.y = y-96

    def grid(self):
        """Only the relevant rectangle of the grid. The two legs are cell counts."""
        top = self.y
        x = X+22
        dx, dy = 29, 18
        for a in range(4):
            for b in range(5):
                self.c.setFillColor(HexColor(RULE))
                self.c.circle(x+a*dx, top-9-b*dy, 1.45, stroke=0, fill=1)
        a, b = x+3*dx, top-9-4*dy
        self.line(x, top-9, a, b, RULE, .8)
        self.line(x, top-9, a, top-9, TEAL, 1.8)
        self.line(a, top-9, a, b, TEAL, 1.8)
        for xx, yy, color in [(x, top-9, TEAL), (a, top-9, RED), (a,b,TEAL)]:
            self.c.setFillColor(HexColor(color))
            self.c.circle(xx, yy, 3.8, stroke=0, fill=1)
        self.word(x-8, top-12, "Γ₂", 10.5, TEAL, right=True)
        self.word(a+10, top-12, "Ireton", 10.5, RED)
        self.word(a+10, b-3, "Geddes", 10.5, TEAL)
        self.line(X+183, top-3, X+183, top-87)
        xx = X + 204
        self.word(xx, top-15, "A TURN ON THE 2004 PAGE", 9.2, RED, spacing=.72)
        self.y = top-25
        self.par("From Chemnitz (Γ₂), move three columns right and four rows down. "
                 "The triangle works in grid units. The distances on paper differ.",
                 11.5, 15.8, 0, "Sans", QUIET, W-208, xx)
        self.y = top-103

    def results(self, table):
        rows = [[v.strip() for v in line.strip("|").split("|")] for line in table.splitlines()]
        assert len(rows) == 6 and all(len(row) == 2 for row in rows)
        self.y -= 4
        for i, row in enumerate(rows[:1] + rows[2:]):
            y = self.y
            self.line(X, y, X+W, y, TEAL if not i else RULE, 1.0 if not i else .55)
            ends = []
            for t, x, width in zip(row, [X+1, X+213], [191, W-214]):
                self.y = y-8
                self.par(t, 12.35 if i else 10.5, 15.95 if i else 13, 8.2,
                         "Serif" if i else "Sans-Bold", INK if i else TEAL, width, x)
                ends.append(self.y)
            self.y = min(ends)
        self.line(X, self.y, X+W, self.y, TEAL)
        self.y -= 16

    def comparisons(self):
        y = self.y-11
        self.word(X, y, "RECURRING WORDS AND MOTIFS   /   21 COMPARISONS", 9.5, RED, spacing=.7)
        for count, start, label, color in [
                (16, 0, "16 wins", TEAL), (2, 16, "2 losses", RED), (3, 18, "3 ties", QUIET)]:
            x = X + start * 22.5
            for i in range(count):
                self.c.setFillColor(HexColor(color))
                self.c.rect(x+i*22.5, y-26, 19, 12, fill=1, stroke=0)
            self.word(x, y-40, label, 9.4, color)
        self.y = y-59

    def group(self, sections):
        for i, paragraph in enumerate(sections, 1):
            if paragraph.startswith("**"):
                title, txt = paragraph[2:].split("** ", 1)
                if i > 1:
                    self.y -= 5
                self.line(X, self.y, X+W, self.y)
                self.y -= 12
                self.par(title.rstrip("."), 16, 20, 6, "Serif-Bold", RED)
            else:
                txt = paragraph
            self.par(txt, 13.25, 17.45, 11)


def make():
    fonts()
    a = blocks("CONCLUSION.md", [4, 4, 7, 4, 2, 2, 3, 2])
    b = blocks("comparative/conclusion.md", [3, 4, 3, 4, 3, 3])
    assert a[7][1] == b[5][1] and b[5][2] == "---"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    c = Canvas(str(OUT), pagesize=PAGE, invariant=True, pageCompression=1,
               initialFontName="Serif", initialFontSize=12)
    c.setTitle("The Mayday Mystery | Two conclusions")
    c.setAuthor("Mayday investigation")
    c.setSubject("What readers are asked to do, what the notices promise, and how two accounts fared")
    ends = []

    p = Page(c, 1, a[0][0])
    p.heading(a[0][0], 30, 6)
    p.word(X, p.y - 9, "TWO CONCLUSIONS    /    DECEMBER 2026", 8.8, QUIET, spacing=.66)
    p.word(X+W, p.y - 9, "Second reading on page 5", 9.4, TEAL, right=True)
    c.linkRect("", "p5", (X+W-132, p.y-15, X+W, p.y+4), relative=0, thickness=0)
    p.y -= 26
    for s in a[0][1:]:
        p.par(s, 13.2, 17.25, 10)
    p.y -= 5
    p.heading(a[1][0], 20, 6)
    for s in a[1][1:]:
        p.par(s, 13.2, 17.25, 10)
    ends.append(p.end())

    p = Page(c, 2, a[2][0])
    p.heading(a[2][0])
    for i, s in enumerate(a[2][1:], 1):
        p.par(s, 12.75, 16.7, 8.5)
        if i == 2:
            p.margins()
    ends.append(p.end())

    p = Page(c, 3, a[3][0])
    p.heading(a[3][0])
    for s in a[3][1:]:
        p.par(s, 12.65, 16.6, 9)
    p.y -= 7
    p.heading(a[4][0], 20, 7)
    for s in a[4][1:]:
        p.par(s, 12.65, 16.6, 9)
    ends.append(p.end())

    p = Page(c, 4, a[5][0])
    p.heading(a[5][0])
    for s in a[5][1:]:
        p.par(s, 13.55, 18.3, 12)
    p.y -= 5
    p.heading(a[6][0], 21)
    for s in a[6][1:]:
        p.par(s, 13.55, 18.3, 12)
    p.y -= 6
    p.line(X, p.y, X+W, p.y)
    p.y -= 14
    p.par(a[7][2], 10.2, 13.5, 3, "Sans-Bold")
    ends.append(p.end())

    p = Page(c, 5, b[0][0])
    p.heading(b[0][0], 26.25, 6)
    p.par(b[0][1], 12.4, 15.2, 12, color=QUIET, width=400)
    for s in b[0][2:]:
        p.par(s, 12.8, 16.65, 8.5)
    p.heading(b[1][0], 19.5, 7)
    for i, s in enumerate(b[1][1:], 1):
        p.par(s, 12.8, 16.65, 9)
        if i == 2:
            p.grid()
    ends.append(p.end())

    p = Page(c, 6, b[2][0])
    p.heading(b[2][0])
    p.par(b[2][1], 13.35, 17.5, 16)
    p.comparisons()
    p.results(b[2][2])
    p.par(b[2][3], 13.35, 17.5)
    ends.append(p.end())

    p = Page(c, 7, b[3][0])
    p.heading(b[3][0], 26, 16)
    p.group(b[3][1:])
    ends.append(p.end())

    p = Page(c, 8, b[4][0])
    p.heading(b[4][0])
    for s in b[4][1:]:
        p.par(s, 13.45, 18.55, 12)
    p.y -= 6
    p.line(X, p.y, X+W, p.y, RED, 1.25)
    p.y -= 28
    p.word(X, p.y, a[7][0].upper(), 10.2, RED, spacing=1.2)
    p.y -= 13
    p.par(a[7][1], 18.4, 24, 21, "Serif", INK, W-8)
    p.line(X, p.y, X+W, p.y)
    p.y -= 15
    p.par(b[5][3], 9.1, 13.5, 3, "Sans")
    ends.append(p.end())

    if min(ends) < 50:
        raise ValueError("Layout extends into footer, adjust paragraph styles before saving.")
    c.save()


if __name__ == "__main__":
    make()
