# The clock hidden in a horoscope

**May 1, 2005 at noon in Las Vegas** is the best reading of the wheel published on [December 1, 2004](http://www.maydaymystery.org/mayday/offsite/04-dec1.jpg). The date and approximate hour are exceptionally well determined. The city depends on the natural convention of using a whole hour. The wheel contains enough information to test both.

The [full printing, page 10](http://www.maydaymystery.org/mayday/offsite/04-dec1.pdf) has a clearer image than the archive clipping. The PDF contains a 1,840 × 1,830 pixel black and white wheel with a blank center and a separate 345 × 340 pixel stamp placed on top. All ten positions and the twelve outer divisions used below can be read there. The heading dates the newspaper. The wheel supplies a second date five months ahead.

[In January 2005, Juls](http://www.maydaymystery.org/mayday/texts/04-dec1.html) proposed May Day from the approximate constellations and in February 2006 asked for a precise check. Juls had also correctly identified the two lunar nodes. The solution comes from using those two observations together. [Beacon in March 2005](http://www.maydaymystery.org/mayday/texts/delivery02282005.html) considered going on to recover Earth coordinates by reversing a projection. It turns out that the angles of the outer divisions will do.

The [*May Day Mystery* manual, calculation s1-75, rows 1044–46](https://mayday-manual.tfcastro.chatgpt.site/canon-calculations.js) gives all four parts of the answer, **true node, 19:00 UTC, Koch houses and Las Vegas**. I found the same result independently. The checks below ask how many other hours fit, whether a separate lunar calculation agrees, and how much freedom a small error in time leaves on the map. The panel's own publication date is unclear.

## Change the zero of the scale

There is a ship on a stamp at the center. Immediately to the right of the Sun, the symbol like headphones is the Moon's ascending node, the direction in which its orbit crosses the plane of Earth's orbit heading north. The diagram puts it exactly at 0° Aries and the opposite node at 0° Libra. That is characteristic of a [draconic chart](https://www.astro.com/astrowiki/en/Draconic_zodiac). In this convention all the angles are measured from the ascending node. The astronomy needed to check that convention is independent of any belief in astrological prediction.

For example, at the proposed time the geocentric ecliptic longitude of the Sun was 41.4898°. The true node was at 22.6599°. Take the difference, 18.8299°, or 18°49.8′. The Sun on the page is at 18°49′. **Apply the same subtraction to every body, including Pluto.** The model also gets the two retrograde marks, Jupiter and Pluto, and the direct motion of the true node.

![The ten longitudes in the announcement compared with the calculated sky after a single change of origin](../figures/wheel.svg)

The discrepancies are small but real. They exceed rounding alone, especially for Mars and Saturn. The root mean square discrepancy using this convention is **1.01 arcminutes**. Using the Moon's mean node instead gives 44.52′. Standard Lahiri and Fagan–Bradley sidereal settings give about 76′ and 129′. Without a shift the discrepancy is 1,360′. This comparison holds the time fixed.

## Test 200 years, then check a second clock

I examined **1,753,176 whole UT hours** from January 1, 1900 through December 31, 2099. The criterion was agreement to within three arcminutes on every one of the ten bodies, under the true-node convention. Only **May 1, 2005 at 19:00 UT** passes. The test uses the observed chart to choose a convention and tolerance. It measures uniqueness within an explicit search, without assigning a probability to a coincidence.

1. Subtract the printed Sun from the printed Moon on the 360° circle. This removes any common rotation. The result is 276°56′. Allowing six arcminutes for the difference between two numbers each within three leaves 978 candidate hours.
2. Check the Sun relative to the true node. **One hour survives.** At that instant the Sun–Moon separation itself misses by only 0.10′.
3. Check the other bodies without moving the time. All pass. The worst residual is 2.08′. A separate computation with [JPL DE421 and Skyfield](https://rhodesmill.org/skyfield/planets.html) recovers the same result, obtaining the ascending node directly from the Moon's position and velocity.

Now look at the [very next May Day announcement](http://www.maydaymystery.org/mayday/offsite/05-april29.jpg). Its first paragraph sets the Augsburg observance at **JD 2453547.29166667**. Subtract the wheel's Julian date, **2453492.29166667**. The answer is **55 days**. It is now June 25 at exactly the same hour. This is the most telling cross-check in the series. A December diagram anticipates the next May Day, and a May Day notice anticipates the next Augsburg anniversary, both at noon on the same clock.

## Read the outer rim separately

The outer divisions, or houses, depend on terrestrial location and time. The houses have opposite pairs, so only six entries carry independent information. Start with just the horizontal line through 17°56′ Cancer and the vertical line through 9°10′ Aries. Restore the same nodal angle. At 19:00 UT those axes alone give roughly **36.15° N, 115.14° W**. They leave four boundaries to check. I used the [Swiss Ephemeris house routines](https://www.astro.com/swisseph/swephprg.2.10.htm).

**Koch houses** predict all four withheld divisions to better than 0.8′. Fitting all six gives [36.163° N, 115.144° W](https://www.openstreetmap.org/?mlat=36.163&mlon=-115.144#map=13/36.163/-115.144), downtown Las Vegas. Substituting the [city coordinates used by UNLV](https://www.physics.unlv.edu/~jeffery/astro/sky_map/sky_map_current_time_las_vegas2.html) directly, without fitting, gets every division within 1′. [Daylight saving time was in force](https://www.timeanddate.com/time/change/usa/las-vegas?year=2005). The clock there read **noon**.

| System | Root mean square error after fitting six divisions |
| --- | ---: |
| Koch | 0.28′ |
| Regiomontanus | 107.65′ |
| Placidus | 132.43′ |
| Campanus | 175.85′ |
| Porphyry | 196.08′ |
| Equal | 250.50′ |

The precision of the best fit is **conditional**. Moving the time by one minute shifts the inferred longitude by about a quarter of a degree, around 22 km here. The Moon is a good clock but the printed positions have errors of minutes of arc. The whole-hour assumption, the recurrence of noon and independent evidence for the city all matter. There is no basis for naming a particular hotel or identifying an actual meeting.

## Why Las Vegas is credible

Look at the stamp in the middle. [Juls](http://www.maydaymystery.org/mayday/texts/04-dec1.html) identified USS *Constellation*. The [February 24, 2005 envelope](http://www.maydaymystery.org/mayday/offsite/delivery03012005/front.jpg) carries **three of those stamps**, cancelled in the very city the wheel predicts. [Beacon](https://web.archive.org/web/20050405153635id_/http://www.maydaymystery.org:80/mayday/texts/delivery03012005.html) reported Nevada and the ship before May. Read the two cancellations together for Las Vegas. [The earlier chart and its envelope](postmark.md) explain why it is worth comparing a computed date or place with a cancellation in the first place.

The playing cards under the chart make a gambling city apt. Hance also records [Las Vegas postmarks in 2002](http://www.maydaymystery.org/mayday/texts/letter011502.html). A 2013 mailing actually encloses [a Strip and downtown map](http://www.maydaymystery.org/mayday/offsite/letter01182013/map001.jpg) and a [metro map](http://www.maydaymystery.org/mayday/offsite/letter01182013/map002.jpg). In [August 2020](http://www.maydaymystery.org/mayday/offsite/20-aug4.jpg), Cromwell's own paragraph specifies a different location in the same city, by [the casino bearing his name](https://www.caesars.com/cromwell).

## From the casino to the courthouse

A [July 2016 image](http://www.maydaymystery.org/mayday/offsite/letter07222016/003_photo.jpg) places a Jacobs Facilities sign beside an inscription on sandstone telling the viewer to hear the other side. [Readers matt, AJ, aemiliapaulla and Ash](http://www.maydaymystery.org/mayday/texts/letter07222016.html) suggested downtown Las Vegas. Mike C related it to work at the adjoining jail. There is now a good case for the construction office of the **Clark County Regional Justice Center and jail project**.

* The [September 2005 photograph](http://www.maydaymystery.org/mayday/offsite/deliverysept62005/page2.jpg) and the [November reply](http://www.maydaymystery.org/mayday/texts/freaks184.html) establish the scene and the sender's claim about a construction headquarters before the mailing of the picture that shows the full sign.
* A [business directory](https://www.whereorg.com/jacob-s-facilities-inc-29915990) lists the contractor under construction management at exactly the readers' address, **428 South Casino Center Boulevard**. [A second listing](https://www.merchantcircle.com/nv-las-vegas-89101/professional-services/office-supplies-and-services) also inserts an apostrophe in Jacobs. These listings may share a source. The sign in the photo has no apostrophe.
* The [April 20, 2005 local report](https://lasvegassun.com/news/2005/apr/20/county-dumps-builder/) places the construction project at South Casino Center and Clark. On [September 13](https://lasvegassun.com/news/2005/sep/13/columnist-jeff-german-project-from-hell-is-opening/) the county was still awaiting permission to move in. The [October 4 report](https://lasvegassun.com/news/2005/oct/04/columnist-jeff-german-facility-brings-order-to-val/) describes the first office to open there.
* [Jacobs worked on the project](https://api.courthousenews.com/clark-county-sues-over-courthouse-work/).
* [The architects](https://moregroup-inc.com/portfolio/regional-justice-center/) describe a canyon of native sandstone bearing quotations about justice.
* [A court signage guide, page 22](https://www.tmcec.com/wp-content/uploads/2023/04/SJI-If-Walls-Could-Talk-Signage-Toolkit-Print-Version.pdf#page=22), photographs the same unusual lettering and attribution to Augustine around AD 400, above a window marked *Traffic Customer Service*.
* [The Nevada court](https://www.clarkcountycourts.us/las-vegas-justice-court-and-municipal-court-traffic-customer-service-counter-is-closed/) confirms that counter was on the building's first floor.

The guide does not label the city in that photograph. I infer that the panel at 428 was a sample of the eventual inscription. The addresses refer to different things. The sign belonged to the contractor. The finished counter was inside the court. Neither the sign nor the stone identifies a particular entrance to the jail. See the [earlier pictures and Augustine’s use of the words](cutouts.md) for a second courthouse with the same warning and a different design.

The [hour search](../evidence/wheel-search.csv), [longitudes](../evidence/wheel-planets.csv), [independent calculation](../evidence/wheel-de421.csv) and [location comparisons](../evidence/wheel-houses.csv) can be reproduced with `scripts/check_wheel.py --search --independent`. The check leaves the writer's request for a *fourth root* open. The chart yields a date and plausible setting without a further mathematical operation.
