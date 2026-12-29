# The numerical example and the reader’s list

[The letter](http://www.maydaymystery.org/mayday/texts/repub021401.html) · [What the numbers suggest](../chapters/measure.md) · [Test plan and sequence of discoveries](order-plan.md) · [Results](order.tsv) · [Script](../scripts/check_order.py)

## A beautiful false lead

Suppose we take 15, 22 and 23 in the [1849 example](https://archive.org/download/sim_british-almanac-companion_1849/page/n15.jpg) as **row numbers** in [Jessica’s Excel file](https://web.archive.org/web/20040725184651id_/http://www.maydaymystery.org:80/mayday/texts/Scriptures.xls). Keep the heading in row 1. All three quotations are in blue. Only ten of the 63 are.

| Row | Verse | Position among Excel’s stored strings | A check |
| --- | --- | --- | --- |
| 15 | Psalm 76:10 | 151 | [October 2000 hint](http://www.maydaymystery.org/mayday/texts/freaks107.html) after the [Hebrew between the swords](http://www.maydaymystery.org/mayday/offsite/00-sept20.jpg) |
| 22 | Habakkuk 2:3 | 156 | [Blue note naming the verse and the Hebrew](http://www.maydaymystery.org/mayday/offsite/letter1_032000/032000campusnote.jpg) on [May Day 1991](http://www.maydaymystery.org/mayday/offsite/91-may1.gif) |
| 23 | Habakkuk 2:4 | 154 | [June 2000 letter](http://www.maydaymystery.org/mayday/offsite/letter060400/page1.jpg) with [the Hebrew on May Day 2000](http://www.maydaymystery.org/mayday/offsite/00-may1.jpg) |

All three are tied to Hebrew text in earlier notices. Move this pattern along the page by one row at a time, keeping both gaps fixed. There are 55 placements. Only one more triple, 31, 38, 39, is all blue. Only the first has a pair in the same chapter. Wrapping around the bottom changes neither result. Counting the first quotation as 1 spoils the result. Then the three positions are rows 16, 23 and 24.

**Why I would reject this as an instruction to select the rows.** The letter comes first. It requests a list from a different person, leaves the format open and never specifies a selection of just 63 quotations. The [file’s author](../chapters/workbooks.md) left out whole passages, included duplicates and added some comments from the site. [The ten blue quotations](../comparative/ink.md) have an independent explanation in the correspondence. The worksheet's internal list separates these three. There is no evidence anyone supplied Jessica with the full set, header, duplicates and colors in advance.

Even the apparently exact reference from the Psalm to another blue row is deceptive. In each digital cross-reference set, Psalm 76:10 reaches just one of the 63 distinct worksheet verses, **Acts 12:10**, row 39. But under *remainder* the [printed reference on p. 384](https://archive.org/download/treasuryofscript0000rato/treasuryofscript0000rato.pdf#page=396) is **Acts 12:3, etc.** Both datasets treat that as 3 through 19. Retain only individually specified verses and the connection goes away.

## What does survive in the text?

The numbers and the wording of the Bible were available to the writer before the request. Two biblical readings are worth keeping apart.

* [Paul](../chapters/measure.md) has the only pair of verses that share the specified comparison in the KJV. The ASV loses one. Both Greek editions keep the pair. The sequence of whole words is the test. The Greek search counts the two masculine plural forms *pantas* and *pantes*, neither every form of *pas* nor every way to make a comparison. Even without *kai* the same two verses come back. Both editions put the noun *tagma* at 1 Corinthians 15:23 alone. For contrast, *taxis*, also translated *order*, occurs at 1 Corinthians 14:40, in Colossians, in Luke and repeatedly in Hebrews.
* [Matthew](../chapters/woman.md) offers the only scene among the eight verses with the mercy plea and the David title where someone other than a blind man or men is asking. Matthew 15:22 and 15:33 send a reader back to rows 25 and 29 using individually named verses in the *Treasury*. Of the proposed Pauline texts, only Romans 5:18 sends a reader directly to any row, via Romans 3:19 in row 40. Neither 1 Corinthians passage has a direct target in the worksheet.

Any choice between the readings depends on how one weighs the steps. The second makes better use of the actual quotations. The first accounts for both the number **V.18** and the choice of the example. Neither constitutes a mathematical derivation of the list.

## Why a unique arrow alone is weak

There are 32 verses numbered 5:18, and 19 pairs of verses numbered 15:22–23. That gives 1,216 possible directed links, allowing any book on either side. Only Romans 5:18 → 1 Corinthians 15:22 occurs, even when individual targets are required. The return trip depends on allowing a span in this reference work. The [Greek margin](https://archive.org/download/nestle-aland/page/n291.jpg) groups the verse before it with the same argument.

For a check after finding this match, hold the source at 5:18, let the destination chapter range from 10 to 20 and let the first of two consecutive verses range from 20 to 30. Here are the 121 counts from the expanded *Treasury*.

| Links found | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pairs of destination numbers | 70 | 37 | 9 | 2 | 3 |

There is no probability model here. These windows overlap and real cross-references come in groups. **A single match is commonplace.** Romans 5:17 also leads to 1 Corinthians 15:22. No 5:18 leads to 17:23–24 or 17:40–41, the two examples one could extract from the neighboring paragraph in [De Morgan, p. 15](https://archive.org/download/sim_british-almanac-companion_1849/page/n14.jpg). Those numbers are outside the paragraph selected by the writer.

## Reproduction

From the repository root, use Python 3.10 or newer with xlrd 2.0.2. Put the following in the ignored local cache.

* `.research/texts/Scriptures.xls` as [archived](https://web.archive.org/web/20040725184651id_/http://www.maydaymystery.org:80/mayday/texts/Scriptures.xls).
* In `.research/ext/`, eBible’s [KJV](https://ebible.org/Scriptures/eng-kjv_vpl.zip) and [ASV](https://ebible.org/Scriptures/eng-asv_vpl.zip), saved as `eng-kjv-vpl.zip` and `eng-asv-vpl.zip`. Use the [SBL](https://ebible.org/Scriptures/grcsbl_vpl.zip) and [Byzantine](https://ebible.org/Scriptures/grcbyz_vpl.zip) files with their original underscores.
* In the same folder, the [CrossWire TSK 1.4 archive](https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/TSK.zip). The [OpenBible.info archive is in the repository](sources/README.md), CC BY 4.0. The [comparison script](../comparative/treasury.py) checks both file digests. See [the separate parsing notes](../comparative/treasury-methods.md) for limitations. I include same-chapter references throughout.

Run `python3 scripts/check_order.py --check` to compare [the 231 rows](order.tsv). Without the flag the script writes the file. The programs use book codes from each edition, ignore capitalization, accents in Greek and punctuation, and check the English word pairs only within chapters. For the Greek verb on the [1992 page](../chapters/numbers.md) one verse contains it twice. The program repeats that address. For the worksheet it checks Excel font color index 12 for blue, then verifies the displayed reference columns against the [existing row list](gestalt-list.tsv).
