# When must the fifth line be green?

[The switches in the notices](joins.md) · [Interactive test](../explore/joins.html) · [Drawing and sources](graph.md)

A strict test of the legend on [sheet 8 of June 2025](http://www.maydaymystery.org/mayday/offsite/letter06242025/008.JPG) gives three different answers, depending on the question.

| Starting rule | What follows |
|---|---|
| Four different names stand for four different colors on joins 1–4 | **48** solutions for each possible color of join 5 |
| The ink of each name colors its join, red, blue, red, blue | **120** solutions in total. Eight admit both observed changes as separate red-blue interchanges |
| Use those inks and keep black to a minimum | **One** solution. Join 5 is green. Both changes work |

Each join links the two points with the same printed number. Put B before a number to identify its point on the blue circuit and R for the red one. For the **lines** let R, B, G and K mean red, blue, green and black. Every point must meet three different inks. The palette follows the sequence on [sheet 6](http://www.maydaymystery.org/mayday/offsite/letter06242025/006.JPG). Neither the palette as a rule nor the assignment of names to joins is explicit.

## Count without a computer

Fix red, blue, red, blue on the first four joins. Try each of the four colors for the fifth. Now the two circuits are independent. If you put a color on an edge, avoid the join color at either end and the color you just used. When you close the loop, check the first edge too. Here are the numbers of ways to go round, including the closing check.

| Fifth | B loop 1–2–3–4–5–1 | R loop 1–3–5–2–4–1 | Product | Fewest black lines, including join 5 |
|---|---:|---:|---:|---:|
| Red | 2 | 14 | 28 | 2 + 1 + 0 = 3 |
| Blue | 2 | 14 | 28 | 2 + 1 + 0 = 3 |
| Green | 4 | 8 | 32 | **1 + 1 + 0 = 2** |
| Black | 4 | 8 | 32 | 1 + 1 + 1 = 3 |

There is a shortcut to the last column.

1. On the B loop, the three successive edges from B1 to B4 all lie between opposite join colors. They have to go green, black, green or black, green, black. **At least one black**.
2. On the R loop, try using no black. R1–R4 has to be green, R1–R3 blue and R4–R2 red. Now **both** lines to R5 would have to be green, impossible. So each circuit needs black.
3. Aim for just two black edges overall. The B loop has one. It must start green, black, green, then go red and blue through B5. The fifth join has only green left.
4. To see where that black goes, try making R1–R4 green. Along R1–R3–R5, at least one line must be black. Otherwise the first is blue and the second has no color left, given the red and green joins at R3 and R5. Along R4–R2–R5 the same problem occurs with red and blue reversed. That costs **two** blacks on this loop. So R1–R4 is black. R5 now sees blue toward R3 and red toward R2. This forces the other two edges green.

Read in the orders at the head of the table. The B loop is **G K G R B**, the R loop **G B R G K**. The black lines join **B2 to B3** and **R4 to R1**. The five green lines touch each of the ten points exactly once. Either red-blue interchange in [the picture](../figures/joins.svg) leaves those seven lines alone.

## Does the other evidence require that last rule?

No. Across the [120 rows](../evidence/joins.tsv), 1 uses two black lines, 31 use three, 79 use four and 9 use five. There are good reasons to stop short of the unique answer.

* **The two changes.** All eight solutions that allow both swaps have exactly the two red-blue paths in the picture. The remaining edges form two three-edge paths and the join between the 5s. Alternate green and black on each path, starting either way, then choose green or black for the join. That gives 2 × 2 × 2 choices. Six keep the numbers of lines in the four colors within one of each other. Balancing is an actual topic of [the cited article, in the version current in June and July 2025](https://en.wikipedia.org/w/index.php?title=Edge_coloring&oldid=1250288509#Additional_properties). It leaves three with green at 5 and three with black.
* **The other pairs.** For each proper coloring follow every connected group of red and blue lines. In 16 cases one group changes only 1 and 4 among the named joins. In 16 it changes only 2 and 3. None can change just 1 and 2, or just 3 and 4. Changing just 1 and 3 or just 2 and 4 is possible in 52 cases each. Those last changes would turn two like inks into the other ink. They cannot exchange a red with a blue. Both same-ink operations coexist in 32 cases, with the fifth join involved in one operation.
* **Other legends.** Among the 16 ways to write four names with red or blue, four give one solution under the minimum-black rule. They are RBRB, BBRR, RRBB and BRBR. All have the same green and black edges. RBBR and BRRB give four solutions each. Three names in one ink give ten, and a uniform list gives 108. Even the unique case is fairly easy to reach. Release any one of the four printed constraints and the number of minimum-black solutions rises to 28.
* **The hidden line.** If we omit the connection between the two 1s, then respect the ink assignments at 2, 3 and 4, there are 752 solutions. Five keep black to a minimum. Simply moving the whole legend to the visible joins 2–5 gives 132 solutions and seven at the minimum. Keeping the hidden line but shifting all four names still produces one best answer, by rotation. The numbers beside the names favor the unshifted test.
* **Distinct names.** If all four joins receive different colors, the required repetition at 5 can be with any of them. The five numbers on the two circuits, taken together, give each possible pair as neighbors once. The two equal joins are therefore neighbors on one circuit and separated by a step on the other. The two loops contribute 8 and 6 choices, in either order. This explains the four equal counts of 48, even when ordering by level.

These are overlapping checks. The changes on the next page and the transposition of I and IV in the legend are particularly close. Counting them as two independent trials would exaggerate the evidence.

## What if we forget the labels altogether?

Alois P. Heinz recorded [49,920 proper colorings in 2009](https://oeis.org/A159233). The [manual, decisions 223–224 and 229–231](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-002.json), counted the solutions with and without the disputed edge and gave a lower bound of 18 after allowing both graph symmetries and color permutations. Its decision 240 also checked all 120 possible matchings of the two pentagons, ten of which lead to a Class 2 graph. Our check reproduces that result. That **120** counts possible drawings, a different question from the 120 solutions of the fixed legend.

The exact answer after those identifications is **21**. Here are two ways to check it.

1. Rename colors in order of first occurrence. That leaves 49,920 / 24 = 2,080 patterns. Generate all permutations of the ten vertices preserving adjacency. Apply all 120 to each remaining pattern and set aside every copy before proceeding. The [21 representatives](../evidence/petersen.tsv) have orbit sizes 20 once, 40 twice, 60 three times and 120 fifteen times. The weighted sum is 2,080.
2. Count patterns unchanged by each symmetry, allowing renaming. The identity fixes 2,080, 20 symmetries fix ten each, 15 fix sixteen each and 84 fix none. The average is (2,080 + 200 + 240) / 120 = **21**, by double counting fixed pattern and symmetry pairs.

This is already a generous equivalence. A symmetry of the graph can move a printed number, a name or even the special pair of circuits. [A superficially similar sequence](https://oeis.org/A270842) drops the requirement that incident lines have different colors, so its counts cannot be substituted.

## Reproduce

Run `python3 scripts/check_petersen.py --check` and `python3 scripts/check_joins.py --check`. The [first program](../scripts/check_petersen.py) builds the graph from the transcription in [check_graph.py](../scripts/check_graph.py), allowing one invisible edge as explained by [the original artist](https://blog.plover.com/math/petersen-graph.html). The [second](../scripts/check_joins.py) tests each interchange and recovers all 120 rows separately by the two-circuit method. Each uses the Python standard library.

[The viewer](../explore/joins.html) works offline when downloaded. `python3 scripts/render_joins.py --check` verifies the generated files. With Playwright and Chromium installed, `python3 scripts/test_joins.py` checks both layouts and compares every available switch and every row against the Python results.
