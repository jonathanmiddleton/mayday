# One and yet three

The second sheet of [June 25, 2021](http://www.maydaymystery.org/mayday/offsite/21-june25002.JPG) looks like an answer to the question of how many people started the enterprise. It shows six figures. An underlined phrase right below them names the **triune God**.

There is a way to read both rows that a correspondent spelled out fifteen years before the picture appeared.

| Heads, in the order printed | In base two | Words in the letter |
| --- | ---: | --- |
| 0 · 0 · 1 | 1 | One |
| 0 · 1 · 1 | 3 | Three |

Start on [sheet I](http://www.maydaymystery.org/mayday/offsite/21-june25001.JPG). It gives the 491st anniversary of the Augsburg Confession. Open [Article I, §§2–3](https://thebookofconcord.org/augsburg-confession-single-page/). There is one divine essence **and yet** three persons. The conjunction falls right on the break between the two numbered clauses in this edition. All of this has a straightforward reason to be on June 25.

## A letter gives the numbers in order

Read the [March 24, 2006 message to Hance](https://web.archive.org/web/20071024204606id_/http://www.maydaymystery.org/mayday/texts/freaks187.html). It says “grace of the Triune God” and immediately glosses the phrase. It even doubles the conjunction in “both One and and yet Three”. Then it tells all who contribute to the site to look up **Luke 11:23** and names **Kierkegaard**. Now go back to sheet II.

* The five words about grace recur exactly, apart from case. The second sheet also follows them with Kierkegaard. Here he appears in Danish under his initials.
* The [Mayday manual, cell P112](https://mayday-manual.tfcastro.chatgpt.site/data/s1.json), had read the heads straight across both rows as `001011`, or **11**. It explicitly gave that operation low confidence. We now have a possible reason for 11, the chapter the letter assigns. There is no comparable instruction on the sheet for 23.
* Reading the rows **separately** keeps the line break the artist supplied. It gives both values in the order the letter and the confession supply, and accounts for the wording directly under the picture. That is the reading I prefer.

There are firm limits even here. No instruction says to use base two. The [November 2026 study](../prior/by-notice/111.md#q-social-zero-convention) considered the strokes through the zeros as a typographic convention and also entertained [cancellation](../prior/by-notice/111.md#q-social-cancellation). It noticed something the arithmetic leaves unexplained. One diagonal is black and two are red. The sheet has an arrow pointing from the earlier date to the later one, which supports the usual reading direction only weakly.

## What does it mean to read backwards?

The [manual already identified the journal passage](../prior/by-notice/111.md#q-kierkegaard-direction). The caption itself says *mere eller mindre*, more or less. [Kierkegaard's 1843 entry JJ:167](https://teol.ku.dk/skc/om-soeren-kierkegaard/soeren-kierkegaard-citater/) goes a sentence further than the familiar advice to understand life backwards and live it forwards. In time, he says, he cannot get a moment of complete repose in which to take up that backward stance. Full understanding keeps slipping away.

Two entries earlier he is [answering a critic of *Either/Or*](https://github.com/kb-dk/SKS_tei/blob/27a6b110c24e97b381e010595b50f3ca3d4ca8c9/data/v1.9/jj/txt.xml#L2451-L2492). In that book a man trying to decide what course to take is [already under way](turn.md). The helmsman can keep thinking, but the ship keeps moving. The letter's warning against waiting too long makes much better sense in that light. The [next announcement, August 2021](http://www.maydaymystery.org/mayday/offsite/21-aug23_003.jpg), anticipates the founders' own deaths. That context also gives the arrow, from [August 30, 1969 to May 1, 1972](dallas.md), a role in the argument. The founders could tell the story backwards only after they had acted.

There is a useful caution three entries before the journal saying. In JJ:164 Kierkegaard thinks a writer drawing on personal experience ought to keep its truth to himself and let it appear refracted in different ways. We have no evidence that the advertising writer knew these adjacent entries. The [Copenhagen editors](https://teol.ku.dk/skc/om-soeren-kierkegaard/soeren-kierkegaard-citater/) even give an example of the familiar abridgment as a book title.

## How much else can the digits do?

Too much. Here are two examples of why I would stop with the rows.

* The sum of the two rows is 4, written `100` in base two. [The last sheet](http://www.maydaymystery.org/mayday/offsite/21-june25004.JPG) actually spells out **FOUR** in red and the 2006 letter ends its warning with the possibility of living to 100. But the letter is talking about a lifespan, the fourth sheet has a perfectly good reason to say four, and nobody asks for addition.
* Reversing all six digits gives `110100`, or 52. Pair that with the forward 11 and [Luke 11:52](https://biblehub.com/kjv/luke/11.htm) concerns a key. The [October 2000 notice](http://www.maydaymystery.org/mayday/offsite/00-oct10.jpg) really does put the founders and the holder of a key on one page. But the key in [the earlier notice it cites](http://www.maydaymystery.org/mayday/offsite/90-oct24.gif) is David's. Luke names the key of knowledge. We would have to introduce a rule for making a chapter and verse out of two readings, and the letter gives a different verse.

The [arithmetic check](../scripts/check_founders.py) also shows why the apparent uniqueness of the picture is cheap. Only one of the twenty ways to distribute three ones among six positions gives the two stipulated three-digit numbers. That would be true for **any** specified pair fitting those constraints. The joined value and the sum are consequences of those same two numbers. Counting them as separate confirmations would inflate the evidence.

## Can we count authors this way?

No. The drawing establishes how many figures are depicted. The letter and the confession give us grounds for thinking the **distribution of their numerals** is part of a lesson. Six historical founders could still have inspired it. Even a fully documented six-person meeting would leave open [who wrote the advertisements](voices.md).

### Check the words

Of the [420 readable correspondence files](../evidence/participation.md), three contain *triune God*. The other two are blessings in [2001](http://www.maydaymystery.org/mayday/texts/freaks128.html) and [2009](http://www.maydaymystery.org/mayday/texts/freaks212.html). Only the 2006 file has the longer phrase. A single machine reading of 129 numbered entries finds the longer phrase only in June 2021. That pass misses even the digits in the drawing. The two positive readings can be verified directly.

Run `python scripts/check_founders.py`. With the [local copies](../prior/witnesses.md), add `--mail`, or `--memento FILE` with the raw [2007 archive copy](https://web.archive.org/web/20071024204606id_/http://www.maydaymystery.org/mayday/texts/freaks187.html). It matches all 1,755 bytes of the file catalogued as W251. The optional `--print-ocr` uses the local machine readings. These are counts of files, including some comments and repeated material. They do not count independent speakers.
