# Why four names go with five numbers

The [June 2025 packet](http://www.maydaymystery.org/mayday/texts/25-jun24.html) gives us a way to separate a good mathematical identification from a claim about its author’s training. On [page 6](http://www.maydaymystery.org/mayday/offsite/letter06242025/006.JPG) we read *edge coloring, Class 2*. On [page 8](http://www.maydaymystery.org/mayday/offsite/letter06242025/008.JPG) the red and blue numbers each run to five. A key below gives just four names. How many colors would we need for the **lines**?

**A second question.** Can we use the *ink* of the four names to do something on the graph? [Two switches through the 5s](joins.md) reproduce the changes of ink in other notices. The [counts](fifth.md) show exactly which assumptions it takes.

## The missing line is real

[The May Day Mystery manual, decisions 195–196](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-001.json), had identified the two cycles and the Petersen graph **conditional on a fifth connection**. [Decisions 203, 223, 229 and 231](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-002.json) give the edge-coloring argument, both of the first two counts below and the important limitation that Class 2 cannot distinguish these readings. The entries are dated October 12, 2026. For the complete graph Alois P. Heinz gave [the count in 2009](https://oeis.org/A159233). My first pass reproduced the graph and the counts independently. I missed the manual’s decisions until I checked the separate research logs.

A reader of this investigation asked whether the technical material might have been copied whole. That turned out to be the right question for deciding between the first two readings.

The [independent comparative investigator](../comparative/petersen.md) found [Mark Jason Dominus’s original diagram](https://pic.blog.plover.com/math/petersen-graph/Petersen-fourcycle-pentagons.svg). Compare the two 1s, the positions and colors of the other eight numbers and the dotted arc. At the end of [his February 7, 2018 essay](https://blog.plover.com/math/petersen-graph.html) Dominus explains that each of the two shapes in the cross stands for a **single point**. Only 14 edges are drawn. **Edge 15 joins those two points.** He asks the reader to find the hidden pentagons. Page 8 of Mayday uses the illustration behind his *Spoiler* link, the one that gives the answer.

This settles the drawing. It also changes what we should credit to the advertiser. Dominus made the art, supplied the numbers and used colors to make the pentagons visible. The names, dates and levels below are additions. Dominus is illustrating **fourfold symmetry**. The problem of **edge coloring** is a different one, raised by the words on page 6. There is a simple way to connect them. [A standard reference](https://mathworld.wolfram.com/Class2Graph.html) gives the Petersen graph as its first example of Class 2. The advertiser could have made the association without ever coloring the edges.

## A pencil test

Follow numbers of the same color in the original drawing. Start at either 1 and come back to it.

* **Blue** goes 1 → 2 → 3 → 4 → 5 → 1.
* **Red** goes 1 → 3 → 5 → 2 → 4 → 1. Include the dotted arc between 5 and 2.
* The other visible connections pair equal numbers of opposite colors at 2, 3, 4 and 5. The two 1s touch in a cross. Pull them apart and draw in the missing edge.

![Three views of the Petersen graph showing the numbered circuits, their equivalent pentagon and star, and a valid four-color edge assignment](../figures/graph.svg)

The first two steps make a pentagon and a five-pointed star. Join each point of the pentagon to its counterpart in the star. That is exactly the [Petersen graph](https://mathworld.wolfram.com/PetersenGraph.html), famous as an exception in an edge-coloring problem. All ten points have three incident lines. You must color all those lines so no two meeting at a point have the same color. Three might seem enough. In fact it requires **four**, which is precisely what [Class 2](https://mathworld.wolfram.com/Class2Graph.html) means for a graph of maximum degree three.

Here is a short check. If three colors worked, any one color would have to reach each point exactly once. There are [only six ways](../evidence/graph-matchings.csv) to choose those five lines. Every choice leaves two loops of length five. You cannot go around even one of those loops alternating two colors and end correctly. The example on the right proves four suffice.

## What if we had read the picture differently?

Before we knew the source, I enumerated the colorings under alternate readings of the center. The first row agrees with Dominus. Crossings without numbered dots are treated as ordinary crossings. Counts below distinguish permutations of the color names.

| Reading | Maximum degree | Three-color assignments | Four-color assignments | Class |
| --- | ---: | ---: | ---: | ---: |
| Two 1s, joined | 3 | 0 | 49,920 | 2 |
| Two 1s, no join | 3 | 0 | 52,992 | 2 |
| One shared point | 4 | 0 | 10,368 | 1 |
| Two 1s, no join and no dotted arc | 3 | 24 | 56,352 | 1 |

The exact Petersen graph requires that central connection. **The four-color conclusion and Class 2 both survive its omission** as long as the two 1s remain distinct and the dotted arc counts. A four-entry legend fits. The four men already recur together elsewhere, and page 6 explicitly points to May 2004. Reading its instruction across to page 8 is an inference. There is considerable freedom in assigning the colors. The diagram alone gives no unique assignment of individual names to particular lines. See [all variants](../evidence/graph.csv) and [the check](../scripts/check_graph.py).

The [manual also checked all nine sheets, decisions 457–458](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-004.json). No fifth name is assigned to the two 5s. Calling the fifth person Chemnitz, Geddes or Ireton would satisfy the same printed constraints. The source illustration explains why there are two 5s in the first place.

What the writer actually labels is worth preserving.

| Number | Name in the legend | Notice and level cited |
| ---: | --- | --- |
| 1 | Luther | [May 1981](http://www.maydaymystery.org/mayday/offsite/81-may1.jpg), IV |
| 2 | Calvin | [May 1990](http://www.maydaymystery.org/mayday/offsite/90-may1.gif), II |
| 3 | Gustavus Adolphus | [May 1998](http://www.maydaymystery.org/mayday/offsite/98-may1.gif), III |
| 4 | Cromwell | [May 2017](http://www.maydaymystery.org/mayday/texts/17-may1.html), I |

On [page 9](http://www.maydaymystery.org/mayday/offsite/letter06242025/009.JPG) Cromwell is recited at level **III** in 2008. The same man can take a different level in a different year. And the tiny 1981 notice has no printed item 4 to look up. These observations argue against any permanent assignment of the four names to four levels.

## A broken barrel and the living present

[Page 5](http://www.maydaymystery.org/mayday/offsite/letter06242025/005.JPG) is particularly rewarding. The [May Day Mystery manual, workbook N126](../prior/by-notice/125.md#q-rava), already identifies the Aramaic, the Greek, the attribution to Archimedes, the edge-coloring terminology on sheet 6 and the Chaucer line on sheet 9. The headings about the dead past and the living present appear consecutively in [Longfellow's *A Psalm of Life*](https://www.hwlongfellow.org/poems_poem.php?pid=36). The poem disputes the idea that life ends at the grave. The lines after this pairing ask readers to consider the lives of great men, the footprints they leave and the effect on a shipwrecked brother. Here is what is actually printed between the headings.

**The dead past.** The top block is Aramaic from the Babylonian Talmud, [*Bava Metzia* 99b, paragraph 9](https://www.sefaria.org/Bava_Metzia.99b.9?lang=bi). Rava considers porters who broke a shopkeeper's barrel of wine. Its selling price is **five** on market day and **four** on other days. On market day a replacement barrel restores the opportunity to sell for five. On a different day the ruling calls for five in money. The clipping ends there. The [next two paragraphs](https://www.sefaria.org/Bava_Metzia.99b?lang=bi) qualify the loss and deduct costs avoided. Time changes what it takes to make a debt good.

**The living present.** The Greek is [Philippians 3:11](https://biblehub.com/text/philippians/3-11.htm), Paul's hope of attaining the resurrection **from the dead**. Those last words are underlined. In [verses 13–14](https://biblehub.com/kjv/philippians/3.htm) Paul leaves what lies behind and presses toward **the prize**. The [May 2001 notice](http://www.maydaymystery.org/mayday/texts/01-may1.html) explicitly directed readers to verse 13. The verse after that supplies a strong candidate for what [an early letter](http://www.maydaymystery.org/mayday/texts/greatgame.html) deemed worth an entire life of effort.

The closing Latin on page 5 is the traditional [dying request attributed to Archimedes](https://mathshistory.st-andrews.ac.uk/Biographies/Archimedes/quotations/), to leave his circles undisturbed. Two views of the round earth immediately precede it. The two circuits in the diagram follow. The recurrence of four and five in the Talmud and the drawing is suggestive. A more decisive test brings back the **wine**.

## Do what page 6 says

The instruction names Jenny Geddes, Ireton and Chemnitz, and specifies the square Γ₂ on [May Day 2004, a zoomable original on page 32 of the newspaper](http://www.maydaymystery.org/mayday/texts/04_may1.pdf). Count rows down from the header of the grid, columns from left, including the maps.

1. **Row 7, column 3** is indeed Chemnitz, Γ₂. Go **one square up**. In Ω are the date May 1, 1972 and the same unusual phrase about the necessary preparation for the main event that runs across [pages 6 and 7 of 2025](http://www.maydaymystery.org/mayday/offsite/letter06242025/007.JPG). The older box has three stars. Finding the next words in the adjacent square is a particularly good check on the alignment.
2. **Row 7, column 6** is Ireton, Ε₂. The ship puts down four anchors as in [Acts 27:29](https://biblehub.com/acts/27-29.htm), where the travelers wait for daylight. Between the two named boxes are the Deutsche Oper Berlin map and Fabius Cunctator.
3. **Row 11, column 6**, directly below Ireton in the same column, names Jenny Geddes. Her cargo is *vinho dos mortos*. Follow the arrow to the continuation at **row 10, column 7**, Boticas. [Eri and other readers](http://www.maydaymystery.org/mayday/texts/04-may1.html) transcribed the shipment and located the town. [Portugal's tourism office](https://www.visitportugal.com/en/NR/exeres/B0ADF19F-4263-46CF-A952-5187ED068F89) and [a local producer](https://www.vinhodosmortos.pt/page/vinho-dos-mortos-pagina-teste) describe the practice that earned it the name **wine of the dead**. It is buried, then brought back up.

Thus the old page joins the two seemingly disconnected subjects on the new one, a shipment of wine and a return from burial. I would treat this as strong evidence for deliberate cross-reference. It still leaves the references to class 1 and a meeting at local noon unresolved.

The quotation from Ω gives us a question about the graph itself. Why would a packet that takes so much trouble over a mathematical exercise describe the work on either side of it as [preliminary training](prelude.md)?

## A hinge, a field and a horse

The phrase on page 6, *The Hinge of Fate*, is the title of [volume IV of Churchill's war history](https://www.hachette.com.au/winston-s-churchill/the-second-world-war-the-hinge-of-fate-volume-iv). The ad then denies fate and retains the hinge. A theological reading is unusually apt in 2025. In the conclusion of [*The Bondage of the Will*](https://ccel.org/ccel/luther/bondage/bondage.xiv.ii.html), Luther thanks Erasmus for going straight to the hinge of the whole dispute, the capacity of the will in salvation. The book was published in [December 1525](https://www.ccel.org/ccel/s/schaff/hcc7/cache/hcc7.pdf#page=340). The five-hundredth anniversary and the repeated attacks on Pelagianism support the connection. They cannot prove it.

[Page 9](http://www.maydaymystery.org/mayday/offsite/letter06242025/009.JPG) actually pairs two beasts of burden. The line above the blind horse attributed to Luther is Middle English from [Chaucer's *Knight's Tale*](https://www.ped.muni.cz/weng/outline_of_english_fiction/works/ct-knights_tale.html). The Knight has a large field to plow. The omitted next line says his oxen are weak. The [horse followed by the Latin line](choice.md) also makes a pair in Luther’s discussion of the will. [Go back one stanza in Longfellow](plow.md) and we get both a field and cattle. The lines missing from the two poets also give two sayings a Mayday reader had already put together in 2006.

[The sentence below Chaucer appears in a May 2001 message](horse.md) with an interpretation attached. It goes with grace and the perseverance of the saints. That makes a connection to the will more plausible and leaves the source of the English saying open.
