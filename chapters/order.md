# The past can be drawn twice

The [March 10, 1993 ad](http://www.maydaymystery.org/mayday/offsite/93-mar10.gif) puts a small diagram of four horizontal lines between the words *past* and *future*. The [May ad](http://www.maydaymystery.org/mayday/offsite/93-may1.gif) puts a vertical tree at the bottom of the page. They show exactly the same seven events in exactly the same **partial order**. A person reading the paper in order can watch one diagram turn into the other.

![Two views of the seven events in 1993, with the redundant links in red, compared to the seven dates of December 2015](../figures/order.svg)

### How to check it

In [Friedemann Mattern's paper, figures 4 and 5](https://pages.cs.wisc.edu/~remzi/Classes/739/Papers/mattern89.pdf#page=13), each horizontal row is one process. It has its own sequence of events. A message must be sent before it can be received. Those rules establish some pairs in order, while leaving others open. The figures above shorten e11 to 11 and so on. Filled circles are the events on the past side of the cut in March. The same three, **11, 41 and 42**, are in the bubble in May.

* In March, 11 comes before 42 by a direct arrow, and also by 11 → 41 → 42. The arrow to 42 can be omitted in a picture of the order.
* Similarly the first row tells us 11 precedes 12. The path 11 → 41 → 31 → 12 already establishes that. Leave out the horizontal connection too.
* Draw the remaining seven links going up. This gives May. All 16 ordered pairs survive, and the same 11 possible sequences of the seven events remain. Try putting 12 before 21, then 21 before 12. Both work. Try putting 31 before 41. It fails.

This goes a step beyond matching the illustrations. A copy of the paper actually **impedes** the check. In the [exact ETH figures file captured on June 14, 2001](https://web.archive.org/web/20010614012126id_/http://www.inf.ethz.ch/vs/publ/papers/VirtTimeGlobStates.figs.pdf), figure 5 labels **three** dots e21. Its loop even leaves the bottom dot outside. The ad labels the bottom dot e11, the upper left e12, and includes the bottom dot in the past. March and the paper's figure 4 vindicate all three changes. We cannot tell whether the advertiser used a better printing, redrew it or had a different intermediate source.

Credit belongs to [dave on May 15 and 29, and mikey on May 23, 2001](https://web.archive.org/web/20010718103827id_/http://www.maydaymystery.org/mayday/texts/93-may1.html), [Bob on October 15](http://www.maydaymystery.org/mayday/texts/93-mar10.html) and [November 6](http://www.maydaymystery.org/mayday/texts/93-may1.html). The correspondence gives a rare check that the writers cared. A [message preserved by May 2002](https://web.archive.org/web/20020510182753id_/http://www.maydaymystery.org/mayday/texts/freaks124.html) praises the person who found the Swiss diagrams and, in the same paragraph, urges attention to mistakes and Blake. The [third ad of 1993](http://www.maydaymystery.org/mayday/offsite/93-dec1.gif) puts error and expulsion in God's design.

[The manual's Mattern panel, s1-44](https://mayday-manual.tfcastro.chatgpt.site/editorial-models.js) already identifies the two repeated labels, the unique one-event repair of the past and the eleven possible sequences. It goes further. Only one of the 55 pairs of sequences agrees on *exactly* the required comparisons. The panel's date is uncertain. The 2001 [archived illustration](https://web.archive.org/web/20010614012126id_/http://www.inf.ethz.ch/vs/publ/papers/VirtTimeGlobStates.figs.pdf) dates the faulty labels independently.

An unusual use of this diagram now has some independent support. [A correspondent singled out Dave's find](room.md) and, in a follow-up, approved another reader's suggestion of a virtual meeting. One of Mattern's own examples is how to count a population consistently. The relationship of his paper to the guests in the other part of the ad remains an inference.

### Who is in the past?

In the two large May triangles six corners explicitly pair letters with events. Use the list below Cantor, at top left.

| Process | First event | Second event |
| --- | --- | --- |
| 1 | 11, A, **Matthias Flacius** | 12, B, Owsley |
| 2 | 21, C, Winthrop | 22, D, Gerhard |
| 3 | 31, E, Farragut | None drawn |
| 4 | 41, F, **Schrödinger** | 42, **unassigned** |

The two bold names are in the past. **The third past event has no explicit name.** G, Bradwardine, is the next letter, as mikey suggested for the slot. But G also has three stars like the other starred letters I, J and K. The triangles could simply have room for six corners. The diagram leaves open whether a past event describes a person's status, a completed job, or an earlier appearance. It cannot sort people by year of death. Winthrop, in the future here, died centuries before Schrödinger.

## The second diagram of the cast

The two large triangles are linked to the globe **between** them. Read their corners A, B, C on the left and D, E, F on the right. Those are exactly the top two bands of the globe. Bob noticed I and J missing. There is a geometric reason there are only twelve places.

![The globe drawn as an icosahedron, with names grouped by horizontal circle](../figures/icosahedron.svg)

Trace just the heavy lines, including dashed ones. Five meet at each vertex. There are 30 edges, enclosing 20 triangular faces. I checked that all 30 edges of the [regular icosahedron](https://mathworld.wolfram.com/RegularIcosahedron.html) can be put in one-to-one correspondence with them. The thin lines across the interior help mark additional triangles in parallel planes. D, E, F form one. G, H, K form the other. These two are **sections through the solid**. Only ABC and LMN are faces. Viewed straight down through ABC, each of the four sets is an equilateral triangle. The drawing is approximate, with a root mean square displacement of about ten pixels in a circle about 313 pixels across when fitted to a regular model.

This gives a second way to check membership. A person on the front has an opposite on the back. The six pairs are AM, BN, CL, DG, EH and FK. For instance, the only vertex three steps away from Schrödinger (F) is Melanchthon (K). There is no need to add a thirteenth or fourteenth vertex. **Why Chemnitz and Morgan** are left off the globe specifically remains open. The four circles supply another arrangement of the cast into four layers. No words on the page compel us to call those the four levels.

[All the letters, neighbors and opposites](../evidence/icosahedron.csv) · [Build the solid and check its faces](../scripts/check_icosahedron.py) · [Draw the rings](../scripts/figure_icosahedron.py)

## The triangle that should not be there

[Hyacinth](https://www.maydaymystery.com/index.php?title=12/2/15&oldid=167) suggested the mathematician Helmut Hasse among other candidates. The [*May Day Mystery* manual, s1-99](https://mayday-manual.tfcastro.chatgpt.site/data/archive-reading.json) calls for a check of the covering relations. We can do that without knowing what the relation means to the people in the story.

The [November project](https://github.com/siddhanttiwary25-eng/may-day-mystery/blob/8f66a0bfe4b4484ffaf535a0a51a79015e5e18e1/findings/KEYSTONE_1989.md#L109) already calls the picture a partial order, and [decision 539 of the *May Day Mystery* manual](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-005.json) distinguishes it from the 1993 drawings by the different numbers of possible sequences. I use those counts below and test how much the two drawings have in common with other orders of the same size.

The word in brackets on [December 2, 2015](http://www.maydaymystery.org/mayday/offsite/15-dec2.jpg) has a technical reading that can be tested. A [Hasse diagram](https://web.stanford.edu/class/archive/cs/cs103/cs103.1184/notes/Mathematical%20Foundations%20of%20Computing.pdf#page=284) is just the kind of drawing that the May 1993 cut produced. It shows only the relations you need to reconstruct the whole order. It cannot contain a triangle. Any orientation of those three edges either goes in a circle or repeats a relation.

Read upwards. One link alone can be removed without losing any comparison. It runs directly from **May 1, 2004** to **June 19, 2013**. The path through **June 25, 2014** already does the job. The middle date is the only one fully underlined, and the point at its lower left is the only one written with four year digits, two of them underlined. The dates make the distinction between order and calendar especially clear. The path goes forward ten years and back one.

There are two checks against overinterpretation.

1. The six outer points by themselves have the familiar arrangement of the divisors of 12, with 1, 2, 4 up the left and 3, 6, 12 up the right. This is a description of the shape. There is no need to assign those numbers to the ads. The seventh point subdivides one link and the drawing supplies an extra stroke.
2. Both March 1993 and December 2015 have seven points, nine direct links and 16 ordered pairs. They are **different orders**. March permits 11 sequences, December nine. March has two possible final events. December has only May 1989. Transferring the names from one drawing to the other has no unique justification.

The following [spring's page](http://www.maydaymystery.org/mayday/offsite/16-apr30.jpg) refers to the December sheet at level II in connection with a hyperspace and Riemannian space. The writers may have wanted a graph with a deliberate extra path, or may simply have drawn a loose version of a Hasse diagram. There is a firm result either way. The triangle gives a reason to read three of the notices together. [May 2004](http://www.maydaymystery.org/mayday/offsite/04-may1.jpg) opens with a work that death cannot diminish. [June 2013](http://www.maydaymystery.org/mayday/offsite/13-jun19.jpg) has Kurtz attend by way of a burial ground. [June 2014](http://www.maydaymystery.org/mayday/offsite/14_june25.jpg) marks the next anniversary of the same confession.

### Can one recover a pair of readings?

There really is only **one pair of ways through each of the two orders** if the two readings have to agree on exactly what the diagram requires. This is the [manual's Mattern test](https://mayday-manual.tfcastro.chatgpt.site/editorial-models.js) applied to the later page too. Think of two people each putting the events on a timeline. Where the drawing leaves the order open, they have to disagree.

| Page | One reader | The other reader | Pairs tested |
| --- | --- | --- | ---: |
| March and May 1993 | 11 41 31 12 21 42 22 | 11 41 42 31 21 22 12 | 55 |
| December 2015 | A B C D E F G | A D E B F C G | 36 |

The letters are ours. **A** is February 2, 1988. **B, C** go up the left side through May 1991 and April 1983. **D, E, F** go up the other side through May 2004, June 2014 and June 2013. **G** is May 1989. Notice that the two readers put **B** on opposite sides of **E**, but both must put **E before F**. The [date at A is disputed](needle.md).

Should the unique pair count as another intended link? I would give it little weight. [Enumerate](../scripts/check_realizers.py) all **2,045** shapes of partial orders on seven points. Add one new maximal point at a time, try each subset closed under predecessors below that point and merge equivalent labelings. The program checks both the [number of shapes](https://oeis.org/A000112) and the [number with distinct labels](https://oeis.org/A001035) at every size.

* Of the 83 shapes with sixteen comparisons, 25 have exactly one such pair. If we instead give equal weight to orders on seven named points, 126,000 of 242,550 have it.
* Keep the number of possible timelines too. **All seven** shapes with eleven timelines and **all ten** with nine give a unique pair. Once we have counted the timelines on the two pages, this apparent extra agreement comes free.

[Edges and every implied pair](../evidence/orders.csv) · [Independent enumeration](../scripts/check_hasse.py) · [Redraw the figure](../scripts/figure_order.py)
