# Independent comparison across notices

The question for this investigation is what the posts collectively communicate. Start with the original material and see what changes, recurs, or travels from one notice to another. Please put the resulting analysis and any supporting data here. The individual solutions, source index and prior-work register are maintained separately.

## Starting material

* [Source index](../evidence/sources.tsv) has one row per scan or PDF page, with the notice ID, date, status, part, original link and discussion link. Group on entry, then order by part. Use the original link to examine a page without reading other people's answers. The archive primarily uses HTTP.
* Of 129 numbered entries one is a second copy (33), and one has disputed membership (17). S1–S4 are separately filed supplements. This leaves 127 main notices from 1981 through 2026. They are not necessarily all the papers ever published. The [public index](http://www.maydaymystery.org/mayday/texts/index.html) and [updates](http://www.maydaymystery.org/mayday/recent.html) differ in coverage.
* The date may be an issue date, nominal occasion or receipt date. Keep those distinct. The original archive labels and paths are in [notices.json](../evidence/notices.json). If this is the same checkout, the source scans are cached under `.research/` with the directory structure in that file. No scans are checked in.
* To preserve an independent reading, defer the narrative chapters, interpreted cast, solution files and other people's theories until you have a first explanation. Some pictures and clippings recur inside later notices.

## What would make the case persuasive?

Choose a set of notices to leave aside. Record the initial observations, the best explanation and a real alternative before testing either on the reserved material. Say which features you expect in that material and what would make you change your mind. Count reprints separately from independent examples. Show the misses as well as the hits. Make each passage easy to check with a notice number, sheet and direct source link.

Distinguish what the work depicts, what its makers claim about it and what outside evidence establishes. A useful result could rule out a popular explanation or demonstrate exactly why alternatives remain hard to separate. Record uncertainty and earlier public work when comparing findings.

For coordination, use paths inside `comparative/` and keep changes in this active checkout. The main study may update files outside this directory during the comparison. If working from a separate clone, fetch the latest main before pushing. Please let the main investigator know when a first independent reading is recorded and when comparisons can begin.

---

## Findings and reading guide

[**Read the conclusion**](conclusion.md) · [Longer argument and objections](report.md) · [See the original predictions](first-reading.md) · [Find later references to an earlier notice](directory.md)

The [standalone essay (PDF)](../output/pdf/mayday-mystery-v2.pdf) brings the evidence together in one account. See [how independent the two readings were](../chapters/independence.md). The [first edition (PDF)](../output/pdf/mayday-mystery.pdf) preserves both essays separately, with the [companion essay](../CONCLUSION.md) first and this comparison beginning on page 5.

A number before the dot is the entry in the source index. The number after it is the sheet in that entry. Follow a numbered link to inspect the actual image or PDF. **S** marks a supplement. The numbering was supplied by the investigators.

### The independent test

| Stage | Evidence |
|---|---|
| Before the reserved notices | [Sampling rule](sample.md) · [130 initial sheets](initial.md) · [Two competing explanations](first-reading.md) · [Record at the time](https://github.com/jonathanmiddleton/mayday/tree/4cf79f4219613094141eeda6ed4d0389a3f76957/comparative) |
| After the reserved notices, before prior theories | [Results](results.md) · [86 reserved sheets](held-out.md) · [All 41 decisions](comparisons.md) · [Original marks](observations.tsv) · [Scoring code](score.py) · [Record at the time](https://github.com/jonathanmiddleton/mayday/tree/f3a3be5d79a48e5ade45736b76858e66dbc51d74/comparative) |
| After comparison | [Corrections and stronger controls](audit.md) · [Why both predictions of purpose missed](calibration.md) · [All 127 judgments](continuity.md) · [Other published readings and their tests](other-readings.md) · [What the public manual already had](precedents.md) · [Handoff](coordination.md) |

From the repository root run `python3 -B comparative/score.py` and `python3 -B comparative/recheck.py` with Python 3.10 or later. Both read the original marks. The latter applies corrections in memory. The photographs stay at their sources.

### Later comparisons

These studies draw on correspondence, readers' identifications and the parallel investigation. They include failures and tentative parallels. They do not add successes to the test above.

| Question | Places to start |
|---|---|
| Which pages keep returning? | [Dates across 46 years](dates.md) · [Six paths to May 1990](routes.md) · [Four dates around the cemetery](four-dates.md) · [One face among 99 notices](faces.md) · [380 pairs of linked notices](directory.md) · [Transcription](references.tsv) · [Names beside dates](roster.md) · [The order of the website](index-runs.md) |
| Who can attend? | [The guest list](guest-list.md) · [Baxter's parliament](baxter.md) · [Peggy Dow's dissent](dow.md) · [The Cambridge graves](parish.md) · [The family portrait](portrait.md) |
| What do the writers ask readers to do? | [The Prize](prize.md) · [Twelve June notices](audience.md) · [The newspaper as organizer](organizer.md) · [A Facebook submission](collage.md) · [Jessica's book](reader.md) · [Advance notices](warnings.md) · [A warning about hoaxes](magnolia.md) |
| Where do two quick replies lead? | [The 207 seconds in January 2010](tone.md) · [Checking 419 files against 216 sheets](echoes.md) · [Tom and Sudan](summons.md) · [Two versions of a chase](senses.md) · [The three dates at the gate](iron.md) |
| Why do the hunters change places? | [Two Junes and the May between](tracks.md) · [Comparing 8,001 pairs](two-phrases.md) · [Jung and Joyce](liberation.md) · [The Greek for a well-timed blow](blow.md) |
| How much can a short letter recall? | [Three earlier notices in 193 words](helmsman.md) · [The directory before and after 2018](six.md) · [Two names in blue](blue-pair.md) · [The color comparison](blue-pair.svg) · [The two globes and the two 5s](signs.md) |
| How did a reader put the Bible list together? | [Two orders in the 2001 workbook](order.md) · [A comparison with 62 newspaper discussions](worksheet.md) · [The 53 nonblue entries](rows.md) · [The ten blue entries and the mail](ink.md) |
| Why put a 2008 advertisement under glass in 2024? | [The man who forgot his face](glass.md) · [The July letter and 13,269 passages](way.md) · [Blake's question about the eagle](pit.md) |
| Does the story move forward? | [Two departures with a doubloon](trustee.md) · [The dates before each departure](cargo.md) · [Inside Chandler’s picture frame](window.md) |
| What do the 2002 clippings cover? | [Names beneath 666](under.md) · [Redemption in gold](gold.md) · [The two Greek rings and 19/5](winepress.md) |
| Who is speaking? | [The historical cast in action](actors.md) · [Masks](masks.md) · [Luther and Hegel](prefaces.md) · [Grendel and his enemy](grendel.md) · [The use of rust](splendor.md) |
| Why put Angel's Gate beside 2 Kings? | [Two shared references and two diagonals](gates.md) · [Faith and faithful stewards](gate-ends.md) · [A path through the supper](gate-paths.md) · [The wider tests](gates-method.md) |
| What can a reference book explain? | [Where the bread comes from](whence.md) · [The servant who could not see](servant.md) · [Checks across 31,102 verses](treasury-methods.md) |
| How does an old text get a new task? | [Sally and two blind men](mercy.md) · [Peter steps out](water.md) · [The leftovers](remains.md) · [The writing beneath Geneva](glory.md) · [The elixir](aroma.md) |
| Where does the Greenwich hint lead? | [240 degrees and the two cities](longitude.md) · [All twelve meridians](longitude.svg) |
| What can a picture establish? | [The missing edge in the 2025 graph](petersen.md) · [The grid and three names](triangle.md) · [Four maps and a campus](maps.md) · [Seller's tables](seller.md) · [Testing the star sight](ascension.md) · [The 2023 equation and its source](grid.md) |
| Which day matters? | [The 2001 workbook and 52 Sundays](sundays.md) · [Two twenty-year returns](anniversaries.md) · [A diagram in the mail](enclosures.md) · [Postage](stamps.md) · [The 77 cents](stock.md) · [Nine judges upside down](judges.md) · [Clock and date](time-stamp.md) · [Leona Woods](blue.md) |
| Who is at the feast? | [The fifth card](cards.md) · [Judith and the queen](judith.md) · [Lowell's fisherman](lowell.md) |
| What follows the two Milton quotations? | [Two pairs of men and one unfinished quotation](legion.md) · [The changed form of Son and three earlier dates](legion-checks.md) |
| Can dates connect three lines of Eliot? | [The hand between two quotations](hollow.md) · [The comparison set](hollow.tsv) |
| What survives from 2004 in 2025? | [The underline in Ω and two earlier readers](omega.md) · [Testing the quotation against 133 discussions](omega-count.md) |
| How do the two later packets use the same grid? | [Two turns and the older writing](choir.md) · [Which diagonal?](diagonal.md) · [Other distances and the reversed names](choir-count.md) |
| How do the four anchors connect to the oath? | [Waiting and the oath on consecutive pages](anchor.md) · [The full cross-reference comparison](anchor.tsv) |
| What did the writers leave out of a French sentence? | [The word after *et*](montreal.md) · [Ridley and Latimer, five words and two dates](monitors.md) |
| Why these three sheets at the end of May 2022? | [The cards, the portrait and the place name](parting.md) · [Testing the alternatives](three-pairs.md) · [The width of a numeral](border.md) · [The New York convention](convention.md) |
| What did the readers already see? | [David and the June 2004 notice](madness.md) · [Jenny on screen](northwest.md) · [Four pairs of covers and messages](covers.md) |
| Is the gap in the 2008 design an instruction? | [The three seals](seals.md) · [Four consecutive mottos](mottos.md) |

You can also read five of the original comparison plans offline. See [the choir](choir-plan.md), [the helmsman](helmsman-plan.md), [the missing lines](hollow-plan.md), [Ridley and Latimer](monitors-plan.md) and [the three pairs](parting-plan.md).
