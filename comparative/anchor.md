# What the four anchors recall

Read the bottoms of two consecutive notices. At [70.1](http://www.maydaymystery.org/mayday/offsite/03-dec3.jpg), December 2003, Jeremy must wait no longer. At [71.1](http://www.maydaymystery.org/mayday/offsite/04-may1.jpg), April 2004, Matthias must honor the oath. Each instruction follows **the same five cards**, right down to their suits. In the body of the first Ireton is to supply an itinerary. In the second he has the [order to triangulate](triangle.md).

There is a way of reading both commands together using the passage assigned to Ireton, **Acts 27:29**. It works in a particular reference book. I have no evidence the writer opened that book when preparing either ad.

## Two routes from one verse

Take the [old printed *Treasury of Scripture Knowledge*, Acts 27:29, right column](https://archive.org/download/treasuryofscript0000rato/treasuryofscript0000rato.pdf#page=709). One circumstance is the casting of four anchors. Another is the wish for daylight. The editors give a cross-reference for each.

| Start from the ship | Where the editors send you | One verse earlier |
|---|---|---|
| Waiting for day | [Psalm 130:6](https://biblehub.com/kjv/psalms/130.htm), waiting more eagerly than the watch for morning | Psalm 130:5, waiting in hope. The [reference under *and in his*](https://archive.org/download/treasuryofscript0000rato/treasuryofscript0000rato.pdf#page=414) sends you to **Hebrews 6:18**. |
| Anchors | [Hebrews 6:19](https://biblehub.com/kjv/hebrews/6.htm), hope as an anchor | **Hebrews 6:18**, confidence in the promise and oath just described in verses 16–17. [Check all four verses together](https://archive.org/download/treasuryofscript0000rato/treasuryofscript0000rato.pdf#page=764). |

Both destinations also give **Acts 27:29** in return. The Hebrew over the surgeon’s report in December is the start of **the same Psalm**, verse 1. [mbs, August 16, 2004](https://web.archive.org/web/20041205090730id_/http://www.maydaymystery.org:80/mayday/texts/03-dec3.html), identified it **after** the second ad appeared. December does not print verses 5–6. In the grid Ο explicitly names Psalm 107:29–30. Those verses too are in the [same printed page of the *Treasury*](https://archive.org/download/treasuryofscript0000rato/treasuryofscript0000rato.pdf#page=709), this time under the escape of the company at Acts 27:44.

An easier route goes by the bottom line. It gives [Exodus 17:16](https://biblehub.com/exodus/17-16.htm). [sjwk and M., December 4, 2003](https://web.archive.org/web/20040202202851id_/http://www.maydaymystery.org:80/mayday/texts/03-dec3.html), already had the King James reading in which the Lord has **sworn**. The [Hebrew](https://biblehub.com/text/exodus/17-16.htm) actually mentions a **hand** and the throne. One can reach either the oath or the hand of cards by translation choices. It is an oath about continued war with Amalek, not an undertaking by Matthias. [Piggott’s suggestion of Saul](../prior/by-notice/070.md#q-social-saul) has an interesting independent return. The [Nestle–Aland margin at Hebrews 6:18](https://archive.org/download/nestle-aland/page/n342.jpg) points to 1 Samuel 15:29 in the account of Saul and Amalek. But that edition gives **no corresponding route** from [Acts 27:29](https://archive.org/download/nestle-aland/page/n259.jpg) or at Hebrews 6:19. For the *Treasury* as a reader’s choice compare [D. Thomasson, October 7, 2006](http://www.maydaymystery.org/mayday/texts/99-may1.html), on a different verse.

## How special is the second pair?

I knew these links before [specifying the checks](anchor-plan.md). In the [two digital collections](treasury-methods.md) with ranges expanded, seven of 31,102 verses refer out to both chapters. Two point to both exact verses, **Psalm 119:147** and **Acts 27:29**. Only Acts also gets both references back. Drop ranges and only Acts points to both. The two collections share source material.

Fix any source and pick two of its destinations with three different biblical books involved. Does the verse before the first point to the verse before the second? Keep both orders. These are the counts **when both destinations must also point back to the source**.

| Collection | Ranges | Sources passing / eligible sources | Ordered pairs passing / eligible pairs |
|---|---|---:|---:|
| CrossWire | Single verses only | 886 / 10,293 | 1,445 / 186,806 |
| OpenBible | Single verses only | 335 / 8,109 | 466 / 116,270 |
| CrossWire | Expanded | 2,402 / 13,661 | 4,647 / 338,188 |
| OpenBible | Expanded | 2,734 / 14,423 | 5,699 / 391,634 |

At Acts 27:29 the only success is Psalm first and Hebrews second with both steps backwards. That holds even allowing purely outgoing links. In both single-verse collections Acts 27:**34** and **35** also produce a successful pattern with other destinations. Expand ranges and **14** and **18** join them. Across all books with CrossWire single verses, changing the two steps from back/back to back/forward, forward/back and forward/forward gives 679, 567 and 939 passing sources. Remove the need to point back to the source and the first count rises to **6,932 of 24,303**.

I give more weight to the already printed Psalm and the repeated name than to the shape of a group of cross-references. The practical gain is that a reader encountering four anchors can recover an entire paragraph about **waiting, the oath and hope**. The reference book makes that a reasonable connection. It leaves room for the plain military reading of the closing order.

[Full results](anchor.tsv) include movements in both directions, dropping returns, the same-chapter restriction on ranges and both exact targets separately. Use [the public inputs and attribution](treasury-methods.md#reproduce) and run [the script](anchor.py) with `python3 -B comparative/anchor.py /path/to/TSK.zip`. Steps stay within chapters. Sources need at least two eligible destinations in different books for the pair comparison.
