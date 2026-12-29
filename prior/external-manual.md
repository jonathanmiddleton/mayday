# What the manual and its readers had already found

[Additional questions](external-manual.tsv) · [Further credits for existing questions](manual-credits.tsv) · [Other catalogues](external-long.md) · [Public discussions](external-social.md)

The systematic check covers publication records **1–74**. Later spot checks on [the August 1969 references in record 115](../chapters/dallas.md#the-festival-and-the-limits-of-the-evidence) add earlier credits to existing questions. The [May Day Mystery manual](https://mayday-manual.tfcastro.chatgpt.site/) is particularly useful where a brief identification on a reader’s page became a much more specific claim. Three examples are the timing of the four angles in 1989, the origin of the Greek quotation in 1993 and the book behind multiple physics cells in 2004. The two tables keep extra references to the same answer out of the question count. Several new questions have conditional answers. Showing that a proposed rule fails, or that a calculation works under stated assumptions, can settle that test while leaving the intended use open.

## Finding the evidence

I compared the [notice inventory](https://mayday-manual.tfcastro.chatgpt.site/data/s1.json), [individual parts](https://mayday-manual.tfcastro.chatgpt.site/data/archive-parts.json), [comparison sheet](https://mayday-manual.tfcastro.chatgpt.site/data/s24.json) and calculations with the registers and screened 748 decision records for relevant results. On sheet `s1` the row is the publication number plus one for this period. For example, `s1-26` and cell `N26` belong to entry 25. An attached workbook carries the date September 28, 2026. The web pages have continued to change.

In the tables, **Decision** means the value of `source.source_row` in the linked JSON. The decision number is separate from the notice number. These are the groups I checked, including gaps in the row numbers.

| File | Source rows |
| --- | --- |
| [000](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-000.json) | 2–100 |
| [001](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-001.json) | 101–200 |
| [002](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-002.json) | 201–300 |
| [003](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-003.json) | 301–400 |
| [004](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-004.json) | 401–500 |
| [005](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-005.json) | 501–600 |
| [006](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-006.json) | 601–624, 686–718, 720–731, 786–816 |
| [007](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-007.json) | 817–865 |

A decision date records when the author logged a result. It cannot establish the day the public first saw the result. Dates marked **recorded** identify the report when a reader’s own post date is unknown. The credits for reports from the discussion group rely on the manual’s public account. I did not independently inspect those posts. In its separate [sources file 007](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/sources/chunk-007.json) count from zero. For example, `[22]` covers Jonathan Goodwin’s book illustrations, `[40]` the Greek, `[52]` the twelve physics cells, `[68]` Joseph Idoneus’s correction and `[90]` Oğuz Duman’s two dates.

## 7 and 12 · Dates, minutes and places

**7.** Jake and sjwk had read the two pairs on [November 22, 1983](http://www.maydaymystery.org/mayday/offsite/83-nov22.jpg) as calendar dates in 1984. Duman’s addition was to take *North* and *West* seriously. The [1984 Observer’s Handbook](https://www.rasc.ca/sites/default/files/publications/ObserversHandbook-1984.pdf#page=36), PDF pages 36 and 42, gives the June solstice and Mercury’s western elongation. I solved for solar longitude 90° and maximized the angular separation of Mercury and the Sun with the Moshier calculation in Swiss Ephemeris. The maximum is about 17.9078°. The time-zone test in decisions 864–865 makes a material difference.

| Event | Approximate UT | Subtract one hour | Tucson, UT minus seven hours |
| --- | --- | --- | --- |
| Northern solstice | June 21, 05:02 | June 21, 04:02 | **June 20**, 22:02 |
| Mercury farthest west | September 14, 01:15 | September 14, 00:15 | **September 13**, 18:15 |

Tucson gives both printed dates. The instruction involving Greenwich and minus one leaves the unit open. Reading it as one hour gives neither date. The choice of Mercury is also an assumption. Of the two proposed issue dates only [September 13](http://www.maydaymystery.org/mayday/texts/84-sept13.html) has a recovered notice.

**12.** At [item 10 in 1986](http://www.maydaymystery.org/mayday/offsite/86-may1.gif) the minutes interpretation gives 32.28333°, −96.78333°. Compare [Nash, Ellis County](https://www.tshaonline.org/handbook/entries/nash-tx-ellis-county) at about 32.26570°, −96.81277°. A great-circle calculation with radius 6,371 km gives 3.4 km. Owsley’s [December 1989 pair](http://www.maydaymystery.org/mayday/offsite/89-dec6.jpg) reads 32.47 and 96.48. Goodwin’s suggestion of an April 8 echo depends on comparing to that later city. [Source 007](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/sources/chunk-007.json) `[83]` gives no post date. The April 1987 notice already existed by the time the Dallas pair appeared.

## 23 and 24 · A disputed phrase and a fly’s eye

**23.** [Juls on October 1, 2005](http://www.maydaymystery.org/mayday/texts/89-feb8.html) counted the Hebrew words of Habakkuk 2:4. Without vowel points they read וצדיק באמונתו יחיה, with five, seven and four letters. The manual’s cell N24 agrees. At the same notice, a claim in decision 836 is contradicted by the [original picture](http://www.maydaymystery.org/mayday/offsite/89-feb8.gif). Read the second line of item 1. **The Orphanage** is there. Craig’s 2004 identification stands, as does the later reader’s observation in source `[51]`. Even the manual’s own `[48]` records the delivery to the Orphanage.

**24.** Joan had identified the eye. A later reader whose name is missing from source `[82]` identified a particular plate. Compare the [seven circles and four axes](http://www.maydaymystery.org/mayday/offsite/XX-mar8.gif) with the report on figure 5.2, p. 46 of [Valentino Braitenberg’s 1977 book](https://link.springer.com/book/10.1007/978-3-642-87702-5). The [source panel](https://mayday-manual.tfcastro.chatgpt.site/editorial-sources.js) also cites a 1973 German figure. I could verify the book record and the [number of units per eye](https://users.umiacs.umd.edu/~fermulcm/postscript/compound-springer.pdf#page=2). The ad switches the unit to a lens, explicitly calling it an analogy. The exact reproduction remains **partial** pending independent comparison with the plate.

## 25 · The four angles

[Decisions 382–384](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-003.json) and [407–408](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-004.json) already have the four bodies, the Moon’s southern sign, the exact midnight, the one-day discrepancy with the [printed Julian date](http://www.maydaymystery.org/mayday/offsite/89-may1.gif) and two further checks. Bob had the Julian date and the navigation lead. The manual deserves credit for the astronomical solution.

I repeated its tests with Swiss Ephemeris 2.10.03 using Moshier, apparent geocentric equatorial coordinates and universal time. At the start of June 25, 1989 the declinations in degrees for the Sun, Moon, Mercury and Venus are approximately +23.398426, −4.315511, +19.768930, +22.613551. Take absolute values, multiply by 60 and round each to the nearest minute. Of 1,096 midnights in 1988–90, 1,085 have no match, ten have one, and **June 25 alone has four**. The [independent JPL calculation](../chapters/sky.md) gives the same four matches.

* Start 300 seconds on either side of that midnight. Bisect each interval toward the point where the largest absolute rounding error reaches 0.5′. The Moon sets both limits, about −126.26 and +95.49 seconds, a span of **221.76 seconds**. The lower endpoint is about 23:57:53.74. Truncating and rounding to whole seconds differ there.
* At the midpoint repeat the comparison for each ordered choice of four distinct objects from the Sun, Moon, Mercury, Venus, Mars, Jupiter and Saturn. One of 840 works. At the printed JD 2447703.5, all 840 fail. Neither check singles out a precise second of composition.

## 31 and 35 · A count and a word order

**31.** The [October 1990 notice](http://www.maydaymystery.org/mayday/offsite/90-oct24.gif) gives 89, 144, 233 beside a brace. Bob identified the Fibonacci sequence. The [comparison sheet](https://mayday-manual.tfcastro.chatgpt.site/data/s24.json) at row 23 counts the Latin between the two stars. The eleven word lengths total **55**, the preceding term. The same sheet withdraws the inference that an instruction naming a third level necessarily applies to the Latin.

**35.** At [March 20, 1991](http://www.maydaymystery.org/mayday/offsite/91-mar20.gif), the [archive summary](https://mayday-manual.tfcastro.chatgpt.site/data/archive-parts.json), group 0 entry 2 in panel s1-36 counting from zero, names [Colossians 4:5](https://biblehub.com/text/colossians/4-5.htm). The manual’s cell N36 instead gives [Ephesians 5:16](https://biblehub.com/text/ephesians/5-16.htm). Only Ephesians puts the participle first, as printed. Carlos already knew both parallels for the later occurrence.

## 36, 38, 40, 41 and 42 · Diagrams and digits

Goodwin’s illustration list is preserved in [decision 794](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-006.json). It names the *VNR Concise Encyclopedia of Mathematics* p. 257 for the framework, gives further page numbers and credits *Numbers* p. 35 for the Dedekind and Lipschitz extract. It leaves several specific page-to-picture assignments uncertain. See [Sights](../chapters/sights.md) for the navigation figures. A separate identification in decision 40 is particularly precise. Compare the [1991 plot](http://www.maydaymystery.org/mayday/offsite/91-may1.gif) to [Takahashi and colleagues, figure 4b](https://articles.adsabs.harvard.edu/pdf/1990ApJ...363..206T#page=6).

**38 and 40.** The [December 1991 table](http://www.maydaymystery.org/mayday/offsite/envelope/91-dec4.jpg) and the [May 1992 library scan](https://archive.org/download/MayDayMystery/scans/1992-05-01_page20.pdf) agree in all sixteen cells. Hance had recognized the reuse. Decisions 423–424 correct the manual’s earlier transcription of the second cell of Π. The actual change is in the third row heading, `n!` to `n`.

* In the order !, #, ∗, ★, choose one cell of each kind independently. There are 3 × 3 × 3 × 7 = **189** choices. Of these, 28 use four different columns. To reproduce the latter count, take all 24 permutations of column numbers 1 through 4. For each permutation multiply the four counts of the required signs in those columns, then add the products.
* Requiring the cells to share one row leaves the three column sequences **3421, 3142, 2413**. The row of solid stars contributes none. This extra condition is a hypothesis.
* The # diamond is next to an explicit reference to 1.6 in May 1991. Owsley has that prefix on the [earlier margin](../chapters/vision.md) and the # beside 64 in December. A direct association with a person has a limit. In the later comparison of the sixteen places in 1995 with the 1991 signs, only Schrödinger and Chemnitz agree out of six. The manual already reports this failure in decision 215. See [the separate comparison for May 2000](middle-notes.md).

**40.** Decisions 398–400 test the equations below the photograph over just two values. Set `b′ = 1 − b`. The printed condition `a ≠ b′` leaves 00 and 11. Test both chains of equalities, including their middle expressions.

```
a ⊕ (b ⊗ b′)       = a ⊕ φ  = a
(a ⊕ b) ⊗ (a ⊕ b′) = I ⊗ b′ = b′
```

Each binary operation has four outputs to fill in, giving sixteen truth tables. Try all 16 × 16 × 4 assignments of the two operations and two constants. Exactly two work.

| φ | I | x ⊕ y | x ⊗ y |
| --- | --- | --- | --- |
| 0 | 1 | x AND (NOT y) | XNOR |
| 1 | 0 | x OR (NOT y) | XOR |

Neither ⊕ commutes. There is a quick obstruction if φ and I must be distinct two-sided identities. Set `a = b = φ`, hence `b′ = I`. The second chain starts at φ and ends at I. The separate [five-element example](early-notes.md) uses a different domain.

**41.** Compare the [second sheet](http://www.maydaymystery.org/mayday/offsite/letters032100/letter08/92-sep2.jpg) with [figure 3.6.1b in Numerical Recipes](https://cnl.gmu.edu/facility/NumericalRecipesinC.pdf#page=148). Decision 25 identifies bicubic interpolation. The figure reference is a further check. In the two thirty-place runs, counting after the decimal point, φ and π agree at positions **12, 14 and 18**. The first two are nines, the third an eight. Of the 29 adjacent pairs the only reversal of different digits is 83 above 38 at 25–26. Juls had drawn attention to 38, and Bob to the circles. Decisions 499–501 distinguish the circles and stars.

## 43 and 44 · Four processes and seven events

The sources are the [two original announcements](../chapters/order.md), [Mattern’s figures 4 and 5](https://vs.inf.ethz.ch/publ/papers/VirtTimeGlobStates.pdf#page=13), the [manual’s Mattern panel](https://mayday-manual.tfcastro.chatgpt.site/editorial-models.js) and [cases](https://mayday-manual.tfcastro.chatgpt.site/downloads/mattern-cases.json). Dave, mikey and Bob had already identified the interpretation of the loop and the six letters in 2001. The exact counts below can be checked from the nine links in [the transcribed drawing](../scripts/check_hasse.py).

**Messages and cuts.** A set of events can be the past only if it includes every predecessor of every event in it. Fourteen of 128 subsets pass. Keep the six arrows joining different processes when counting messages. One of them, 11 → 42, is redundant for ordering but still sends a message. For the past `{11,41,42}`, two arrows leave the set, **41 → 31 and 42 → 22**. Six other sets leave two messages in transit. One such set is `{11}`, with two messages going from process 1 to process 4. Only the printed cut has precisely the two directed channels 4 → 3 and 4 → 2.

**Three dimensions for the past sets.** The events are covered by three chains, `11 < 41 < 31 < 12`, `21 < 22` and `42` alone. A past set takes a prefix of each chain. Three counts therefore capture inclusion by coordinatewise comparison. Sorting lexicographically with each coordinate in turn as the first gives three linear orders whose common comparisons are exactly inclusion. To prove that two are insufficient, start with `{11,41,31}`. Any subset of `{12,21,42}` may now be added. In this eight-set cube each singleton must come after the complementary pair in at least one of the representing orders. Two such reversals in one order would make a cycle. Three orders are necessary.

**Six letters.** In the order A to F the named events are 11, 12, 21, 22, 31 and 41. Ignoring 42 in each of the eleven full sequences leaves only AFEBCD, AFECBD and AFECDB. All three can begin 11, 41, 42, the printed past, before the remaining named events. [Mikey on May 23, 2001](http://www.maydaymystery.org/mayday/texts/93-may1.html) explicitly suggested G for the unassigned event. G also has three stars. That reading remains a proposal.

[Decision 539](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-005.json) already distinguishes this order from [December 2015](http://www.maydaymystery.org/mayday/offsite/15-dec2.jpg) by the eleven versus nine sequences. Even the possible final events differ. In 1993 either 12 or 22 can be last. In 2015 there is one possible endpoint.

### Why only six spatial orders survive

The [manual’s comparison](https://mayday-manual.tfcastro.chatgpt.site/downloads/mayday-repro-216.zip) allows one fixed position per process on a line. Event b can follow a precisely when the time difference is positive and at least the distance between the positions. The result also holds when all required differences must strictly exceed the distance. This is an extra model of the printed order.

Here is a short way to exclude the other eighteen possibilities. Sort the events once by time plus position and once by time minus position. Break ties by time. The pairs that agree in both orders are exactly the required comparisons. The [only possible pair](../chapters/order.md) is

```
11 41 31 12 21 42 22
11 41 42 31 21 22 12
```

For every disagreement the event earlier in the first list must be farther left. Subtracting time minus position from time plus position gives twice the position. The resulting constraints on process positions are `1 < 2 < 4` and `3 < 4`. They allow just three orders. Swapping the two lists reflects the line. I checked the following witnesses from the manual against every pair of events. Times and positions are in arbitrary units.

| Left to right | Positions for processes 1, 2, 3, 4 | Times for 11, 12, 21, 22, 31, 41, 42 |
| --- | --- | --- |
| 1234 | 0, 2, 3, 5 | 0, 13, 12, 14, 9, 6, 10 |
| 1324 | 0, 2, 1, 3.5 | 0, 11, 10, 12, 8, 4.5, 9.5 |
| 3124 | 1, 3, 0, 4.5 | 0, 15, 14, 16, 10, 4.5, 13.5 |

### The quotation and its underlines

[Decision 809](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-006.json) credits Goodwin with the [Killing equation](https://mathworld.wolfram.com/KillingVectors.html) immediately below the four lines in March. The record dated October 30 predates the November 23 repository reading in `43.social-killing`. The possible joke about a gift in contemplation of death is already there, though the record is less clear about who proposed it.

In the [May 3, 1993 library copy](https://archive.org/download/MayDayMystery/scans/1993-05-03_page16.pdf), turn the left box clockwise. Goodwin identified the Greek below the projective limit instruction as the opening of [*Magna Moralia* I.4, 1184b23](https://aristotle.johnhboyer.com/MM/book/1/?loc=1184b%3A23), traditionally attributed to Aristotle. The words ἐν ψυχῇ δέ ἐστιν ἀρετή mean *virtue is in the soul*. This gives a source for the saying. A projective limit needs maps relating the objects. Even for two copies of a two-element set, identity and interchange lead to different pairs.

Idoneus corrected the underline count after Goodwin queried one letter. The three lines mark **12 + 2 + 1 = 15** occurrences and cover every letter A through N. I read `h a n e g i f d h J M l`, `k b`, `c`. The second H is at the end of *death*. In Milton’s name the i between M and l has no underline. This accounts for all fourteen distinct names above the quotations without deciding how to use their order.

## 45, 46 and 48 · When a roster changes

The comparison with the [May 1991 list](../chapters/vision.md) counts Ridley and Latimer as one entry. In May 1993, thirteen of the fifteen entries recur. The two collectives are missing and Albrecht joins the list. [Decision 160](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-001.json) corrects decision 98. Only **twelve** of fourteen carry into the [December 1993 roster](http://www.maydaymystery.org/mayday/offsite/93-dec1.gif) by name. Mistah Kurtz is absent and May’s Albrecht differs from December’s Alberich.

**46.** Bingo had the December roster and its two duplicated names. If all 25 labels are joined into one path before Leibniz and Kitchener are each merged, retaining every edge, the connected graph has 24 edges on 23 vertices. Its cycle rank is two whichever path one takes. That number cannot choose an order. The more specific source for the [topological wording of April 1994](https://archive.org/download/MayDayMystery/scans/1994-04-29_page16.pdf) is [Čech, Frolík and Katětov, *Topological Spaces*, §33 A.1, p. 596](https://dml.cz/bitstream/handle/10338.dmlcz/402631/SingleBooks_43-1966-1_9.pdf#page=47). Decisions 144 and 216 link it to the proximities on the May 1993 sheet. Sections 23–25 of the same book treat those spaces.

**48.** [Thifcastro’s Reddit reply](https://www.reddit.com/r/UnresolvedMysteries/comments/4hq4o1/comment/pgk7csy/) and decision 99 both match all sixteen entries on the [May 1995 page](http://www.maydaymystery.org/mayday/offsite/95-may1.gif). The two dates differ by a day. The manual’s October 12 date is earlier, with no separate evidence of when it became public. Count Hebrew labels down each column in 1993, beginning with 1 for Alef. Here are the positions of the sixteen names, in g order.

```
16   12   20   11
 6    3    8   13
 1    2    4    7
17   21   24   22
```

* Kitchener has two places, Peh at 17 and Segol at 25. De Moivre appears only at Hiriq, 24. Including both Kitchener positions gives **17 of 25**. Both top rows are required in full. Removing a whole column necessarily loses a name. A perimeter alone loses four.
* Decision 170 compares the 24 ways of ordering the four intact rows. For each, count pairs of numbers out of order. Reading rows **3, 2, 1, 4** minimizes that count at 12 out of 120 pairs, rising to 14 when 25 replaces 17.
* A separate check in decision 171 illustrates the sensitivity to the duplicate. Count only pairs inside the same row. Six of 24 pairs are out of order, or nine with 25. Of the `24⁴ = 331,776` permutations within rows, 9,872 score six or fewer and 66,495 score nine or fewer. These counts condition on the observed membership of each row.
* Of the [1990 mathematical roster](http://www.maydaymystery.org/mayday/offsite/90-dec5.gif), sixteen of seventeen names reappear in December 1993. Twelve of those appear in May 1995. Farragut, Alekhine, Melanchthon and Alberich drop out, while Cranmer, de Moivre, Captain Morgan and the bishops together supply the other four places. Neither keeping every old name nor requiring prior membership works.

### Which publications supply the 1995 parallels?

* **G below the folding figure.** Decision 15 gives [Brans and Dicke, 1961, (29a), p. 931](https://pages.jh.edu/rrynasi1/PhysicalPrinciples/literature/Brans%2BDicke1961MachsPrinciple%2BARelativisticTheoryOfGravitation.pdf#page=7). It gives a ratio of two linear expressions in ω multiplied by the reciprocal of the reference scalar field. [Equation 2.3 of Scheel, Shapiro and Teukolsky](https://arxiv.org/pdf/gr-qc/9411026#page=4) gives another check. Decision 51 observes that none of the six off-diagonal pairs in the number table are equal, excluding their direct use as a symmetric metric.
* **Winthrop at g14.** Bob had [Saul’s search in 1 Samuel 9](https://biblehub.com/kjv/1_samuel/9.htm). Decision 279 gives [Walter Bagehot on Adam Smith](https://oll-resources.s3.us-east-2.amazonaws.com/oll3/store/titles/2165/Bagehot_1451-07_EBk_v6.0.pdf#page=138), matching *went in search*, and [Goethe in English](https://upload.wikimedia.org/wikipedia/commons/1/14/Wilhelm_Meisters_Apprenticeship_And_Travels_Vol._2_%28IA_in.ernet.dli.2015.41231%29.pdf#page=157), with *went out to seek*. The actual intermediary is unknown. [Balances](../chapters/balances.md) pursues the economic comparison.
* **Gerhard at g22.** Decision 302 supplies the parallel in [Larry Griffin’s 1986 road test](https://www.caranddriver.com/reviews/a61084995/1986-nissan-300zx-turbo-archive-test/). All three verbs occur there in the same order, with the conjunction *and*. The words could circulate independently of that article.
* **Fabius at g31.** Decision 249 identifies the Italian as a proverb and traces the longer form to 1900. The [Cervantes entry](https://cvc.cervantes.es/Lengua/refranero/Ficha.aspx?Lng=8&Par=58901) has an early parallel using *son*. A closer witness is in the Tuscan collection by Giusti and Capponi. Look under *Piacere, Dolore* in [1853](https://www.proverbi-italiani.org/pdf/1853.pdf#page=116) and [1871](https://www.proverbi-italiani.org/pdf/1871.pdf#page=152). Both use the wording *i gran dolori sono muti*.

## 56 · Two different kinds of match

**An exact identity.** [Decisions 517–518](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-005.json) give the sign change, degree reduction and bound independently checked in [the middle notes](middle-notes.md). Hance identified the earlier list with the whole polynomial. The manual also identifies a publication predating the notice. See [Mossinghoff, 1998, table 2, p. 1704, rank 43](https://doi.org/10.1090/S0025-5718-98-01006-0) and the [table text](https://www.researchgate.net/publication/220576296_Polynomials_with_small_Mahler_measure). I compared all 35 coefficients with [Boyd’s row 39.5](https://www.cecm.sfu.ca/organics/papers/boyd/paper/html/Salem.html) reflected around its middle term. They agree. For that degree 34 polynomial B the [announcement](http://www.maydaymystery.org/mayday/offsite/99-may1.gif) prints

\[
P(x)=(x+1)^2(x^2-x+1)B(-x).
\]

The manual applies Sturm’s theorem to the degree 17 expression in `x + 1/x`. The rational sign changes in the middle notes give another proof of the bound. Both give Mahler measure about **1.2962106595933**.

**A proposed reading.** [D. Thomasson, October 7, 2006](http://www.maydaymystery.org/mayday/texts/99-may1.html), used sjwk’s octal number 11431542 for the ticket. He read its halves as [John 11:43](https://biblehub.com/john/11-43.htm), the call to Lazarus, and [1 Corinthians 15:42](https://biblehub.com/tsk/1_corinthians/15-42.htm), on resurrection. He asked readers to consult *The Treasury of Scripture Knowledge* for the latter and compared the lettering on the cross to 1 Corinthians 15:54–57. Bill had translated that lettering in 2002. The book choices remain open.

There is a check on the scope of the cross-references. The *Treasury* list for 1 Corinthians 15:42 includes verses 52–54. The list for [verse 52](https://biblehub.com/tsk/1_corinthians/15-52.htm) in turn names John 5:25 and 1 Thessalonians 4:16. The list for [John 5:28](https://biblehub.com/tsk/john/5-28.htm) includes John 11:25, 1 Corinthians 15:42–54 and 1 Thessalonians 4:14–17. These are further comparisons. The first list gives no direct link to John 11:43, and Thomasson’s comment does not claim one. See [Numbers](../chapters/numbers.md) for the quite separate Greek comparison in 1992.

## 40, 57 and 65 · The square in three different years

[Thomasson in February 2006](http://www.maydaymystery.org/mayday/texts/01-dec5.html) had the total 1,984 and the [1992 octagon comparison](http://www.maydaymystery.org/mayday/texts/05-dec7.html). Carlos had the 286 rule for filling the grid. The [manual’s calculations](https://mayday-manual.tfcastro.chatgpt.site/canon-calculations.js), panels `s1-58` and `s1-66`, give the characteristic polynomial, a signed row and column representation and tests with two added numbers from 1999. Its [further calculations](https://mayday-manual.tfcastro.chatgpt.site/editorial-evidence.js) and [rank supplement](https://mayday-manual.tfcastro.chatgpt.site/downloads/mayday-square-rank.zip) also give the ranks and the large counts of squares. I checked these results using the [reconstructed square](../evidence/winter-square.csv). The [seven-clue reconstruction](../chapters/winter.md) works directly from the 2001 sheet.

### Three sets of places

Let B and G be the black and gray cells of the [1992 octagon](http://www.maydaymystery.org/mayday/offsite/92-may1.gif), centered on the square. A is the [2001 set](http://www.maydaymystery.org/mayday/offsite/01-dec5.jpg) with the zero at row 5 column 5. These are the values in the [1999 square](http://www.maydaymystery.org/mayday/offsite/99-dec1.jpg) at those places, read by rows. The list fixes **positions** for the comparisons with other squares. The numbers themselves may then change.

```
B   77 67 47 41 117 103 43 2 35 75 58 53 72 69 60 49 15 30 42 102 26 108 17 3 1
G   94 63 130 132 16 126 76 29 116 104 141 87 68 85
A   64 78 41 117 39 121 0 55 91 76 60 115 13 112 116 100 102 26 106 36 104 141 127 71 73
```

**The rim.** Take the 32 octagon cells with an orthogonal neighbor outside the octagon. Order them around the edge, with a diagonal step at a cut corner. Removing the seven black rim cells leaves paths of lengths 1, 2, 2, 3, 6 and 11. On an odd path the largest selection without neighbors is unique. On a path of length 2k there are k + 1 ways of taking k nonadjacent sites. This gives **16** choices of fourteen cells. The sixteen sums are distinct. The gray set gives 1,267.

Allow the black cells and there are `32 × C(18,14) / 18 = 5,440` choices on the cycle. To reproduce the search, at each place either skip it or include it and skip the next place. Forbid taking both first and last. Six of the fourteen-cell sets sum to 1,267. Only the original avoids both 69 and 77. These are tests with the answer already known.

**The two sets of 25.** The best rotation or reflection of B overlaps A at seven sites. A simple parity test also excludes any affine transformation of the grid modulo twelve. Reducing the map modulo two must permute the four parity classes because all four occur in A. Their sizes would have to match. In B the sorted sizes are 4, 4, 8, 9. In A they are 3, 5, 7, 10. The three-by-three local rule fails too. At row 8 column 9 and row 10 column 8 there are black cells to the northeast and south and seven white cells. Only the second center survives in A.

### How much is fixed by the values?

For the next formula only, number r and c from zero. With six row parameters u and six column parameters v, the 144 equations are

\[
2M_{rc}-143=(-1)^{r+c}\left((-1)^{\lfloor r/6\rfloor}u_{r\bmod 6}
+(-1)^{\lfloor c/6\rfloor}v_{c\bmod 6}\right).
\]

Each indicated position supplies one row with two signed ones among twelve coefficients. Reducing the rows over the rationals gives the following ranks. All printed locations below use ordinary numbering from one.

| Given values | Rank | Unfixed part of this linear model |
| --- | ---: | --- |
| G, fourteen | 12 | None |
| B, twenty-five | 11 | One parameter shared by rows 4 and 10. The only gray value there is 104 |
| A, twenty-five | 12 | None |
| A without the zero and the four parenthesized numbers | 11 | One parameter in rows 5 and 11. Restoring 141 suffices |
| A without 13 | 11 | One parameter in columns 4 and 10 |

Removing any other single value from A leaves full rank. For every pair of deletions I also checked the effect of adding 92 at row 1 column 2 and 94 at row 1 column 4, both taken retrospectively from 1999.

| Extra information | Pairs of deletions leaving rank 12, out of 300 |
| --- | ---: |
| None | 274 |
| 92 alone | 275 |
| 94 alone | 299 |
| Both | 300 |

This proves the manual’s single-change result for the same model. If two candidate originals differ from the observation in at most one place each, they agree outside at most two places. Those other equations plus 92 and 94 already force equality. The argument covers 25 × 143 = **3,575** possible changes of a value to another integer from 0 through 143. It assumes the two added numbers are intact.

### How much is fixed by the sums?

First allow just two independent changes. Add x, −x, x, −x and so on to row 4, subtracting that sequence from row 10. Do the same with y on rows 5 and 11. The other terms stay fixed. Keeping all entries in 0–143 permits x from −4 through 104 and y from 0 through 108. Of these 11,881 pairs, eight still give each integer exactly once. The sums become

\[
B=1312+4y,\qquad G=1267-x-y,\qquad A=1984-x-y.
\]

Thus A minus G is always 717 in this test. A rival normal square at `x = −4, y = 4` keeps both totals. Its two changed leftmost numbers are 19 and 20. Its black sum is 1,328.

Now vary all twelve terms. The [enumerator](../scripts/check_winter.py) produces 84 ordered pairs of sets. The six absolute values in each direction have `6! × 2⁶ = 46,080` signed arrangements. This gives 178,362,777,600 oriented squares, eight times the [unoriented total](https://oeis.org/A051235).

| Conditions on each candidate | Survivors |
| --- | ---: |
| B = 1,312 and G = 1,267 | 84,418 |
| Also A = 1,984 | 262 |
| Also 104 at row 10, column 11 | 10 |
| Also 55 at row 6, column 2 | 1 |
| From the ten, use 106 at row 10, column 3 in place of 55 | 1 |

The calculation can avoid a loop over 178 billion candidates. Sum the coefficient rows above on each set and subtract 143 per cell from twice the target total. Here are the three equations and the optional single-cell constraints, with u coefficients on the left, v coefficients in the middle and targets at right.

```
B     0 -3  1  0  4 -1    -1  3 -2  2 -1 -2    -951
G    -3  0 -2  1 -1  3     4  0  2 -2  0  0     532
A    -2  1 -2  1 -1  0     1  0  0  1  2 -1     393
104   0  0  0  1  0  0     0  0  0  0  1  0      65
55    0  0  0  0  0  1     0  1  0  0  0  0     -33
106   0  0  0  1  0  0     0  0 -1  0  0  0      69
```

For each pair `a,b` returned by `split()`, form the six values `2k − max(a)` for k in the first half of a. Permute them and choose each sign independently. Do the same for b. For the rows of equations being tested, count the tuples of dot products of u with the left coefficients. Separately count the tuples of target minus the dot products of v with the middle coefficients. Multiply the two frequencies for equal tuples and sum over tuples and families. This reproduces the table. The sums were obtained from the finished square. Success in this test cannot establish an independent instruction for choosing them.

### The cube root

The manual gives the characteristic polynomial `z⁹(z−858)(z²+28656)`. As a check, the traces of the first three positive powers are 858, 678852 and 631628712. The matrix has rank three, so the zero eigenspace has dimension nine. Take zero on it, the real cube root on the 858 eigenspace and a conjugate pair of cube roots on the remaining two eigenspaces. Each of the three choices on the nonreal pair gives a real matrix cube root. This addresses only the matrix interpretation of the instruction.

## 64 · What the upper right actually shows

[Decision 808](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-006.json) credits Goodwin with [Tsuyoshi Yukami’s 1986 article](https://doi.org/10.2307/2274022), p. 689. The manual describes a supplied image of that page. Equations numbered 7.2 through 7.6 are visible behind the dates on [the clipping](http://www.maydaymystery.org/mayday/offsite/01-may1/quad2.jpg). The journal record and clipping check. I could not independently compare the whole printed journal page, so the precise source remains **partial**.

Decision 817 calls attention to three vertical pairs. Compare the references to Kitchener and Khartoum in [February 1988](http://www.maydaymystery.org/mayday/offsite/88-feb22.gif) and [March 1985](http://www.maydaymystery.org/mayday/offsite/85-mar15.gif). The two starred dates name Schrödinger. But [September 1987](http://www.maydaymystery.org/mayday/offsite/87-sept14.jpg) and [October 2000](http://www.maydaymystery.org/mayday/offsite/00-oct10.jpg) also share a line across columns. The August 28, 1988 item is still unlocated.

**54 ones.** The same decision agrees with Thomasson on the 71 fours but reports 58 ones in this part of the page. The [full sheet](http://www.maydaymystery.org/mayday/offsite/01-may1n1.jpg) and the [independent newspaper scan, first page](https://archive.org/download/MayDayMystery/scans/2001-05-01_page6%2B7.pdf) resolve the disagreement. Each horizontal run has 14. Each vertical run has 13. The separate enlargement cuts the stems off after four rows.

For a check on the 800 by 1,224 sheet, count from the upper left starting at zero. In rows 339–471 take columns 609–618 and 644–653 in turn. Keep scan lines with two or more pixels darker than 140 on a 0–255 scale. Each strip gives thirteen runs of at least four consecutive qualifying lines. On the independent PDF the corresponding runs can be counted by eye between the fours and the band of Greek.

## 66, 67, 68 and 69 · Pictures, words and symbols

* **66.** Decision 794 identifies two different Hogben figures. In [the newspaper](http://www.maydaymystery.org/mayday/offsite/02-may1-stupid-huge.jpg) the upper globe uses the Bristol to Kingston example, figure 121 in the fourth edition and [125 in 1937](https://archive.org/download/dli.ministry.16929/page/n373.jpg). The lower globe with the parallel rays is figure 60 in the fourth edition and [61 in 1937](https://archive.org/download/dli.ministry.16929/page/n169.jpg). Beacon explained the latter geometry. For the bridges Goodwin gives VNR p. 689. Rotate [the German figure 35-6](https://mathematikalpha.de/wp-content/uploads/2019/03/Kleine_Enzyklopaedie_der_Mathematik.pdf#page=744) by half a turn and tilt slightly. The river boundary and seven bridges agree. Placement of the Roman numerals differs. The exact edition remains open.
* **66, outer Greek circle.** The manual’s cell N67 gives [Revelation 14:19](https://biblehub.com/text/revelation/14-19.htm), answering Eric Phillips’s question about ληνόν, a winepress. His reading of the neighboring material in chapters 16–17 was correct. The register keeps his separate negative claims about the outer circle and records the manual’s answer in [the credits](manual-credits.tsv).
* **67.** Cell Z68 counts [the September border](http://www.maydaymystery.org/mayday/offsite/02-sept26.jpg). The top and bottom have 33 stars each. Add 16 on each side between the corners for 98. The later December frame is different.
* **68.** The [manual’s GPS panel](https://mayday-manual.tfcastro.chatgpt.site/editorial-models.js) suggests [Strang and Borre’s introductory essay](https://math.mit.edu/~gs/books/gps_toc.html). Strang lists the original under [item 120](https://math.mit.edu/~gs/papers/papers2.html). It describes the integer and fractional parts of phase in prose. Bob had identified the measurement in 2002. I would keep the book as a possible verbal antecedent.
* **69.** The [left square near Cromwell](http://www.maydaymystery.org/mayday/offsite/03-may1.jpg) gives the Π row from the earlier Dimensions tables when read down one column and then down the next. This is the addition in decision 465. Rich and Beacon already had the rotation and Charlie P. the 2008 repeat.

## 71 · How many of the physics cells can be placed in one book?

[Perkins, June 17, 2008](http://www.maydaymystery.org/mayday/texts/04-may1.html), suggested Robert G. Sachs’s [*The Physics of Time Reversal*](https://press.uchicago.edu/ucp/books/book/chicago/P/bo5963834.html) as the intermediary for Zocher and Török. The [December 1995 announcement](http://www.maydaymystery.org/mayday/offsite/95-dec6.gif) actually cites p. 266 at bottom right. Goodwin’s much wider list is reported in [decisions 837–844](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-007.json). Source `[52]` gives [his November 7, 2026 post](https://www.facebook.com/groups/MayDayMystery/posts/10165120392043288/). Source `[55]` reports a comparison with the 1987 book.

The manual says its comparison was between the book and Goodwin’s list and that the original notice still needed checking. I checked the [large print](http://www.maydaymystery.org/mayday/offsite/04-may1-huge.jpg) against that account, counting all columns including the central strip of maps. The third column below gives **reported book locations**. I could check the Chicago publication record and the twelve cells, but could not independently inspect those pages of the book.

| Printed row and column | Subject or reference | Reported page and locator |
| --- | --- | --- |
| 1.7 | Aleph, entropy | 27 |
| 12.3 | Bet, Schrödinger equation | 33, (3.5) |
| 1.2 | Gimel, Heisenberg equation | 33, (3.6) |
| 11.2 | Dotted letter, linear momentum | 39, (3.36b) |
| 5.3 | He, angular momentum | 43, (3.60) |
| 10.6 | Vav, ratio of matrix elements | 44, (3.70) |
| 5.6 | Het, Alterev in the notice | 59, full reference on 279 |
| 6.7 | Tet, neutron limit | 59, (4.29), note 6 |
| 12.2 | Resh, upper limit | 71, (4.62) |
| 1.3 | Ayin, Zocher and Török | 24, note 5 |
| 8.1–2 | Transition probability | 105, (5.9) |
| 8.5–6 | Mass and width differences | 249, (10.22b) |

The [smaller print](http://www.maydaymystery.org/mayday/offsite/04-may1.jpg) suffices to check the main qualifications.

* Goodwin’s first five lettered entries have printed formulas. The remaining five have handwritten formulas at 10.6, 6.7, 12.2 and typed citations at 5.6 and 1.3. At 11.2 the rounded letter closely resembles the resh just below it, with a dot added. Calling it dalet is uncertain. Ayin appears again at 2.5.
* The ad omits the final `= −1` reported in Sachs for the ratio. The neutron bound has no printed units and the bracket at 6.7 reads **Anandan, 1981**. Sam’s [Altarev article](https://doi.org/10.1016/0370-2693%2881%2990202-1) supplies the numerical bound. If the reported Sachs footnote to Anandan 1982 is correct, it favors [Will’s neutron article](https://doi.org/10.1103/PhysRevLett.48.1660) over [Beacon’s 1981 candidate](https://doi.org/10.1103/PhysRevD.24.338). [Will on May 25, 2004](http://www.maydaymystery.org/mayday/texts/04-may1.html) also specifically addressed the year. The [journal history](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.48.1660) confirms receipt on **December 18, 1981** and publication on June 14, 1982. Both dates can therefore refer to the same paper. The reason for printing 1981 remains open.
* For the ten lettered items, dropping the last entry leaves nine page numbers in nondecreasing order. Using page 279 for the full reference at 5.6 breaks that sequence too. Eight can then be kept by omitting 279 and 24. Both omissions are necessary to reach eight if 59 and 71 are retained. This pattern relies on the order of the proposed list and the choice of what counts as a location.
* Read row 7 through the map. The five consecutive labels give Alberich, Owsley, Chemnitz, Fabius Cunctator and Ireton. [Decision 805](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-006.json) retracts the older assignment of Δ₂ to Ireton. The correct label is **Ε₂**. Chemnitz does have Γ₂.
