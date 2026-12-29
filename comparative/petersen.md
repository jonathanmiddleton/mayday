# Where the missing edge went

Compare [125.8](http://www.maydaymystery.org/mayday/offsite/letter06242025/008.JPG), sent in June 2025, with the [last puzzle in Mark Dominus’s *The many faces of the Petersen graph*](https://blog.plover.com/math/petersen-graph.html), dated February 7, 2018. Open [his question](https://pic.blog.plover.com/math/petersen-graph/Petersen-fourcycle.svg) and then [his answer, behind the link marked *Spoiler*](https://pic.blog.plover.com/math/petersen-graph/Petersen-fourcycle-pentagons.svg). **Mayday printed the answer.** Even the two little white 1s, one above and one to the left of the center, are there.

The public manual distinguishes the [two diagrams in its June 24, 2025 note](https://mayday-manual.tfcastro.chatgpt.site/archive-ui.js) and warns against reducing the second to just four fully connected points. Its [second worksheet, N126](https://mayday-manual.tfcastro.chatgpt.site/downloads/May_Day_CONSOLIDADO_MESTRE_126_SEGUNDA_REVISAO_E_APROFUNDAMENTO_6_2026-09-28.xlsx), identifies the subject of edge coloring. **The manual already has the graph identification and the four-color test.** See the TF Castro manual’s fuller [records 195–196](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-001.json) and [203, 223–224, 229–231, 240–241](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-002.json), dated October 12, 2026. They distinguish a prism, recognize Petersen conditional on the central connection and connect **Class 2** on page 6 to this picture. They even give the counts of proper assignments with four named colors, 49,920 with that connection and 52,992 without. They explicitly reject the two cycle colors as a proper coloring. See [how to locate the entries](precedents.md#the-later-records).

The [main investigator](../chapters/graph.md) independently reconstructed a Petersen graph from the notice and checked competing readings of the middle. They asked if the drawing itself showed technical work by the advertiser. Searching for the two differently ordered cycles and their colors led me to Dominus. He explains why there are twelve round ends, ten vertices and only fourteen visible edges.

* Each of the two dumbbells in the middle stands for **one** vertex. The two long lines through the center belong to different circuits.
* One edge is omitted. It joins those two central vertices. This settles the ambiguity for **the source drawing**. A reader would need a further reason to change its meaning in the notice.
* Dominus supplies the numbers, the division into red and blue, their order, the purple joins and even the interrupted curve. His question is how to see the two pentagons. He does not give the names, dates or Roman numerals printed beneath the diagram.

The order of publication is checkable despite a later addendum to the blog. [On January 28, 2022](https://web.archive.org/web/20220128220223id_/https://blog.plover.com/math/petersen-graph.html) both the explanation and the link to the answer were already present. The [November 30, 2023 capture of the answer](https://web.archive.org/web/20231130161831id_/https://pic.blog.plover.com/math/petersen-graph/Petersen-fourcycle-pentagons.svg) and the current SVG agree in all 17,698 bytes. There could have been an intermediate copy.

## A check beyond the shape of a diamond

I measured the 645 × 837 JPEG, with zero in the upper left. In the top 600 rows I searched for dark circular rims with a lighter exterior, regardless of the color and the number inside. The twelve strongest responses separate cleanly from the next one. I used just the left, right, top and bottom disks to scale and shift the SVG onto the page. One scale factor, no rotation or stretching. These are the other eight results. This is an alignment check made after finding the illustration.

| Place | Prediction from the SVG, in pixels | Measured center | Distance |
|---|---:|---:|---:|
| Blue 4 | 191.1, 181.5 | 191, 181 | 0.46 |
| Red 5 | 443.0, 181.5 | 443, 181 | 0.46 |
| Red 2 | 191.1, 434.6 | 191, 435 | 0.44 |
| Blue 3 | 443.0, 434.6 | 443, 435 | 0.44 |
| Blue 1 | 317.2, 276.6 | 318, 277 | 0.84 |
| Other blue end | 317.1, 340.9 | 317, 341 | 0.12 |
| Red 1 | 285.0, 308.7 | 285, 309 | 0.30 |
| Other red end | 349.3, 308.9 | 349, 309 | 0.34 |

The dashed red curve supplies a finer check. The SVG specifies both the ellipse and the lengths of its dashes and gaps before transforming it. Using the same placement, sample the middle 80% away from the axes. Measure darkness from 0 for white to 255 for black.

| Where the drawing calls for ink | Mean there | In the gaps | Five pixels above | Five pixels below |
|---|---:|---:|---:|---:|
| Red curve | 92.7 | 25.0 | 6.4 | 6.5 |
| Blue curve | 144.1 | continuous | 22.5 | 15.5 |

The red dashes follow the source down to their spacing. The original SVG matters here. Some renderers display the interrupted stroke as continuous or show guides that should be hidden.

To reproduce, save the linked answer SVG and [125.8](http://www.maydaymystery.org/mayday/offsite/letter06242025/008.JPG) as files. Run [petersen.py](petersen.py) with NumPy and Pillow. It checks the two input file digests, reads the coordinates and transforms directly from the XML and computes both tables. The labels in the first column follow the SVG. The test measures geometry and red versus blue. The white numerals can be compared by eye.

```sh
python3 -B comparative/petersen.py Petersen-fourcycle-pentagons.svg 008.JPG
```

## What the notice added

Two pages earlier, [125.6](http://www.maydaymystery.org/mayday/offsite/letter06242025/006.JPG) names **edge coloring** and **Class 2** beside May 1, 2004. The [main study’s pencil test](../chapters/graph.md) shows why four edge colors fit this particular graph. In Dominus’s illustration there are **three** line colors. At the top vertex, for example, both the line leading down and the one to the upper left are blue. Those colors help distinguish the cycles. They fail the proposed edge-coloring rule. The notice supplies no new assignment of colors to edges. We cannot infer that the maker carried out the proof. Nor does the earlier instruction explicitly send the reader two pages forward. It does send us to [a specific place on the 2004 page](triangle.md).

The names and dates belong to a different, demonstrably recurring practice.

* On [110.2](http://www.maydaymystery.org/mayday/offsite/20-may01_002.JPG) the positions of the red stars give Luther 1, Calvin 2, Cromwell 3 and Gustavus Adolphus 4. See [Nathan3301’s observation and the prior-work review](../prior/by-notice/125.md#q-rank). That is clockwise from the upper left. **Read across each row instead** and one gets the order under the 2025 graph, with the last two swapped.
* In 2025 the names are alternately red and blue. Taking those colors and numbers literally as vertex addresses selects red 1, blue 2, red 3, blue 4. The first and third are adjacent, the second and fourth are not. Neither 5 has a name. As [records 176 and 180](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-001.json) and [457–458](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-004.json) note, the whole packet gives no explicit fifth assignment. The Roman numerals in order are IV, II, III and I. A fixed numbering of the four people across years fails at once. Compare also Cromwell at I in the legend with Cromwell at III on [125.9](http://www.maydaymystery.org/mayday/offsite/letter06242025/009.JPG).
* The years ascend. [1.1](http://www.maydaymystery.org/mayday/offsite/81-may1.jpg) has no visible item IV or name Luther. [29.1](http://www.maydaymystery.org/mayday/offsite/90-may1.gif) names Luther, Gustavus Adolphus and Cromwell, yet I do not see the assigned Calvin in the print. [54.1](http://www.maydaymystery.org/mayday/offsite/98-may1.gif) and [102.1](http://www.maydaymystery.org/mayday/offsite/17-may1_002.jpg) each supply all four names. Compare [the 2000 roster](roster.md) where a date beside a name also need not simply locate the name in an earlier text.

The [two blue names](blue-pair.md) give the only isolated pair of dates in a short message already archived in 2018. Matching its date pair to the list does not require assigning a permanent number to either person.

This distinguishes two kinds of evidence. For the [2023 icosahedron](../chapters/riddle.md), blank disks on the earlier drawing were filled in by the time it reached Mayday. For [125.8](http://www.maydaymystery.org/mayday/offsite/letter06242025/008.JPG), even the solution to the earlier illustrator’s puzzle arrived ready-made. **Choosing** a solved diagram that still supports a *different* problem would be characteristic of this series. Whether that was the point here remains open.
