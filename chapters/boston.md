# Norbert's House

One set of directions can be checked against a map. In [September 1987, item 9](http://www.maydaymystery.org/mayday/offsite/87-sept14.jpg), the journey begins on the State House steps, looks along Pinckney Street at sunset, crosses a stretch of water and ends at *Norbert's House*. In [January 1988, the bottom paragraph](http://www.maydaymystery.org/mayday/offsite/88-jan20.gif), Winthrop makes the reverse journey, rowing across the Charles and walking up Pinckney Street to the State House. That fixes the Boston end. It is the Massachusetts State House on Beacon Hill. The Old State House near State and Washington streets is a different building.

The [December 2003 notice](http://www.maydaymystery.org/mayday/offsite/03-dec3.jpg) puts the Cambridge section at Norbert's and sends them up the street to Widener. [Readers in 2000](http://www.maydaymystery.org/mayday/texts/00-sept20.html) and [2003](http://www.maydaymystery.org/mayday/texts/03-dec3.html) proposed mathematician Norbert Wiener at MIT and [Widener Library at Harvard](https://library.harvard.edu/libraries/widener/about). That gives us two specific places to test.

![The line of Pinckney Street from the State House across the Charles River into MIT Building 2](../figures/boston.svg)

## Draw the line before picking a room

I used the endpoints of the [eastern](https://www.openstreetmap.org/way/8647351/history/14) and [western](https://www.openstreetmap.org/way/380662085/history/10) sections of the mapped street, then continued the geodesic without bending it to reach a target. The street runs **595 metres** at an initial bearing of **269.26°**. The extension to the east intersects the [Massachusetts State House](https://www.openstreetmap.org/way/29718019/history/29). To the west it passes the sailing pavilion and continues through **[MIT Building 2](https://www.openstreetmap.org/way/32517707/history/26)**, from 2,035 to 2,067 metres from the street's eastern end.

[MIT's campus map](https://whereis.mit.edu/?go=2-321) lists the mathematics department and the Norbert Wiener Common Room in that building. [MIT's account of the renovation](https://math.mit.edu/documents/integral/integral_2017.pdf#page=10) describes a larger room in the renovated building. I have no evidence placing the 1987 announcement in today's room. The street line crosses the State House footprint, which is a weaker claim than a literal view from a particular step.

| Direction tested | Initial bearing | Crosses Building 2 |
| --- | ---: | --- |
| Both sections together | 269.26° | Yes |
| Eastern section alone | 269.41° | Yes |
| Western section alone | 268.86° | Yes |
| Due west from the east end | 270.00° | Yes |

The full line misses Harvard's Widener Library by about 1.64 km. It also misses MIT's Great Dome by about 91 metres. It intersects MIT Buildings 3 and 5 beyond Building 2, so geometry by itself does not select just one structure. The name and the geometry together make the mathematics building compelling. The trip onward to Widener is consistent with Harvard and MIT both being on Massachusetts Avenue. [May 2012](http://www.maydaymystery.org/mayday/offsite/12-may1_v2.jpg) pairs the two names again.

The [calculation](../scripts/check_boston.py) and [complete table including misses](../evidence/pinckney.csv) use modern [OpenStreetMap data, © contributors, ODbL](https://www.openstreetmap.org/copyright). They test the printed direction with a street axis. No assumption about the writer's line of sight, actual travel or use of institutional facilities is required.

## Two different Boston clues

The coordinates repeated in [September](http://www.maydaymystery.org/mayday/offsite/00-sept20.jpg) and [October 2000](http://www.maydaymystery.org/mayday/offsite/00-oct10.jpg), 42.358002° N, 71.062206° W, are about a metre from the mapped wall of the [Boston Athenaeum](https://www.openstreetmap.org/way/405941805/history/8) at [10½ Beacon Street](https://bostonathenaeum.org/about/contact-us/). This agrees to building scale with [Ken's identification](http://www.maydaymystery.org/mayday/texts/00-oct10.html). The Congregational Library and the Granary Burying Ground are also close. This spot lies about 86 metres off the street line. I would keep it separate from both State Houses.

## What a copying mistake can tell us

A useful test of whether the newspaper and its audience interact is to look for something in the *comments* that was absent from the newspaper. One appears in Boston.

| Source | Latitude | Longitude | Distance to the 2005 position |
| --- | ---: | ---: | ---: |
| September and October 2000 print | 42.358002 | −71.062206 | 799.56 m |
| Hance's [September 2000 page](http://www.maydaymystery.org/mayday/texts/00-sept20.html) | **42.3508002** | −71.062206 | **0.43 m** |
| [April 29, 2005, last paragraph](http://www.maydaymystery.org/mayday/offsite/05-april29_big.jpg) | **42.350804** | −71.062207 | 0 m |

Hance inserted a zero and labeled both numbers west. He specifies Boston so I treat the first as north. A contributor called One Two promptly located the resulting point in Chinatown near a doughnut shop. On [May 10, 2001, lysis explicitly called out the typo](http://www.maydaymystery.org/mayday/texts/01-may1.html) and joked about the people at the shop missing the real action. In 2005 the writers sent both ships to within half a metre of the **web error**, a few steps from the intersection of [Kneeland](https://www.openstreetmap.org/way/8651676/history/17) and [Knapp](https://www.openstreetmap.org/way/8641909/history/15). The [distances](../evidence/echo.csv) compare printed numbers. Coordinates recorded to six places do not imply surveys accurate to centimetres.

**The order is independently checkable.** The Internet Archive captured the mistake twice on July 3, 2001, on the [September page](https://web.archive.org/web/20010703110709id_/http://www.maydaymystery.org:80/mayday/texts/00-sept20.html) and the [October page](https://web.archive.org/web/20010703110348id_/http://www.maydaymystery.org:80/mayday/texts/00-oct10.html). Its [July 7, 2001 capture](https://web.archive.org/web/20010707152418id_/http://www.maydaymystery.org:80/mayday/texts/01-may1.html) contains the correction and joke. The [May 12, 2005 capture](https://web.archive.org/web/20050512090711id_/http://www.maydaymystery.org:80/mayday/offsite/05-april29_big.jpg) of the large April scan is byte-for-byte identical to the 1,185,838-byte file on the site today. Here are the [six checks](../evidence/captures.csv).

This makes the site a plausible **source for the later ads**, down to a slip made in discussion. The writer could have used it as a joke, copied it unwittingly or made a similar error independently. The September web page's own map link uses the correct latitude to five places, reinforcing the evidence for a transcription slip. The finding cautions against treating the notices as a fixed body of material completed in 1972.
