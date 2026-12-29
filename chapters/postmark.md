# A date from the edge of a circle

The chart in the [Chicago letter](http://www.maydaymystery.org/mayday/texts/delivery04162004.html) fits **Friday, January 30, 2004**. The envelope was stamped **Friday, April 16**, 77 days later. It carries **77 cents** in postage.

You can get the date from the drawing before you see the envelope. You can also get it by subtracting the postage from the postmark. The first method is far more secure. There is no instruction to try the second.

Follow the writer’s own message and a third connection appears. The same paragraph asks Hance about a bag of coins and tells him to concentrate on the Chicago letter. On the day that letter went into the mail, the Gospel in two church calendars was the story behind the coins.

## Reading a damaged page

Open [the fragment](http://www.maydaymystery.org/mayday/offsite/delivery04162004/page1.jpg). The center of the wheel lies well outside the frame. The bottom is displaced sideways. Even so, the straight lines tell us where they were going.

[Rich asked for a date, Mike proposed June 19, 2006 and Beacon recognized the Moon and the lines joining points](https://web.archive.org/web/20040626020943id_/http://www.maydaymystery.org:80/mayday/texts/delivery04162004.html). In the [later discussion](http://www.maydaymystery.org/mayday/texts/delivery04162004.html), Juls identified the headphones-shaped symbol above the Moon. It marks the **ascending node**, the direction in which the Moon crosses the plane of Earth's orbit going north. That is the decisive observation.

The researcher reviewing the correspondence recovered the date. I repeated the astronomy with [JPL's DE421](https://rhodesmill.org/skyfield/planets.html) and tried a second way of measuring the drawing. The [original search and measurements](../scripts/check_chart209.py) and [second search](../scripts/check_postmark.py) share the same selection of lines and corrections for the breaks in the scan.

![The two Mercury lines traced from the surviving fragment, the other inferred endpoints and seven matches](../figures/postmark.svg)

### A check with four lines

Take the node as zero, as in [the other wheel printed that December](wheel.md). This is the [draconic convention](https://www.astro.com/astrowiki/en/Draconic_zodiac). The Moon is a little way round the rim, toward the horizontal. We can measure that gap twice without finding the center.

* Follow the almost horizontal line leaving the node to the right. Its line from the Moon to the same missing point rises more steeply. Their slopes make angles of −0.55° and −4.94° from the horizontal, measuring down as positive. The difference is 4.39°.
* Two lines running down and right toward a different missing point make angles of 53.73° and 49.41°. The difference there is 4.32°.

At a point on a circle the angle between two chords is **half** the angle subtended at the center. Double those differences and the gap is 8.78° or 8.64°. Fitting [sixteen slopes together](../evidence/chart209/slopes.tsv) gives **8.65°**. The [first method](../evidence/chart209/angles.tsv), which estimates where the arcs meet the chords, gives 8.648°. The pairs of lines have to be identified for this to work. Their agreement and the checks below are reasons to accept those pairings.

### Which passage of the Moon?

Take every time the Moon is that far ahead of the node from the start of 1800 to the end of 2249. On each, compare the Sun and Mercury through Pluto against the eleven remaining angles. Give the drawing the benefit of **any** pairing. Count a given body or point once at most. The other four points can be left over.

| Search using the slopes | Within ½° | Within 1° | Within 2° |
| --- | ---: | ---: | ---: |
| January 30, 2004, measuring from the true node | 7 | 7 | 7 |
| Best other passage out of 6,040 | 3 | 4 | 6 |
| Best with ordinary tropical longitudes and node near zero | 1 | 2 | 4 |

[All counts](../evidence/chart209/controls.tsv). For the last row the Moon has to be at 8.65° of Aries itself. Out of 6,016 such passages, 34 also put the node within 1° of zero. Even dropping that requirement gives at most four other matches at 1°. **Mike’s date really does fit the two visible symbols**. Using the first measurement and the true node, June 19, 2006 gives only one further match at 1°.

The [first search](../evidence/chart209/passages.tsv) also finds the same winning day with the smoothed mean node. The true node fits more closely. It puts the Moon at the measured separation at about **15:40 UT**. Allowing the remaining angles to help set the time, with the four extra points interpreted as the ascendant, midheaven, Libra point and Part of Fortune, gives about **15:36 UT** at latitude and longitude zero. Two [short strokes left out of the fit](../evidence/chart209/strokes.tsv) land within half a pixel of ink at the median. A change of less than half a pixel in one input can shift the inferred longitude by a degree. There is no secure terrestrial destination here.

The match is to the layout, independently of any claim that astrology predicts events. The previous actual upward crossing of the plane was on **January 29**. The drawing does not show the instant of crossing.

## The envelope makes a prediction too

Compare the [outer envelope](https://web.archive.org/web/20050516151824id_/http://www.maydaymystery.org:80/mayday/offsite/delivery04162004/outerenvelope1.jpg) with the [enclosure](https://web.archive.org/web/20050516153740id_/http://www.maydaymystery.org:80/mayday/offsite/delivery04162004/page1.jpg). Both files match the archived 2005 copies [byte for byte](../evidence/captures.csv). Look at the leftmost cancellation for **APR 16 2004**. The next day’s [message about the dispatch](https://web.archive.org/web/20050408202243id_/http://www.maydaymystery.org:80/mayday/texts/freaks165.html) gives the date and Chicago independently of Hance’s approximate heading.

Juls counted nineteen stamps and asked about the numbers. Read the face values across the four strips.

| Design | Count | Value | Total |
| --- | ---: | ---: | ---: |
| [Gadsden Purchase](https://www.mysticstamp.com/1028-1953-3c-gadsden-purchase/) | 5 | 3¢ | 15¢ |
| [New York City](https://www.mysticstamp.com/1027-1953-3c-new-york-city/) | 5 | 3¢ | 15¢ |
| [Gunston Hall](https://www.mysticstamp.com/1108-1958-3c-gunston-hall/) | 5 | 3¢ | 15¢ |
| [Pharmacy](https://www.mysticstamp.com/1473-1972-8c-pharmacy/) | 4 | 8¢ | 32¢ |
| **Total** | **19** | | **77¢** |

January has one day left after the 30th. February has 29 days in 2004. Add 31 in March and 16 in April. That makes **1 + 29 + 31 + 16 = 77 days**, exactly eleven weeks. The [2004 Domestic Mail Manual, §§9.1 and 12](https://pe.usps.com/Archive/HTML/DMMArchive20041209/R100.htm) gives 37¢, 60¢ and 83¢ as the first three single-piece First-Class rates. Even the 12¢ surcharge on an eligible one-ounce letter gives 49¢. I cannot weigh this mailing from a scan.

There is a good reason to hesitate. The writers already used elaborate combinations of old stamps. The [June 2003 envelope](http://www.maydaymystery.org/mayday/offsite/letter061103/front.jpg) carries 51¢ on fifteen stamps. The [August 2003 envelope](http://www.maydaymystery.org/mayday/offsite/delivery08_01_2003/envelope_big.jpg) carries 122¢ on 26 stamps. It even has five of the same Gadsden stamps, six New York and two Pharmacy. The correspondence and comparative researchers checked these controls. Excess postage alone establishes very little. The **exact interval**, discovered after recovering a date from inside the envelope, is what makes this one interesting.

There is also a [possible historical reason](weeks.md) for the two dates. The drawing falls on the seventieth anniversary of the law ending gold redemption. The same form on which the writer announced the Chicago letter leads to [another date check, this time on a key](thirtythree.md).

## A question about the wrong Tuesday

On the [153 coins page](http://www.maydaymystery.org/mayday/texts/delivery04232004.html) Anon identified Tuesday in Holy Week as April 6. Beacon asked whether the appointed readings could explain the contents and pointed out a difficulty. The [red card](https://web.archive.org/web/20071031075836id_/http://www.maydaymystery.org/mayday/offsite/delivery04232004/page.jpg) gives **John 21:11**. That was not the Gospel for that Tuesday.

Try the day the [writer links to the coins](http://www.maydaymystery.org/mayday/texts/freaks165.html) instead.

| Day in 2004 | What fixes it | What to check |
| --- | --- | --- |
| Tuesday, April 6 | Heading of the card | Five days before Easter. [Holy Tuesday](https://www.episcopalchurch.org/wp-content/uploads/2021/02/book-of-common-prayer-2006.pdf#page=915) gives John 12:20–36 in this Episcopal table. It was also [the first day of Passover](https://www.hebcal.com/holidays/pesach-2004). |
| Saturday, April 10 | [Message about spending the money](http://www.maydaymystery.org/mayday/texts/freaks164.html) | The writer tells Hance to look up the reference and wishes him a happy Easter. |
| Sunday, April 11 | [Easter table for 2004](https://www.episcopalchurch.org/wp-content/uploads/2021/02/book-of-common-prayer-2006.pdf#page=882) | The two printed dates fall five days to either side of this Sunday. |
| Friday, April 16 | Chicago cancellation | **Acts 4:1–12 and John 21:1–14**, including the catch of 153 fish. See [the April 9, 2004 *Criterion*, p. 19, Daily Readings](https://www.archindy.org/criterion/files/2004/pdfs/20040409.pdf#page=19) and [the Episcopal table, p. 916](https://www.episcopalchurch.org/wp-content/uploads/2021/02/book-of-common-prayer-2006.pdf#page=916). |
| Saturday, April 17 | [Message about both packages](https://web.archive.org/web/20050408202243id_/http://www.maydaymystery.org:80/mayday/texts/freaks165.html) | It explicitly says **Friday 16 April**, then tells Hance to expect the letter by Tuesday, April 20. |
| Around April 23 | Hance’s heading for the coins | Two earlier messages already discuss the money. This is a poor guide to when the sender acted. |

The **Friday** assignment is common to the two traditions. It cannot settle the writer's denomination. On a longer view, even that Gospel can recur. The same Episcopal table also uses it on the third Sunday of Easter in Year C. The merit of Friday is that the writer specifies the exact day in a message about the money.

### What came inside the letter

[Stephan in 2018](http://www.maydaymystery.org/mayday/texts/delivery04162004.html) recognized the three words on the [red envelope](http://www.maydaymystery.org/mayday/offsite/delivery04162004/envelope1.jpg). They open [Pirkei Avot 2:3](https://www.sefaria.org/Pirkei_Avot.2.3?lang=bi), a warning to be wary of governing authorities. In [the other reading for that Friday](https://bible.usccb.org/bible/readings/040513.cfm), Peter and John are arrested. Peter answers the rulers about a healing, then quotes the rejected stone. Compare [the stones on the page about building](stones.md).

There is a second calendar here. [The Jewish weekly for April 18–24, 2004, last page](https://w2.chabad.org/media/pdf/84045.pdf#page=10) assigns **chapter 2 of Avot** for Saturday, April 24. That is the first Sabbath after the stated Tuesday delivery target. The exact delivery day is unknown. This is a match to a chapter in one custom, with a choice of whether to use mailing or expected receipt. I give it less weight than the Gospel. The [yod on the flap](http://www.maydaymystery.org/mayday/offsite/delivery04162004/envelope2.jpg) remains unexplained.

## Why the ship matters

The other [enclosure](http://www.maydaymystery.org/mayday/offsite/delivery04162004/page2.jpg) is a cartoon in which a cannonball strikes the ship carrying the observer. Mike identified [Nick Kim’s *Nearing Zero* no. 103](http://www.maydaymystery.org/mayday/texts/delivery04162004.html). On [December 1, 2004](http://www.maydaymystery.org/mayday/offsite/04-dec1.jpg) a second draconic wheel arrives in print. At the center is **a postage stamp of a sailing warship**. As [Juls recognized the next day](http://www.maydaymystery.org/mayday/texts/04-dec1.html), the ship is USS *Constellation*.

The [USPS notice](https://about.usps.com/postal-bulletin/2004/html/pb22129/p-sx.html) dates the 37¢ issue to June 30, 2004. That is 154 days, twice 77, before December 1. Both are Wednesdays and the available dates are plentiful. There is no matching 154¢ on either piece. I would put this second multiple aside.

The better check is a **city**. The outer divisions of the [December wheel](wheel.md) fit Las Vegas at noon on May 1, 2005. Before that day arrives, [three copies of the same stamp](http://www.maydaymystery.org/mayday/offsite/delivery03012005/front.jpg) are cancelled at Las Vegas on **February 24, 2005**. Read the two incomplete cancellations together, particularly the left for LAS and the right for NV. [Beacon identified Nevada and the ship](https://web.archive.org/web/20050405153635id_/http://www.maydaymystery.org:80/mayday/texts/delivery03012005.html). [Cman later counted the postage](http://www.maydaymystery.org/mayday/texts/delivery03012005.html). The comparative researcher drew my attention to this cover. It held a disc with [a photograph Hance had received five years earlier](vision.md).

The exact stamp returns in a place independently recoverable from the page that pictured it. A writer could do that with an ordinary chart program and a supply of stamps. The skill this demonstrates most clearly is the ability to set up a question in one medium and supply a check in another.

### Reproduce the checks

Run `python scripts/check_chart209.py --independent` and `python scripts/check_postmark.py` from the repository root. The first script describes the packages needed for the main search. Its optional second ephemeris uses Skyfield and skyfield-data. Both accept `--image PATH` for the original 600 × 696 JPEG. Add `--write` to regenerate [the measurements](../evidence/chart209/). [The drawing](../scripts/figure_postmark.py) uses those tables. The plotted lines extend the surviving chords. No estimate of the missing page artwork enters the test.
