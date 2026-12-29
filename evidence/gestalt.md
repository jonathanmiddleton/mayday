# Checking the 63 rows

The question was whether the writer’s two hints, [Matthew 13:13](https://biblehub.com/kjv/matthew/13.htm) and [Jeremiah 5:21](https://biblehub.com/kjv/jeremiah/5.htm), would help someone read [Jessica’s workbook](../chapters/workbooks.md) as a whole. **The word counts give modest support. The strongest result is local.** The worksheet puts the two feeding accounts together, and a later notice points to the verse explaining the disciples' failure to understand them.

## What is being counted?

[The list](gestalt-list.tsv) gives the worksheet row, the location, any decision needed to read it, the two sight and hearing flags for the eleven-verse window, the count of other verses linked directly across book boundaries and any such verses on the list. A window scores 1 for sight, 2 for hearing and 3 for both.

* Sixty-three rows in *Quotes*, numbered 2 to 64. In rows 8, 9 and 12 two verses are quoted. Count the two endpoints in each. Three repetitions in rows 30–31, 46–47 and 48–49 leave 63 distinct locations in 55 chapters of 26 books. The two parts of 2 Corinthians 2:16 occupy separate rows.
* Eight rows need more than a straightforward book, chapter and verse lookup. These are 8–12, 47, 50 and 52. The 53 distinct single-verse references left after ignoring all eight form a separate check. The script tests the reference cells, not Jessica’s accuracy as a translator.
* All resampling uses 20,000 draws with the fixed seed 20011031. Each sample preserves the real number of **distinct** locations per group. It samples uniformly without replacement within each group. Groups can be books, chapters or books subdivided by count of links. The latter bins have 0, 1, 2–3, 4–7, 8–15, etc. links to verses in other books.
* The original questions were [written before the count](gestalt-plan.md) but after I had seen some of the passages. The follow-ups on [sums](gestalt-followup.md) and [consecutive entries](gestalt-sequence-plan.md) started with hits I had already seen. A control can tell us how easy it is to find a similar pattern. No comparison here calculates the probability of intent.

## How often do both senses occur?

The window can cross a chapter boundary, never a book boundary. Exclude the **words** of the two supplied hints from the search without moving the other verses. Count each distinct location only once, even if its window has multiple hits. In the following table the comparison is with random locations in the same books. Counts include ties.

| Search span | KJV observed | Mean | As many or more | ASV observed | Mean | As many or more |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Quoted verse | 0 | 0.38 | 20,000 | 1 | 0.40 | 6,729 |
| Two either side | 7 | 4.90 | 4,285 | 6 | 5.15 | 8,296 |
| **Five either side** | **20** | **14.69** | **1,281** | **19** | **14.64** | **2,215** |
| Fifteen either side | 40 | 36.60 | 3,801 | 38 | 36.76 | 8,300 |
| Entire chapter | 36 | 36.23 | 11,810 | 35 | 36.11 | 13,815 |

The difference at five either side survives replacing each verse in its own chapter. That comparison gives means 15.04 and 14.88. Omit the six locations singled out in the plan and 18 of 57 and 17 of 57 still qualify. Restrict the test to the 53 easily numbered locations and the counts fall to 16 and 15, against book means of 13.08 and 12.75.

The numbers overstate coherence. The two verses from [Judges 16](https://biblehub.com/kjv/judges/16.htm) both get the eyes from Samson, but the ears from a [different person’s story in chapter 17](https://biblehub.com/kjv/judges/17.htm). A repeated quotation, a repeated scene and several windows overlapping one scene all have different evidential value. Spelling, word senses and verse divisions also matter. [All controls and percentiles](gestalt-tests.tsv).

## Do the verses point to one another?

In the [OpenBible.info file](sources/README.md), 344,799 entries precede filtering. Five contain unrecognized locations, and fourteen have reversed or cross-book target ranges. Discard these. For this first test, exclude links within one book and count A → B and B → A only once. There are 174,541 links between individual verses.

| Scope | Pairs observed | Book mean | Book and link count mean |
| --- | ---: | ---: | ---: |
| Single-verse targets | 3 | 1.33 | 3.07 |
| Same, at least five votes | 2 | 0.63 | 1.59 |
| Expand ranges too | 5 | 3.09 | 5.70 |
| Single-verse targets, omit Revelation | 0 | 0.90 | 2.44 |

[Inspect the links](gestalt-pairs.tsv). The direct pairs are Daniel 7:25 and 12:7 with Revelation 12:14, plus Acts 12:10 with Revelation 3:7. With ranges come Psalm 76:10 with Acts 12:10 and Matthew 7:8 with John 3:10. The hint pair links to itself in both directions when ranges count. Neither hint has a direct link to a quoted location by these rules.

A check on recall is especially valuable. Rows 21 and 38 are Joel 2:31 and Acts 2:20. A [page at Hance's site](http://www.maydaymystery.org/mayday/texts/freaks111.html) places the two side by side below a letter dated October 21, 2000. [Acts 2:16](https://biblehub.com/kjv/acts/2.htm) names Joel. The database starts the corresponding link at verses 16 and 17, with another at verse 19. **Even allowing ranges, the direct test misses the clearest quotation on the sheet.**

### A second way to find the parallel

Keep direction, expand target ranges, allow targets within either book and look for *common* targets of the 1,871 pairs from different books. A target is counted once per pair. [All overlaps](gestalt-overlap.tsv) and [the individual targets](gestalt-shared.tsv) include the supplied pair for comparison. Seventy-three of the 1,871 have any overlap. Here are the two leaders.

1. **Joel 2:31 and Acts 2:20**, seven other verses in common. Four survive excluding ranges. This recovers the quotation.
2. **Luke 5:5 and Romans 11:15**, six verses in common. All six are in the valley of dry bones. The [printed entries for Luke](https://archive.org/download/treasuryofscript0000rato/treasuryofscript0000rato.pdf#page=647) point to Ezekiel 37:4–7 and 11–12. The [entry for Romans](https://archive.org/download/treasuryofscript0000rato/treasuryofscript0000rato.pdf#page=717) points to the entire passage 1–14. The comparative investigator checked the print references. A single story has become six counts. None survive excluding ranges.

For Matthew 13:13 and Jeremiah 5:21 the modern count is four. One link goes the other way in the older volume. See [the printed path](../chapters/gestalt.md). Direction matters.

## Does sorting put related chapters together?

Collapse consecutive occurrences of the same chapter. For each of the 52 runs of four remaining chapters, call the successive chapters A, B, C and D. Can we find three consecutive verses in **B** which point in turn to chapters A, C and D? Count a run once, however many ways it works. [All the matched windows](gestalt-sequence-routes.tsv) include every target in the modern file. Here same-book references matter. The vote threshold is off.

Only two runs work, and they overlap. Each has an older [printed check at Matthew 14](https://archive.org/download/treasuryofscript0000rato/treasuryofscript0000rato.pdf#page=615) or [at Mark 6](https://archive.org/download/treasuryofscript0000rato/treasuryofscript0000rato.pdf#page=633).

| A | B with three entries | C | D | Targets exactly on the sheet |
| --- | --- | --- | --- | ---: |
| Matthew 12 | Matthew 14:13–15 | Mark 6 | Mark 8 | 0 of 3 |
| Matthew 14 | Mark 6:51–53 | Mark 8 | Luke 5 | 1 of 3 |

The first run sends to Matthew 12:15, Mark 6:34 and Mark 8:3. The second sends to Matthew 14:28–32, Mark 8:17–21 and Luke 5:1. The old volume specifies 17, 18 and 21 in the middle. **With any of the four chapters as source, none has three exact targets.**

| Control for the two runs | Mean number found | At least two per 20,000 |
| --- | ---: | ---: |
| 55 chapters, same books, sorted | 0.81 | 3,844 |
| 55 actual chapters, shuffled | 0.02 | 2 |
| 13 Gospel chapters, same books, sorted | 0.08 | 74 |
| 13 actual Gospel chapters, shuffled | 0.11 | 137 |
| Sorted Gospels keeping both actual Mark chapters | 0.10 | 131 |
| Also keeping Matthew 14 | 0.16 | 312 |
| Also keeping Matthew 12 | 0.33 | 697 |

[All controls](gestalt-sequences.tsv). Keeping particular chapters was an additional check after seeing the two overlapping runs. In that check the other chapters are sampled without replacement from the remainder of each book. A shuffled list puts the same book or story next to itself much less often than the requested sort. The book-preserving comparison is fairer. The Gospel result is interesting precisely because it is **local**. The Gospels are parallel accounts, and our interest in this group of chapters preceded the calculation. The two successes share three chapters and one story. They cannot be treated as independent hits.

Relaxing the four-chapter rule to allow any source gives four runs, then eight if any order of targets counts. Three chapters with two consecutive references in order from any source give 18 runs against a mean of 11.96. That shorter test again has **zero** runs with both targets exact. This is evidence that the chapter order makes comparisons available. It gives no complete verse-by-verse procedure.

## The coincidence at 26

An observation made **after** following the sense of the passages. Matthew 13:13, Jeremiah 5:21 and Mark 8:18 all have chapter plus verse equal to **26**. In both Bibles only [one more verse](gestalt-both.tsv) has that sum and both kinds of sense word. In [Ezekiel 8:18](https://biblehub.com/kjv/ezekiel/8.htm) the eye and the refusal to hear are God's. The roles are reversed. The sum uses the numbering of these English editions. The bare label 8:18 cannot distinguish Mark from Ezekiel.

As a control, take all linked pairs in the modern index with a verse from each Testament, expanding ranges, all scores. In each pair find a third verse in a third book to which **both** refer. Count an entire pair once regardless of the number of such third verses.

* Of 120,515 cross-Testament pairs, 49,306 point to any common third verse, 1,797 have equal sums and 54 also point to a third with that sum.
* Of 100 cross-Testament pairs with **both** senses in each verse in the KJV, four have equal sums. Only the two supplied hints point to a third with an equal sum. The corresponding ASV figures are 97, four and one. Requiring links in both directions between the initial pair keeps that result.
* Requiring a minimum of five votes for each reference **or** restricting the test to exact single-verse links loses Mark 8:18. So does using only the outgoing arrows from each hint in the old reference book. This is a fragile property of a particular index. [Counts](gestalt-totals.tsv) and [all qualifying combinations](gestalt-triples.tsv).

In the actual list four locations sum to 26, namely Mark 6:20, Romans 11:15, Revelation 12:14 and Revelation 21:5. Of those four only the first has **either** family of sense words in the verse itself. Revelation 21:5 reverses Jeremiah 5:21. Six locations sum to **22**, the most frequent total. In the book-matched comparison 1,171 of 20,000 lists reach four at 26. **17,381** reach four at some sum. [See the other controls](gestalt-counts.tsv). The arithmetic gave me a memorable way to remember a textual connection. I have no instruction to add these numbers, or to turn the numbers into words.

## Repeat the comparisons

From the root of the checkout, with Python 3.10 or later, the [two data archives and their credits](sources/README.md) are sufficient. These commands regenerate the tables in this directory. The optional workbook check uses xlrd 2.0.2.

```sh
python3 scripts/check_gestalt.py
python3 scripts/check_gestalt_sequence.py
python3 scripts/check_gestalt_sums.py
```
