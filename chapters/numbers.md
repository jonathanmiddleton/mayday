# Why a map can contain π

Start at the upper left of [May 1, 2000](http://www.maydaymystery.org/mayday/offsite/00-may1.jpg). Under the name Calvin are two sets of latitudes and longitudes. The first set is in the Los Angeles area. The second runs up the west side of southern Africa. Some of the positions look odd, especially the first two, which are out at sea.

Now look at the supposed precision of the **first pair**.

| Source | South | East |
| --- | ---: | ---: |
| [December 6, 1989](http://www.maydaymystery.org/mayday/offsite/89-dec6.jpg), next to M. Flacius | 33.55 | 18.22 |
| [May 1, 2000](http://www.maydaymystery.org/mayday/offsite/00-may1.jpg), lower group under Calvin | 33.55**3141** | 18.22**5926** |

The order, hemispheres and the first four digits of each component all match. The extra eight digits just happen to be the beginning of π, **including the 3**. The same panel prints an exceptionally good fraction for π, 103993/33102. What about the other coordinates?

![Which coordinate endings repeat the digits of pi](../figures/constants.svg)

I took all four groups of five pairs, kept their printed order, and compared the last four places of each component with the start of π. In the southern group **eight of ten** endings occur in order, with gaps. Both exceptions are in the middle row. **Zero of thirty** in the other three groups occur at all in that span. This uses the first 38 digits because the last matching group ends there. It is an observed match, with no claim that the cutoff was chosen blind. Extending the test to the full 41 digits printed elsewhere on the page makes no difference. Check [all forty readings](../evidence/coordinate-endings.csv) and the [calculation](../scripts/check_constants.py).

This discovery has consequences for the map.

1. The author had [already used 33.55 and 18.22](http://www.maydaymystery.org/mayday/texts/89-dec6.html) in a list where 37.45 N, 122.27 W and 51.53 N, 12.40 E make sense as degrees and **minutes** at San Francisco and Wittenberg. In that convention, [33°55′ S, 18°22′ E](https://www.openstreetmap.org/?mlat=-33.916667&mlon=18.366667#map=13/-33.91667/18.36667) is at Cape Town. The 2000 pair is very plausibly the old one decorated with π. The six decimal places tell us nothing about a position to the nearest metre.
2. The last pair without the extra digits reads 31.28 S, 19.45 E. In minutes this is about 2.4 km from the center of [Calvinia](https://en.wikipedia.org/wiki/Calvinia), which [the municipality says](https://www.hantam.gov.za/wp-content/uploads/2018/11/Hantam-2016_17-Approved-Annual-Report.pdf#page=8) owes its name to **John Calvin**. The six-place decimal position is about 36 km away. The column is headed **CALVIN**. [D. Thomasson identified the town and the connection to the heading in 2006](https://web.archive.org/web/20081007011836/http://www.borderschess.org/MM-00May1.htm). His [June 4 comment](http://www.maydaymystery.org/mayday/texts/00-may1.html) links to that page. The closer fit in minutes and the separated π digits are further checks. In 2009 someone sent a [railway map](http://www.maydaymystery.org/mayday/offsite/delivery05192009/page002.jpg) and an [enlargement with Calvinia circled in red](http://www.maydaymystery.org/mayday/offsite/delivery05192009/page003.jpg). Beacon [noted the name](http://www.maydaymystery.org/mayday/texts/delivery05192009.html). This is strong corroboration for the town, though the map does not explicitly point back to May 2000.
3. The middle pair resists the rule twice. Neither ending matches, and **74 and 96 cannot be minutes**. Taken as decimal degrees the printed point is near [Brug Street in Paarl](https://www.openstreetmap.org/?mlat=-33.749438&mlon=18.967846#map=17/-33.749438/18.967846). A switch of convention is possible. I leave that row intact. The other groups, especially [the five positions around SMU](dallas.md), make geographic sense as ordinary decimal coordinates.

There is another ordered sequence right outside the numbers. [Both columns of dates reproduce a count through Hance's website](margins.md), then the dates under Luther continue through what remains.

## The year that comes from rounding

[Hance and readers](http://www.maydaymystery.org/mayday/texts/00-may1.html) noticed the borders. Read the three outer bands inward, then the four inner fields in reading order, and continue across the line under Gustaf Karlsson Horn. The first 2 of that line belongs to the frame. Matt recognized the continuation. D. Thomasson noticed the plus at the end. Here is what happens to the end of the number.

| Treatment | End of the first 40 places after the decimal point |
| --- | --- |
| Truncate | …5028841971 |
| Round, since the next digit is 6 | …5028841972 |
| Printed, then a plus | …5028841972+ |

The whole construction gives **π correctly rounded to forty places**. The number itself explains a visible 1972, one of the two years the writer cares most about. [May 2001](http://www.maydaymystery.org/mayday/offsite/01-may1n2.jpg) runs the number further, keeping 197169. The coincidence makes the year available for a deliberate pun, though a standard round number of decimal places gives it automatically.

## A likely trace of how the pages were made

Follow the [2001 first page](http://www.maydaymystery.org/mayday/offsite/01-may1n1.jpg) clockwise from the top left. Its expanding crosses carry 31415926, and below Cromwell comes 53589. Two rows on the next page continue it. [Ashton reported two omissions in 2001](http://www.maydaymystery.org/mayday/texts/01-may1.html). Compare those with the unrelated constant on the [handwritten banner in 2003](http://www.maydaymystery.org/mayday/offsite/delivery02042003/012.jpg).

If the first character is the integer and the second is the decimal point, then all three omissions end at a multiple of **78 characters**.

| Constant and year | Positions missed, inclusive | Characters | Next visible group |
| --- | ---: | ---: | --- |
| π, 2001 | 70–78 | 9 | 0899862803 |
| π, 2001 | 148–156 | 9 | 1745028410 |
| φ, 2003 | 69–78 | 10 | 0244970720 |

For π the first **69** characters survive twice. For φ the first **68** survive once. Imagine a source with lines 78 characters wide and the rightmost nine or ten characters unseen. That accounts for all three restarts. A lost edge or a copying habit makes a better first explanation than a special significance for any omitted number. The match concerns the **source** lines. The published line break on page two falls elsewhere.

I checked the most tempting source. The [printout used to wrap the 2003 box](http://www.maydaymystery.org/mayday/texts/delivery02042003.html) is identified as Exeter's million digits of π. A [January 2003 capture](https://web.archive.org/web/20030115150458id_/http://newton.ex.ac.uk/research/semiconductors/theory/collabs/pi/pi6.txt) has groups of ten, **fifty digits** per line. The [Gutenberg text for φ](https://www.gutenberg.org/files/633/633.txt) has 78-character lines but its first numerical line is **79** characters, one off. Neither is an exact model without reformatting. The actual source and mechanism remain open. [Line comparison](../evidence/copy-gaps.csv).

## A textbook underneath three notices

One source we **can** put a finger on is H.-D. Ebbinghaus and collaborators' *Numbers*. This gives a practical way to check whether a proposed quotation really fits. Follow it through different authors and media.

| Where it appears | What the book supplies |
| --- | --- |
| [January 22, 1992](http://www.maydaymystery.org/mayday/offsite/92-jan22.gif) | The Leibniz definition at the top, down to the selection and ellipsis, occurs among the epigraphs on [p. 27](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/numbers.pdf#page=46). [Partes Flagrante](http://www.maydaymystery.org/mayday/texts/92-jan22.html) found this in 2007. The parts of a continuum share a boundary. The ad sets the words above a castle and its reflection. |
| [December 1992, left](http://www.maydaymystery.org/mayday/offsite/envelope/92-dec2.jpg) | [Myles](http://www.maydaymystery.org/mayday/texts/92-dec2.html) translated the fragment about Euclid's silence. [Page 35](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/numbers.pdf#page=54) gives the rest of Dedekind's answer to Lipschitz. The matter left silent is **completeness** and the foundations of the irrational numbers. At the top of that page the book returns to the same Leibniz epigraph. |
| [December 1992, right](http://www.maydaymystery.org/mayday/offsite/envelope/92-dec2.jpg) | The pentagon is the illustration on [p. 95](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/numbers.pdf#page=114), illustrating the fifth roots of unity. Compare the dashed circle, the letters around it, the labels above the first vertex, the angular arc and the positive real axis. |
| [March 2000, on the back of a picture](http://www.maydaymystery.org/mayday/offsite/letter1_032000/032000tunnelback.jpg) | They supply **page 95 itself**, highlighting de Moivre, polar coordinates and a name for the roots. This is the photograph that [returns in June 2023](vision.md). |

The book even explains the link to the number assigned to the characters in [May 1991](http://www.maydaymystery.org/mayday/offsite/91-may1.gif). Read on from the epigraphs. The first example is the pentagon. On [pp. 29–30](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/numbers.pdf#page=48) the diagonal divided by the side gives **φ**. In the later illustration, the horizontal component of the marked vertex is cos 72° = (√5 − 1)/4 = 1/(2φ). This helps explain why the drawing belongs here. Five campus points around the drawing need not form a regular pentagon.

The [Portuguese workbook](https://mayday-manual.tfcastro.chatgpt.site/downloads/May_Day_CONSOLIDADO_MESTRE_126_SEGUNDA_REVISAO_E_APROFUNDAMENTO_6_2026-09-28.xlsx), *Analise Mestre 126*, N43 and *Referencias Mestre*, E189, already identifies the letter to Lipschitz, completeness, Romans 11:15 and the reading of the second Greek element in 1 Corinthians 15. [Carlos](http://www.maydaymystery.org/mayday/texts/92-dec2.html) had given the sense of awakening. The link to the book containing **both** the words and the diagram makes the [2001 letter about the omitted assumption](fourth.md) particularly interesting.

The two Greek pieces between Dedekind and the diagram read *life from the dead* and *is raised*. The first is the conclusion of [Romans 11:15](https://biblehub.com/text/romans/11-15.htm). The verb is repeated in [1 Corinthians 15:42–44](https://biblehub.com/text/1_corinthians/15-42.htm), among other places. The page brings together two different questions of continuity, one about a line, the other about the dead.

[Counting exact forms](../evidence/order.tsv) gives one place in two Greek editions for the three words from Romans, and six occurrences of ἐγείρεται in each. Four occur in those three verses of 1 Corinthians, two in verse 43 itself. In [John 13:4](https://biblehub.com/text/john/13-4.htm) the same verb means getting up from supper. The SBL text also has [John 7:52](https://biblehub.com/text/john/7-52.htm), the Byzantine [John 11:29](https://biblehub.com/text/john/11-29.htm), where Mary gets up in the story of Lazarus.

A reader independently chose Lazarus and **1 Corinthians 15:42** for a different puzzle. In the [October 7, 2006 entry under May 1999](http://www.maydaymystery.org/mayday/texts/99-may1.html), D. Thomasson split sjwk’s octal reading of a ticket number into John 11:43 and 15:42 in 1 Corinthians. He even instructed readers to use the *Treasury of Scripture Knowledge* at the latter verse. The connection to **that ticket** is conjectural. It documents a reader using a method we have tested [with the 2001 letter](measure.md).

There is a limit to following this book. In [May 1993](http://www.maydaymystery.org/mayday/offsite/93-may1.gif) lengths marked by pieces of π link boxes on both sides of Cromwell. Beneath *kairos* appears φ to ten places, the entry for Melanchthon [recognized by mogul](http://www.maydaymystery.org/mayday/texts/93-may1.html). Beneath *chronos* appears *e* to twelve places. The definition of a set above the list of people is close to the Cantor quotation on [p. 357](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/numbers.pdf#page=376) but differs in wording. As Jonathan Goodwin identified, according to [the manual’s decision 827](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-007.json), the Greek attributed to Aristotle on the left comes from [*Magna Moralia* I.4, 1184b23](https://aristotle.johnhboyer.com/MM/book/1/?loc=1184b%3A23), on **virtue in the soul**. The Aristotle epigraph on page 27 is from the *Physics*. Similar company is a reason to look, and the wording gets the final vote.
