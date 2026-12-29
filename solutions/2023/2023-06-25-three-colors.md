# Can we predict the colors of the three undated dots?

[2023-06-25 · Entry 119 · sheet 6](http://www.maydaymystery.org/mayday/offsite/letter06252023/006.JPG) · **Conditional** · **No earlier match found**

**Yellow, red, yellow** at G, H, I in the drawing below. This is the only way to minimize the number of same-color edges on the visible face.

## Check

[The uncolored source picture](https://commons.wikimedia.org/wiki/File:Icosahedron-golden-rectangles.svg) establishes the edges of an icosahedron. Hold the six rim colors fixed. Each inner dot has five neighbors in a ring. Without a shared-color edge those neighbors would have to alternate two colors around a five-cycle. All three rings need relief. Only an edge of the inner triangle can do this for all three at once. So the best solution, if it has only one clash, must avoid every outer clash. The boundary colors force exactly the three printed inks. The only clash is G–I.

![The printed dots and the possible backs](../../figures/riddle.svg)

## Prior work and limits

[The archive](http://www.maydaymystery.org/mayday/texts/23-jun25.html) gives the challenge and no posted answer in the copy examined. The coloring rule is inferred. I had seen the filled dots before testing it. This checks the drawing's structure, leaving the choice of dates partly open.

[Full analysis](../../chapters/riddle.md) · [All fillings](../../evidence/riddle.csv) · [Program](../../scripts/check_riddle.py) · [Solution index](../README.md)
