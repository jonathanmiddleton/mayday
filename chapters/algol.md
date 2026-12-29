# Three people hidden by the light of one star

The last [July 2000 enclosure](http://www.maydaymystery.org/mayday/offsite/letters072000/letter8/page.jpg) shows an observatory, three graphs and the title of a play. Two pieces of paper hide enough information to make the photograph a puzzle. Both cuttings come from **one article in the issue for the month of mailing**.

Open Sheila Kannappan and Daniel Fabricant, *Getting the Most from a CCD Spectrograph*, *Sky & Telescope*, July 2000, [p. 125](https://users.physics.unc.edu/~sheila/skytel.pdf#page=1) and [p. 129](https://users.physics.unc.edu/~sheila/skytel.pdf#page=5). Compare the [early archive of the mailing](https://web.archive.org/web/20001121021400id_/http://azstarnet.com:80/~bhance/mayday/texts/letters072000.html) and [preserved image of the insert](https://web.archive.org/web/20020830165037id_/http://maydaymystery.org:80/mayday/offsite/letters072000/letter8/page.jpg).

![The position of both coverings, a check against six stars and a calendar control](../figures/algol.svg)

## What disappears

* The blue paper bearing [Eugene O’Neill’s title](https://www.nps.gov/euon/learn/historyculture/long-day-s-journey-into-night.htm) covers the original **caption**. This would have given us Harvard’s Science Center in Cambridge, Massachusetts, and the names of three people. See also the [rooftop lab](https://astrolab.fas.harvard.edu/directions.html).
* The long cutting covers **those people**. Left to right they are Daniel Fabricant, Sheila Kannappan and Charles Hughes. The article credits Kannappan with building the instrument, Fabricant with advice and Hughes with machining. Craig Michael Utter took the picture.
* The graphs come from the right side of p. 129. Their explanation, left behind, explicitly names **Algol**, β Persei.

The roof, tower and skyline establish the match by eye. Here is a check on just how well the cuttings fit. Match small neighborhoods in each source to the scan by SIFT, require a nearest to second nearest distance ratio below 0.74 in both directions and fit one translation, rotation and uniform scale per cut. Distances are measured in pixels of the 1000 × 1088 postal image. The middle row tests a different page of the same article containing graphs of stars including Algol.

| Source | Mutual matches | Within 3 px of fit | Median error of those | Pixels per source point |
| --- | ---: | ---: | ---: | ---: |
| 125, photograph | 376 | 337 | 0.61 | 1.808 |
| 127, comparison | 40 | 4 | 0.99 | 4.913 |
| 129, graphs | 173 | 149 | 0.33 | 1.816 |

The two well supported scales agree to half a percent. Place six points on p. 125 at the three heads and pairs of shoes. All six fall at least 19 pixels inside the graph paper. The four corners of the text box of the caption fall inside the blue paper too, three within two pixels of an edge. A pixel or two of uncertainty is reasonable for locating the paper edges by hand. The fit identifies the material obscured. It can't say why it was covered.

## What the graphs measure

One observation passes through three stages. The horizontal axis starts as pixel number. A lamp supplies known wavelengths. A correction for the response of the instrument changes even the slope of the curve. The thin depressions near **486 and 656 nanometers** agree with the two hydrogen lines identified on [p. 127](https://users.physics.unc.edu/~sheila/skytel.pdf#page=3). They concern the colors of the light. **No graph here measures a change with time.**

There is a second way to identify the star if someone removes the p. 129 caption. Take the final red graph and the six labeled stellar spectra on p. 127. Read the line segments directly from the PDF. Compare at 501 evenly spaced points across each trace, allowing each its own vertical scale and offset. Algol leads on shape with *r* = .99988, though Vega is close at .98854. Compare changes from one sample to the next to reduce the effect of long slopes. Algol still leads, .911 to .762. [All six comparisons](../evidence/algol-spectra.csv) use the labels in the paper. This is a check on the reuse of one observation within the article.

## A tempting coincidence in Illinois

The [archive heading](http://www.maydaymystery.org/mayday/texts/letters072000.html) is approximate. The covers give [July 11 in Calumet City](http://www.maydaymystery.org/mayday/offsite/letters072000/letter8/stamps.jpg), [July 12](http://www.maydaymystery.org/mayday/offsite/letters072000/letter4/stamps.jpg) and [July 14 at Irving Park](http://www.maydaymystery.org/mayday/offsite/letters072000/letter1/date.jpg). Algol is an eclipsing system. The earliest and latest dates fall on **successive predicted primary minima**.

| Formula for Julian day, with whole cycle number E | July 11 in Illinois | July 14 in Illinois |
| --- | ---: | ---: |
| [2452253.567 + 2.867321 E](https://calgary.rasc.ca/algol_minima.htm), E = −180, −179 | 17:47 | 14:36 |
| [2457360.307 + 2.867351 E](https://www2.arnes.si/~ucotar/astro/Sky%26Telescope/2025/aas_st_202512.pdf#page=52), E = −1961, −1960 | 17:22 | 14:11 |

The first uses measurements surrounding 2000. The other extrapolates back from the formula in *Sky & Telescope*, December 2025, in the observing tables under Minima of Algol. These are nominal linear times at UTC−05, rounded to minutes and without a light travel correction. Both predictions put both minima in daylight. Neither gives a match to a known time of posting. The intermediate date fails the test. I found no schedule in the letter directing a reader to the two outer dates.

How often would it work if we had chosen **any** three-day separation? Slide that pair through the leap year 2000, using the same offset throughout. For each formula **110 of 363** possible pairs work. A period of 2.867 days makes one fit very likely to be followed by another three calendar days later. It would be a mistake to count the two hits as independent.

There is even a literary parallel. [Eri in 2006](http://www.maydaymystery.org/mayday/texts/95-may1.html) identified the line attached to Gödel in the May 1995 notice and supplied the continuation in [Milton, *Samson Agonistes*, lines 80–82](https://milton.host.dartmouth.edu/reading_room/samson/drama/text.shtml). As the independent comparative researcher pointed out, darkness at noon leads immediately to an eclipse. Gödel is present in the same July packet. But Samson describes blindness, Algol remains visible to a dark-adapted observer even at minimum, and the source article itself already explains the choice of graphs to accompany the photograph. The dates and the literary parallel remain suggestions.

[Measurement script](../scripts/check_algol.py) · [Fits](../evidence/algol-pairs.csv) · [Positions](../evidence/algol-cuts.csv) · [Separate answers](../solutions/README.md)
