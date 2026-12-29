# A ship in the north, a star in the south

[December 1992](http://www.maydaymystery.org/mayday/offsite/envelope/92-dec2.jpg) connects the *Arbella*'s route with the “horizontal system” of [May 1992](http://www.maydaymystery.org/mayday/offsite/92-may1.gif). Look for two pieces of a navigation lesson on the May page. One diagram still has a caption. A little table still has its answer. Recovering the **question** turns it into a hard test of geography.

**The star is Miaplacidus. It never rises at any of the four northern latitudes on the sheet.** The observation in the table would have to be made **south of the equator**. A ship depicted a year earlier turns out to be making a different observation, of the Sun in the North Pacific. The notices contain at least two distinct worked examples.

## The line that gives away the book

The diagram labelled **12.3-5** is [Gellert and colleagues, *Kleine Enzyklopädie Mathematik*, tenth edition, 1977, p. 297](https://mathematikalpha.de/wp-content/uploads/2019/03/Kleine_Enzyklopaedie_der_Mathematik.pdf#page=297). See the [English chapter](https://link.springer.com/chapter/10.1007/978-94-011-6982-0_13). The German printing supplies the color which the newspaper loses. The shaded plane is a local horizon. The angle **h** measures height from that plane. **a** measures direction around it. Follow the red arc carefully. In [this book's convention, p. 298](https://mathematikalpha.de/wp-content/uploads/2019/03/Kleine_Enzyklopaedie_der_Mathematik.pdf#page=298), the astronomical azimuth runs from **south toward west**. A compass bearing measured clockwise from north would differ by 180°.

The translated letters are especially useful. Check **E** on the horizon in place of **O** for *Ost*, **CS** for the circumpolar star marked **ZS**, **LC** for lower culmination and **D** where a body goes down. The edition that supplied the newspaper cutting remains open. The drawing on the [preceding page](https://mathematikalpha.de/wp-content/uploads/2019/03/Kleine_Enzyklopaedie_der_Mathematik.pdf#page=296) led to [a solution of the gamma question from 1991](gamma.md).

## The table with the star above it

The [*May Day Mystery* manual](https://mayday-manual.tfcastro.chatgpt.site/), [calculation s1-41, rows 1064–67](https://mayday-manual.tfcastro.chatgpt.site/canon-calculations.js), matches all five figures and signs and names **Miaplacidus**. Its comparison edition postdates the announcement. We can now put the exercise in print **fifteen years before** the announcement and test whether the ship could have seen the star from the places on the page.

Compare the table beginning **IC** in the May ad with the left of the two solutions on [Bowditch, *American Practical Navigator*, 1977, volume I, p. 433, §1624](https://archive.org/download/DTIC_ADA082196/page/433.jpg) ([bound volume](https://archive.org/download/DTIC_ADA082196/DTIC_ADA082196.pdf#page=453)). Even the plus sign, star and minus sign at the head, and the arrangement of the little minute marks are the same. The missing question gives a **50-foot height of eye**, a marine sextant, a reading of **27°54.0′** and the name of the star. It asks for the observed altitude using each of two almanacs.

| Line | Operation | Minutes of arc |
| --- | --- | ---: |
| IC | Add the instrument's index correction | +1.0 |
| D | Allow for the dip of the visible horizon at 50 feet | −6.9 |
| ☆-P | Apply the star and planet correction | −1.8 |
| Sum | The negative column totals 8.7 and the positive 1.0 | **−7.7** |
| hs → Ho | Subtract 7.7′ from 27°54.0′ | **27°46.3′** |

The decimal distinguishes the **Nautical Almanac** solution from the adjacent **Air Almanac** solution, 27°46′. A [later printing, §1621](https://thenauticalalmanac.com/2024_Bowditch-_American_Practical_Navigator/Volume_1/05_Volume_1_Part_3_Celestial_Navigation/Chapter_16_Sextant_Altitude_Corrections.pdf#page=9) keeps the same star and numbers with a different layout. This is a stock calculation. The example was already in print fifteen years before this notice.

## Can one of the named places be the observer's position?

Find [Miaplacidus, β Carinae](https://www.iau.org/static/science/scientific_bodies/working_groups/280/WGSN_bulletin2.pdf), in the **left star list** of [*The Nautical Almanac* for April 30 through May 2, 1992, printed p. 90](https://marineredition.com/wp-content/uploads/2025/04/selected-pages-from-nautical-almanac-1992.pdf#page=13). Its declination δ is **69°41.5′ south**. Using the year of the ad for this check costs us no guess about longitude or time of day.

![Possible heights of the star over a day versus latitude. The observed height meets that band only in southern latitudes.](../figures/sights.svg)

At latitude φ, the star's maximum and minimum altitudes in a full turn are

    high = 90° − |φ − δ|
    low  = |φ + δ| − 90°.

These are the two meridian crossings. They follow by substituting +1 and −1 for the cosine of the hour angle in the altitude equation below. South is negative. The test is **low ≤ 27°46.3′ ≤ high**.

* At **42°30′ N** even the maximum is **22°11.5′ below the horizon**. The other three northern labels, 42.15, 37.52 and 51.53, all fail as well. Reading the points as decimal separators changes none of these conclusions.
* At the **equator** the maximum is still only **20°18.5′**.
* The two limits are **7°27.8′ S** and **48°04.8′ S**. Still farther south the star stays **too high** all day. In between there are many solutions. At 30° S, for example, the altitude varies between 9°41.5′ and 50°18.5′. The sight by itself gives no unique position.

One location in an earlier notice **does** fall inside the band. [The separate Ascension Island check](../comparative/ascension.md) uses the coordinates and the Ascension Day appointment at 15:17 from January 1990. For May 24, 1990 at 15:17 UTC it gives **22°48.2′**, almost five degrees too low. Moving the hour to the nearest match puts the sight in daylight and still misses by over three minutes of arc.

This tests the sight **as printed in its source exercise**. If the writers meant a different star they would need to supply another identification. Neither the day of the observation nor the presence of any real ship follows from the use of the table.

## The earlier sphere has half a picture missing

At the top left of [May 1991](http://www.maydaymystery.org/mayday/offsite/91-may1.gif) find the sphere beside the portrait. [Anton in 2001 and Beacon in 2003](http://www.maydaymystery.org/mayday/texts/91-may1.html) recognized celestial navigation and several labels. Go to [figure 12.3-11 and example 2, p. 302](https://mathematikalpha.de/wp-content/uploads/2019/03/Kleine_Enzyklopaedie_der_Mathematik.pdf#page=302), in the same reference work that supplied 12.3-4 and 12.3-5. The ad uses the **left half**. The two small circles are the **Sun seen twice**. Pₙ is the north celestial pole, Z the zenith. The second half, omitted in the ad, plots the motion of the **observer** on Earth. The illustration belongs to the problem **below** it. The 54°57′ N in the paragraph above belongs to a different ship.

| Problem data | First sight | Second sight |
| --- | ---: | ---: |
| Time | 18:50 Greenwich mean time | Local apparent noon |
| Sun's altitude | 21.7° | 35° |
| Declination | −10.15° | −10.21° |
| Textbook position | 44.7° N, 151.41° W | 44.79° N, 151.74° W |
| Recalculation | **44.694° N, 151.391° W** | **44.790° N, 151.721° W** |

Here is a way to do it without the book's tables.

1. At the second sight the Sun is due south. Subtract its altitude from 90° and add its signed declination. That gives **44.79° N**. Compare the [example mailed in 2024](sky.md).
2. Between observations the ship sailed **15.2 nautical miles** on a great circle starting N 67.5° W. For a sphere of radius 6,371 km the arc s is 0.25316°. Solve for the first latitude from **sin φ₂ = sin φ₁ cos s + cos φ₁ sin s cos 67.5°**. The change in longitude is **0.32957° west**.
3. To find the first hour angle H use **sin h = sin φ sin δ + cos φ cos δ cos H**. It is morning, so H is **−45.1285°**. Apparent solar time is 12 hours plus H divided by 15 degrees per hour, about **08:59:29**. The book gives the equation of time as +15 minutes 3 seconds. Local mean time is therefore **08:44:26**, behind Greenwich by a little over ten hours. That gives the first longitude.
4. The book rounds the time from the meridian to **3.01 hours** before changing it to 3 hours 36 seconds. The extra five seconds of time explain most of the small difference in longitude. The forward calculation in the [script](../scripts/check_sights.py) checks the initial altitude, the track length and the final latitude.

## How early was Bowditch in use?

At least by [May 1990](http://www.maydaymystery.org/mayday/offsite/90-may1.gif). [Bob, November 8, 2001](http://www.maydaymystery.org/mayday/texts/90-may1.html) found the **2500** illustration in Bowditch. Its [ray diagram](https://archive.org/download/DTIC_ADA082196/page/391.jpg) explains the **factor of two** in a sextant. The early notices review found the **5000** object at the other end of the row in [the very same chapter](https://archive.org/download/DTIC_ADA082196/page/400.jpg). The scales belong to the micrometer drum and vernier of a sextant. In the uncropped photo the reading is **29°42.5′**, quite distinct from the example in 1992. The review also identified the scale carrying the caption about willing one thing with [a nautical slide rule](https://archive.org/download/DTIC_ADA082196/page/141.jpg). [D. Thomasson on October 5, 2006](http://www.maydaymystery.org/mayday/texts/99-may1.html) expressly recommended Bowditch to readers following Juls's suggestion of celestial navigation.

The series puts the instrument, the measurement of altitude and the means of using an altitude in front of the reader. The recovered examples are excellent instructions for **how to find a position**. Their numbers do not describe a continuous voyage.

[Latitude limits](../evidence/sights-star.csv) · [Ship positions](../evidence/sights-ship.csv) · [Recompute both](../scripts/check_sights.py)
