# What is under Geneva?

The small box on the lower right of [50.1](http://www.maydaymystery.org/mayday/offsite/96-may1.gif), May 1996, gives a date, **May 1, 1995**, a position **g₃₄**, a title by Kenneth Patchen, **“Glory never guesses”**, and the coordinates of Geneva. It partly covers Tibetan print. Here is what survives a check against the text underneath.

* **The date.** The 1995 notice [48.1](http://www.maydaymystery.org/mayday/offsite/95-may1.gif) quotes Bernhard Riemann over a map of Rome. In one book containing that quotation, Riemann's epitaph is [the middle of Romans 8:28](https://archive.org/download/gesammeltemathem00riemuoft/page/558.jpg). That is the verse I place behind the box.
* **The title.** The first exposed line below the box contains the openings of **two** verses, one about children who will share in **glory** and one about **foreknowledge**. In an [October 2000 explanation](http://www.maydaymystery.org/mayday/texts/freaks111.html) a writer actually cites the second of those verses, **Romans 8:29**, in defense of an outcome decided outside time.
* **A failed detail.** I thought *Glory* might have been put directly over its Tibetan equivalent. This does **not** work. After two corrections the nearest secure instance is two lines below the box, well to the left. And the 1995 entry at g₃₄ names Gödel and quotes **Milton**.

## What the newspaper scan changes

![A guide to the two columns of Romans 8 behind the Geneva box](geneva.svg)

Work from the [full newspaper, page 24](https://archive.org/download/MayDayMystery/scans/1996-05-01_page24.pdf), located by the late-period reviewer in [nimaid’s collection](https://archive.org/details/MayDayMystery). Use the embedded 6164 × 9670 image for the **next two sections only**. The [middle-period reviewer](../prior/middle-notes.md#the-tibetan-page-behind-calvin-is-romans-8) has corrected the reading on the left. The number near Calvin is **17**. I withdraw the argument about [the shared verb for giving life](dow.md) that depended on seeing verse 11 there. The numbers on the **right** stand up.

Here is what to look for just beneath the lower edge of the Patchen box.

| Side | Approximate position | Beginning of the verse |
|---|---|---|
| Left | x 3510 y 5945 | **17** followed by *sras yin na*, if children. [Comparison text](https://www.heshallcome.com/cn/wp-content/uploads/sites/3/2025/05/T-OV.pdf#page=1880), last three lines. |
| Right | x 5140 y 5980 | **29** followed by *spun*, sibling. [Next page of the comparison](https://www.heshallcome.com/cn/wp-content/uploads/sites/3/2025/05/T-OV.pdf#page=1881). |

Each is the first exposed line below the box. The numbers are about a quarter of a line apart vertically. The kinship terms appear particularly close because of the **word order**. In [Greek](https://biblehub.com/text/romans/8-29.htm) the brothers are the very last word of verse 29. In Tibetan they come first. [The other column](https://biblehub.com/text/romans/8-17.htm) makes children heirs. See [the comparison across the diagonal](../chapters/romans.md) for heirs in Romans 4 and the references linking 5:2 with the glory of 8:18 and 30.

One line lower, *dpal brjid* in 17 supplies **glory**. In [the comparison text](https://www.heshallcome.com/cn/wp-content/uploads/sites/3/2025/07/TOV1.pdf#page=864), look near the end of the right column, then on the next page at *dpal* in 18. The latter also survives on the notice, just left of the formula. With mild smoothing, a 165 × 90 sample from **18** at (3195, 6920) finds its best nonoverlapping match in a 2890 × 4300 area at (3582, 6051), precisely the expected spot in **17**. With a Gaussian blur of 4 pixels this works in both directions, correlation .772. At 5 the reverse search places two other fragments ahead of it. At 7 neither direction wins. The score is sensitive to sample size and proximity to a dark rule. I chose the rectangles looking at both words. The printed numbers and sequence of syllables carry more weight than a shape match alone.

The first of these words starts about **680 pixels left** of the English *Glory* and a few hundred pixels below. Its place is just under the **left edge** of the box. My first proposed overlay still fails.

## Two strips alongside the box

In [the reprint](https://www.heshallcome.com/cn/wp-content/uploads/sites/3/2025/07/TOV1.pdf#page=865), verse 28 starts with *dkon mchog*. After about a line it repeats the expression. Can the little strips numbered 1 and 2 in the diagram be fragments of those words? I had expected two partial matches on the earlier GIF and got one. On the larger image I can distinguish something I missed there. The first strip looks like the **opening** of the expression and the second like its **ending**.

I compared each strip of 163 × 100 pixels with the beginning and end of **four** clearer examples, in 19, 27, the heading and 31. I used the best normalized correlation in each placement window, then averaged the four scores. The rows below include the closest competitors. I dropped 5110 from the ranking because it is part of the sample from verse 27.

| Center y, x starts at 5440 | Opening | Ending |
|---|---:|---:|
| 5257 | .422 | .533 |
| **5541** | **.613** | .399 |
| **5689** | .524 | **.727** |
| 5833 | .412 | .530 |
| 6416 | .554 | .436 |

At the settings shown, **5541** ranks first for the opening in three of four comparisons and **5689** first for the ending in all four. The first fit puts the word beginning around x 5500. The second puts its beginning about 200 pixels farther left, behind the box. In 42 overlapping windows on other parts of the same page, none selected both lines this way. These are hand-selected controls. They test whether any fragment would do.

The two ranks hold together in **19 of 25** choices of brightness threshold and smoothing with that geometry and **290 of 450** when I vary the height and left edge too. One frequent false match is a rule through y 4967. These variants are correlated. I developed the test after seeing the strips. This is some additional evidence for the position of 28. I cannot read its number, nor could those fragments alone identify the verse.

Run [glory_scan.py](glory_scan.py) with `python3 -B comparative/glory_scan.py path/to/1996-05-01_page24.pdf --vary` and PyMuPDF, NumPy and OpenCV. The displayed strip scores use grays below 130, σ = 5 pixels and a choice among 11 nonsample lines. Positions are measured on the newspaper. For comparison I keep the earlier test on the archive GIF below. The two files show the same printing and cannot provide two independent instances of the arrangement.

## The small number below the box on the older GIF

The [review of the middle years](../prior/middle-notes.md#the-tibetan-page-behind-calvin-is-romans-8) identified the underlying text as Romans 8 in the Tibetan Old Version. I learned of that identification from the main investigator. The reviewer first read the number near y 955 as 22. I challenged that reading on spacing, then we arrived independently at 29. The reviewer identified the trace of 30 beside the next box. The [older print](https://www.heshallcome.com/cn/wp-content/uploads/sites/3/2025/05/T-OV.pdf#page=1881) and the [legible reprint TOV1, p. 856](https://www.heshallcome.com/cn/wp-content/uploads/sites/3/2025/07/TOV1.pdf#page=865) are guides to the words. Neither has the same layout as the notice.

Use the original 1031 × 1510 GIF. Increase magnification. Coordinates are pixels from the top left. Read the pale writing *between* the black labels, especially the first few syllables after each small number. [A guide to the script](https://www.w3.org/TR/2020/WD-tlreq-20200616/) helps with the vowels.

| Where to look | Reading and check |
|---|---|
| x 795–951, y 800–821 | End of 26, then **༢༧** and the start of *dkon mchog*, a [designation for God](https://journals.sagepub.com/doi/10.1177/20516770241249933). Compare the same two syllables in verse 31. |
| x 624–922, y 870–936 | The box with Patchen and Geneva. The last of 27 and much of **28** run under it. The end of 28 is on the next line down. |
| x 795–951, y 946–967 | At left the three high vowels in ཚོས་ཤེས་སོ།, then **༢༩**, then སྤུན་, *spun*. There is a long **u** mark below the first stack. Verse 22 would start སྣོད་, *snod*, with **o** on top. The three syllables before the number also end verse 22. But that would make the number **23**, whose opening *de ma zad* fits poorly too. |
| x 795–947, y 970–988 | Continue with verse 29, *khong gi sngar mkhyen*. Compare [the Greek word for knowing beforehand](https://biblehub.com/text/romans/8-29.htm). |
| x 925–941, y 994–1010, and x 796–876, y 1066–1086 | The small **༣༠** beside the quotation on black holes is particularly damaged. The line below that box ends verse 30. In the reprint look for [དཔལ་, *dpal*, glory](https://www.gsungrab.org/etdkst/tibetan/entries/glory.htm), a few syllables before the end. |
| x 795–1027, y 1185–1255 | A short line appears to begin with *dkon mchog*. I could not secure the rest on this GIF. On the newspaper scan the [reviewer](../prior/middle-notes.md#the-tibetan-page-behind-calvin-is-romans-8) reads a heading on God’s love. Beneath are **༣༡** followed by *da dung ci smra* and *dkon mchog*, then **༣༢** on the next line. Compare [the old text at the page turn](https://www.heshallcome.com/cn/wp-content/uploads/sites/3/2025/05/T-OV.pdf#page=1882). |

The check against the other [available version, TOV2](https://www.heshallcome.com/cn/wp-content/uploads/sites/3/2025/07/TOV2.pdf#page=852) is especially useful. It has a shorter word for God in verses 27, 28 and 31. See the [reviewer's two matching pairs](../prior/middle-notes.md#the-tibetan-page-behind-calvin-is-romans-8) for an independent way to check 27 against 31 and the end of 26 against the end of 30. I withdraw my initial comparison with the blindness and lost hope in Milton and the hope of something unseen in [8:24–25](https://biblehub.com/kjv/romans/8.htm). My placement of that text here depended on reading 22.

## Can the words fit?

At the right edge of the GIF we lose the original ends of some lines. Take a working column width of **260 pixels**, then vary it from 230 to 300. The line spacing in the GIF is about 24 pixels. Count Tibetan syllables in TOV1, using the printed separators and excluding the numbers. A move of two rows plus 54 pixels is 2.21 lines at the working width. All positions below are approximate.

| Distance on the GIF | Syllables in TOV1 | Per line at 260 pixels |
|---|---:|---:|
| Start of 27 to start of 29, six rows plus 5 pixels | 61 | 10.13 |
| Start of 29 to probable 30, two rows plus 54 pixels | 24 | 10.87 |
| Probable 30 to end of 30, three rows less 52 pixels | 28 | 10.00 |
| Start of 31 to start of 32, one row plus 147 pixels | 16 | 10.22 |
| If **22** to 30, two rows plus 54 pixels | 205 | 92.86 |
| Even if **22** to 31, allowing all the blank space and disregarding the possible 30 | 233 | 21.49 |

This check assumes continuous text. A deliberate splice could change it. Notice that the first two rows cannot both be right if the material just under the box belongs to an earlier part of the chapter. I would need evidence for such a cut before setting aside the letters on both sides of the number.

**How closely can we place 28?** Measure the total widths of the printed characters in the reprint, a different setting, as an alternative to treating every syllable as equally wide. Between the two small numbers in the GIF, 27 and 29, the share for verse 27 in the reprint is 464.6 / (464.6 + 450.0). Its end puts the next number about **x 883, y 882**, inside the box. Across the three widths the x estimate ranges from 882 to 885. That narrow range understates the uncertainty. Use the same conversion to predict 30 and we get x 937 instead of about 927. At the end of 30 we miss by about **37 pixels**. Spaces, paragraph endings and the difference in type matter. This is good evidence for the placement of the passage. It is too imprecise to fix an invisible character.

**One further test in the exposed strip.** Verse 28 contains *dkon mchog* twice. About one line separates them. If the estimate is right there might be some of the same lettering to the right of the box on the lines at 882 and 906. I compared every 22 × 19 strip starting at x 929 from y centers 786 through 1074, spaced by 24, to three samples of that expression. I excluded the line at 810 containing the first sample itself. I allowed horizontal and slight vertical shifts and used the strongest normalized correlation within each sample.

| Strip center | Start of 27 | Within 31 | Possible heading |
|---|---:|---:|---:|
| 882 | .588 | .497 | .499 |
| **906** | **.769** | **.705** | **.731** |
| 930 | .531 | .504 | .548 |

On all three comparisons **906 ranks first** among the twelve tested rows. It still does at three blur settings and three choices of left edge. **882 is unconvincing**. The shape test alone is weak. Among seven other line beginnings used as comparison samples, one also favors 906. Another scores **.737** there and **.811** elsewhere. A strip this small can match more than one expression.

[Recompute the estimates](glory.py) with `python3 -B comparative/glory.py`. For the text widths add `--tov1 path/to/TOV1.pdf` with PyMuPDF installed. For the strip test add `--gif .research/offsite/96-may1.gif` with Pillow, NumPy and OpenCV. The latter isolates the pale ink at grayscale 239 and compares it after Gaussian smoothing. The table uses σ = 1 pixel.

## The book at the other end of the date

1. Follow **5/1/95** from Geneva to [48.1](http://www.maydaymystery.org/mayday/offsite/95-may1.gif). The opening sentence, attributed to Riemann, sits above **Rome**. Life from the dead in Greek is directly under Calvin. [Kipawa Condor](http://www.maydaymystery.org/mayday/texts/95-may1.html) connected the words to [Romans 11:15](https://biblehub.com/text/romans/11-15.htm). In 1996 it is a different passage of *Romans*, in another language, that occupies the lower right with Calvin.
2. Martin's earlier identification of the lecture can be checked in [Heinrich Weber’s 1892 edition with Richard Dedekind](https://archive.org/details/gesammeltemathem00riemuoft), [p. 275, section 3](https://archive.org/download/gesammeltemathem00riemuoft/page/275.jpg). The German is about decomposing a manifold. There is a spelling difference in the notice. The opening belongs to Riemann. It does not depend on our reading of the 1996 page.
3. [The same volume, p. 558](https://archive.org/download/gesammeltemathem00riemuoft/page/558.jpg), ends the life of Riemann with a transcription of the inscription. The note reports that the stone had been removed. Compare [Dedekind's text in another edition](https://www.emis.de/classics/Riemann/Leben.pdf#page=17) and [the identification of the verse](https://www.nationalacademies.org/read/10532/chapter/26). The last sentence promises that all things must work for good to those who love God. It omits both the opening *we know* of [Romans 8:28](https://bibelnah.de/bibel/roemer/8/28) and the closing qualification concerning those called according to purpose.
4. [One page before it](https://archive.org/download/gesammeltemathem00riemuoft/page/557.jpg), his wife brings him bread and wine. He raises his eyes when she prays for forgiveness of *Schuld*, guilt or debt. The heading of [50.1](http://www.maydaymystery.org/mayday/offsite/96-may1.gif) makes one time **owe** another. It places a bread seal in the center. These are associations. There is no evidence the makers owned this particular edition.

The [main investigation](../chapters/projection.md) had already identified the epitaph in connection with [S2.7](http://www.maydaymystery.org/mayday/offsite/letter12032022/007.JPG), the passage about the end of Riemann’s life, and pointed out a discrepancy. His friend describes lifelong faith. The 2022 writer makes it a **return** at the end. The 1995 quotation and the 1996 placement give a route to that epitaph without using any of the 2022 material.

## The wrong quotation and the right dispute

**Read the subscript.** At [48.1](http://www.maydaymystery.org/mayday/offsite/95-may1.gif) the item g₃₄ associates Gödel with the darkness of noon. [Eri](http://www.maydaymystery.org/mayday/texts/95-may1.html) found it in [*Samson Agonistes*, lines 80–82](https://milton.host.dartmouth.edu/reading_room/samson/drama/text.shtml). [Eri on 1996](http://www.maydaymystery.org/mayday/texts/96-may1.html) also knew Patchen's work. [The University of Houston](https://findingaids.lib.uh.edu/repositories/2/archival_objects/11324) catalogues *Glory Never Guesses* as a portfolio of picture poems. In other words the later artist has put a **new text beside an old address**. A reader expecting a quotation copied verbatim will miss the change. For another application of this distinction compare [the April 1988 Patchen passage and the return of the ashes](../chapters/cast.md) with the last line of [117.1](http://www.maydaymystery.org/mayday/offsite/22_july4.JPG).

**Read the verbs.** On a page concerned with the direction of time, the use of a past tense for the final glory is a particularly good reason to look at [Calvin’s comments on 8:28–30](https://ccel.org/ccel/calvin/calcom38/calcom38.xii.ix.html). In 29 he takes foreknowledge as adoption, already distinguishing children from others. At the end of 30 he says the past stands for the present. **The editor**, note 270, quotes a different argument from Turrettin. The verbs can speak of what is still to come as already done because its accomplishment is certain in God’s decree. Compare the speaker who takes pains over her **tenses** while reporting her own death [in 2009](http://www.maydaymystery.org/mayday/texts/freaks212.html).

That commentary supplies a historical comparison. Much firmer evidence for the intended question is the [message about delay in 2000](http://www.maydaymystery.org/mayday/texts/freaks111.html). It describes waiting for a contributor to make sense of a twelve-year-old notice, gives an author outside time responsibility for bringing the story about, and explicitly cites **8:29** while insisting that one is either on or off the bus. Check [8:30](https://biblehub.com/text/romans/8-30.htm) for the actual verb *called*. The correspondent reads the series of verbs together. [Lorenzo Dow reads the same sequence differently](dow.md).

Another reason to put these verses here is more elementary. A notice opposing Pelagians and putting Calvin directly next to Geneva could have used this text without any intention to evoke a gravestone. The heading, map, epitaph and number **28** give the Riemann reading more support than simple proximity to the portrait. They do not settle who picked the text, why the printers used that size, or which book they had open. This is a retrospective reading of a [reserved notice](held-out.md). None of it enters the [original scores](results.md).
