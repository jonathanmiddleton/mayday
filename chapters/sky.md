# Four angles that tell time

In the [May 1, 1989 announcement](http://www.maydaymystery.org/mayday/offsite/89-may1.gif), look just below the portrait of Cromwell. Item 1 gives the day as JD 2,447,703.5. Item 2 calls four angles **the hour**. Item 3 gives music in place of an address. Item 5 expects a report by the 459th anniversary of the Augsburg Confession. The confession was [read to Charles V on June 25, 1530](https://www.lcms.org/resources/post/the-presentation-of-the-augsburg-confession). That gives us a date to check independently of the angles.

Thirty-five years later, [Winter 2024, page 3](http://www.maydaymystery.org/mayday/offsite/delivery12072024/mm003.JPG) supplies the missing unit of meaning. It labels 5/1/89, II **declination**. Declination measures how far a celestial body lies north or south of the sky's equator. The first number, near the Sun's greatest northern declination, suggests an almanac near the June solstice. A natural sequence to try is the Sun, Moon and the first two planets in order from the Sun.

## The almanac test

I used apparent positions as seen from Earth's center. These values are from [NASA JPL Horizons, observer quantity 2](https://ssd.jpl.nasa.gov/horizons/manual.html), with no atmospheric refraction. I kept the signs in the calculation and compared absolute values because the printed list supplies neither north nor south. Values below are degrees and arcminutes, at midnight UT at the **start** of each date.

| Body | Printed in item 2 | June 25, 1989 | June 26, 1989 |
| --- | ---: | ---: | ---: |
| Sun | 23°24′ | +23°23.91′ | +23°22.22′ |
| Moon | 4°19′ | −4°18.93′ | +2°15.20′ |
| Mercury | 19°46′ | +19°46.14′ | +20°07.43′ |
| Venus | 22°37′ | +22°36.81′ | +22°24.47′ |

**Only June 25 matches all four of the 365 midnight rows in 1989.** The largest discrepancy is 0.187 arcminutes, well within rounding to the nearest minute. On the next-best day, January 12, at least one misses by over two degrees. The Moon is particularly useful because its declination changes so quickly. Choosing the anniversary and interpreting the angles came before the full-year comparison. This is a consistency test within the advertised year, with a chosen order and rounding rule. It supplies no statistical odds of authorship.

The components of the finding are separable. Readers of [the original discussion](http://www.maydaymystery.org/mayday/texts/89-may1.html) had already identified the anniversary, the Julian date boundary and the possibility of celestial navigation. The correspondence of the four *particular numbers in order* to a single almanac row is the additional test. The short and full data tables are in `evidence/sky-midnights.csv` and `evidence/sky-1989.csv`. Each row includes its [Horizons query](https://ssd-api.jpl.nasa.gov/doc/horizons.html). The calculation can be repeated with `scripts/check_sky.py --year`.

## Two different midnights

The [Naval Observatory's date convention](https://aa.usno.navy.mil/data/JulianDate) puts midnight at a fraction of .5. June 25 begins at JD 2,447,702.5. The printed JD is **2,447,703.5**, the *end* of June 25 UT. The almanac row and day label therefore bound the anniversary, 24 hours apart. Reading the hour simply as midnight makes either boundary intelligible. They do not specify the same instant. The later boundary still falls on June 25 in the continental United States.

Another example helps. The [1992 ad](http://www.maydaymystery.org/mayday/texts/92-may1.html) uses JD 2,448,799.5 for the 462nd anniversary, again June 26 at 00:00 UT. In [2005](http://www.maydaymystery.org/mayday/texts/05-april29.html) JD 2,453,547.29166667 lands on June 25 at 19:00 UT, noon in Tucson and San Francisco. I would leave open whether the one-day difference in 1989 is an end-of-day convention, a mistake or an intended interval. It cannot be erased by changing time zones for both observations together.

The result also tests the numbering system. At least here, a later Roman numeral points to the numbered item with exactly the indicated kind of data. It gives reason to look for a place when the writers specify III. It does not establish that every reference to a level, quadrant or asterisk throughout the series follows the same rule.

## A second test of those instructions

[The three lines in 2024](http://www.maydaymystery.org/mayday/offsite/delivery12072024/mm003.JPG) direct the reader to three different advertisements for the components of a noon sight. Turn the page twice to see [a worked example](http://www.maydaymystery.org/mayday/offsite/delivery12072024/mm005.JPG).

**The little table is borrowed intact.** Here are the [sailing site on September 6, 2024](https://web.archive.org/web/20240906193842/https://www.nauticalalmanac.it/en/navigation-astronomy/celestial-navigation), its [illustration that night](https://web.archive.org/web/20240906233336id_/https://www.nauticalalmanac.it/images/Robimg/8_astronavigation_meridian_passage.gif) and the [illustration under a new name](https://www.nauticalalmanac.it/images/Robimg/astronavigation-meridian-passage.gif). After scaling by the borders and labels alone, the Pearson correlation in the withheld region including the numbers is [0.91](../evidence/noon.csv). The [site's prose](https://www.nauticalalmanac.it/en/navigation-astronomy/celestial-navigation) even has a small slip which the graphic avoids. For a meridian sight to the south, take the distance from the zenith and add the signed declination.

**90° − 58°43.6′ + 23°04.9′ = 54°21.3′ N.** The graphic is right. The prose gives 54°23.3′. Neither is a latitude we have derived for the Orphanage. Substituting just the first 1989 angle would give a different latitude, 54°40.4′ N.

* **True altitude, March 10, 1993, IV.** [Four stars over the walking directions](http://www.maydaymystery.org/mayday/offsite/93-mar10.gif) introduce a northerly leg of **58** paces, then 79 and two shorter numbers, 25 and 6. The [walk led Hance to a painting](door.md). There is a small illustration immediately to the left.
* **Latitude, December 4, 2002, III.** [Three stars introduce the notes](http://www.maydaymystery.org/mayday/offsite/02-dec4.jpg). Their first angle is **55°**, with 20,200 km and a 12-hour period, exactly the [standard GPS orbit](https://www.esa.int/articles/about-us/directorates/earth-observation-programmes/meteorological-missions/metop/gras-description) recognized by [the early readers](http://www.maydaymystery.org/mayday/texts/02-dec4.html). A rival reading of III would follow **point 3 on the globe** back to [the two handles in May 1988](http://www.maydaymystery.org/mayday/offsite/88-may1.gif). That offers two latitudes, neither 55°. The page also sends us directly back to May 1989 at point 6, in connection with sterling.

Here is a tempting result, with the assumption exposed. **At whole degrees, 90 − 58 + 23 = 55.** Take the first relevant number from each starred section and discard the minutes. With minutes retained the result is 55°24′, still 55° rounded. That matches the GPS number. Several choices are involved, including treating paces as degrees and orbital inclination as latitude. No instruction I have found supplies the minutes or establishes those conversions. I'd regard this as a possible numerical joke. It would be a poor basis for picking a city.

## An angle we can recover

[Rollo in 2004](http://www.maydaymystery.org/mayday/texts/93-mar10.html) identified the tiny star with two other arrows in March 1993. An original map clears up the blurred print and reverses the tentative west reading. At the bottom of the [USGS 1983 Tucson 7½-minute quadrangle](https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/PDF/AZ/24000/AZ_Tucson_313817_1983_24000_geo.pdf), look left of the scale. The star means true north. Both arrows are to its **east**. The grid north label is **0°02′, 1 mil**. Magnetic north is **12½°, 222 mils**. See [USGS on the three directions](https://www.usgs.gov/educational-resources/method-1). These are horizontal angles. Nothing here fixes the height of an object in the sky.

I [compared ten maps](../evidence/quads.csv), including two later revisions. The [Tucson North sheet](https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/PDF/AZ/24000/AZ_Tucson%20North_313832_1984_24000_geo.pdf) and [Tucson SW](https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/PDF/AZ/24000/AZ_Tucson%20SW_313844_1983_24000_geo.pdf) carry the same numbers. Fitting the arrows and then comparing pixels in the unseen labels favors Tucson 1983, correlations 0.77 against 0.39 and 0.25. Different printings, scans and letter placement affect that test. The strongest independent reason to prefer the Tucson sheet is that it actually covers the law library. The [comparison script](../scripts/check_quads.py) reads the ad and the maps directly.

## A third latitude hiding in the picture

The sky above the table is quite precise. I measured 21 star positions in the original 620 × 815 pixel page, identified them in the [Hipparcos catalogue](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=I/239/hip_main), and fitted a [stereographic projection](https://ytliu0.github.io/starCharts/docs/star_charts.html). This is like finding the position, angle and scale of an unseen circular star wheel when only a slice has survived. Presuming a standard chart centered overhead, the declination of its center gives the observer's latitude. The marked compass directions and arc of the horizon provide a check on that presumption.

![Celestial positions calculated for spring 1986 and compared to the marks in the 2024 mailing](../figures/halley.svg)

* **40° north.** The fitted center is at declination +39.93° in modern coordinates, above the top of the clipping. Repeating the fit with each star omitted in turn gives 39.84° to 40.09°. Fixing the center to 40° gives 0.34 pixels root mean square error per coordinate. Forcing the table's 54°21.3′ gives 4.27 pixels, even after refitting rotation, scale, right ascension and position. This comparison assumes the same scale in both directions. The predicted southeast and south horizon points fall at (146,358) and (562,339), above the corresponding printed labels.
* **Early morning, spring 1986.** The fit gives about 16h44m local sidereal time. For example, on March 26 near 90° W that corresponds to about 4:29 a.m. local mean solar time. The same view occurs earlier each morning. The meridian is illustrative. These observations cannot fix a longitude.
* **An independent check.** I kept the Moon, planets and comet out of the fit. At an illustrative 10:30 UT, Earth's center, [JPL DE421](https://rhodesmill.org/skyfield/planets.html) puts all six Moons from March 29 to April 3 within five pixels of the disks, including the pass above Antares. Mars and Saturn are within four. [Horizons for 1P/Halley](https://ssd.jpl.nasa.gov/horizons/app.html) puts all three comet heads within seven pixels at 00:00 UT on the respective dates. The hours are approximate reference choices. The comet points are systematically a little farther left in print. For comparison, a [different contemporary finder chart](https://astrosociety.org/file_download/inline/878d07aa-5863-44b1-888a-3c0e51c19db8#page=3) uses 40° N too. I could establish the sky in this picture more precisely than the publication it came from. See the [measurements](../evidence/halley.csv) and [calculation](../scripts/check_halley.py).

Why put a returning comet here? In the March 1993 diagram, one of four Russian words is **память**, memory. Above the chart [Aaron identified](http://www.maydaymystery.org/mayday/texts/24-dec7.html) [James 1:17](https://biblehub.com/text/james/1-17.htm), the Father of lights, unchanged amid shifting shadows. Below, the White Queen of [*Through the Looking-Glass*, chapter V](https://www.gutenberg.org/files/12/12-h/12-h.htm) remembers the future. An almanac does just that. It can tell us when to look for the return of something we last saw long ago.

There is a further test of the 1989 angles. [A drawing labelled with two reformers' names](projection.md) gives one striking match and one clear miss.

Another [partially clipped illustration in 1991](sights.md) once came with a complete problem about finding latitude at local noon. That ship gets as far as **44.79° N**. The star in the **1992** table supplies an independent check on whether a single voyage can be read straight from these figures.
