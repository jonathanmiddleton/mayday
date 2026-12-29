# Three labels on the wheel lead to one question

Start below the wheel in [Winter 1999](http://www.maydaymystery.org/mayday/offsite/99-dec1.jpg). For **θ**, [Bryan Hance](http://www.maydaymystery.org/mayday/texts/99-dec1.html) linked to *Center of Gravity With Integer Coordinates*. The title and filename match [this MathPages article](https://mathpages.com/home/kmath129.htm). The review of the middle years found two further matches. Follow them in the order they occur in the article.

| Label | What the text supplies | What the notice adds |
| --- | --- | --- |
| θ | The question is how many points with integer coordinates one needs to guarantee three whose average also has integer coordinates. | The title itself. |
| χ | Each coordinate of the sum must be divisible by three. The article now works **modulo 3**. | A reference to [December 4, 1991](http://www.maydaymystery.org/mayday/offsite/91-dec4.gif). |
| ע | A **locally maximal solution set** is one to which no further point can be added without producing such a triple. The example contains sixteen points. | A reference to [May 1, 1992](http://www.maydaymystery.org/mayday/offsite/92-may1.gif) and a statement that the roster remains in use. |

The three verbal matches identify a source with high confidence. The article explicitly mentions triangles, a possible fourth connection to the three places at β. The article gives no procedure for turning a place into a point on an integer lattice.

There is [a second printed source for the center of gravity](mason.md). The 1991 block is figure 8.2-8 in a book that explains just below the picture that all four space diagonals meet at that point.

## What the answer of 19 means

Replace each coordinate by its remainder on division by three. That leaves 27 types, from 000 to 222. To get an integer average in any one coordinate the three remainders must be **all equal or all different**. Apply this test separately in x, y and z.

* Three points of the same type always work. If two points have the same type, the third must have it too for the average to work. So in a list avoiding integer averages, one can always use each occupied type twice.
* Among distinct types, any pair has exactly one forbidden third type, obtained by taking the negative of their sum modulo three. For example, 001 and 120 forbid 212. Finite geometers call a set avoiding all such triples a *cap*.
* The largest caps here contain **nine** types. Doubling them gives **eighteen** points. The next point forces an integer average. Smaller caps can get stuck. The article's eight-type example really does give **sixteen** points to which no further point can be added safely.

One qualification about the word *triangle*. The result concerns triples, allowing a degenerate triangle. If three collinear points do not count, a line full of integer points defeats every proposed threshold. Requiring that no three input points be collinear restores the result. For the sharp example with eighteen points, choose successive representatives of each required type away from the finitely many lines already determined. Every residue class contains a whole three-dimensional lattice.

## A mistake in the article and a short way to see it

![Eight occupied types, nine, then the same nine with two axes exchanged](../figures/centroid.svg)

The middle square is example I. Write the coordinates of each point in the order **z,y,x** instead of **x,y,z**. Integer averages remain integer averages. The right square must work too. But the article's six families all have one height in each cell. Turning, reflecting or relabeling those squares will never put two heights in a cell.

There is an even smaller numerical check. Start with all 2,925 choices of three types out of 27. Each pair has one forbidden completion. Each forbidden triple was counted at three pairs. Remove 351 ÷ 3 = 117, leaving **2,808**. The article gives **2,592**.

Two enumerations, [one building sets point by point and one combining three planes](../scripts/check_centroid.py), agree. So does [Alan Lew, *Spectral gaps of generalized flag complexes*, figure 6.11](https://www.math.cmu.edu/~alanlew/files/theses/msc%20thesis.pdf#page=74). His row starts at dimension zero, the one-point sets.

| Distinct types | Article | Recount | Cannot add a new type |
| ---: | ---: | ---: | ---: |
| 0–2 combined | 379 | 379 | 0 |
| 3 | 2,592 | 2,808 | 0 |
| 4 | 11,178 | 14,742 | 0 |
| 5 | 27,864 | 50,544 | 0 |
| 6 | 39,744 | 107,406 | 0 |
| 7 | 30,456 | 126,360 | 0 |
| 8 | 10,044 | 63,180 | 44,226 |
| 9 | 162 | 2,106 | 2,106 |
| **Total** | **122,419** | **367,525** | **46,332** |

Here is an extra rule that reproduces **every entry** of the smaller table. If any cell holds two heights, forbid the third height **everywhere**. At size three that wrongly excludes 9 choices of the doubled cell × 3 height pairs × 8 other cells for the remaining height = **216** cases, exactly the first discrepancy. [The full comparison](../evidence/centroid.csv) checks this rule through size nine. I have neither the author's counting program nor a verified 1999 copy of the table. This is one explanation of the numbers published at the surviving link.

### Why the last row is off by exactly thirteen

There are 26 nonzero directions as vectors of residues, or **13** after pairing each with its negative. Vertical is just one. By an invertible change of coordinates any of the thirteen can play that role. So for each direction there are 162 nine-type sets that meet each of its nine parallel lines once.

No set can be counted for two directions. Choose those two as the x and y axes. In each layer of constant z, no two points can then have the same x, and no two can have the same y. To fit nine points one needs three in each layer, all different in x, all different in y and all equal in z. That is the forbidden triple. The thirteen groups are disjoint. Together they give 13 × 162 = **2,106**, exhausting the recount.

## Try it on the dates supplied

Both dates lead to a **four-by-four table** labeled with May 1, 1991. Compare [the marked copy of 1991](http://www.maydaymystery.org/mayday/offsite/envelope/91-dec4.jpg), [the other copy](http://www.maydaymystery.org/mayday/offsite/91-dec4.gif) and [1992](http://www.maydaymystery.org/mayday/offsite/92-may1.gif). An asterisk and a filled five-point star are different marks. The third row loses its exclamation point in the **heading**. All sixteen entries stay put.

| Row | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Π | ★ | ∗ | ! | # |
| e | # | ★ | ! | ∗ |
| n! → n | ∗ | ! | ★ | # |
| ⊕ | ★ | ★ | ★ | ★ |

**Test one.** Could those sixteen cells supply the sixteen points? Take row and column as the first two coordinates and assign any integers at all as heights. Reduction modulo three fills every one of the nine planar cells. The four corners all fall on the same planar cell. Give them a common height modulo three and any three of them work. Give them different heights and the grid already contains at least ten types. Either way there is an integer average. The sixteen positions cannot be the article's example under this rule.

**Test two.** Throw out the seven solid stars, leaving nine positions, three of each remaining mark. Use the three remainders for the three marks in any order. The first row alone now defeats the proposal. Its last three columns have different remainders and so do their marks. In fact the three qualifying triples have planar averages at (1,3), (2,3), (2,3), all at **!**. How surprising is the repeated third column? Of 216 arrangements preserving one of each mark per row and the positions of the solid stars, 36 give exactly this list. There is no compelling evidence here for a specific appointment at level three.

[Eih in 2016](http://www.maydaymystery.org/mayday/texts/92-may1.html) explicitly connected the three positions of **!** with de Moivre. [D. Thomasson in 2006](http://www.maydaymystery.org/mayday/texts/91-dec4.html) claimed a solution to the dimensions problem. The [linked page as retrieved](https://web.archive.org/web/20210516225738id_/http://www.borderschess.org/91-dec4-dimensions.htm) is a parked domain. [Don](http://www.maydaymystery.org/mayday/texts/01-jan17.html) reports that Thomasson associated a five-point star with five. These references leave his full argument unresolved.

A more modest reading survives. The notice uses an actual example of a roster that could admit **no one else** despite falling short of the largest possible size. That distinction has a precise mathematical meaning. Whether it describes the people in one of the earlier announcements is open. The [instructions for the Tucson meeting](meeting.md) give a second reason to investigate centers of gravity.
