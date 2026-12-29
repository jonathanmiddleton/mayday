# Why there are two 5s

**My best candidate for the June 2025 puzzle is a pair of switches.** One changes the ink of Luther and Cromwell. The other changes the ink of Calvin and Gustavus. Each switch goes through a different 5. The old pages show the result of one switch and the next page shows the result of the other.

This is a conditional answer. We can prove how the switches work. We still have to decide what receives the colors in the first place.

[Try all 120 possibilities offline](../explore/joins.html) · [Pencil proof and counts](fifth.md) · [How the graph was identified](graph.md)

## The instruction has a history

Look at the first three lines of [sheet 1](http://www.maydaymystery.org/mayday/offsite/letter06242025/001.JPG). Green, red, blue. The third asks what sign you see. On [sheet 6](http://www.maydaymystery.org/mayday/offsite/letter06242025/006.JPG) the date May 1, 2004 is black. *Edge* is green, *coloring* red, *Class 2* blue. The same three colors in the same order. Two sheets later there's a diagram and a legend of four names.

The *May Day Mystery* manual reports a further hint dated **July 5, 2025**, eleven days after the [archive heading](http://www.maydaymystery.org/mayday/texts/25-jun24.html). [Decision 546](https://mayday-manual.tfcastro.chatgpt.site/data/mayday-v2/details/decisions/chunk-005.json) attributes a photograph of a note to Gwendolyn Woods, signing as secretary to R.T.H. It directs attention to edge coloring, the primary colors in the latest announcement and the Wikipedia entry on the subject. I have the public report. I haven't independently authenticated the photograph or its sender. The wording as reported gives no rule for using the primary colors and no sheet number.

Check the article that readers could have consulted [on both dates](https://en.wikipedia.org/w/index.php?title=Edge_coloring&oldid=1250288509). Under *Regular graphs* it actually names the **Petersen graph**, the one on [sheet 8](http://www.maydaymystery.org/mayday/offsite/letter06242025/008.JPG). Under *Additional properties* it describes following a line of alternating colors as far as you can go and interchanging the two colors. This is a **Kempe chain**. Interchanging colors on the whole chain preserves the rule that any two edges meeting at a point must have different colors. The article discusses balancing the numbers of edges in each color. That is an important alternative to the extra rule I try below.

## Read the legend twice

[Mark Jason Dominus](https://blog.plover.com/math/petersen-graph.html) supplied the original art. Follow his two circuits. The blue numbers go 1, 2, 3, 4, 5. The red numbers go 1, 3, 5, 2, 4. Each blue number is joined to its red counterpart, even the two 1s at the center. Dominus explains that he left that edge invisible. The [source comparison](../comparative/petersen.md) establishes which drawing was used.

**First assumption.** Put each name's ink on the line joining its two numbers. That's one way to assign colors to *edges* when the labels appear on *points*. The numerals and dates in the legend are blue. The names alternate.

| Join | Name | Ink | Level | If we read the names in level order instead |
|---|---|---|---|---|
| 1 | Luther | Red | IV | I is Cromwell, blue |
| 2 | Calvin | Blue | II | II is Calvin, blue |
| 3 | Gustavus Adolphus | Red | III | III is Gustavus, red |
| 4 | Cromwell | Blue | I | IV is Luther, red |

The only exchange is **1 with 4**. Turn straight to [sheet 9](http://www.maydaymystery.org/mayday/offsite/letter06242025/009.JPG). Of the four, only those two are named. **Luther is now blue and Cromwell red.** The date next to Cromwell also changes and has its own level, III. This comparison keeps track of ink alone. We can't observe the other two names there.

Now go back. [June 2022](http://www.maydaymystery.org/mayday/offsite/letter06252022/001.JPG) has **Luther and Calvin in red, Gustavus and Cromwell in blue**. The page calls a noon assembly at the Hotel California and mentions a pig. June 2025 gives noon on sheet 6, then [welcomes the Pigs to the Hotel California on sheet 7](http://www.maydaymystery.org/mayday/offsite/letter06242025/007.JPG). [May 2023](http://www.maydaymystery.org/mayday/offsite/mayday2023/003.PNG) has those same name colors. Its [last sheet](http://www.maydaymystery.org/mayday/offsite/mayday2023/006.PNG) supplies the blast, the May 2008 date and the invitation to orphans that recur here. To get the earlier inks from the June 2025 legend, exchange **2 with 3**.

These color changes, their limits and the two dates that accompany the blue names were noticed in [the independent comparison](../comparative/blue-pair.md). We looked for a way to make the directed operation on the graph produce them.

## Put a finger on each 5

![The two paths in the Petersen graph, with one four-color solution. The path through blue 5 connects joins 1 and 4. The path through red 5 connects joins 2 and 3.](../figures/joins.svg)

Here the large circles retain their original colors. B5 means the blue 5. The small disks indicate **line** colors, with K for black. All fifteen lines are present. Follow either horizontal path. The black arches and green lines stay put.

* **Upper path.** R1 → B1 → B5 → B4 → R4. Change red, blue, red, blue to blue, red, blue, red. Only the name colors of **Luther and Cromwell** change.
* **Lower path.** B2 → R2 → R5 → R3 → B3. Change blue, red, blue, red to red, blue, red, blue. Only the name colors of **Calvin and Gustavus** change. The dotted arc in the original matters here.

Why those paths? At every number from 1 through 4, the join has already used red or blue. An alternating path cannot run along the rim through any of these numbers because it would need **both** colors free. It can pass through a 5. To exchange two different inks in one chain, the intervening segment must have even length. A single edge is too short. A detour through **both** 5s has three intervening edges. Only the two-edge routes through **one** 5 work. Look at the two neighbors of each 5 in the original. They give precisely the two pairs. [The companion study](../comparative/signs.md) gives this shortcut and a further check.

## Check the signs on the globes

The last date in the legend, [May 1, 2017](http://www.maydaymystery.org/mayday/offsite/17-may1_002.jpg), attaches four signs to these same four people. Transfer those assignments to [sheet 3](http://www.maydaymystery.org/mayday/offsite/letter06242025/003.JPG) and [sheet 4](http://www.maydaymystery.org/mayday/offsite/letter06242025/004.JPG). The signs themselves are all blue.

| Globe | Upper left | Upper right | Lower left | Lower right |
|---|---|---|---|---|
| Americas | Semicolon · Gustavus 3 | ! · Luther 1 | # · Calvin 2 | ★ · Cromwell 4 |
| Europe and Africa | # · Calvin 2 | ★ · Cromwell 4 | Semicolon · Gustavus 3 | ! · Luther 1 |

Both columns turn over. The left gives **2 and 3**, the right **1 and 4**. This works with the May issue specified. [October 2017](http://www.maydaymystery.org/mayday/offsite/17-oct25.jpg) has the same men on the same sides with different signs. It gives the two same-ink pairs instead. A similar globe in [May 2024](http://www.maydaymystery.org/mayday/offsite/mayday05012024/004.JPG) also admits a different assignment by matching corners. Of 24 possible assignments, eight produce the same division into two pairs. There's real scope for coincidence.

## How much is forced?

There are **120** proper colorings respecting the four joins. **Sixteen** can make the last sheet's change in one red-blue switch. **Eight** can make both exchanges separately. Every one of the eight gives the two paths drawn above. The other seven lines can still trade green and black.

**Second assumption, used only to choose the picture.** Use the three primary colors of light on as many lines as possible, reserving black for the fewest. This picks **exactly one** of the 120. It gives a green line joining the 5s and black lines joining 1 to 4 and 2 to 3. Both exchanges come out without requiring them in advance. [The counts and counterexamples](fifth.md) show why I put less weight on that last step. Balancing the four inks instead leaves six possibilities even after both switches are required.

The two switches make sense of the surplus numbers, the actual changes of ink and the ordering of the legend. I would retain that reading even if the green fifth line proved wrong. A different use of the names, or a demonstration that the instruction refers only to the May 2004 grid, would challenge the whole construction.
