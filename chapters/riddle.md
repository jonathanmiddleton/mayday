# The only way to color the three inside dots

[June 25, 2023, sheet 6](http://www.maydaymystery.org/mayday/offsite/letter06252023/006.JPG) actually issues a challenge. **“Riddle this, Hirelings.”** Red, yellow, blue. The [preceding May](http://www.maydaymystery.org/mayday/offsite/mayday2023/002.PNG) issued the same three colors in the same order, attached to three dates.

The face below the challenge points to another comparison. The May sheet with the colored ears has seven hairs. June's five-haired drawing matches the one between the colored blocks of [May's fourth sheet](http://www.maydaymystery.org/mayday/offsite/mayday2023/004.PNG). See [the comparisons across notices](emblem-study.md#how-unusual-are-the-pairs).

For the first five sheets see [the host at his own funeral](banquet.md). The [manual’s icosahedron-source panel](https://mayday-manual.tfcastro.chatgpt.site/editorial-sources.js) also identifies the [WPI illustration](https://users.wpi.edu/~martin/MATHKIDS/images/icos.jpg) **before the colors were added**. Compare [Fropuff and Mysid's vector drawing](https://commons.wikimedia.org/wiki/File:Icosahedron-golden-rectangles.svg), [the figure in John Baez's 2017 essay](https://johncarlosbaez.wordpress.com/2017/12/10/from-the-icosahedron-to-e8/) or [the large version at Worcester Polytechnic Institute](https://users.wpi.edu/~martin/MATHKIDS/images/icos.jpg). Three perpendicular golden rectangles make up the twelve corners of a regular icosahedron. The front nine corners are circles, **all white**. I aligned their six outside centers to the announcement and predicted all three inside centers to within two pixels. The same odd little shadows are on the same planes. The match identifies the illustration, without telling us where the writer got a copy.

That supplies a way of separating the puzzle from the scenery. Keep the lines of the original, the three inks and the six dated dots. Cover just the three undated dots. Try to make as many lines as possible run between **different** colors. There is only one winning arrangement. **It predicts all three inks under the cover.** This is an inference about the intended question. The result given the question is exact.

![Front and two possible backs, with double lines where colors repeat](../figures/riddle.svg)

These letters are mine. The outside goes clockwise from the upper left. The middle and right panels remove the front to show the possible backs, keeping the outside fixed as if the solid were transparent.

| Point | Date and level | Ink | Opposite |
| --- | --- | --- | --- |
| A | [6/25/22](http://www.maydaymystery.org/mayday/offsite/letter06252022/001.JPG), I | Red | D |
| B | [5/1/89](http://www.maydaymystery.org/mayday/offsite/89-may1.gif), IV | Blue | E |
| C | 8/24/90, II | Yellow | F |
| D | [5/1/94](http://www.maydaymystery.org/mayday/offsite/94-may1.gif), III | Blue | A |
| E | [5/1/00](http://www.maydaymystery.org/mayday/offsite/00-may1.jpg), IV | Red | B |
| F | 8/25/17, I | Blue | C |

Two of the blue dates also have a possible textual link. The [partial date in the 1994 handwriting](cycle.md) favors **5/1/89**. This would run from D to B, two vertices without a common edge. The Summer Tour reference in [May 2006](mandate.md) already calls May 1989 Level IV.

The two dates I cannot match in the main chronology are the two ends of **one diameter**, C–F. Both are Fridays. Their month and day also resemble [August 24, 1981](http://www.maydaymystery.org/mayday/texts/81-aug24.html) and [October 25, 2017](http://www.maydaymystery.org/mayday/texts/17-oct25.html). I found no matching ad in the [32 digital pages of the August 21–29, 2017 edition](https://issuu.com/arizonadailywildcat/docs/complete_issue_95cd33bad1b744). See the [newspaper search](calendar.md). A date can refer to an event or another venue. I see insufficient reason to replace either date.

## A proof by inspection

1. Look at **H**. Its three outside neighbors B, C and D are blue, yellow and blue. Look at **G** and **I**. Each one's outside neighbors use red and blue. To avoid any outside clashes, H must be red, G and I yellow. That is the printed pattern. It has one clash, the line G–I with yellow at both ends.
2. Can we do better, or tie it another way? A lone clash anywhere has to explain the problem at **all three** inside dots. Take G. Its five neighbors make the cycle A–B–H–I–F–A. If none of the six dots in that wheel touched its own color there, the rim would have to alternate the two other inks around an odd cycle. Impossible. The same is true at H and I.
3. Only the three sides of the inner triangle are present in **all three wheels**. Thus the only clash must be inside. Every line going out is clean, so step 1 forces **yellow, red, yellow**. A direct count gives the same answer in [all 27 fillings](../evidence/riddle.csv).

## Now put back the other three dots

The back of a regular icosahedron is determined. Every vertex has a wheel of five neighbors. Each same-color edge can help only **four** wheels, those centered at its two ends and at their two common neighbors. Twelve wheels therefore need at least three such edges. The drawings achieve three. One yellow pair on the front and one red and one blue pair on the back.

I counted [all 531,441 assignments](../evidence/riddle-counts.csv). Only 120 attain three. Hold the six outside points fixed and there are just **two** best choices out of 729. Both have the printed front. Both put yellow at K, directly behind and opposite the red H. Red and blue can exchange places at J and L. The midpoints of the three same-color edges form an equilateral triangle centered on the center of the solid. All of this follows from one proposed rule.

## What else fits?

* The [1993 globe](order.md) is exactly this graph. All 120 ways to match the two sets of corners were checked. If the horizontal groups from 1993 were levels I–IV in order, opposite levels would sum to five. **No** opposite pair in the dated list does. At best three of the six labels agree. That is a good reason to withhold the names in this case.
* The three circles of each color could be a design choice. Even among the 1,680 equally balanced colorings of the front, however, only 18 achieve one clash. The rule was suggested by the drawing itself, so this ratio is descriptive. It is not a statistical test selected in advance.
* Add a fourth ink on the front and two ways to eliminate every clash appear. **Neither** can be continued to a proper four-coloring of the back with this particular rim. The [2025 instructions](graph.md) explicitly discuss coloring the **lines** of a different graph. Here, only the **dots** have acquired color. The distinction matters.
* The two best backs give no reason to choose a unique fourth word, date, person or place. The way the dots are colored is a solvable part of the riddle. The full reason for choosing those six dates is still open.

[Source coordinates and graph](../evidence/riddle-points.csv) · [Check the geometry and enumerate the fillings](../scripts/check_riddle.py) · [Draw both completions](../scripts/figure_riddle.py)
