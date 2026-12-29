# What comes after the Hebrew?

Start with the [third enclosure from Massachusetts](http://www.maydaymystery.org/mayday/offsite/letters102000/letter3/letter3inside.jpg). A plot, a Hebrew line and a telephone number. The same Hebrew ran **between two swords**, also under a graph, in September at [59.1](http://www.maydaymystery.org/mayday/offsite/00-sept20.jpg). The first graph measures errors in GPS positions. The second shows a **supernova remnant**. The next word in the incomplete Hebrew verse means, among other things, **remnant**.

I can identify the spectrum with high confidence. I think the words left out are worth reading. I would give the play on words much less weight than the match to the chart.

## The last envelope

[On Hance's page](http://www.maydaymystery.org/mayday/texts/letters102000.html), jough in December 2019 recognized a gamma spectrum and suggested cobalt-60. One difficulty even there was the second peak. Following the peak a little left of 1,200 through [Alexander Murphy's slide 13, left](https://indico.cern.ch/event/155736/attachments/168664/237846/20111026_Murphy.pdf#page=13) led me to a figure available well before the mailing. See [Roland Diehl and F. X. Timmes, 1998, p. 647, figure 7](https://iopscience.iop.org/article/10.1086/316169/pdf#page=11) or [this copy](https://www.mpe.mpg.de/~rod/papers/Gammalines_PASP_98.pdf#page=11). The reviewer of this period for the main study independently identified the source in [A. F. Iyudin and colleagues, 1997, p. 40, figure 7 and table 2](https://articles.adsabs.harvard.edu/pdf/1997ESASP.382...37I#page=4). Diehl and Timmes credit that work.

It is **Cassiopeia A**, observed by COMPTEL over five phases, showing the 1,157 keV line associated with titanium-44 decay. The fitted center of the peak is 1,144 ± 14 keV. The counts are residuals after subtracting background, hence the negative steps. Try the four steps centered at 1,340, 1,360, 1,380 and 1,400 keV in the enclosure. I get roughly **+111, +5, −70, +116**. Those two spikes and the deep notch between them reappear in the scientific figure.

![The enclosure follows all 58 steps of the full Cassiopeia A plot. The plot for the last three observing phases diverges.](cassiopeia.svg)

I checked the entire interior, including the irregular fluctuations on both sides. The control in the second panel is especially useful. [Figure 6 on the same page of Iyudin](https://articles.adsabs.harvard.edu/pdf/1997ESASP.382...37I#page=4) is the **same object, instrument and spectral line**, with only phases 3–5 included. A match on subject or peak alone would accept both. The smaller bars distinguish them.

| Comparison to mailing | Bins | Mean absolute difference, counts | Correlation |
|---|---:|---:|---:|
| All five phases, Diehl and Timmes | 58 | 1.65 | .99993 |
| Same, omitting 1,000–1,300 keV inclusive | 42 | 1.80 | .99984 |
| Phases 3–5 | 58 | 32.39 | .81422 |
| Same, omitting that middle | 42 | 25.91 | .69539 |
| All five displaced one bin either way | 57 | 51.24–51.34 | .505–.506 |

These are checks on **copies of a drawing**, with correlated errors. The precision of the calculation far exceeds the precision of a single reading. Even the largest difference in the first comparison is only 3.31 counts, just over two pixels on the mailed plot. I have yet to locate an intermediate publication with these exact English axis labels and the error bars removed.

<details>
<summary>How to reproduce or challenge the readings</summary>

Use [cassiopeia.py](cassiopeia.py) with Python 3.10 or later. From the repository root run `python3 comparative/cassiopeia.py`. Add `--plot comparative/cassiopeia.svg` to regenerate the illustration. The arrays give approximate pixel rows for the horizontal steps every 20 keV from 740 to 1,880. Read the line of the step, ignoring the smooth curve and the vertical errors. Where two traces meet, particularly near 860, 980 and the flanks of the peak, a different reader might shift a row by a few pixels.

Use the raw JPEG and the embedded bitmaps in the cited PDFs, with coordinates from the upper left. In each row below the two x anchors are the ticks for 800 and 1,800 keV. The two zeroes are heights of the zero line extrapolated to 720 and 1,900 from the printed axes. Interpolate between them to allow for slight tilt. Subtract the step row and divide by pixels per count.

| Image | Approximate x anchors | Zeroes | Pixels per count |
|---|---|---|---:|
| Letter, 600 × 554 | 183, 408 | 200, 202 | .624 |
| Diehl, left bitmap without caption, 3228 × 1804 | 570, 2975 | 1093, 1092 | 3.64 |
| Iyudin, left plot on 4800 × 6632 page, subtract 1027 from all y positions | 896, 2138 | 619, 613 | 3.07 |

</details>

## Two ways of completing a sentence

On [October 9](http://www.maydaymystery.org/mayday/texts/freaks107.html) the correspondent actually directed the Hebrew reader of [59.1](http://www.maydaymystery.org/mayday/offsite/00-sept20.jpg) to **Psalm 76:10**. Juls identified it under the spectrum in January 2006. The printed part, כי חמת אדם תודך, says human wrath will praise God. Compare [the full Hebrew](https://biblehub.com/text/psalms/76-10.htm), [numbered 76:11 in Hebrew editions](https://mechon-mamre.org/p/pt/pt2676.htm). The same line appears a third time on [the back of the letter printed on November 10](http://www.maydaymystery.org/mayday/offsite/letter111000/messageback.jpg), on polar graph paper. What all three pictures leave out is **שארית חמת תחגר**.

* The first missing word can mean [remnant or residue](https://biblehub.com/hebrew/7611.htm). Both senses suit the October picture. The astronomical object is a remnant, and even the plot shows what is left after subtraction.
* The last word is a form of [חגר, gird](https://biblehub.com/hebrew/2296.htm). What would one gird on? Compare the **sword** in [Psalm 45:3](https://biblehub.com/text/psalms/45-3.htm). Both [Barnes](https://biblehub.com/commentaries/psalms/76-10.htm) and the [Cambridge commentary on 76:10](https://biblehub.com/commentaries/cambridge/psalms/76.htm) discuss this specific reading. The adversary's anger becomes a weapon in God's hand. Compare the [earlier use of hostile assistance](magnolia.md).
* Read [one verse further](https://biblehub.com/text/psalms/76-11.htm). Make and discharge vows. Between the first two appearances of the half-verse, [60.1](http://www.maydaymystery.org/mayday/offsite/00-oct10.jpg) tells the founders to prepare to honor their oath. That page specifies October 11. The [first postmark](http://www.maydaymystery.org/mayday/offsite/letters102000/letter1/letter1front.jpg) reads Boston on the afternoon of that date.

The [1995 NASB](https://www.bible.com/bible/100/PSA.76.10.NASB1995) gives **both** remnant and gird. Several [other versions](https://biblehub.com/psalms/76-10.htm), including the KJV, have *restrain*. The Cambridge commentary also allows an ornament. And there is a sword already in verse 3. Swords are common in these pages. One need only go back to [20.1](http://www.maydaymystery.org/mayday/offsite/88-may1.gif), the [very sheet the October messages prescribe](splendor.md). No private choice of translation is recoverable here.

There is even a local control for the wording. [The first message](http://www.maydaymystery.org/mayday/texts/freaks109.html) invokes Winthrop and Endicott. [Winthrop's journal, March 1639, p. 293](https://marbleheadmuseum.org/wp-content/uploads/2021/01/pp-187-260-331Winthrop_s_Journal_History_of_New_Englan.pdf#page=322) lists the Cambridge press's first efforts in order, the freemen's oath, an almanac and the metrical Psalms. Look at [Psalm 76:10 in the 1640 Massachusetts printing, leaf S2 verso](https://tile.loc.gov/image-services/iiif/public:rbc:2008amimp02405:0155/full/780,/0/default.jpg). Where the mailed Hebrew breaks off, the next line actually has **“the remainder of the earth”**, followed by *restraine*. [Jeremy Dibbell's notes on the John Carter Brown Library copy](https://philobiblos.blogspot.com/2012/11/the-bay-psalm-book-of-1640-where-are.html) record an ink correction of *earth* to *wrath* at that very point. The coincidence is a warning about choosing convenient editions. I see no indication the sender cited that printing.

## The first envelope

[Juls, September 25–26, 2005](http://www.maydaymystery.org/mayday/texts/letters102000.html) found the [Tibetan insert](http://www.maydaymystery.org/mayday/offsite/letters102000/letter1/letter1inside.jpg) in **KD0060**, *The Meeting of Father and Son*. Compare the [84000 catalogue](https://84000.co/translation/toh60). The review for the main study located the archival copies of the [list of downloads](https://web.archive.org/web/20001011071604id_/http://asianclassics.org/download/KangEng.html) and [Roman transcription](https://web.archive.org/web/20010420075449id_/http://www.asianclassics.org/download/texts/kangyur/KD0060M.ACT). The latter file is byte for byte identical to [the transcription I used](https://acip-archive.christian-steinert.de/flat/KD0060M_T.TXT), all 637,676 bytes. Even the interruption by the folio mark **@02B** in mid-phrase is present on paper.

What does the fragment actually depict? **A leader surrounded by a company like himself.** The opening in Tibetan gives a quality of the Buddha, then ascribes that quality to his company, over and over. Look at [the gloss for the entourage](https://rywiki.tsadra.org/index.php/%27khor) and [the Sanskrit and Tibetan pairing in *Mahāvyutpatti*, entry 412](https://sa.wikisource.org/wiki/महाव्युत्पत्तिः). The first pair is the liberated one with a liberated retinue. The title describes the larger work. The paper cuts into the opening description before the encounter.

To check where one pair ends and the next starts, count **'KHOR** up to *SH'AKYA'I YUL* in the file. Then, independently, count **眷屬** in the opening of the [Chinese version, Taishō 310, fascicle 61](https://deerpark.app/cbeta/T0310/61), after the names of the monks. Both give **37**. The ordering of the setting and the list of people differs. The descriptions do not translate one for one. Compare the still different opening of [Taishō 320](https://deerpark.app/cbeta/T0320/1).

* The mailed paper begins with the **end of the first half of pair 20**, exactly at the start of the third block of @02A. Read back three syllables across the break and the repeated expression is *yid rnam par dang ba*. Compare entry 423 of the glossary, [the range of *dang ba*](https://rywiki.tsadra.org/index.php/dang_ba) and **靜意**, a tranquil mind, at position 20 in the Chinese. Juls's comparison with Kierkegaard on purity of heart in [20.1](http://www.maydaymystery.org/mayday/offsite/88-may1.gif), upper left, is plausible. The [sender specifically chooses that quarter](http://www.maydaymystery.org/mayday/texts/freaks112.html). The same start could result from taking a complete block of the downloaded file.
* There are **three** green double arrows. They mark repetitions in pairs 29, 32 and 35, on the first lines of three successive blocks. The other available repetition on the first of these three lines, pair 28, is unmarked. The choice of every third pair could easily reflect the layout.
* The figures on the sheet add to **39**, as written. A simple count of the paired descriptions gives a different answer in both languages, even taking the whole opening instead of the excerpt.
* Neither **20** for a notice in 1988 nor **60** for the October notice came from the authors. Both are the main study's modern index positions. They give no support to choosing a particular Tibetan book or starting point.

### Can the arrow lengths be checked?

Juls suggested letter counts. I counted the horizontal **places** occupied by consonants in the first expression of each pair. A consonant stack occupies one place. Vowel marks and syllable dots add no places. See the [W3C explanation of Tibetan layout](https://www.w3.org/TR/tlreq/). To get from one place to the corresponding one on the repeat, count both ends. This gives the length of the expression plus one. The glosses below are rough guides to the comparison, not an edition of the translation.

| Pair | Repeated expression in the file | Chinese cue | Places by syllable | Including both ends | Written |
|---|---|---|---|---:|---:|
| 29 | DON GYI MTHAR THUG PA | 事訖, task completed | 2 + 1 + 3 + 2 + 1 | 10 | 10 |
| 32 | RNAM PAR RTOG PA YONGS SU CHAD PA | 斷有覺, a cutting off of thought | 2 + 2 + 2 + 1 + 3 + 1 + 2 + 1 | 15 | 15 |
| 35 | SEMS SHIN TU RNAM PAR GROL BA | 心善解脫, mind well freed | 3 + 2 + 1 + 2 + 2 + 2 + 1 | 14 | 14 |

See entry 431 of the glossary for the first, [*rtog pa*](https://rywiki.tsadra.org/index.php/rtog_pa) and [*grol ba*](https://rywiki.tsadra.org/index.php/grol_ba) for the others. Counting syllables would give 5, 8 and 7. Counting the first expression's consonants separately, including stacked ones, gives 10, 16 and 15. **The fit is to the repeat lengths.** Only the first arrow clearly points to corresponding initial letters. The second and third run roughly between interior positions, with the right tips possibly a place short. I cannot show how exactly the sender counted or what they wanted done with 39.

The [middle enclosure](http://www.maydaymystery.org/mayday/offsite/letters102000/letter2/letter2inside.jpg) has a diagram, an airmail label and a red underline calling attention to connections left out. That is an attractive commentary on both neighbors. It is also a literal feature of a technical illustration.

The most useful comparison here is between **what travels** and **what has to be supplied**. The sender transported an actual ancient description of shared attributes and a real modern observation of what survives a stellar explosion. Neither explains the project on its own. The contemporary links to the notices come from the [four October messages](splendor.md), the cancellation and the repeated, abruptly broken Hebrew line. On that evidence I would keep the parallel between a leader and his company in view without assigning either the community or its writers a Buddhist identity.
