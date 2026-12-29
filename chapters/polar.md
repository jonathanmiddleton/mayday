# Where should Archimedes rest the lever?

A letter signed The Orphanage gives an unusually concrete assignment. Take [December 1, 1999](http://www.maydaymystery.org/mayday/offsite/99-dec1.jpg), put it on the polar paper, and look to the notice for the fulcrum. See [the second instruction](http://www.maydaymystery.org/mayday/texts/HanceHowtodothemeeting.wpd) in the [letter for a real meeting](meeting.md). **The best candidate is the hub of the 22-letter wheel.** There are at least two different centers on the printed page.

![Where the centers differ and what happens if you match a vertex to a degree line](../figures/polar.svg)

## What the equation says

The little equation immediately after *Winter Tour, 1999* is the **time-independent Schrödinger equation for two bodies in center-of-mass and relative coordinates**. Compare [University of Maryland, problem A, equation 2](https://physics.umd.edu/courses/Phys402/bedaqueFall14/homework_4.pdf#page=1) term by term. The notation Δ in the ad corresponds to ∇² in the problem. The arguments of the wave function are listed in the opposite order. These are modern checks of the physics.

| Symbol | Meaning | What to check |
| --- | --- | --- |
| **R** | Location of the balance point | (m₁r₁ + m₂r₂) / M. In the first term the mass M is the **sum** of the two masses. |
| **r** | One body’s position relative to the other | r₁ − r₂. In the second term the reduced mass μ is the **product divided by the sum**. |
| V(r) | Interaction depending on separation | The potential and energy terms come last. Motion of the center separates from relative motion. |

Two **equal** weights at opposite ends of a diameter balance at its midpoint. The other ten diameters do, too. The equation alone gives neither masses nor locations. The μ entry in the list below it gives a mass for caesium-133, which is insufficient to determine either body. [This derivation](https://www.cond-mat.de/teaching/QM/lect10.pdf#page=1) shows how spherical polar coordinates can enter the relative-motion problem. The two-dimensional mail enclosure needs a further interpretation. Eri already noticed [an earlier letter about a lever and foreign exchange](light.md).

The clue θ literally names the center of gravity. The [article Hance found](centroid.md) asks about a set of **three** equally weighted points in space. The last row of [a table published with the wheel](stones.md) also gives a specific reason to begin at the center. The letter goes on to mention Riemann and, separately, phase shifts. I see no prescription for a particular angle there.

## What would actually meet at the center?

**The wheel.** The middle-years review fitted the 22 positions from the upper left of the 700 × 842 scan. For n = 0 through 21 take u = cos(nπ/11), v = sin(nπ/11). A point on the right is n = 0. The approximate coordinates are

    x = 354.74 + 199.20u +   3.41v
    y = 293.27 −   1.97u + 198.06v

Take all 231 pairs. For each, sample the gray level at 331 places on the middle 84% of the straight line, then try parallel paths up to four pixels away at quarter-pixel intervals. The lower the mean the darker the path. I repeated the test and rotated the model **before** fitting those little offsets as a control.

| Orientation | Paths below 80 of 255, unadjusted | After adjustment |
| --- | ---: | ---: |
| Fitted positions | 157 | **231** |
| Turned a quarter of a vertex spacing | 16 | 42 |
| Turned half a spacing | 19 | 39 |

The false positives concentrate at the rim. At either wrong angle **none** of the paths spanning five or more steps pass. At the fitted angle **every** path passes. This supports a drawing of all pairs. The [small inaccuracies in the lines](gates.md) turn out to supply better evidence of the picture's origin than their mathematical arrangement.

**The frame.** Take the [full square recovered by earlier readers](winter.md) and treat its numbers as weights at the centers of cells numbered 0–11 in each direction. Each row and column totals 858. The total is 10,296. Its balance point has coordinates **(5½, 5½)**. The 44 visible numbers alone total 3,146 and give **(17263/3146, 8649/1573)**, about (5.487, 5.498). The rectangular frame in the actual ad has corners near (10, 21), (686, 14), (694, 825), (20, 834). Their average, around (353, 424), falls **130 pixels below** the hub. Even restoring the magic square will not bring the two centers together.

## Two pieces of paper

[Hance reports January 12](http://www.maydaymystery.org/mayday/texts/letter1200.html) as the arrival of a paper copy of [the January 10 message](numbered.md). He shows the [unprinted side](http://www.maydaymystery.org/mayday/offsite/letterjan1200/polar.jpg). On [February 23](http://www.maydaymystery.org/mayday/texts/box022300.html) another [polar grid](http://www.maydaymystery.org/mayday/offsite/grail_2_23_00/bag/page7.jpg) accompanies [a question about the 1991 diagram](http://www.maydaymystery.org/mayday/offsite/grail_2_23_00/bag/page6.jpg). Compare the **National 12-187** markings. The sheets share a design. Zero is **at the bottom**, with 180 at the top.

| Scan | Grid center in pixels | Horizontal and vertical radii | Clockwise tilt |
| --- | --- | --- | ---: |
| January, 800 × 1057 | 433.0, 530.8 | 489.6, 494.5 | 0.06° |
| February, 500 × 723 | 249.9, 365.4 | 340.5, 339.5 | 1.04° |

The sides are clipped. To avoid counting absent lines as blank paper I used sectors above and below the center. In both scans the strongest periodic variation along a radius is **50 cycles**. The script detects 50 individual peaks in January and 49 in February, missing the second near the hub. Every fifth ring is emphasized. In a 60° sector the successive five-ring bands give 6, 12, 30, 30, 60, 60, 60, 60, 60, 60 cycles. That means rays at **10°, 5°, 2°, 2°, then 1°**. The image headers suggest 150 and 300 dots per inch respectively, with quite different implied paper sizes. They cannot safely set the size of the newspaper wheel on the paper.

## Two tempting rules fail exactly

* Put one corner of a regular 22-gon on a whole-degree mark. Each step is 180/11 degrees. **Only its opposite can also be exactly on a whole-degree mark.** No rotation or enlargement can fix that.
* Put the perimeter on an integer ring. The midpoints of chords spanning k steps lie at radius fraction cos(kπ/22). For a perimeter on ring 50 they would fall at 49.49, 47.97, 45.48, 42.06, 37.79, 32.74, 27.03, 20.77, 14.09, 7.12 and **0**. None except zero can be exact on this scale or any whole-ring scale.

For the second claim, let x = 2 cos(kπ/22). The recurrence P₀ = 2, P₁ = x, Pₙ = xPₙ₋₁ − Pₙ₋₂ gives twice the cosine of n times the angle. Hence P₄₄(x) = 2. This is a monic integer polynomial equation, so a rational root must be an integer. For k = 1 to 10, the only candidate between zero and two is one. That would require an angle of 60°, impossible for integral k here.

A paper overlay could still be a useful **approximate** measuring device. The invitation to use a lever has a good answer at the hub. Its words alone leave the choice of orientation, size and object of measurement open.

[Reproduce the checks](../scripts/check_polar.py) · [Spacings by scan](../evidence/polar-paper.csv) · [Paths by separation](../evidence/polar-chords.csv)
