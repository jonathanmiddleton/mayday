# A page from the book behind the wheel

Compare [December 1, 1999](http://www.maydaymystery.org/mayday/offsite/99-dec1.jpg) with [figures 18 and 19 side by side](https://rb-sample-assets.s3.amazonaws.com/ta-24141/M2251_SeferYetzirah_BonusPDF.pdf#page=38) in Aryeh Kaplan's *Sefer Yetzirah*. The [publisher dates the revised edition](https://redwheelweiser.com/book/sefer-yetzirah-9780877288558/) to 1997. The top picture is a wheel without letters. The bottom one gives it 22 Hebrew letters. The newspaper uses eleven Hebrew and eleven Greek.

The match goes beyond drawing every possible line between 22 points. **Even the little deviations from a regular figure are in the same places.** The evidence favors a common drawing, closest to Kaplan's **unlettered figure 18**, in that orientation. The illustration could have reached the newspaper through an intermediary.

[The archive discussion](http://www.maydaymystery.org/mayday/texts/99-dec1.html) has three distinct contributions. Gordon and Judson counted the positions. Darque_phizzix supplied the 231 gates of *Sefer Yetzirah* on May 6, 2005. On January 25, 2011, French guy linked [another illustration, page 3](https://web.archive.org/web/20140501190429id_/http://www.jefflemat.fr/autres/26_333_le_tserouf_et_les_chemins_de_la_conscience.pdf#page=3). This last drawing is especially useful for testing the claim. It too shows a network of **exactly the same kind**.

![One displaced chord and the ink comparisons in 44 placements](../figures/gates.svg)

## A detail to check by eye

Start with the point directly on the right and call it zero. Count clockwise. Take the line from the point one place **above** zero down to point five, a little to the right of the bottom. Next take all the other lines that span exactly six steps. In a regular drawing all these lines would be the same distance from the center.

The first line stands out. Compared with the average of all 22, it is **farthest from the center**, by 2.09 units on a wheel of radius 200. On [page 111 of the revised book](https://leonbahrmanministries.org/wp-content/uploads/2018/01/Aryeh-Kaplan-Sefer-Yetzirah2.pdf#page=129) I get **2.22** for the top picture and **2.21** for the bottom. Both times this exact line is again the most displaced outward in its group. In [the separate set of illustrations](https://rb-sample-assets.s3.amazonaws.com/ta-24141/M2251_SeferYetzirah_BonusPDF.pdf#page=38) I get **2.10** and **2.47**. The French diagram has a different outlier. This example was chosen after looking at the [individual lines](../evidence/gates-strokes.csv). The broader test below uses the entire inner drawing.

## How to compare two very similar wheels

1. Fit each scan **separately** to a regular drawing. Allow translation, rotation, stretching and shear. Maximize the darkness on the 231 chords after successively smaller amounts of blurring. There is no attempt to fit the newspaper directly to Kaplan. Here are the [six fits](../evidence/gates-fit.csv).
2. Leave out the labels and the neighborhood of the corners. Measure ink at 220 radii, from 4% to 93% of the fitted radius, in 2,200 directions each. Reflect the image and turn both versions through all 22 positions. The average of these 44 views is what the wheel would look like if it were perfectly symmetrical. **Subtract it.** A mathematically perfect drawing would leave essentially nothing apart from sampling and printing effects.
3. Compare the remaining patterns by normalized correlation. Check all 44 ways to align the two wheels again. In Kaplan the reference position keeps the diagrams upright. The French drawing has a point near the top instead of a horizontal top edge. For it the **best of all 44** is the relevant comparison.

| Image | Reference position | Best of the other 43 |
| --- | ---: | ---: |
| Revised edition, figure 18 | **0.670** | 0.238 |
| Revised edition, figure 19 | **0.430** | 0.121 |
| Separate illustrations, figure 18 | **0.551** | 0.231 |
| Separate illustrations, figure 19 | **0.454** | 0.215 |
| French illustration | −0.084 | **0.116** |

Split the radius into three bands and repeat. For each version of each Kaplan figure the same position still wins in all three bands. The closest image in each band is the unlettered figure in the revised book. The scores are measures of similarity on these scans. The ink samples overlap and the two editions of the drawings are closely related. The scores do not give a probability of authorship or four independent discoveries.

Run [check_gates.py](../scripts/check_gates.py) for the [comparisons by position and band](../evidence/gates-test.csv). The separate stroke measurement follows each straight line over its middle 84% at 201 locations, testing parallel paths within three units in tenths of a unit. The [first test of the complete graph](polar.md) explains why that particular drawing was fitted.

## A second trail leads to the same book

Read [the 2003 message signed U bud](http://www.maydaymystery.org/mayday/texts/freaks151.html). It is about an **earlier** puzzle. [September 14, 1987](http://www.maydaymystery.org/mayday/offsite/87-sept14.jpg) prints three dots in a triangle under the first letter of the divine name. [Ninja Rabbi](http://www.maydaymystery.org/mayday/texts/87-sept14.html) observed that one would expect two in a vertical line, as under the mem in the second word. D. Thomasson identified [Psalm 135:13](https://biblehub.com/text/psalms/135-13.htm). The correspondent confirms the expected reading and claims that the change from **sheva** to **segol** was intentional.

Can one book account for the correspondent's oddly specific collection of references?

| Detail supplied in 2003 | Page in Kaplan |
| --- | --- |
| The name *Hilkhot Yetzirah* | [Introduction, xix](https://leonbahrmanministries.org/wp-content/uploads/2018/01/Aryeh-Kaplan-Sefer-Yetzirah2.pdf#page=14) discusses this alternate title. Historically the relationship between the names is a question of its own, as in [this study](https://cris.iucc.ac.il/en/publications/the-book-of-formation-of-the-world-sefer-yetzirah-and-hilkhot-yet/). |
| About eighty major commentaries | [Introduction, xxvi](https://leonbahrmanministries.org/wp-content/uploads/2018/01/Aryeh-Kaplan-Sefer-Yetzirah2.pdf#page=21) gives over eighty commentaries and refers to a list of the major ones. The qualifications differ. |
| Segol, Sunday, Chesed | [Page 184](https://leonbahrmanministries.org/wp-content/uploads/2018/01/Aryeh-Kaplan-Sefer-Yetzirah2.pdf#page=199) has **Sunday with Segol** in table 39 and **Sunday with Chesed** in the little table directly below. Compare [the separately published table 39](https://rb-sample-assets.s3.amazonaws.com/ta-24141/M2251_SeferYetzirah_BonusPDF.pdf#page=71). |
| The commentary called Raavad, followed by *Shaar Ruach HaKodesh* | Look at the bottom of that very page, then [chapter four, notes 54 and 55, p. 371](https://leonbahrmanministries.org/wp-content/uploads/2018/01/Aryeh-Kaplan-Sefer-Yetzirah2.pdf#page=369). The notes give the same sources in this order. The first note includes both. The second specifically cites the latter for the material of table 39. |
| A rabbi named Abraham ben David, died 1198 | The [entry under Abraham ben David](https://rb-sample-assets.s3.amazonaws.com/ta-24141/M2251_SeferYetzirah_BonusPDF.pdf#page=122) gives the conventional attribution and 1198. It also **rejects the attribution**. |

That last discrepancy matters. The writer could have found the reference under a famous name without ever consulting a medieval manuscript. The commentary circulated under that name. The [bibliography](https://rb-sample-assets.s3.amazonaws.com/ta-24141/M2251_SeferYetzirah_BonusPDF.pdf#page=130) discusses other possible authors. Moreover, the footnotes do not say that each medieval source makes every one of the connections in the message.

**The date is a control.** The 1987 ad predates this edition. The evidence connects a **2003 explanation** and a **1999 illustration** to the book. It cannot establish why a vowel appeared that way in 1987. The letter's author disclaims adherence to Kabbalah and uses antisemitic language about contemporary Jews. Attribution of a borrowed diagram implies no religious affiliation.

### A reply apparently sent before the question

The index assigns June 11, 2003 to the reply. The reader's [comment as preserved in August](https://web.archive.org/web/20030819024825id_/http://www.maydaymystery.org/mayday/texts/87-sept14.html) says July 14. Three checks help.

* The [June 18 copy of the index](https://web.archive.org/web/20030618163506id_/http://www.maydaymystery.org/mayday/recent.html) has one June 11 letter, about an office delivery. It lacks the reply.
* By [August 7](https://web.archive.org/web/20030807104455id_/http://www.maydaymystery.org/mayday/recent.html) the reply is listed between August 6 and June 25. The date **duplicates** that of the earlier delivery.
* The [August 29 copy of the reply](https://web.archive.org/web/20030829132216id_/http://www.maydaymystery.org/mayday/texts/freaks151.html) is identical to today's file, all 2,533 bytes. It names Ninja Rabbi and answers the objection about **both** letters. It carries no independent date.

The best explanation is a repeated date in the index. The text was public in 2003, well before the reader connected the 1999 wheel with the book in 2005. The [other side of the page spread](stones.md) bears on what the 1999 picture means.
