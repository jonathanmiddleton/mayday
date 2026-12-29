# Two pages of Romans behind the cross

On [May 1, 1996](http://www.maydaymystery.org/mayday/offsite/96-may1.gif) the important letters are almost the color of the paper. **The upper left is Romans 4–5 in Church Slavonic. The lower right is Romans 8 in Tibetan.** Read across the cross and the two pages are talking to each other. Follow the same verses forward two years and some of them are now on the right in a third language.

[Andy B.](http://www.maydaymystery.org/mayday/texts/96-may1.html) spotted a possible Bible and recognized the Tibetan in 2007. The [middle-period review](../prior/middle-notes.md#the-church-slavonic-page-behind-luther-is-romans-45) identified both passages, the precise printing at upper left and the links between specific verses. This chapter adds tests against two entire books and the limits of a check within the photograph.

## Above the horizontal arm

Look just left of Cromwell’s head and a little above it. The faint lines come from **Romans 4:17**, in a setting preserved on [printed page 1498 of the 1900 St Petersburg Synodal Bible](https://upload.wikimedia.org/wikipedia/commons/c/c6/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D1%8F_1900.pdf#page=1504). That page starts with [4:6](https://only.bible/en/bible/elizabeth/rom-4/#rom-4-6) on David and ends with 5:5. The opening lines of [4:11](https://only.bible/en/bible/elizabeth/rom-4/#rom-4-11) include печать, *seal*, in a discussion of a sign of faith. The conspicuous mark at the very center of the ad is itself a [seal](prothesis.md). The two kinds of seal are different.

The reviewer used the locations of **4:6 and 4:11** to establish the position and scale of the page. I kept the resulting transformation fixed and checked three other locations. In each I compared the light and dark pattern in the ad with the corresponding patch in every page of Romans and 1 Corinthians in this volume. Higher correlation means closer agreement.

| Part of the ad | Passage | Predicted position on PDF 1504 | Best other page at that position | Best other page even after shifting |
| --- | --- | ---: | ---: | ---: |
| Left of Luther, just above the crossbar | 4:17 | **.366** | .153 | .236 |
| Below the words of Augustine | 4:23–24 | **.362** | .092 | .139 |
| Beside the upper minus sign | 5:1 | **.451** | .147 | .229 |

Each of the 33 alternatives got **1,681 tries per patch**, up to 20 pixels each way on both axes. The chosen page beats all those attempts without moving. Allowed the same freedom, its best shifts are zero across and one or two pixels down in all three regions. The conclusion concerns the layout, including the breaks between lines. A reprint could preserve that layout. These three pieces all come from the same physical region of the advertisement, so these are checks on a single identification.

[The 102 comparisons](../evidence/romans.csv) · [Code and coordinates](../scripts/check_romans.py). Run `python scripts/check_romans.py --out my-check.csv` at the repository root. The first run downloads the full volume unless given a local copy with `--book`.

## The strip under the Geneva coordinates

Above Calvin and to the right there is a box containing **Glory never guesses**. [Eri identified the title](http://www.maydaymystery.org/mayday/texts/96-may1.html). The type just visible **under** the box belongs to [Romans 8:28–29 in the Tibetan Old Version](https://www.heshallcome.com/cn/wp-content/uploads/sites/3/2025/05/T-OV.pdf#page=1882). Here is the check that changed our reading.

* Both **22** and **28** end with the same Tibetan syllables for *we know*. That ending alone cannot locate a line. The first proposed reading put the number **22** at y 955. That would require fitting about 233 syllables into the space before 31, roughly eleven lines even if the gap above 31 were available. The next numbered interval has 16 syllables in about a line and a half.
* Read the number as **༢༩**, then look at the lower vowel in སྤུན་, *spun*, immediately **after** the number. Those are the brothers in verse 29. The next line concerns foreknowledge. The word for glorification in **30** comes later still, in the region of the box about black holes. The ink gives no grounds for claiming that Patchen's *Glory* sits directly over its translation.
* Two researchers converged on 29 after the [comparative researcher challenged the spacing and checked the partly covered text](../comparative/glory.md). Compare the [reviewer’s transcriptions](../prior/middle-notes.md#the-tibetan-page-behind-calvin-is-romans-8). The original typesetting remains unidentified.

The [script](../scripts/check_romans.py) checks the repeated words in both directions at three amounts of blur. The word for God in 27 and 31 gives the strongest match in both directions every time, excluding the patch itself. The last words of 26 match the end of 30 best, but the reverse search ranks the end of 26 **second**. Similar letter groups recur. The combined evidence from phrasing, spacing and sequence carries more weight than either match alone.

## What makes the pairing interesting

Look at [every New Testament occurrence of the verb ζωοποιέω](https://biblehub.com/greek/2227.htm), *give life*. In Romans there are **two**. Both fall in identifiable sections of the ad. Two nearby comparisons work in both directions in the margins of an independent Greek edition.

| Upper left | Lower right | Check |
| --- | --- | --- |
| [4:17](https://biblehub.com/text/romans/4-17.htm) | [8:11](https://biblehub.com/text/romans/8-11.htm) | The same Greek verb. God gives life to the dead and through the Spirit will give life to mortal bodies. |
| [4:24](https://archive.org/download/nestle-aland/page/n265.jpg) | [8:11](https://archive.org/download/nestle-aland/page/n268.jpg) | Raising Jesus. The margins on pp. 416 and 422 refer to each other. |
| [4:25](https://archive.org/download/nestle-aland/page/n265.jpg) | [8:32](https://archive.org/download/nestle-aland/page/n269.jpg) | Handing Jesus over. The margins on pp. 416 and 424 refer to each other. |

These are connections in the underlying texts. The publisher of the Slavonic Bible supplies different references. We have no evidence of the compiler's copy of the Greek edition.

The most economical explanation for including Romans in the first place is **printed at the bottom of the ad**. The occasion is the 466th anniversary of the Augsburg Confession. Its [article on justification, §3](https://bookofconcord.org/augsburg-confession/of-justification/) appeals to Romans 3 and 4. Its [defense, §§76–77](https://bookofconcord.org/defense/of-justification/) follows the clipping to David's psalm. And [the 500th anniversary of the Reformation](http://www.maydaymystery.org/mayday/offsite/17-oct25.jpg) makes Romans **5:1**, the last of the three measured patches, its motto.

There is direct evidence that the other passage matters to the writer. [In 2000](http://www.maydaymystery.org/mayday/texts/freaks111.html) the text actually points to **Romans 8:29** to explain [who is on the bus](call.md). Read the [2001 reply](http://www.maydaymystery.org/mayday/texts/freaks129.html) as well. And compare [the inscription on Riemann’s stone](projection.md), verse **28**, to the [date above the strip](../comparative/glory.md).

## The same passage changes sides

In [May 1998](http://www.maydaymystery.org/mayday/offsite/98-may1.gif) look at the faint column between Cromwell and Gustavus. [Eri recognized the script and suggested Mon. AE Taylor identified Burmese](http://www.maydaymystery.org/mayday/texts/98-may1.html) and recovered several subjects in 2021, including Abraham. Our [middle-period reviewer](../prior/middle-notes.md#may-1-1998--the-eastern-edge) placed the surviving text **from inside 4:9 to the start of 4:18**, entirely within that 1900 page. Here are three places to verify it against the [Judson version](https://ebible.org/myajvb/ROM04.htm).

| Where to look | Visible part | What the verse concerns |
| --- | --- | --- |
| Immediately above Augustine | ဤလောကကို in [4:13](https://ebible.org/myajvb/ROM04.htm#V13) | The promise of inheriting the world |
| Below the quotation from 1 Kings, before Hamlet | ငါသည် သင့်ကို လူမျိုး and သေလွန်သော in [4:17](https://ebible.org/myajvb/ROM04.htm#V17) | Abraham becoming father of nations and God giving life to the dead |
| Alongside the bottom of Hamlet’s box | သင်၏အမျိုးအနွယ် in [4:18](https://ebible.org/myajvb/ROM04.htm#V18) | His descendants |

**Three things move together.** The upper left in 1996 included the Colorado time service, Augustine's words about love and dread across the top, and this passage about Abraham. In 1998 all three are at the eastern edge. They now accompany an announcement that a family will be destroyed. That is the very edge the writer asks Hance to study in [the invitation](http://www.maydaymystery.org/mayday/texts/hance2.html). Read [the two doorways](threshold.md) for what happens when the new quotation is read alongside the old one.
