# The two diagrams in letter eight

[March 2000, letter eight](http://www.maydaymystery.org/mayday/offsite/letters032100/letter08/note.jpg) asks for the figures at the far left and far right to be enlarged for technical readers. Try it with [the unmarked enlargement](http://www.maydaymystery.org/mayday/offsite/letters032100/letter08/92-sep2.jpg). **Both figures are in the same book.**

On June 11, 2000 [Bjarke Ebert](http://www.maydaymystery.org/mayday/texts/92-sep1.html) identified the right one, gave the method and named the *Numerical Recipes* family. On the [delivery page](http://www.maydaymystery.org/mayday/texts/letters032100.html), C saw a function of two variables on the other side. Following Ebert’s lead to the chapter on interpolation turns up the missing half of the pair. It also gives a picture the author of the notice left out.

| In the September 2, 1992 ad | Press, Teukolsky, Vetterling & Flannery, *Numerical Recipes in C*, 2nd edition | Check in *Numerical Recipes in Fortran 77*, 2nd edition |
| --- | --- | --- |
| Table on the left | [p. 124, figure 3.6.1b](https://cnl.gmu.edu/facility/NumericalRecipesinC.pdf#page=148) | [p. 117](https://perso.ens-lyon.fr/christophe.winisdoerffer/INTRO_NUM/NumericalRecipesinF77.pdf#page=147) |
| Graph on the right | [p. 294, figure 7.3.2](https://cnl.gmu.edu/facility/NumericalRecipesinC.pdf#page=318) | [p. 284](https://perso.ens-lyon.fr/christophe.winisdoerffer/INTRO_NUM/NumericalRecipesinF77.pdf#page=314) |

Use the printed page numbers if the PDF viewer loses the links. Even the lettering, orientation of the slanted instruction, order of the derivatives and direction of the little arrows under the graph agree. Because the same art appears in multiple versions, these are witnesses to the diagrams. They cannot tell us which edition, printing or programming language the people behind the ad used.

## Put the corners back

Bicubic interpolation estimates a value **inside a rectangle**. Columns 1–4 refer to the four corners. In each column the user supplies the function value, the slope in each of two coordinate directions, and the mixed derivative. Sixteen inputs constrain sixteen coefficients. On coordinates scaled to the unit square the approximation has the form

$$
p(u,v)=\sum_{i=0}^3\sum_{j=0}^3 a_{ij}u^i v^j.
$$

The [derivation just below the picture](https://cnl.gmu.edu/facility/NumericalRecipesinC.pdf#page=149) explains the distinction between derivatives with respect to actual distances and derivatives after scaling. The table is a form for recording data. There are no sixteen supplied numbers printed in the ad.

Figure 3.6.1a, **omitted from the clipping**, numbers the corners from the lower left, going counterclockwise. It puts number three in the upper right. Compare the [stars labelled Levels at the right of May 1997](http://www.maydaymystery.org/mayday/offsite/97-may1.gif) and the [stars beside the four portraits in May 1998](http://www.maydaymystery.org/mayday/offsite/98-may1.gif).

| Read as upper left, upper right / lower left, lower right | Top | Bottom |
| --- | :---: | :---: |
| Textbook, missing panel | 4　3 | 1　2 |
| 1997, number of stars | 4　3 | 1　2 |
| 1998, outer groups | 4　3 | 2　1 |
| 1998, inner groups | 1　2 | 3　4 |

This is an exact local parallel. There are just eight ways to walk around four corners, choosing a start and a direction. The lower pair already changes in the following year. A [correspondent writing in October 2000](http://www.maydaymystery.org/mayday/texts/freaks112.html) even calls the upper left the first quadrant for [1988](http://www.maydaymystery.org/mayday/offsite/88-may1.gif), carefully restricting the statement to that case. The comparative investigator independently checked the stars in 1997 and distinguished the inner and outer groups in 1998. See [what can actually be recovered about the levels](levels.md).

## Read the arrow under the steps

Ebert's identification is precise. The right picture illustrates the **rejection method for sampling an integer-valued distribution**. The solid S-shaped curve is used in drawing a trial value. Beneath the arch, the heights of the steps give the region in which to accept it. An accepted real value drops to the integer at the **left** end of its interval. In the drawn example it lies between 3 and 4. Follow the dotted U-turn below the axis. The output is **3**.

Ebert and Bob both considered a binomial distribution. The [paragraph introducing this very illustration](https://cnl.gmu.edu/facility/NumericalRecipesinC.pdf#page=317) is about *Poisson* deviates and immediately generalizes the device to any distribution on the integers. There is no need to fit a particular law to the outline.

## What did the marker add?

Compare the [copy with colour](http://www.maydaymystery.org/mayday/offsite/envelope/92-sep1.jpg). On the left the red arrowhead lands just above the gap between the circled 3 and 4, pointing down and left toward 3. On the right the red circle is unmistakably on 3. The **printed** dotted arrow already returns there in the clean version. Sixteen numbers, a rectangle or a probability law are all poor explanations for why somebody specifically marked these spots. A better clue is what the page asks us to read on each side.

* The left bracket names December 4, 1991 and de Moivre. [His name](http://www.maydaymystery.org/mayday/offsite/envelope/91-dec4.jpg) heads the vertical chain of seven names beneath the mathematical diagram. The [back of the photograph in the immediately preceding delivery](http://www.maydaymystery.org/mayday/offsite/letter1_032000/032000tunnelback.jpg) supplies **page 95** of the [book behind the 1992 pentagon](numbers.md), with de Moivre emphasized. That answers letter eight's second question about where the reader has recently seen him.
* The right bracket names January 16, 1991 and Cana. [Open the clipping](http://www.maydaymystery.org/mayday/offsite/91-jan16.gif). The line with 8 and a third is directly above the wedding. [Bob, September 4, 2001](http://www.maydaymystery.org/mayday/texts/92-sep1.html), pointed out the marked numbers in [September 1990](http://www.maydaymystery.org/mayday/offsite/envelope/90-sep5.jpg). The same quantities already appeared together. There is a further check in [the dates at the two meals](cana.md).

For the third question in the letter, try [the two buildings](sundial.md). One of them has changed since the original photograph.
