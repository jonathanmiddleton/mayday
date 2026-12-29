# How many other routes can a reader find?

[The two passages](gates.md) · [The reversal](gate-ends.md) · [The paths through Revelation](gate-paths.md)

These checks answer a narrow question about the **specificity of an interpretation**. I knew one path through the key and the psalm, and I chose this comparison because of it. I wrote the [first comparison](gates-plan.md) before counting other destinations, [the second](gates-control.md) after finding the other diagonal and [the third](gate-ends-plan.md) after inspecting both of their endpoints. The last comparison, [paths through Revelation](gate-paths.tsv), is exploratory throughout. None changes the [reserved scores](results.md).

## Sources

I used the [same two files, parsing rules and checks as before](treasury-methods.md). **TSK** here is CrossWire's electronic *Treasury of Scripture Knowledge* 1.4. The file postdates the notices. **OB** is the [OpenBible.info](https://www.openbible.info/labs/cross-references/) file in [evidence](../evidence/sources/README.md). It draws on the *Treasury*. The OB parts of these tables, derived by expanding, filtering and counting outgoing references, are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). They include all vote totals. These are related comparisons. The [historical scan](https://archive.org/details/treasuryofscript0000rato) is the evidence for what could have been read at the time. Counts pertain to the files.

* A reference always runs **from** an entry **to** a numbered verse. Ignore links within the source chapter by default, even to an adjacent verse. **Single** requires identical start and end. **Expand** counts every included verse of a range, deduplicating per source.
* I used [the main investigation’s 63 distinct locations](../evidence/gestalt-list.tsv) for the 63 rows of [Jessica’s February–March 2001 file](http://www.maydaymystery.org/mayday/texts/Scriptures.xls). The equal numbers result from three duplicate addresses and three rows each counted at two endpoints. The ten blue addresses come from [the stored records](order.tsv). Leaving out every row with a nonempty resolution note drops **2 Kings 6:16** and **2 Timothy 1:12**. Conclusions needing those entries require the printed pages or an attribution.
* Positions in the Mayday notices, the worksheet and the *Treasury* are three different things. Nobody directed me to make the grid. The 2001 writer identified two passages for Jessica. The classification by color and choice to look one verse on are mine.

## From two passages to two destinations

[Script](gates.py) · [All counts and cases](gates.tsv)

Compare 1,871 pairs from different books in **both** directions. For starts A, B take two outgoing references X and Y of the verse **after A**. Can X also be found at B and Y **after B**? Require X and Y in different books. Treat a missing neighbor as having no references. Count a success once per direction even if there is more than one choice for X or Y.

| Out of 3,742 ordered pairs | TSK single | OB single | TSK expand | OB expand |
|---|---:|---:|---:|---:|
| Forward test | 2 | 2 | 7 | 8 |
| Of these, X on the list | 1 | 1 | 1 | 1 |
| Either X or Y on the list | 1 | 1 | 1 | 1 |
| All four books different | 2 | 2 | 4 | 4 |
| X and Y allowed to be in the same book, still different verses | 2 | 2 | 8 | 9 |
| Any of the six directions, X and Y in different books | 16 | 10 | 41 | 45 |
| Of these, X on the list | 3 | 2 | 3 | 3 |

The two single hits are opposite orientations of 2 Kings 6:16 and Acts 12:10. Expanded examples also let Romans 8:29 work with Hebrews 11:6 or Revelation 21:5. The six tests move A forward, nowhere or back, and pair B with the next or the preceding verse, within a chapter. Allowing those choices produces other hits with a listed X.

| Moves on A and B | A | B | X | Y |
|---|---|---|---|---|
| None, back | Revelation 12:14 | Daniel 7:25 | Daniel 12:7 | Revelation 17:3 |
| Forward, back | Revelation 17:5 | Daniel 12:7 | Daniel 7:25 | Revelation 6:10 |

The second fails in OB singles. Both are plausible **Mayday** materials. Compare the interval at [7.1](http://www.maydaymystery.org/mayday/offsite/83-nov22.jpg), the map on [58.1](http://www.maydaymystery.org/mayday/offsite/00-may1.jpg) and [the latest use of the duration](../chapters/eagle.md). In both alternatives X is in B's own book and Y in A’s.

**Keep the destinations fixed.** Consider all 31,102 verses. Only 2 Kings 6:17 sends directly to both Revelation 3:7 and Psalm 34:7. Among 29,913 adjacent pairs in a chapter, only Acts 12:10–11 adds a pair with both, excluding pairs that include the single hit. Allow either order. The same answer obtains. In [the paper at Acts 12:9](https://archive.org/download/treasuryofscript0000rato/treasuryofscript0000rato.pdf#page=696), under *he went*, the link to John 2:5 gives a prelude to these two. Compare [the similar reading from Cana](whence.md). Among 28,724 runs of three, only Acts 12:9–11 gives John 2:5, Revelation 3:7 and Psalm 34:7 successively. Keeping any two at the same spacing also identifies that position uniquely. All four file settings agree. These choices were known before the count.

**The disputed range.** There are nine direct links between list entries in each file with singles. Only Acts 12:10 → Revelation 3:7 touches a blue address. Expand ranges and there are 12 in TSK or 11 in OB, with **one** addition involving blue, Psalm 76:10 → Acts 12:10. Compare [W110 on the psalm](http://www.maydaymystery.org/mayday/texts/freaks107.html). Both files supply 12:3–19. The [historical entry](https://archive.org/download/treasuryofscript0000rato/treasuryofscript0000rato.pdf#page=396), middle column, *remainder*, only prints Acts 12:3 followed by *etc.* The extension to the gate is sensible, but the number **10** is absent.

## Taking away the worksheet

[Script](gatechecks.py) · [Results, both directions and one- and two-book requirements](gatechecks.tsv)

Now require a next verse to exist for both starts and take each pair once. This leaves **1,809** worksheet pairs and **432,991,438** in the whole Bible. Take the references shared by the two **following** verses. Require two different books there. Also require one shared verse on each **diagonal**, in two more books. Exclude the two source books from all four choices. These are six different books. Count a pair once if there is any way to choose them.

| Forward, all starts | Right column only | Also at least one diagonal | Both diagonals | Of those, one OT and one NT start |
|---|---:|---:|---:|---:|
| TSK single | 174,220 | 20,635 | 933 | 191 |
| OB single | 97,910 | 8,588 | 272 | 58 |
| TSK expand | 377,012 | 67,549 | 4,290 | 1,058 |
| OB expand | 384,947 | 70,271 | 4,770 | 1,148 |

Fix just **2 Kings 6:16**. There are 29,219 possible partners. Fix just **Acts 12:10**. There are 28,934. In all four settings the other member of our pair is the only solution to the six-book condition. Looking **backwards** with either fixed gives none, though 1,041 and 320 other pairs qualify in TSK and OB singles. With only **one** common book needed on the right, the unrestricted forward single counts rise to 3,812 and 1,320.

I indexed starts by each reference of the following verse. Only pairs with at least one shared reference can succeed. The script then checks whether distinct books can be assigned to the required positions. It tests that shortcut against every allocation of four books to three sets. With `--verify` it also checks the full counts on the sheet and for each fixed starting verse by a separate direct enumeration.

## Reversed addresses

[Script](gate_ends.py) · [Results and all matching endpoints](gate-ends.tsv)

Follow each diagonal target for one further direct reference. The two new verses must be from different books, but those books can have appeared already. The chapter and verse numbers must be unequal and swap places. Try all permissible choices of the diagonal targets.

| Forward | Any reversal | At least one end on the list | Both on list or in hints | One listed and one hint |
|---|---:|---:|---:|---:|
| TSK single | 555 | 16 | 1 | 1 |
| OB single | 132 | 4 | 1 | 1 |
| TSK expand | 3,291 | 202 | 1 | 1 |
| OB expand | 3,705 | 216 | 1 | 1 |

The last result is always **Jeremiah 5:21 and Revelation 21:5** from our original pair. No backward case reaches the last two columns. The endpoint condition is selective in its own right. There are 121 possible combinations of one worksheet address and one hint in different books. **Only one** reverses. Allow equal chapter and verse numbers, or count all 126 combinations, and there is no addition.

As a separate comparison, ignore how one gets to the two diagonal targets. Among pairs of verses in different books with one link to a listed verse and the other to a hint in a different book, **447 of 46,270** qualify for that reversal in TSK singles and **448 of 29,841** in OB singles. Of these 447 and 448 pairs, **27** in each have at least one of the intermediate verses already on the worksheet. None have both. Substituting a second listed location for the hint permits **two** reversed final pairs. They can be reached from 1,875 of 833,681 intermediate pairs in TSK singles and 983 of 495,127 in OB singles. [What is actually printed](gate-ends.md) helps distinguish the two.

## Sensitivity and reproduction

* Drop the few ranges that cross a book boundary with `--within-book`. The first table is identical. The expanded six-book totals become **4,286 and 4,769**, of which **3,290 and 3,705** admit reversals. The fixed starts have the same partners. The same reversed pair still reaches the last column.
* With `--same-chapter`, the first two hits in each singles file gain **one** competitor. In TSK it is Hebrews 9:11 with Romans 8:29. In OB it is Ephesians 1:7 with Romans 8:29. Their two targets are in different books but reuse a source book. Thus the stricter six-book results do not change. The final reversal with a listed passage and a hint still appears just once. The [route through Revelation](gate-paths.md) acquires a shortcut.
* The fourth script counts paths via distinct verses of Revelation starting elsewhere and ending one verse forward or back in the original chapter. It lists every case passing the six-verse word test, counts alternative routes separately and also counts distinct starts. It says nothing about a reader’s likelihood of choosing any one of them.

Run from the repository root with Python 3.10 or newer. Use the [two reference archives](treasury-methods.md) and, for the last step, the [Greek verse files](under.md#check-the-counts). The output goes to the terminal or a fresh file. The text counts and file checks go to standard error.

```sh
python3 -B comparative/gates.py TSK.zip > /tmp/gates.tsv
python3 -B comparative/gatechecks.py TSK.zip --verify > /tmp/gatechecks.tsv
python3 -B comparative/gate_ends.py TSK.zip > /tmp/gate-ends.tsv
python3 -B comparative/gate_paths.py TSK.zip grcsbl_vpl.zip grcbyz_vpl.zip > /tmp/gate-paths.tsv
```

Compare the four tables with [gates.tsv](gates.tsv), [gatechecks.tsv](gatechecks.tsv), [gate-ends.tsv](gate-ends.tsv) and [gate-paths.tsv](gate-paths.tsv). The optional sensitivity switches operate on one script at a time. The sample is highly selected. Editorial choices, repeatedly related verses and overlap between files defeat any reading of these counts as probabilities of authorship or intent.
