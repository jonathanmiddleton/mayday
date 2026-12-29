# A reader’s handwriting made it into the paper

In the middle of an old ad, a sword points to the right. Its handle carries two numbers. Bryan Hance made a little note in the space just below the numbers. Twenty years after the ad first appeared, a piece of it ran again. **The newspaper now printed his note.**

[Charlie P. and Beacon](http://www.maydaymystery.org/mayday/texts/08-april2.html) helped identify the borrowed strip. In the same discussion **sjwk** asked about the hilt on June 17, 2008. Hance replied “They are indeed mine” and explained that he had scribbled on his own copy before scanning it. [The exchange already survives in July 2008](https://web.archive.org/web/20080707080346id_/http://www.maydaymystery.org/mayday/texts/08-april2.html). The [earlier review](../prior/by-notice/083.md#q-hand) and [comparison of the strips](../comparative/splendor.md) credit them.

Here is a check that became possible when **nimaid** scanned library copies of both newspapers. It answers an objection to relying on the website alone. A person could have annotated a second web image too.

| Copy | Where to look | Visible in the grip | Below the grip |
| --- | --- | --- | --- |
| [Arizona Daily Wildcat, Wednesday, April 27, 1988, p. 16](https://archive.org/download/MayDayMystery/scans/1988-04-27_page16.pdf) | Left column, about a third of the way down | Printed coordinates, clear space underneath | No such annotations |
| [Hance’s May Day 1988 GIF, captured February 5, 2005](https://web.archive.org/web/20050205121850id_/http://www.maydaymystery.org:80/mayday/offsite/88-may1.gif) | Same sword | Coordinates plus a row of small marks | More handwriting, on two lines |
| [Wildcat, catalogued April 2, 2008, p. 14](https://archive.org/download/MayDayMystery/scans/2008-04-02_page14.pdf) | Near the bottom of the leftmost strip | Same coordinates and the **same row of small marks** | Those next lines are absent |

The 1988 date is printed at the top. The second paper's date comes from the [scan inventory](scans.md) and [contemporary discussion](https://web.archive.org/web/20090619090254id_/http://www.maydaymystery.org:80/mayday/texts/08-april2.html). Its image begins with a paid announcement heading. A [separate capture of the second web image](https://web.archive.org/web/20110716153729id_/http://www.maydaymystery.org/mayday/offsite/08-april2.jpg) also agrees with the sequence.

## Five strokes to compare

Use the printed rectangle to line up the three grips. Now ignore the border and the coordinates. Looking down the columns of the remaining strip, where are the strongest strokes?

![Only the web copy and the second printing have peaks at offsets 8, 15, 23, 30 and 38](../figures/hilt.svg)

To check that the method works where all three images really should agree, restore the numbers **51.53N** and **12.40 E.** Compare the intensity at each point of the image with Hance's, using the same alignment throughout. A value of 1 would mean the patterns agree perfectly up to a change in brightness and contrast.

| Part tested | First paper vs Hance | Second paper vs Hance |
| --- | ---: | ---: |
| Coordinates | .969 | .928 |
| Writing inside grip | −.030 | **.857** |
| First band below it | −.210 | .095 |
| Second band below it | .079 | −.063 |

A smudge might survive in both. Here all five strongest peaks in the middle graph recur at the same positions in the bottom one. Shift the two handwritten strips sideways relative to one another, wrapping the displaced portion around to the other end. Of the 80 possible shifts, **zero** gives the highest agreement. Varying the smoothing from 0.6 to 1.4 pixels gives the same winning shift and keeps the corresponding peaks within one pixel. The surrounding area went through a different edit. These checks describe a selected piece of writing. The 80 shifts would be poor independent trials of a probability model.

This settles a small but important point about the exchange. The people assembling the 2008 page had access to Hance’s **marked version**. Someone following the site could have obtained it. We cannot tell if they downloaded that particular GIF, had another copy of his scan or found the marks interesting. We can tell that a reader's addition crossed back into print. Compare the [eighteen dates taken from the order of Hance’s web index](margins.md), where the reader's contribution appears to have been used deliberately.

## Two questions the handwriting cannot settle

* Ran's [2005 suggestion](http://www.maydaymystery.org/mayday/texts/88-may1.html) reads the **printed** position as degrees and minutes and lands near [Wittenberg](https://www.openstreetmap.org/#map=12/51.883/12.667). The place can be discussed without trying to read Hance's handwriting.
* The date of April 2 appears **in the text** of the first notice, in a reference to 1988, the year that date fell on the first day of Passover. The [anniversary study](../comparative/anniversaries.md) tests this recurrence independently. The printed 1988 *issue* came out 25 days later.

## Reproduce the comparison

Follow [the scan instructions](scans.md) for entries 20 and 83. Get [the original GIF](http://www.maydaymystery.org/mayday/offsite/88-may1.gif) at 799 × 1201. The [capture record](../evidence/captures.csv) verifies that the 2005 bytes agree. Run [check_hilt.py](../scripts/check_hilt.py) from the project root. It rescales the newspaper images to Hance’s using the rectangular grip, normalizes local ink density and checks the [80 recorded column means](../evidence/hilt.tsv). The main figures use a Gaussian smoothing width of one pixel. Pixel limits are zero-based, excluding the upper endpoint. In the GIF, x runs from 117 to 197, the coordinate band from y 412 to 440 and the writing from 441 to 454. The comparison bands begin at 463 and 482. Use `--write` to regenerate the table and graph.
