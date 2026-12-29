"""Render the standalone second edition from ESSAY.md.

Run from the repository root with the Python, ReportLab and Liberation
fonts described in render_conclusions.py. The first edition stays intact.
"""
from pathlib import Path

from render_conclusions import (
    INK, PAGE, PROJECT, QUIET, RED, TEAL, W, X, Canvas, Page, blocks, fonts,
)

OUT = Path("output/pdf/mayday-mystery-v2.pdf")
TITLES = ("December 2026", "The archive", "Reading together", "The assembly",
          "Authorship and politics", "Method", "Conclusion")


class EssayPage(Page):
    def __init__(self, c, number, heading):
        self.c, self.number, self.y, self.folder = c, number, 730, ""
        mark = f"p{number}"
        c.bookmarkPage(mark)
        c.addOutlineEntry(heading, mark)
        self.word(X, 751, "THE MAYDAY MYSTERY" if number > 1 else "SECOND EDITION",
                  9, RED, spacing=1.3)
        right = TITLES[number-1].upper()
        self.word(X+W, 751, right, 8.6, QUIET, right=True, spacing=1)
        self.line(X, 742, X+W, 742)
        self.line(X, 48, X+W, 48)
        self.word(X, 29, PROJECT.removeprefix("https://"), 9.1, TEAL)
        c.linkURL(PROJECT, (X, 23, X+168, 41), relative=0)
        self.word(X+181, 29, "Text in teal links to sources and further reading.", 9,
                  QUIET, face="Sans")
        self.word(X+W, 28, f"{number}  /  {len(TITLES)}", 10, INK, right=True)

    def section(self, title, size=20, gap=8):
        mark = f"p{self.number}b"
        self.c.bookmarkPage(mark, fit="FitH", top=self.y+12)
        self.c.addOutlineEntry(title, mark, level=1)
        self.heading(title, size, gap)

    def prose(self, parts, size=13, lead=17, gap=9):
        for s in parts:
            self.par(s, size, lead, gap)

    def turn(self):
        """Trace the two steps. The dots are cell centers and not a physical scale."""
        top = self.y-4
        x = X+76
        dx, dy = 19, 19
        a, b = x+3*dx, top-11-4*dy
        self.line(X, top, X+W, top)
        self.line(X, top-100, X+W, top-100)
        for col in range(4):
            for row in range(5):
                self.c.setFillColorRGB(.72, .78, .76)
                self.c.circle(x+col*dx, top-11-row*dy, 1.4, stroke=0, fill=1)
        self.line(x, top-11, a, b, weight=1)
        self.line(x, top-11, a, top-11, TEAL, 1.7)
        self.line(a, top-11, a, b, TEAL, 1.7)
        for xx, yy, color in [(x, top-11, TEAL), (a, top-11, RED), (a, b, TEAL)]:
            self.c.setFillColor(color)
            self.c.circle(xx, yy, 3.7, stroke=0, fill=1)
        self.word(x-8, top-14, "Chemnitz Γ₂", 9.9, TEAL, right=True)
        self.word(a+10, top-14, "Ireton", 10.5, RED)
        self.word(a+10, b-3, "Geddes", 10.5, TEAL)
        self.line(X+195, top-10, X+195, top-90)
        xx = X+216
        self.word(xx, top-21, "THE TURN AT IRETON", 9.4, RED, spacing=.75)
        self.y = top-30
        self.par("At row 7, column 6 the route changes direction. Count one unit per "
                 "cell and the diagonal from Chemnitz to Geddes measures five units.",
                 11.5, 15.5, 0, "Sans", QUIET, W-220, xx)
        if self.y < top-97:
            raise ValueError("Grid caption overflow")
        self.y = top-111


def make():
    fonts()
    a = blocks("ESSAY.md", [4, 4, 5, 2, 4, 6, 7, 4, 3, 4, 7])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    c = Canvas(str(OUT), pagesize=PAGE, invariant=True, pageCompression=1,
               initialFontName="Serif", initialFontSize=12)
    c.setTitle("The Mayday Mystery | What the notices ask of a reader")
    c.setAuthor("Mayday research project")
    c.setSubject("A reading of the Arizona Daily Wildcat notices and their correspondence")
    c.setKeywords("Mayday Mystery, Arizona Daily Wildcat, Tucson, second edition")
    ends = []

    p = EssayPage(c, 1, a[0][0])
    p.heading(a[0][0], 34, 1)
    p.par(a[0][1], 16.7, 20, 13, color=QUIET)
    p.par(a[0][2], 14.2, 18.2, 10)
    p.prose(a[0][3:], 13, 16.8, 9)
    p.y -= 4
    p.section(a[1][0], 21)
    p.prose(a[1][1:3], 13, 16.8, 9)
    p.turn()
    p.prose(a[1][3:], 13, 16.8, 9)
    ends.append(p.end())

    p = EssayPage(c, 2, a[2][0])
    p.heading(a[2][0])
    p.prose(a[2][1:4], 13.1, 17.1, 10)
    p.margins()
    p.prose(a[2][4:], 13.1, 17.1, 10)
    p.y -= 5
    p.section(a[3][0])
    p.prose(a[3][1:], 13.1, 17.1, 10)
    ends.append(p.end())

    p = EssayPage(c, 3, a[4][0])
    p.heading(a[4][0], 25)
    p.prose(a[4][1:], 12.8, 16.8, 9)
    p.y -= 4
    p.section(a[5][0])
    p.prose(a[5][1:], 12.8, 16.8, 9)
    ends.append(p.end())

    p = EssayPage(c, 4, a[6][0])
    p.heading(a[6][0])
    p.par(a[6][1], 14.2, 18.7, 16)
    p.group(a[6][2:])
    ends.append(p.end())

    p = EssayPage(c, 5, a[7][0])
    p.heading(a[7][0])
    p.prose(a[7][1:], 13.3, 17.7, 10)
    p.y -= 7
    p.section(a[8][0], 21)
    p.prose(a[8][1:], 13.3, 17.7, 10)
    ends.append(p.end())

    p = EssayPage(c, 6, a[9][0])
    p.heading(a[9][0])
    p.prose(a[9][1:3], 13.1, 17.2, 11)
    p.comparisons()
    p.results(a[9][3])
    p.par(a[9][4], 13.1, 17.2)
    ends.append(p.end())

    p = EssayPage(c, 7, a[10][0])
    p.heading(a[10][0])
    p.prose(a[10][1:6], 13.25, 17.7, 11)
    p.y -= 6
    p.line(X, p.y, X+W, p.y, RED, 1.25)
    p.y -= 19
    p.par(a[10][6], 18.4, 24, 22, "Serif", INK, W-8)
    p.line(X, p.y, X+W, p.y)
    p.y -= 15
    p.par(a[10][7], 9.65, 13.5, 3, "Sans-Bold")
    ends.append(p.end())

    if len(ends) != len(TITLES) or min(ends) < 50:
        raise ValueError("Check pagination and footer clearance before saving.")
    c.save()


if __name__ == "__main__":
    make()
