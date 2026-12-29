# Why are there more ones than threes?

The [December 2009 frame](http://www.maydaymystery.org/mayday/offsite/09-dec9.jpg) goes clockwise from top through **49 ones, 11 twos, 42 threes, 11 fours**. [Hyacinth’s count](https://www.maydaymystery.com/index.php?title=12/9/09&oldid=302) is right. Add them to get 113. One date inside the frame, May 1, 2003, identifies [69.1](http://www.maydaymystery.org/mayday/offsite/03-may1.jpg), with [62 numbered points](longitude.md) on the globe.

An intriguing coincidence involves the **title** readers associated with the [disc just before the ad](parting.md). *Parting Hand* is at **113** in the [*Southern Harmony* index](https://www.christianharmony.org/books/SoH1854.html) and **62** in the [1991 *Sacred Harp* index](https://fasola.org/indexes/1991/?v=title). Compare [Beacon, Brian and Carpenter](http://www.maydaymystery.org/mayday/texts/delivery10012009.html) and the [earlier review](../prior/mail-late-notes.md#w328w330--a-date-on-one-object-matches-the-issue-date-of-another). The December 2003 notice [70.1](http://www.maydaymystery.org/mayday/offsite/03-dec3.jpg) even mentions the New York State convention.

I think this is a poor guide to intent, for two reasons.

## How much room is there?

The other investigator suggested checking the width. [Two copies](https://image.isu.pub/091209115438-77150877646d4056993046f4bb149b9d/jpg/page_7.jpg) of the same printing permit a check at different resolutions. Count dark strokes through the stems, then fit equally spaced centers to each side.

| Image | Spacing in ones, pixels | Spacing in threes | Ratio |
|---|---:|---:|---:|
| Hance clipping | 13.293 | 15.333 | .86696 |
| Whole newspaper | 18.484 | 21.325 | .86678 |
| Arial example in font units | 987 | 1,139 | .86655 |

The third row is a **control**, not a typeface identification. The font’s normal repeated pair *11* closes up by 152 units. Turn off kerning and all the digits have the same advance. The last 1 on the line does not precede another 1, so allow that 152 back once. With two to six pixels left over **in total** for the ends of each side, the largest number of repeated digits fitting the measured spans is **49, 11, 42, 11** in both images. The last digit of 113 changes if we allow eight pixels. This accounts rather well for a difference that looks numerically suggestive.

## How much freedom is there?

There are 140 shared normalized titles in the two indexes, 146 ordered page pairs. Only *Parting Hand* has the pair 113 then 62. Relax the choice to totals of any complete sides of the frame and any globe label. **Four** page pairs now work in that direction and three in reverse. The shared title is the only one with *hand* as a separate word in both indexes. But it was already known to the readers before this comparison.

The [convention minutes](convention.md) give an even better control. Choosing 62 to close a gathering was routine there. I would keep the disc title and the cards as a possible joke. I would give the number of digits very little additional weight.

To reproduce, use only the two JPEGs and the title indexes linked above. Run [the pixel check](border.py) with Pillow and [the catalogue comparison](parting.py) with standard Python. Optional `--font /path/to/Arial.ttf` uses HarfBuzz’s `hb-shape` to test the width explanation.

```
python3 -B comparative/border.py 09-dec9.jpg page_7.jpg
python3 -B comparative/parting.py --titles SoH1854.html harp.html
```

The script checks source hashes for both images. Different thresholds can merge or split counts on the line of threes, so it prints five thresholds. The intermediate value 128 gives the same counts at all the selected slices in both editions.
