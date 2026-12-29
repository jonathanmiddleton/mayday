# Counting turns and checking their dates

Read [the two examples](choir.md) first. There are three stages of selection. Keeping them separate matters more than any one count.

1. In [the earlier study](triangle.md) I already knew the June 2025 names, their corner at Ireton, the 2000 triangle and the 3 × 4 distances. The same choices turned up the **other** packet, May 2023.
2. When I [wrote down the date test](https://github.com/jonathanmiddleton/mayday/blob/f554236e7330f0b31bdfa28c38283211ac7d8644/comparative/choir-plan.md) I had already seen the Choir, the Team and May 1989. I specified how to check all the alternatives. The test concerned a starting square, an ending square and a date. It did **not** require a named corner.
3. Requiring the corner, the order of the three names, and the left-right reflection across the middle column came **after** the counts. The last two properties look good. All of this work followed the [original held-out test](results.md). It adds no wins to those scores.

## One name or two

Use the [25 action labels and their locations](triangle.py), including repeated names, and [all nine identifiable earlier notices](omega_pairs.py) named by date in the [2004 grid](http://www.maydaymystery.org/mayday/texts/04_may1.pdf). There is no 1972 artifact to check. Numbers refer to notices, positions count from the upper left, both starting at one. The [action list](https://github.com/jonathanmiddleton/mayday/blob/d3a3a8e9bfdc361972adf30e1ebf12fe568e8a2a/evidence/cast.tsv) is the one used before finding the two cases.

From a name try every signed combination of three rows and four columns, and of four rows and three columns. If one endpoint has a date, look at the other endpoint with the two distances exchanged, holding the directions fixed. If it has a **different** name, the old notice identified by the date must feature both in action. Count once for each earlier notice and **ordered** pair even if more than one placement works. The simpler test counts just the starting label and earlier notice. “Possible” counts available trials before checking the cast of the old page.

| Distances 3 and 4 | Possible | Hits | Equal | Higher | Best other distances and hits |
|---|---:|---:|---:|---:|---|
| Both names, groups allowed | 11 | 4 | 31,680 | 4,320 | 1 × 5 and 2 × 4, both 5 |
| Both names, people alone | 4 | 1 | 80,640 | 0 | 1 × 5, 2 |
| Start alone, groups allowed | 19 | 11 | 24,826 | 17,208 | 2 × 4, 14 |
| Start alone, people alone | 11 | 4 | 97,440 | 134,280 | 2 × 4, 10 |

“Equal” and “Higher” count reassignments of the dates to the **same** sets of positions. Each date and all its repetitions travel as one unit. The 362,880 assignments include the actual one. For example the first row has 36,000 as good or better. These are comparisons with permuted labels, **not** probabilities that a writer did something by accident. Some years have many more players than others, and the number of times a date is cited may itself reflect its importance.

* Of the four two-name hits one is the Choir to the Team via [25.1](http://www.maydaymystery.org/mayday/offsite/89-may1.gif), and one is Geddes to Chemnitz via [69.1](http://www.maydaymystery.org/mayday/offsite/03-may1.jpg). The third substitutes the Loyal Order in **the same square** for Geddes. The fourth takes the Team to the Choir via the **other half of the merged box**, also pointing to [69.1](http://www.maydaymystery.org/mayday/offsite/03-may1.jpg). All eleven one-name hits and their coordinates are in [the short list](choir-cases.tsv).
* I used both halves of the merged box as in [the earlier check](omega-count.md). Only the right half has date ink. In the PDF, **5/1/03** starts at x = 218.74 and ends at 251.43 points, within column two (171.4 to 276.8). Drop the left half and the count is **3 of 10**, with 59,040 assignments as good or better. Drop both and it is **1 of 8**, with 176,400 as good or better.
* Both moves require two different positive lengths no greater than six. This gives 15 shapes. A single move can have a longer leg up to eleven provided the other fits across the page, giving 45. The [full comparison](choir.tsv) includes ties. Scale matters. The page gives an actual 3 × 4 triangle in neither inches nor points.

## Add a third name at the turn

The additional [enumeration](mirror.tsv) keeps **both directions**, even failures and moves that end off the grid. The endpoints and corner must have different labels, and all three must occur in the same later notice. For each shape and notice I ask whether **any** route works. In the ordered column I read along two sides, starting at the first label, turning at the second and ending at the third. The positions in the existing cast list serve as a reproducible approximation of first occurrence. I checked the two proposed readings on the images.

| Leg lengths | Later notices with a turn | With a date whose cast includes both endpoints | Also in order | Also has the corner name on the earlier page |
|---|---:|---:|---:|---:|
| 1 and 2 | 3 | 1 | 0 | 0 |
| 1 and 4 | 10 | 2 | 0 | 0 |
| 1 and 5 | 8 | 4 | 3 | 0 |
| 2 and 4 | 5 | 4 | 3 | 2 |
| **3 and 4** | **2** | **2** | **2** | **1** |
| 3 and 5 | 3 | 1 | 1 | 1 |
| Other nine shapes | 34 occurrences across shapes | 0 | 0 | 0 |

Among the successful alternatives, [86.1](http://www.maydaymystery.org/mayday/offsite/09-may1.jpg), [100.1](http://www.maydaymystery.org/mayday/offsite/16-apr30.jpg) and [120.1](http://www.maydaymystery.org/mayday/offsite/mayday12022023/001.jpg)–[120.3](http://www.maydaymystery.org/mayday/offsite/mayday12022023/003.jpg) put the Loyal Order before the Little Orphan Children and then Geddes. This meets the 1 × 5 test and uses the May 2003 date at Β₂. For 2 × 4, [78.1](http://www.maydaymystery.org/mayday/offsite/05-Dec7.jpg) puts Team, Orphanage and Alberich in order for May 2003. [76.1](http://www.maydaymystery.org/mayday/offsite/05-april29.jpg) has the Children, Captain Morgan and Winthrop, and [118.1](http://www.maydaymystery.org/mayday/offsite/mayday2023/001.PNG) the Children, Chemnitz and Winthrop. Both lead to [36.1](http://www.maydaymystery.org/mayday/offsite/91-may1.gif), **which also has the middle name** in each case. This beats 3 × 4 by that stricter rule. [124.2](http://www.maydaymystery.org/mayday/offsite/mayday05012025/002.JPG)–[124.4](http://www.maydaymystery.org/mayday/offsite/mayday05012025/004.JPG) gives the Orphanage, Melanchthon and Winthrop in order for 3 × 5, again with all three in [36.1](http://www.maydaymystery.org/mayday/offsite/91-may1.gif). The alternate dates are real results of the same search.

## What is unusual about the pair?

Count each shape and unordered pair of **different** later notices once, using the transcription order. Across all shapes there are 40 such pairs with turns of the same dimensions. Seven have two distinct earlier dates at the exchanged positions. Three have the two endpoint names active in the corresponding earlier issue each time. They are the **2 × 4** pairs 76 with 78 and 78 with 118, and the **3 × 4** pair 118 with 125.

Now require the same up or down direction and reflect the three positions about column four, allowing **any** translation in rows. Even **before checking the dates**, there are only two pairs of turns.

* With 2 × 4, follow [78.1](http://www.maydaymystery.org/mayday/offsite/05-Dec7.jpg) from the Team (5,5) left four to the Orphanage (5,1) and down two to Alberich (7,1). In [118.1](http://www.maydaymystery.org/mayday/offsite/mayday2023/001.PNG)–[118.5](http://www.maydaymystery.org/mayday/offsite/mayday2023/005.PNG) follow Chemnitz (7,3) right four to Winthrop (7,7) and down two to Morgan (9,7). The dates would have to be at (9,3) and (11,5). The first does give **May 2003**. The second has a drawing labeled with four alphas. No date.
* With 3 × 4, both dates work as [illustrated](choir.svg). Of the nine target casts **only May 2003** has Geddes and Chemnitz. Of the two with both groups, one is again May 2003. This forces **May 1989** into the only remaining position. Therefore exactly **7! = 5,040** permutations still work. Drop the ordering condition and there are **10,080**. The whole test reduces to one or two placement conditions because the selection of turns and dated squares has already done almost all the work.

In particular, the second exercise is not an independent confirmation of the first one. The same cells, the same words and the same two dates do the work twice.

## When a historical action counts

Of four choices of the two Choir and two Team placements, only one makes the right angle at Bradwardine. The Geddes trio has no placement choice. For all ten label triples possible in 3 × 4 the script lists the result of taking **all** cast columns. Two new notices have the Choir set. One is [58.1](http://www.maydaymystery.org/mayday/offsite/00-may1.jpg), where all three names appear in a roster. The other is [74.1](http://www.maydaymystery.org/mayday/offsite/04-dec1.jpg), where Bradwardine is assigned an earlier conversation.

Moving just that conversation into the action list between the Children and Ridley in [74.1](http://www.maydaymystery.org/mayday/offsite/04-dec1.jpg) changes the 3 × 4 count to **three** later notices with a turn. All three can reach a date matching both endpoints in order, if both halves of the wide box count. The reversal in [74.1](http://www.maydaymystery.org/mayday/offsite/04-dec1.jpg) and [118.1](http://www.maydaymystery.org/mayday/offsite/mayday2023/001.PNG)–[118.2](http://www.maydaymystery.org/mayday/offsite/mayday2023/002.PNG) starts at opposite ends of the very same arm. It adds a fourth pair of the same dimensions with two corresponding dates. It adds **no** left-right mirror pair. The **other** order of reading the 2004 names Orphanage, Bradwardine, Choir also gives a 1 × 4 route to the circled 7 date **5/1/89**.

## Reproduce

These checks use Python 3.10+ and PyMuPDF. From the repository root, compare the saved tables with the resulting files. Substitute the [Hance newspaper PDF](http://www.maydaymystery.org/mayday/texts/04_may1.pdf) for the optional last argument. The grid coordinates are in [triangle.py](triangle.py), including both occurrences of each group.

```sh
python3 -B comparative/choir.py --counts /tmp/choir.tsv --cases /tmp/choir-cases.tsv --svg /tmp/choir.svg --pdf /path/to/04_may1.pdf
python3 -B comparative/mirror.py --out /tmp/mirror.tsv
```

[First program](choir.py) · [Further comparison](mirror.py) · [Dated placements](omega_pairs.py) · [Direct page citations and competing explanation](diagonal.md)
