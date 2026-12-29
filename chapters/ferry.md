# Fit the two halves of the waterfront

The [eight envelopes Hance opened around July 15, 2000](http://www.maydaymystery.org/mayday/texts/letters072000.html) contain five maps. Start with [number 7](http://www.maydaymystery.org/mayday/offsite/letters072000/letter7/page.jpg). Put [number 3](http://www.maydaymystery.org/mayday/offsite/letters072000/letter3/page.jpg) **below it**. The pictures are scanned at different scales. Make the grid intervals the same width.

* At the bottom of 7 the guide says **see map 7**. At the top of 3 it says **see map 3**. Thus the two letters have each other's map numbers. The lower page even retains the **7** at its top left.
* Follow the diagonal of the Bay Bridge, the BART tube and the continuing ferry lanes across the join. In particular the **Angel Island / Tiburon** lane highlighted on the lower sheet continues onto the upper. The words *The Embarcadero* are highlighted on both sheets.
* Find **9** beside the fishing pier on the upper sheet. Keep going down the shore to the Ferry Building at the tip of the red triangle. The base cuts through Union Square and starts at **Sutter**. A narrow red rectangle surrounds **Treasury Place**. Treasure Island, unmarked, is on the other sheet.
* Compare [number 2](http://www.maydaymystery.org/mayday/offsite/letters072000/letter2/page.jpg). The two yellow marks in Los Angeles Harbor label another **fishing pier** and **Angels Gate**, including its lighthouse. In [April 2016](http://www.maydaymystery.org/mayday/offsite/16-apr30.jpg) the *Arbella* is to clear that light. [Hyacinth](https://www.maydaymystery.com/index.php?title=4/30/16&oldid=143) identified it. [How to check the Los Angeles maps](harbour-maps.md).

The strongest connections are explicit. [January 1988](http://www.maydaymystery.org/mayday/offsite/88-jan20.gif) has the Embarcadero loaded with *Sutter's Surprise*. [February 1989](http://www.maydaymystery.org/mayday/offsite/89-feb8.gif) puts the *Arbella* at **Pier 9 of the Embarcadero**. It reappears at the foot of [May 1994](http://www.maydaymystery.org/mayday/offsite/94-may1.gif). [R.C. Christian](http://www.maydaymystery.org/mayday/texts/94-may1.html) located the pier. Only two months after the mail, [September 2000](http://www.maydaymystery.org/mayday/offsite/00-sept20.jpg) actually quotes the verse marked on the upper map. [Near a terminal](http://www.maydaymystery.org/mayday/texts/00-sept20.html) spotted the link to [the fishing story](catch.md). The same reader [discussed the financial district behind the ferry dock in December 2001](http://www.maydaymystery.org/mayday/texts/01-may1.html).

## Where does the red line run?

Follow the **upper edge** of the long red triangle in letter 3. As you approach the Ferry Building it cuts across California Street, very close to where two later notices take people to the Hotel California. That is a claim about the geography that can be checked independently of a reading of the story.

![The route to the ferry and the narrow blocks at Front Street, with a check against neighboring buildings](../figures/ferry.svg)

[May 2002](http://www.maydaymystery.org/mayday/offsite/02-may1.jpg) instructs the travelers to turn right at Front and California and gives a drop-off point. [May 2003](http://www.maydaymystery.org/mayday/offsite/03-may1big.jpg) gives **240 California**. [Jessica Augustsson](http://www.maydaymystery.org/mayday/texts/03-may1.html) identified Tadich Grill on the day of the second notice. A different way of reading the first point [moves it across Front Street](california.md), nearly onto the restaurant. Neither reading was chosen using the red line.

I marked [34 public street junctions](../evidence/street-ties.csv) on the 1,500 × 1,124 scan, then used [Census TIGER/Line roads for San Francisco](https://www2.census.gov/geo/tiger/TIGER2024/ROADS/tl_2024_06075_roads.zip) to convert geographic coordinates into scan pixels by a single affine transformation. Refit with one junction at a time omitted. The [median error for the missing one](../evidence/street-errors.csv) is **2.05 pixels**, roughly 5 m, and the largest is **5.51 pixels**. Read the red ink separately. In 423 columns the center of the upper edge follows y = 541.19 − 0.54360 x, measured down from the top left. The median half-width is **3.95 pixels** measured across the stroke.

| Target | Pixel x, y | Distance to the middle of the ink | On a red pixel? |
| --- | ---: | ---: | --- |
| Front and California | 488, 294 | 15.7 px inside | No |
| 2002, modern coordinates | 501, 284 | 13.8 px inside | No |
| 2002, assume an older US map on NAD27 | 465, 286 | 2.0 px outside | Yes |
| 2003, [restaurant map pin](https://www.openstreetmap.org/node/1454042337/history/9) | 466, 290 | 1.8 px inside | Yes |

Inside and outside refer to the triangle enclosed by the **center lines**. The two sides of the same thick stroke can have opposite signs. Omit *all nine* California Street controls together and the last two distances are still 2.3 and 1.5 pixels. Drop the four eastern cross streets together and they become 1.1 and 2.7.

### Can we select the restaurant from the map alone?

**No.** Test all [ten mapped building outlines numbered 100–300 in the local extract](../evidence/california-blocks.json). Eight meet that same band, including all six on the north side between Front and Battery. They include the rival 252 California Street. The [city planning report on 212–214, p. 2](https://commissions.sfplanning.org/cpcpackets/2012.0193D.pdf#page=2) independently describes the profusion of restaurants on that side. The map is consistent with the **block**. The written address settles the restaurant for 2003.

There is a good way to test the words in the notice too. Our middle-years reviewer found [an account of the bar](https://www.sfgate.com/wine/thirst/article/Tadich-Grill-offers-an-ode-to-vintage-drinking-3245822.php). The **brass rail** divides customers who can eat from those who can only drink. That gives practical meaning to the seating instruction before the order for fish. As the same reviewer noticed, a [1983 menu](https://www.flickr.com/photos/chs_commons/12002040406) tells a story of **three men and a tent** at the waterfront in 1849. Look immediately to the left of the instructions on the 2003 page. There is Abraham at his tent looking at three men. [Rich identified Genesis 18](http://www.maydaymystery.org/mayday/texts/03-may1.html). The imagery also works [as a Trinity reference](spheres.md).

### Where the test fails

It would be very natural to start with the five San Francisco points printed only two months before the letters in [May 2000](http://www.maydaymystery.org/mayday/offsite/00-may1.jpg). **None** falls in the triangle. The only one even on the lower page, the fourth, is well south at about (229, 737). [Fourth and Mission from May 2001](http://www.maydaymystery.org/mayday/offsite/01-may1n2.jpg) is also outside. The ferry references are much stronger evidence than proximity alone.

The [August 1, 2000 message](http://www.maydaymystery.org/mayday/texts/freaks105.html) tells readers to look at the stamps and try triangulation with the coordinates in **[November 30, 1988](http://www.maydaymystery.org/mayday/offsite/88-nov30.jpg)**. That notice has the Feather River gold district. The stamps have [gold seekers and the Grand Canyon](../comparative/stamps.md). The 2003 notice actually sends its itinerary to those same placers. But a line from the ferry to the Feather location heads about 23° east of north. Extending either triangle edge gives about 50° or 59°. The map supplies no rule for a fourth location. The later direction to [triangulate from Angel’s Gate in 2023](http://www.maydaymystery.org/mayday/offsite/letter06252023/001.JPG) has its [own two named stops](jenny.md).

## When could someone have seen it?

The [November 2000 archive of the index page for these letters](https://web.archive.org/web/20001121021400id_/http://azstarnet.com:80/~bhance/mayday/texts/letters072000.html) already links eight inserts, then under another host. The [May 20, 2003 capture of letter 3](https://web.archive.org/web/20030520061638id_/http://www.maydaymystery.org:80/mayday/offsite/letters072000/letter3/page.jpg) is byte for byte the scan used here. Its archived original Last-Modified header gives **July 31, 2000, 01:41:44 GMT**. The image capture itself is nineteen days after the 2003 issue. The header, index and reader comments favor an early map. I cannot establish a pre-2003 pixel match from those facts.

[Fit the streets and the ink](../scripts/check_piers.py) · [Comparison for each fit](../evidence/ferry-points.csv) · [All building tests](../evidence/ferry-blocks.csv) · [Draw the comparison](../scripts/figure_ferry.py)
