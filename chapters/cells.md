# The four red triangles

A [business envelope](http://www.maydaymystery.org/mayday/offsite/letter031900/031900stuff.jpg) carries two triangles, the red stagecoach and the blue ship. These were the [first triangular stamps issued by the US Postal Service](https://facts.usps.com/1997-first-triangular-stamp/). Inside, the [message about the money](http://www.maydaymystery.org/mayday/offsite/letter031900/031900message.jpg) is explicit that the serial numbers have no significance. Turn it over to see [four upright red triangles on triangular coordinate paper](http://www.maydaymystery.org/mayday/offsite/letter031900/031900paper.jpg).

On January 27, 2013 [Cman](http://www.maydaymystery.org/mayday/texts/letters031900.html) reported all four triples and the totals 95 and 110. The numbers hold up. What distinguishes the four choices is **how they balance**.

![A new drawing of the four cell positions with signed horizontal offsets](../figures/triangle-cells.svg)

## Why every cell of this kind gives 95

The triangles occupy whole five-unit cells. Read each coordinate from the side **opposite** its letter. Follow the [lines parallel to that side](https://camen.pmf.unizg.hr/_download/repository/Chemical_Fundamentals_of_Geology_and_Environmental_Geoscience%28marked%29%5B3%5D.pdf#page=53), from zero there to 100 at the letter. Each point has three coordinates adding to 100.

Look at the bottom red triangle. Its three corners are (70, 30, 0), (65, 35, 0) and (65, 30, 5). Take the **least** of each column and get Cman's (65, 30, 0). Those minima belong to three lines, with no common point. To reach a corner one must add 5 to one component. To get all three maxima, add 5 to every component, which yields a sum of **110**. To get the actual center, add 5/3 to every component.

All **210** upright cells of this size on the five-unit grid give the same two totals. The choice of size and orientation can still matter. In the next envelope [the back of a photograph](http://www.maydaymystery.org/mayday/offsite/letter1_032000/032000tunnelback.jpg) reproduces [page **95** of *Numbers*](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/numbers.pdf#page=114). [The next batch of mail asks about that very page](recipes.md). Cman suggested Luther’s theses. Neither proposal accounts for the locations by itself.

## What the four locations add

Measure horizontally in half steps, from the vertical through C. The offset is (B − A)/5. The choice of minimum or center makes no difference to the subtraction.

* The second and fourth triangles have the same horizontal position. Both are just left of the vertical. The third touches the midpoint marked **a**.
* With equal weights the offsets add to **−7 − 1 + 9 − 1 = 0**. Their common center of gravity lies exactly on the median, **5/12** of the altitude up from the base. That is neither the center of the large triangle nor a five-unit grid point.
* Their bottom edges have heights 0, 20, 50 and 90. The gaps grow from **20 to 30 to 40**. The lower three almost line up on a slant. At height 20 the line from the first to the third predicts a horizontal coordinate of 46 parts in 100 for the second. Its position is 45, using the midpoint of each bottom edge.

One reason to check this particular balance is the [question in the last main notice before the mailing](http://www.maydaymystery.org/mayday/offsite/99-dec1.jpg). Next to θ it asks about [centers of gravity with integer coordinates](centroid.md). The exact question concerns **three** points. None of the four possible triples has a whole-number mean in the grid coordinates, whether we use the three minima or the actual cell centers. That is a failed test. The four-point balance is a different result.

## How much of this could happen by choice of grid?

Keep the quite conspicuous arrangement of one cell on each edge, excluding corners, and one strictly inside. This leaves 18 × 18 × 18 × 153 = **892,296** placements. Treat the paper as upright throughout.

| Condition tested on that set | Placements |
| --- | ---: |
| Mean on any of the three medians | 68,598 |
| Mean on the vertical median | 22,866 |
| Left edge cell and interior cell vertically aligned | 23,328 |
| Right edge cell touches the printed midpoint | 99,144 |
| All three of the last three conditions | 68 |
| Same four heights, in any order, with no other condition | 792 |
| Same four heights plus the three conditions | 1 |

The last line tells us that these facts suffice to **reconstruct** the picture. The conditions were selected while looking at it. We have no independent instruction to choose those heights or to privilege the vertical. The count cannot measure the probability of an accident. A useful independent test would be another mailing giving the heights before we read off the cells.

[Reproduce the count](../scripts/check_cells.py) with `python scripts/check_cells.py --grid-only`. The full run also estimates each triangle’s location from the red pixels at four color thresholds. It maps the photographed corners to the three axes and rounds the inferred minima to the nearest five. [All sixteen measurements](../evidence/triangle-cells.csv) recover Cman's choices. The K&E form number is 46 4490. The diagram above leaves out the one-unit mesh.

[The marks on the envelopes](envelopes.md) supply a second possible 95 and a way to test the postage groups.
