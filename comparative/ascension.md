# Does the star confirm the appointment?

**No.** The latitude works. At the indicated hour the star is almost five degrees too low. This is a check made after talking to the main investigator. It bears on how strictly to follow the ships' movements from year to year, separate from the [original test](results.md).

## A plausible place to look

[28.1](http://www.maydaymystery.org/mayday/offsite/90-mar21.jpg) schedules simultaneous docking of three ships at 1517 hours on 24 May 1990. [Dave and Perkins](http://www.maydaymystery.org/mayday/texts/90-mar21.html) identified the place and feast respectively. Read the two pairs of digits after points as minutes of arc and one gets [Ascension Island](https://www.geonames.org/2411429/ascension-island.html), 7°57′ S, 14°22′ W. Check 1990 and 1992 in the [table of movable feasts](https://media.musicasacra.com/dominican/EB1.pdf#page=34). The right margin of [40.1](http://www.maydaymystery.org/mayday/offsite/92-may1.gif) returns two of those ships, *City of Richmond* and *Nezach*, to a pair of synchronized events. The first still occurs on Ascension Day. The places have moved north. See [the three ships](../chapters/ships.md).

That 1992 sheet has a boxed calculation below a map in the upper right. The [public manual, calculation s1-41](https://mayday-manual.tfcastro.chatgpt.site/canon-calculations.js) already matches five numbers and their signs to Bowditch and names **Miaplacidus**. The manual qualifies the identification because its comparison edition postdates the announcement. The main investigator located [the exercise in the 1977 edition](https://archive.org/download/DTIC_ADA082196/page/433.jpg) and calculated the [latitude range](../chapters/sights.md). It asks for the corrected altitude of Miaplacidus from a given reading, with **27°46.3′** the answer copied into the notice. The star never rises at the northern coordinates printed there. But 7°57′ S is only half a degree inside the allowed band. Could this be a sight taken at the **earlier** rendezvous? Both the star and height are fixed by the book. The test uses the time and place supplied by the story.

The [manual’s calendar, s1-29](https://mayday-manual.tfcastro.chatgpt.site/editorial-discoveries.js), also credits the old discussion for the concurrence of day and place. My question is whether the **hour** works with the sight in the other notice. See [credit and dating](precedents.md).

## Keep the clock fixed before moving it

I tried 15:17 UTC first. The notice gives no time standard. The final column gives the Sun's geometric altitude when the star reaches the required altitude, in the same order as the two times. Times are rounded to the nearest minute.

| At the island | Why use this day | Star at 15:17 UTC | Reaches 27°46.3′ UTC | Sun then |
|---|---|---:|---|---|
| 24 May 1990 | Actual appointment, [28.1](http://www.maydaymystery.org/mayday/offsite/90-mar21.jpg) | **22°48.2′** | 17:14 and 18:50 | +20.1° and −1.9° |
| 28 May 1992 | Feast in the margin of [40.1](http://www.maydaymystery.org/mayday/offsite/92-may1.gif) | 23°50.8′ | 16:57 and 18:32 | +23.7° and +2.2° |
| 1 May 1992 | Heading of [40.1](http://www.maydaymystery.org/mayday/offsite/92-may1.gif) | 16°24.8′ | 18:43 and 20:18 | +0.7° and −22.3° |
| 25 June 1992 | Booking in the left margin of [40.1](http://www.maydaymystery.org/mayday/offsite/92-may1.gif) | 27°57.6′ | 15:07 and 16:42 | +46.0° and +27.4° |

Only the first row is a joint prediction of day, time and place from one text. At 15:17 on that day the Sun is 44.7° above the horizon. Even reading *both* positions as decimal degrees gives only 22°28.3′ for the star. For the island on that day, testing **every whole-hour displacement** while retaining minute 17 gives a best miss of 3.58′ at 17:17 UTC, in daylight. One hour west, four hours west and seven hours west give 25.96°, 27.09° and 16.33° respectively. I found no indication to advance the printed clock by two hours.

The loose matches warn against choosing parameters after the fact. Keep the island but switch to the heading date and shift five hours. The difference shrinks to 1.79′. Switch to the June booking, move off the island to the literal decimals and shift one hour. Now the miss is only 0.45′, with the Sun still 33° up. Neither is a reconstruction I would defend. A small residual would in any case need a realistic allowance for uncertainty in position, observation and time.

I keep the repeated ships, feast and coordination. I drop the idea that this piece of stock navigation arithmetic confirms their earlier schedule. Nothing in the table itself tells us on which day to observe. This leaves intact the calendrical reading of 1517 as [the year of Luther's theses](https://guides.loc.gov/martin-luther-priest-heretic-outlaw/introduction).

## Repeat the calculation

Run `python3 comparative/ascension.py` for the [short calculation](ascension.py) with no dependencies. Use the [1992 Nautical Almanac, p. 90](https://marineredition.com/wp-content/uploads/2025/04/selected-pages-from-nautical-almanac-1992.pdf#page=13) position for all four days, approximate [Greenwich sidereal time](https://aa.usno.navy.mil/faq/GAST), and apply the [US Naval Observatory altitude formula](https://aa.usno.navy.mil/faq/alt_az). With east positive, local hour angle in degrees is 15 times sidereal hours plus sidereal hour angle of the star plus longitude. Solve the same equation for the two hour angles given the required altitude. The result is already decisive for 1990.

The table uses `python3 comparative/ascension.py --skyfield` with Skyfield 1.55, skyfield-data 7.0.0 and DE421. I used the [SIMBAD row for HIP 45238](https://hvezdy.astro.cz/hipparcos/141-vysledek-vyhledavani?hip_text=Miaplacidus), the built-in time scale, a 50-foot eye, and topocentric apparent directions with atmospheric refraction off. The newspaper value is already corrected. I interpolated the two crossings between minute samples. On 1 May 1992 at 0 UTC the geocentric place reproduces both almanac entries at their printed precision, sidereal hour angle 221°43.1′ and declination 69°41.5′ S. The script checks that all 192 minute-17 samples agree with the simple calculation within 0.05°. This exercise tests a literary reading, with no inference that the ships or an observer were present.
