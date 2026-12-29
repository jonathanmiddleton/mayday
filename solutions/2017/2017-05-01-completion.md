# Which of the two posted solutions fits both layers of the square?

[2017-05-01 · Entry 102](http://www.maydaymystery.org/mayday/offsite/17-may1_002.jpg) · **Conditional** · **Extension**

**Sea Cooke's grid**, beginning 16, 5, 21, 55. It is unique under either of two independent stronger tests.

## Check

Both posted answers use 1–81 once and give 369 in each row, column, long diagonal and box. Even requiring opposite entries to add to 82 leaves both. Now require squared entries in every row and column to sum to **20,049**. The alternative's first row gives 20,593. Exhausting candidate row and column sets leaves just one grid.

Alternatively write each number as 9(A−1)+B with A and B in 1–9. Treat each component as a Sudoku with diagonals. Each has seven ordinary solutions and exactly one diagonal solution. Recombining yields the same grid.

![The given numbers and the full solution](../../figures/square.svg)

## Prior work and limits

[Sea Cooke posted this grid on May 5, 2017](http://www.maydaymystery.org/mayday/texts/17-may1.html), and the discussion gives both the squared numbers and a pair of Sudokus. A reader signing as nobody supplied an alternative. The contribution here is to prove uniqueness twice and to exhibit pencil deductions. The advertisement leaves the rules implicit.

[Full analysis](../../chapters/square.md) · [Both grids](../../evidence/may2017.csv) · [88 deductions](../../evidence/may2017-steps.csv) · [First test](../../scripts/check_square.py) · [Second test](../../scripts/check_square_sudoku.py) · [Solution index](../README.md)
