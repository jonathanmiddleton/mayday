# Checking the cross-references

[The two questions about bread and life](whence.md) · [The sequence in 2000](servant.md) · [First plan](treasury-plan.md) · [Follow-up plan](cana-plan.md)

These are checks on readings I found **before** counting. The inputs were selected for their content. The papers describe a possible reader’s experience. None of the fractions below estimates the chance that a writer used a particular reference work.

## Which book?

The [*Treasury of Scripture Knowledge* scan](https://archive.org/details/treasuryofscript0000rato) supplies the direct evidence. The repository’s [main investigation](../chapters/gestalt.md) notes the [undated title page](https://archive.org/download/treasuryofscript0000rato/treasuryofscript0000rato.pdf#page=7), the catalogue’s 1889 date and the [1998 date due stamp](https://archive.org/download/treasuryofscript0000rato/treasuryofscript0000rato.pdf#page=798). Page links refer to the scan. Printed pagination starts over at Matthew.

* The machine-readable comparator is [CrossWire’s public domain TSK 1.4](https://www.crosswire.org/sword/modules/ModInfo.jsp?modName=TSK), version date **December 15, 2001**, later than the hints. I checked the printed entries individually for the paths described in the text. The counts across the whole Bible pertain to the machine-readable files only.
* [OpenBible.info](https://www.openbible.info/labs/cross-references/) also draws on the *Treasury*. Its [December 28, 2026 file](../evidence/sources/README.md) serves to show where modern references change an answer. I include every vote count and preserve the direction of each reference. The OpenBible-derived results are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). They expand, filter and group the original references as detailed below.

## Counts that put the readings in perspective

[Full results](treasury.tsv) include the starting verses, distributions and distances. A count of three centers beside a single matching verse usually represents three overlapping windows, not three different discoveries.

| Chapters linked from a starting verse | CrossWire, same verse | OpenBible, same verse | CrossWire, center ±1 | OpenBible, center ±1 |
|---|---:|---:|---:|---:|
| Ezekiel 37 and John 2 | 2 | 2 | 16 | 16 |
| Ezekiel 37 and John 21 | 4 | 5 | 35 | 38 |
| John 2 and John 21 | 35 | 36 | 128 | 133 |
| All three | 1 | 1 | 4 | 4 |
| Any pair of the exact verses 37:3, 2:1, 21:11 | 0 | 0 | 0 | 0 |

Of the seven destination chapters of Luke 5:5 in CrossWire, 29 of 35 triples have no second source. **379 of 2,003** sources with seven destination chapters have at least 29 such triples. In OpenBible the equivalent figures are 94 of 120 and **397 of 1,585** sources with ten destination chapters. This extra check was added **after** seeing the first result.

| How far to read from both Kings locations | Chapters in common | Pairs with at least as many, CrossWire / OpenBible | Both reach Romans 11, either file |
|---|---|---:|---:|
| Just the numbered verses | None | 1,871 / 1,871 | 3 |
| Include the next verse | 2 Kings 2 | 902 / 930 | 10 |
| Include the next two | 2 Kings 2 and Romans 11 | 780 / 803 | 21 |

Here pairs are distinct worksheet verse locations in different books. Some are closely related. The lists of exact matches also show whether **both** sources reach either Romans 11:7 or :8. In both files there is just one such pair at the widest window and none otherwise.

| Which entries reach both hints? | Eligible, all / listed chapters | All, CrossWire / OpenBible | Listed chapters, CrossWire / OpenBible |
|---|---:|---:|---:|
| One entry, both verses required | 31,102 / 1,654 | 5 / 7 | 1 / 3 |
| One entry, allow ±1 at each target | 31,102 / 1,654 | 11 / 12 | 3 / 4 |
| Two consecutive entries, both verses required | 29,913 / 1,599 | 11 / 15 | 2 / 6 |
| Two consecutive entries, allow ±1 at each target | 29,913 / 1,599 | 25 / 26 | 7 / 8 |

Two consecutive entries must be in the same chapter. The reported distance is from the nearer of the two to the nearest actual listed verse in that chapter. A source’s presence in a **chapter** on the worksheet is weaker evidence than its presence as a specific verse. No listed verse itself sends to both exact targets.

## The instruction at Cana

[Full results](cana.tsv) count triples with **any** common verse in the two populations in each cell below. The denominators are 34,895 triples for the 63 worksheet locations, and 36,766 for those plus the known favorable addition of Ezekiel 37:3. Every triple must come from three different books.

| File and rule | Just the verse | Include next one | Include next two | Of the last, first hits at 0, 1 and 2 in any order |
|---|---:|---:|---:|---:|
| CrossWire, ranges expanded | 3 / 3 | 27 / 28 | 104 / 108 | 21 / 23 |
| OpenBible, ranges expanded | 3 / 3 | 23 / 24 | 105 / 109 | 24 / 26 |
| CrossWire, individual numbers | 2 / 2 | 11 / 12 | 43 / 45 | 8 / 9 |
| OpenBible, individual numbers | 0 / 0 | 4 / 4 | 31 / 32 | 7 / 8 |

For **John 2** specifically, both files agree. There are no hits until two additional verses are allowed. Without expanding ranges, even then there are no hits until adding Ezekiel. That yields the one triple, Mark 8:4, Ezekiel 37:3 and Luke 5:5. Counting ranges adds Genesis 29:20 as another starting point and hence three more triples. Every hit in the chapter is to **verse 5**. With only the 63 locations and ranges expanded, there is one such triple and its offsets are 2, 2 and 0. This counts a whole wedding narrative under each of its ten verse numbers.

In the TSV, a fixed group's parentheses give the offsets of the first matches in the order of the sources. A row for Mark + Ezekiel + one lists the possible third sources and shared targets. A row for all triples lists the combinations giving John 2:5. A single reference is one with the same start and end. A range containing a verse does not count as a single reference. A list of numbers separated by commas is a list of single references.

## Reproduce

Download the [TSK module ZIP](https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/TSK.zip), [Clementine verse text](https://ebible.org/Scriptures/latVUC_vpl.zip) and [SBL Greek verse text](https://ebible.org/Scriptures/grcsbl_vpl.zip). Keep them zipped. From the repository root with the archives in the current directory, use Python 3.9 or later. These scripts use only its standard library.

```sh
python3 -B comparative/treasury.py TSK.zip --log > results.tsv 2> parser.log
diff -u comparative/treasury.tsv results.tsv
python3 -B comparative/cana.py TSK.zip > triples.tsv
diff -u comparative/cana.tsv triples.tsv
python3 -B comparative/whence.py latVUC_vpl.zip grcsbl_vpl.zip
```

[treasury.py](treasury.py) checks the SHA-256 of the two reference archives and uses the [repository’s verse order](../evidence/sources/README.md) and [63 locations](../evidence/gestalt-list.tsv). Verse outlines and references in unmarked commentary prose are out. Numbered links to other verses of the same chapter are out. I expand valid ranges through both endpoints, including the one valid cross-book range in CrossWire and fourteen in OpenBible. Use `--within-book` in both programs to drop all cross-book ranges. All planned results stay the same. The extra comparison with other sources changes from 379/2,003 to 421/2,003 for CrossWire and 397/1,585 to 396/1,584 for OpenBible. A single Genesis 35:11 span from 1 Samuel to the end of 2 Chronicles affects thousands of individual links. All windows stay within a chapter.

**Parsing exceptions.** The CrossWire edition has 80,023 marked runs under 66,736 groups. A line break with no intervening heading can continue the last book. At [Job 38:35](https://biblehub.com/tsk/job/38-35.htm), for instance, the line following Isaiah 6:8 has just 65:1. There is no Job 65. I join those lines, and normalize separators in 26 groups. Four malformed components, five references to missing locations and twelve reversed spans were excluded. OpenBible has five missing locations in the repository’s verse order, involving 3 John 1:15. The log lists every case. There are **616,467** distinct cross-chapter directed links in CrossWire and **593,648** in OpenBible.

Run [cana.py](cana.py) again with `--stress`, or [treasury.py](treasury.py) with `--literal --split-lines`, to turn off the joins and punctuation edits. All the planned results are unchanged. The extra check on triples unique to other sources gives 378 rather than 379 in CrossWire. That is the only changed row in the two results files.

[whence.py](whence.py) compares the [Clementine text](https://ebible.org/details.php?id=latVUC) and the [SBL Greek New Testament](https://ebible.org/details.php?id=grcsbl), edited by Michael W. Holmes. It prints verse addresses. After case folding and removing accents it checks whole words against the specified forms of *panis* and *ἄρτος*. With Greek ᾔδει and ᾔδεισαν it counts only these two forms. The Latin data have 35,809 records across 73 books, the Greek 7,939 across 27. A verse with two uses counts once. Both are comparison editions. The scan of the 1992 notice differs from the Clementine transcription in a word unrelated to this test.
