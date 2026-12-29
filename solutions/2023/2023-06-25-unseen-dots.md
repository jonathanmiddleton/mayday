# Does the icosahedron force a unique back?

[2023-06-25 · Entry 119 · sheet 6](http://www.maydaymystery.org/mayday/offsite/letter06252023/006.JPG) · **Conditional** · **No earlier match found**

**Two backs tie**. K must be yellow. J and L must take red and blue in either order under the minimum-clash rule.

## Check

All twelve corners need a same-color edge in their five-neighbor wheels. Each clash can serve only four wheels. At least three edges must therefore clash. Enumeration of 531,441 assignments finds 120 with three. Fix the six dated dots and two of 729 remain. Both give the same printed face. The midpoints of their three clashes form an equilateral triangle about the center.

![Both best backs with the same rim](../../figures/riddle.svg)

## Prior work and limits

The [source page](http://www.maydaymystery.org/mayday/texts/23-jun25.html) shows nine colored points with six dated ones. I found no prior solution for the hidden three. The criterion comes from the [front problem](2023-06-25-three-colors.md). Nothing in the tested rule selects one of the two remaining backs.

[Full analysis](../../chapters/riddle.md) · [Counts](../../evidence/riddle-counts.csv) · [Program](../../scripts/check_riddle.py) · [Solution index](../README.md)
