# The harbor below the bottom of the page

Open [June 2026, page 1](http://www.maydaymystery.org/mayday/offsite/mayday06222026/001.png). A ship is crossing a strip of grey water under an enormous cloud. Where is it?

**Seattle, looking out over Elliott Bay.** The evidence is in the [original presentation](http://www.maydaymystery.org/mayday/offsite/mayday06222026/6_25_26_%20Presentation-1.pdf#page=1). Only the upper 61.45% of the photograph appears on the page. The PDF contains the other 38.55% too. It continues down across the waterfront to two signs and a clock.

[The manual's decisions 535–537](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-005.json), dated October 14, 2026, give the telegram, the city and the method of recovering the three signs from the uncropped photograph. I reproduced those results independently. Below I add the measured crop, a check on the time and the connection to augury.

1. The red letters read **PUBLIC MARKET CENTER**. Look at the roof to the right for **MEET THE PRODUCER** and at the building below for **FARMERS MARKET**.
2. Check [the notes to the market's own lesson, slide 2](https://images.pikeplacemarket.org/wp-content/uploads/2021/09/21072953/Script_for_The_Big_Picture_of_the_Pike_Place_Market.pdf#page=1). It describes the clock and the second sign together. [The market's account of its waterfront](https://www.pikeplacemarket.org/press_release/pike-place-market-celebrates-the-opening-of-overlook-walk/) gives the city and body of water. Even without relying on the skyline, we have a specific landmark, **Pike Place Market**.
3. The hands look close to **5:35**. The appointment on [page 2](http://www.maydaymystery.org/mayday/offsite/mayday06222026/002.png) is at noon on the anniversary, in the **Cumulus Chamber** of the hotel. The part that survives on the page illustrates the room name. The photographed clock cannot verify the appointment. The [listing](http://www.maydaymystery.org/mayday/texts/26-jun22.html) gives June 22, while the filename and [anniversary](assembly.md) point to June 25. Neither dates the exposure.

Seattle has a precedent in the story. [December 2023, page 2](http://www.maydaymystery.org/mayday/offsite/mayday12022023/002.jpg) sends the sub-plenary to Pier 91 and then via Link to Pioneer Square. Compare the [Port of Seattle's Smith Cove terminal](https://www.portseattle.org/places/smith-cove-cruise-terminal-pier-91) and [Sound Transit's Pioneer Square station](https://www.soundtransit.org/ride-with-us/stops-stations/pioneer-square-station). These are separate places. The clues identify a city. They leave the transfer to the train unspecified. There is no reason to assign a Seattle address to every [hotel room](assay.md), or even to put the meeting where the photographer stood.

## The message over the clouds

[*What hath God wrought*](https://www.loc.gov/item/mmorse000107/) was sent from Washington to Baltimore on May 24, 1844 in the public demonstration of Morse's telegraph. [The Library of Congress](https://www.loc.gov/item/today-in-history/may-24/) credits Annie Ellsworth with the choice of words from [Numbers 23:23](https://biblehub.com/kjv/numbers/23.htm). Two kinds of message are available at once. June's bulletin about the [exchange in Bombay](course.md) fits the history of communication. Balaam has been asked to curse a people and finds himself blessing them instead. The first part of the very same verse rules out the efficacy of **divination** against Israel.

There is a reason to read that far. [Winter 2025](dial.md) gives Hamlet's defiance of augury, followed in the play by providence and readiness to die. [Winter 2026](eagle.md) opens with a game tablet which an Assyriologist has argued also told fortunes. This makes the biblical context relevant, though the telegraph alone could have prompted the quotation. The cloud also has a long [history in these announcements](ascension.md).

## How to check the crop

Run `python scripts/check_clips.py --inspect` with PyMuPDF, Requests and Beautiful Soup installed. The script measures the window applied to each large image and copies the four cropped originals into a local scratch directory. For a check without the script, use a PDF image extractor on the source file. A screenshot or export of the rendered page will lose the lower part.

| Page | PDF image object | Size, pixels | Rows visible, from top | What goes out of view |
| --- | ---: | ---: | ---: | --- |
| [May, page 4](needle.md) | 19 | 958 × 718 | 552.3 | Foreground below the Needle |
| June, page 1 | 9 | 1440 × 1920 | 1179.7 | The market signs and much of the shore |
| [June, page 5](jenny.md) | 27 | 1104 × 1408 | 1284.2 | Mostly white space below the bottle |
| [Winter, page 1](eagle.md) | 11 | 500 × 1001 | 413.7 | The other face of a Babylonian tablet and a scale |

The [measurements for all sixteen large images](../evidence/clip-windows.tsv) use coordinates from the upper left of each stored image. On the June photograph, divide the clip height, 1581.25024, by the placed image height, 2573.4395. The two rectangles begin at the same top edge. The result is 0.61445, which places the three signs outside the page. See the [calculation](../scripts/check_clips.py). Routine layout cropping is enough to explain this. The surroundings survive because of how the document was made. I found no instruction asking a reader to recover them.
