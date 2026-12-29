# How the paper pieces fit

[In 2010 Hance thought a wavy shape would fit something else.](http://www.maydaymystery.org/mayday/texts/delivery12092010.html) There are at least three distinct ways of putting the scraps back together. Only one requires another delivery.

![The angle of digits sits above the arch. The red sheet folds down over its own lower edge.](../figures/cutouts.svg)

## 1. The page of π

In [November 2008](http://www.maydaymystery.org/mayday/offsite/letter11092008/paperbits.jpg) there are two big pieces of printed decimals. [Charlie P. and Darren](http://www.maydaymystery.org/mayday/texts/letter11092008.html) found exactly where all three circled groups come from. They count the 1 after the decimal point in π as place one. Use their convention throughout this section.

| Circled digits | Start | Cross-check |
| --- | ---: | --- |
| 96567 | 90,886 | The only occurrence in the first 100,000 places. Preceded by 13100. |
| 38543 | 92,481 | Also unique in that span. Preceded by 00721. |
| 17463 | 92,696 | Also occurs at 55,302, 66,487 and 98,123. **80779** on the left and **60924** on the right fix this one. |

Here is a way to recover the layout even though the margins are missing.

* Find the first ten digits of each row of the right angle in π. They start at 90,636, 90,716, 90,796 and so on down to 91,836. Sixteen rows, **80 digits per row**. On the arch, the three groups 34045, 37663 and 51597 run straight down from places 92,226, 92,306 and 92,386. Same spacing.
* The foot at the left of the arch starts with 95383, at 93,081. Twelve rows up, at the horizontal level of 04401, the imaginary left edge would stand at 92,121. The top of the angle begins 1,485 digits earlier. That puts it up 19 rows and to the right by 35 digits, **seven columns** of five. The alternative of moving up 18 and left nine columns cannot fit both patterns on the same page. The arch already spans 13 of the 16 columns.
* This recovers a relative position under the assumption of a continuous layout. The scan has the pieces in the opposite vertical order, and even in their recovered positions several rows separate them. There is no evidence of an original seam or that both came off a single physical sheet. The 80-digit interval also differs from the [78-character interval in two other puzzles](numbers.md).
* Brian [pointed to 53827](http://www.maydaymystery.org/mayday/texts/letter11092008.html). Place 93,091 confirms the five digits immediately beyond the little square step on the lower left. Many other groups in the space under the arch have also disappeared.

The small triangle on this page is an especially good check. Beacon, Charlie P., Darren, Mark and sjwk identified [Romberg integration](https://en.wikipedia.org/wiki/Romberg%27s_method#Example). Calculate the area under **2 exp(−x²) / √π** from 0 to 1 using first one trapezoid, then 2, 4, 8 and 16. For column *j* after the first, multiply the latest estimate from the previous column by 4ʲ, subtract the estimate immediately above it and divide by (4ʲ − 1). All **15** entries agree to every printed digit. The last value is the [error function](https://dlmf.nist.gov/7.2#E1) at 1, approximately 0.84270079. The **normalization itself uses π**. This connects the two bits of mathematics without requiring a message in the three circles.

See the [positions](../evidence/paper-pi.csv) and [check](../scripts/check_cutouts.py). The [2012 copy of the scan](https://web.archive.org/web/20120308074945id_/http://www.maydaymystery.org/mayday/offsite/letter11092008/paperbits.jpg) is byte for byte the one used here.

## 2. The red sheet

[December 9, 2010](http://www.maydaymystery.org/mayday/offsite/delivery12092010/003.jpg) has two straight edges and two wavy ones. A simple answer to Hance's question is that **the cut matches its own reflection**. Fold along the long axis. The little hill at the left end lands on the hollow at the left. So does the much deeper hill in the middle, even where it goes right through the postal label.

I took the first and last colored pixels in each vertical column, fitted a straight line through their midpoints and reflected the top over that line. The calculation allows for the tilt of the sheet. I kept the errors where the pale label blends into the page around x = 215. The drawing shows every tenth column with the vertical scale compressed on top, expanded below. The simpler dotted overlay uses the two heights at the same x. The following numbers use the tilted reflection.

| Scan | Columns measured after reflection | Median error in pixels | 95th percentile | Median as a fraction of the width tested |
| --- | ---: | ---: | ---: | ---: |
| [White sheet with π and φ, January 2009](http://www.maydaymystery.org/mayday/offsite/letter01122009/scan2.jpg) | 751 | 12.96 | 25.03 | 1.71% |
| [Red, December 2010](http://www.maydaymystery.org/mayday/offsite/delivery12092010/003.jpg) | 716 | 0.61 | 2.63 | **0.085%** |
| [Yellow, February 2011](http://www.maydaymystery.org/mayday/offsite/delivery02082011/envelope_and_cutout.jpg) | 1,422 | 39.32 | 78.68 | 2.76% |

The shape is consistent with cutting folded paper. A traced outline could do it too. This leaves the possibility of a fit to some other object open. The [sampled heights](../evidence/paper-fold.csv) and [pixel test](../scripts/check_cutouts.py) use only the public scans.

The [page title](http://www.maydaymystery.org/mayday/texts/delivery12092010.html) says 2009. The [enclosure](http://www.maydaymystery.org/mayday/offsite/delivery12092010/003_large.jpg) bears a 2010 meter impression from Mylapore, Chennai. The [outer cancellation](http://www.maydaymystery.org/mayday/offsite/delivery12092010/001.jpg) reads Las Vegas, December 2010. The [2013 capture of the log](https://web.archive.org/web/20130120215534/http://www.maydaymystery.org/mayday/recent.html) puts delivery on December 9, **2010**, just after [the message signed by Baxter](http://www.maydaymystery.org/mayday/texts/freaks230.html) announcing postal mail. Compare the [archived outer cover](https://web.archive.org/web/20120308012737id_/http://www.maydaymystery.org/mayday/offsite/delivery12092010/001.jpg) and [enclosure](https://web.archive.org/web/20120308024402id_/http://www.maydaymystery.org/mayday/offsite/delivery12092010/003.jpg), both unchanged. The two postal markings belong to different objects. A clipping from India does not establish where the sender traveled.

## 3. Turn the photographs over

The photograph has a longer history than the puzzle pieces. The [September 2005 mailing](https://web.archive.org/web/20071025132327id_/http://www.maydaymystery.org/mayday/texts/delivery09062005.html) already contains [a color photograph of the panel](https://web.archive.org/web/20071029062126id_/http://www.maydaymystery.org/mayday/offsite/deliverysept62005/page2.jpg). Compare the seam running down the gap between OTHER and SIDE, the dark diagonal line in the upper left stone, the windows and the little piece of the sign at the left. Beacon connected the name on it with the opponent of Pelagius. On October 29 Craig gave the legal rule *audi alteram partem* and suggested the panel might have been pasted into the picture.

On [November 10, 2005](http://www.maydaymystery.org/mayday/texts/freaks184.html) a reply signed **Ridley and Latimer** expressly endorses Craig's Latin and disputes the paste-up. It identifies a real building used as a construction headquarters. Both that [reply](https://web.archive.org/web/20071025050517id_/http://www.maydaymystery.org/mayday/texts/freaks184.html) and the picture were already online in 2007. The two [inseparable names](cast.md) make an apt choice of signature under an appeal for a hearing.

The [September 2012 page](http://www.maydaymystery.org/mayday/texts/letter09112012.html) lists three views of a red panel, windows and a contractor's sign. Ingrid read the inscription. Matt later recognized the view [in July 2016](http://www.maydaymystery.org/mayday/offsite/letter07222016/003_photo.jpg). The earlier record survives [with Ingrid's comment in 2013](https://web.archive.org/web/20130608001607/http://www.maydaymystery.org/mayday/texts/letter09112012.html). That capture already has an April date inside the page at odds with its September title. I follow the [dated index](https://web.archive.org/web/20130120215534/http://www.maydaymystery.org/mayday/recent.html).

**The first two numbers are reversed.** Read the fronts in the order listed on the site. Then literally look at the other side.

| Site | Front, checked against a December 2015 capture | Mark on the back |
| --- | --- | --- |
| 1 | [End of the sign, left window and a slice of the panel](https://web.archive.org/web/20151226050438id_/http://www.maydaymystery.org/mayday/offsite/letter09112012/shape_001_front.jpg) | [II inside a diamond](http://www.maydaymystery.org/mayday/offsite/letter09112012/shape_001_back.jpg) |
| 2 | [The words and the right window](https://web.archive.org/web/20151226050618id_/http://www.maydaymystery.org/mayday/offsite/letter09112012/shape_002_front.jpg) | [I in red](http://www.maydaymystery.org/mayday/offsite/letter09112012/shape_002_back.jpg) |
| 3 | [Another view through railings](https://web.archive.org/web/20151225224050id_/http://www.maydaymystery.org/mayday/offsite/letter09112012/shape_003_front.jpg) | [III in blue](http://www.maydaymystery.org/mayday/offsite/letter09112012/shape_003_back.jpg) |

I see no need to make one three-piece photograph. The third repeats the two windows and the entire panel. The three archived fronts match the present images exactly. See the [Las Vegas evidence](wheel.md) for the case linking this scene to the Regional Justice Center and its limits.

There is even a recurrence of the **pair of pictures**. [In 2005](https://web.archive.org/web/20071029062105id_/http://www.maydaymystery.org/mayday/offsite/deliverysept62005/page3.jpg) two boats are on the stocks. [In 2016](http://www.maydaymystery.org/mayday/offsite/letter07222016/002_photo.jpg) we see a hull taking shape in front of palm trees. Construction on land and construction for the sea go together twice. In the first case the sender supplies [a date and a proverb about difficult beginnings](https://web.archive.org/web/20071029062048id_/http://www.maydaymystery.org/mayday/offsite/deliverysept62005/page1.jpg). In the second, [the enclosure](http://www.maydaymystery.org/mayday/texts/letter07222016.html) is money from Bermuda. These are different images. I have no confirmed identification for either shipyard.

### What did Augustine mean?

The inscription gives a surprisingly good lead. An [old note on Latin maxims](https://en.wikisource.org/wiki/Page:Notes_and_Queries_-_Series_11_-_Volume_1.djvu/472) led me to Augustine's [*De duabus animabus contra Manichaeos*, XIV.22](https://www.augustinus.it/LATINO/due_anime/due_anime_libro.htm). Search the Latin for **Audi partem alteram**, with *partem* in the middle. This is an actual use by Augustine. The same instruction circulates as a legal maxim with the last two words exchanged. [The message filed as January 27, 2018](http://www.maydaymystery.org/mayday/texts/freaks01272018.html) repeats the inscription's attribution and approximate date with the **legal** word order already given by Craig.

What joins the two sides in the [argument](https://www.newadvent.org/fathers/1403.htm) is **repentance**. If I am incapable of doing wrong, I have nothing to repent of. Now hear the other side. If I am incapable of any good, where does my will to repent come from? The argument is against two kinds of soul, one wholly good, the other wholly evil. Augustine is making each half of a dilemma answer the other. The panel can be read simply as a judicial maxim. The possibility that the maker meant readers to pursue the theology is an inference.

A useful independent control is [number 45 in the guide to the North Butte County Courthouse](https://www.butte.courts.ca.gov/system/files/educator-guide.pdf#page=15). The words, author and approximate year appear together, and the guide says the source is unknown. That court's [annual report](https://www.butte.courts.ca.gov/system/files/2015-annual-report.pdf#page=7) describes **steel plates in the floor**, a poor match for the vertical stone panel in the photographs. A hit for four words can lead to a different courthouse. The three words of Latin can recover their context.
