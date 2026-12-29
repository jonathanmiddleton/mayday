# How the 2017 square was built

There are two competing solutions to [May Day 2017](http://www.maydaymystery.org/mayday/offsite/17-may1_002.jpg) in [the readers' discussion](http://www.maydaymystery.org/mayday/texts/17-may1.html). Both are real solutions to a reasonable question. Start with the 37 printed entries, fill in the other 44, use each number from 1 through 81 once and make each row, column, long diagonal and three-by-three box add up to the same total. The total has to be 369 because 1 through 81 add to 3,321. **Both Sea Cooke's and nobody's answers meet all those conditions.** Even requiring opposite cells to sum to 82 fails to tell them apart.

There is a much stronger case for **Sea Cooke's** answer. The readers had already found two layers to the square. Here are two independent proofs of uniqueness, followed by a way to predict numbers near the center.

![The 37 givens marked in counting order, the whole square and its mirror relation](../figures/square.svg)

## The first proof needs no boxes or diagonals

A square is [bimagic](http://www.multimagie.com/English/BiMagic.htm) if replacing every number with its square leaves it magic. If so, the squared entries have to total 20,049 per row. The first row of nobody's answer gives 20,593. How many answers survive the stronger test?

1. For row one the printed numbers are 5, 21, 49 and 38. Their sum is 113 and their squared sum is **4,311**. Find five unused numbers summing to 256, whose squares sum to 15,738. There are six possible sets.
2. Repeat for each row. There are **6, 5, 5, 2, 22, 2, 5, 5, 6** choices. With the 44 numbers used once each, there is exactly one way to choose one set per row.
3. Do this independently for columns. There are **10, 10, 3, 3, 51, 3, 3, 10, 10** choices. Again exactly one way to make the sets disjoint.
4. Each blank is now the intersection of a row set and a column set. All are single numbers. The answer is the middle diagram above. Both diagonals and all nine boxes also pass **both** sum checks, though we never asked them to.

The ad gives no express rule requiring bimagic sums. Testing the Sudoku construction supplies an independent reason for preferring this answer.

## The second proof needs no magic sums

Write a printed number by group and place, both counted from one. For instance 21 is the third number in the third group of nine. The 49 across from it is the fourth number in the sixth group. In symbols, **n = 9(A − 1) + B**. Write the groups in one puzzle A and the places in another B.

Solve each as a Sudoku. Each row, column and outlined box must have each digit once. That gives **seven** solutions per puzzle. Now ask for the same rule on the two long diagonals, which are conspicuously **blank except for 41** in the newspaper. That gives **one** solution each.

You can do this with a pencil. Find the digit 2 in A's first row. Four spots are already filled. The upper middle box already has its 2, and so does the last column. This leaves the top left corner. Look for all the places where a digit has only one possible spot in a row, column, box or diagonal. Do these in batches, with each batch based only on what was known at its start. In **each** puzzle 12 cells follow immediately, then 12 more, then all 20 remaining cells. The [88 deductions](../evidence/may2017-steps.csv) specify which digit, where and why. Recombining gives the same 81 entries as the first proof.

Sea Cooke recommended page 111 in the July–August 2017 [*La Recherche*](https://folk.nilu.no/~nikolaos/8.Media/LR525et526_1707_1708_170629_Lumiere_binder.pdf#page=111). Christian Boyer's ninth exercise teaches just this combination. His example begins 11, 45, 67. It differs from the ad and appeared later. [Boyer's explanation was already online by April 29, 2017](https://web.archive.org/web/20170429235925id_/http://multimagie.com/English/SudokuBimagic.htm). See also [Keedwell on Gaston Tarry](https://www.cambridge.org/core/journals/mathematical-gazette/article/abs/gaston-tarry-and-multimagic-squares/A1E8F0975C6F2E26BDB93AD8296D18E6).

## Why these particular numbers?

Mark the givens **by value** on a fresh chart numbered 1 to 81, left to right, top to bottom. Thirty-three make a perfect eight-spoked figure. Four extras, **18, 30, 52 and 64**, seem to break that symmetry. Set them aside. The other 33 are enough to force both diagonal Sudokus. Put them back in the *completed ad*. They are the four nearest neighbors of **41**, the only central cross in this arrangement. In other words the four can be predicted even if they are hidden.

There is an even faster check. Read the group A on one side of a row, then the place B in its mirror on the other side. In the example above group 3 maps to place 4, and group 6 to place 3. Every group has exactly one partner, all nine pairings occur in the printed cells alone, and they hold for all 44 blanks. **Arrange these partners from 1 to 9 and they make the [Lo Shu](https://mathworld.wolfram.com/LoShu.html)** in the right panel. It is the transpose of [the little square on the front of the December 2002 globe](spheres.md). There is only one normal three-by-three magic square up to reflection and rotation, so the resemblance alone is weak evidence of a deliberate reference.

I would keep the big 6 and 9 separate from the proof. They could recall 1969, bracket an allusion to 369 or invite a half-turn, which exchanges each printed pair summing to 82. The arrangement is preserved under a half-turn even though the values change. The math settles the filling more securely than any of those readings.

[Solution with both alternatives](../evidence/may2017.csv) · [Equal-sums enumeration](../scripts/check_square.py) · [Sudoku enumeration and mirror check](../scripts/check_square_sudoku.py)
