# What survives a second reading?

The original [scores](results.md) and [ledger](observations.tsv) stay as recorded at [f3a3be5](https://github.com/jonathanmiddleton/mayday/commit/f3a3be5d79a48e5ade45736b76858e66dbc51d74). After opening other work I compared my marks with the [cast](../evidence/cast.tsv), [four names](../evidence/four.csv), machine readings of the pages and the scans themselves. These comparisons can find errors. The other tables use different definitions and the machine misses words on the edges.

## Corrections

| Page | Change to the [specified labels](first-reading.md) | Reason to inspect the original |
|---|---|---|
| [45.1](http://www.maydaymystery.org/mayday/offsite/93-dec1.gif) | Remove M | I assigned Kurtz in error. In the three columns below the Winter Tour box, **Peh** and **Segol** both say Kitchener Pasha. I find no Kurtz. |
| [48.1](http://www.maydaymystery.org/mayday/offsite/95-may1.gif) | Add P | I missed “standard Pig prefixes” beside the long number under the music. See also the compound in the right margin of [29.1](http://www.maydaymystery.org/mayday/offsite/90-may1.gif), item 11. |
| [76.1](http://www.maydaymystery.org/mayday/offsite/05-april29.jpg) | Remove F under the strict spelling rule | The lower left corner prints CROMWEL. The referent is plain. Keeping the name as a spelling variant gives exactly the same results on the original comparison. |
| [104.1](http://www.maydaymystery.org/mayday/offsite/18-may1.jpg) | Remove H and L | Compare the paragraph in [102.1](http://www.maydaymystery.org/mayday/offsite/17-may1_002.jpg). The twelve words from Room through will, counting Un-reconstructed as one, recur verbatim across the sentence break. The rooms themselves have different names. |

Only [50.1](http://www.maydaymystery.org/mayday/offsite/96-may1.gif) changes its registered pair of scores. With all terms the seasonal prediction goes from 1/2 to 9/16 against 1/14. Without FAHB it goes from 5/12 to 1/2 against 1/11. This brings the overall differences to **+.171** and **+.117**. The win counts, late results and both failed predictions of purpose stand. This is a second reading by the same person. Unreadable words and shorter pieces of reused language remain problems.

## Could the contrast be too easy?

Yes. The original rival always took the immediately preceding installment. What if we use the second or third preceding installment? What if we just guess the most frequent words, as many as the average earlier notice contains? For that rule take the indicated pool of earlier main notices, remove the four exposed IDs, round the mean count to the nearest integer (half up) and average over all ways to resolve a tie at the cutoff. Recalculate from scratch for each arrival and each dictionary.

These are **post-test comparisons**. Each cell is the last comparable occasion's mean similarity advantage over the indicated guess. Positive favors that occasion. Use the same eligible arrivals as before, dropping an arrival if the extra comparison would introduce an exposed source or empty union.

| Other guess | All 18 terms, both groups | 14 terms, both | 18 terms, 2024–26 | 14 terms, 2024–26 |
|---|---:|---:|---:|---:|
| Previous notice, corrected | +.171 | +.117 | +.062 | +.010 |
| Two notices back | +.021 | −.008 | +.048 | −.008 |
| Three notices back | +.091 | +.069 | .000 | .000 |
| Frequent in last ten | +.079 | +.044 | −.039 | **−.080** |
| Frequent in all earlier | +.116 | +.056 | +.028 | −.070 |
| Frequent on that occasion | +.035 | +.038 | −.028 | −.011 |

Three notices back has 20 cases overall. The other rows have 21. Each late column has nine.

* **Calendar and spacing are entangled.** In six of the earlier twelve cases, the previous comparable occasion *is* two notices back. In every late case it is three notices back. A late run of spring, June and December gives no leverage for telling those two rules apart. A convincing new test would need an extra or missing installment.
* **A stable vocabulary can do well enough.** In the last nine, without the four names, confession, hotel and Breitenfeld, copying the previous comparable occasion scores .141 on average. Using only recent frequencies scores .221. Even choosing among tied words separately each time to favor the occasion leaves it behind by .017. With all 18 labels the corresponding range crosses zero. These bounds explore arbitrary tie breaking, with no sampling claim.
* **Size matters.** Requiring at least two marked terms on the target and on each of its two original predictors leaves 16 cases and a lead of .131. Making the same demand with the smaller dictionary leaves 13 cases at .069. A short unmarked predecessor is an easy opponent. Across all four scorable Junes without the anchors there is **one loss and three ties**.

The reserved observations support a recurring calendar vocabulary. They offer little reason to predict the next substantive instructions by copying one earlier issue. That limits how much one can infer from the seasonal win about the work's purpose.

Run `python3 comparative/recheck.py` from the repository root using Python 3.10 or later. The [script](recheck.py) reads the same input as [score.py](score.py) and applies the four changes in memory. It prints each changed score, all three subsets, repeated source IDs, bounds for ties, omissions one at a time and the results by occasion.
