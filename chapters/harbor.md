# The ticket to the Golden Gate

One photograph in the mystery can be checked even though the relevant museum shop page is gone. It also gives us a good test of one of the more seductive numerical coincidences in the story.

On June 25, 2008 a [writer signing N. Bohr](http://www.maydaymystery.org/mayday/texts/freaks204.html) announces the **478th** anniversary of the presentation of the Augsburg Confession and promises something significant by mail. Hance reports receiving [a red ticket marked 478](http://www.maydaymystery.org/mayday/offsite/letter06252008/ticket.jpg) and [a photograph of a picture under glass](http://www.maydaymystery.org/mayday/offsite/letter06252008/photo_front.jpg). A large ship floats beside a broken-looking bridge. Ceiling lights are reflected in the glass.

## A photograph taken at an angle

On July 15 [sjwk linked a museum page](http://www.maydaymystery.org/mayday/texts/letter06252008.html) identifying the Golden Gate Bridge under construction. JHessick agreed. I recovered the [museum's listing archived in 2006](https://web.archive.org/web/20061228161450id_/http://www.sfmuseum.com/treasure/detail.aspx?ID=187) and the [associated photograph archived in 2004](https://web.archive.org/web/20041112120335id_/http://www.sfmuseum.com/treasure/images/gg-6377l.jpg). The catalogue gives **Moulin Studios, *Construction of the Golden Gate Bridge* No. 10, gg-6377-MS**. The [studio documented construction](https://www.christies.com.cn/lot/lot-1089125). The [Bridge District's construction dates](https://www.goldengate.org/bridge/history-research/moments-events/key-dates/) place the start of the suspended structure on June 18, 1936 and the joining of the two sections in November. Look at the short section sticking out from the tower. This view is from **1936**, with most of the crossing still to go.

I was initially sceptical of the picture match. The relative size of ship and tower looks quite different, and so do the heights of the cables. One possibility is two exposures made a few minutes apart. Another is the distortion of photographing a print from one side. A [larger photograph of a Celestial Arts print](https://i.ebayimg.com/images/g/MIAAAOSw60th5lMR/s-l1600.jpg) in a [resale listing](https://www.ebay.com/itm/165519152212) is sharp enough to tell. The test does not require the sender to have had the same edition of the print.

1. Check the print against the little museum picture. I found **146 matching pairs of features** spanning the ship and bridge, with a median discrepancy of **0.35 pixel** in the small picture.
2. Compare the larger print with the mailed scan. Use the ship area only. Fit a single perspective transformation of a flat picture. **174 pairs** agree, median difference **0.83 pixel**. Fitting just a shift, rotation, stretch and shear to the same features gives **10.16 pixels**.
3. If the change in viewpoint explains the discrepancy, that same transformation should also take us to the unfinished bridge and the tiny motorboat below it, well outside the area used for the fit. I marked approximate positions on both files and tested them.

| Detail | Observed in the mailing, x and y | Predicted from the ship | Error, pixels | Error without perspective |
| --- | ---: | ---: | ---: | ---: |
| Tower top | 64, 181 | 45, 173 | 21 | 397 |
| Base of crane | 138, 486 | 124, 491 | 15 | 210 |
| Platform tip | 177, 513 | 169, 515 | 8 | 164 |
| Little boat | 267, 718 | 260, 725 | 9 | 98 |

Coordinates start at the top left of the 1,221 × 825 scan. These are [visual landmarks](../evidence/harbor-holdout.csv), outside the fitting area, although I had seen the whole picture. Errors increase with distance from the ship. Lens distortion and the precise placement of a mark matter too. [Matched features](../evidence/harbor-matches.csv) and [reproducible test](../scripts/check_harbor.py). The most economical explanation is the same photograph, including the little boat in the same position.

### Which ship?

The ship in the print has several tiers of horizontal yards. That weighs against JHessick's candidate, the [three-masted schooner *C. A. Thayer*](https://www.nps.gov/places/c-a-thayer.htm). Compare the [rigging definitions on page 21](https://www.npshistory.com/publications/sama/derby-vessels.pdf#page=21). Another famous San Francisco square-rigger, *Balclutha*, then called *Pacific Queen*, is recorded sailing from San Diego on July 4, calling at San Geronimo Island, Mexico, and reaching Long Beach on September 10. See the [historic ship study, movement record](https://tile.loc.gov/storage-services/master/pnp/habshaer/ca/ca1400/ca1493/data/ca1493data.pdf#page=155). That puts her away for much of the construction window.

An [August 1936 newspaper story](https://oregonnews.uoregon.edu/lccn/sn96088460/1936-08-22/ed-1/seq-13/) places the *Star of Finland* at anchor off Sausalito. That makes her worth considering. The [Coast Guard record](https://vesselhistory.marad.dot.gov/documents/Kaiulani_6049_001.pdf#page=3) describes a three-masted bark. I cannot establish a match to the rig in this nearly end-on view. The museum page names the bridge and the studio, leaving the ship unnamed. The identification of the print stands independently of her name.

## Does a fourth district follow?

For an earlier test of G and D together, compare [the dates on the 2002 globe with the three banknote fragments opposite](redemption.md).

Three [bank seals in the May 2008 ad](bible.md) show A for Boston, E for Richmond and L for San Francisco. The invitation announcing the **478th** sits in the L quarter. The ticket for that anniversary came with a view of San Francisco. That is an unusually concrete check on a link between the travel and the money.

There is no visible fourth bank seal, though that corner does show the **fourth** trumpet. [District 4 is D, Cleveland](https://www.uscurrency.gov/denominations/bank-note-identifiers). Both the Bohr message and Hance's account actually specify **Cleveland** as the destination of the envelope. Why take this any further? Look at [February 8, 1989, item 1](http://www.maydaymystery.org/mayday/offsite/89-feb8.gif).

The second number given for identifying couriers is **D47862515B**. The middle of this correspondence is striking. A ticket marked **478** was posted on **6/25** to a city whose Federal Reserve letter is **D**. The first seven characters agree. The appointment in that same item of 1989 is for **[Ascension](ascension.md)**. And in 2008 Ascension fell on May Day. I checked [the November 2002 capture](https://web.archive.org/web/20021109025920id_/http://maydaymystery.org/mayday/offsite/89-feb8.gif) against the live GIF. The files agree byte for byte. This detail demonstrably predates 2008.

There are reasons for restraint.

* [sjwk located an exact counterpart](reckoning.md) for the 1987 number on a dollar delivered in February 2000. [Craig](../prior/catalogues.md) and [R.C. Christian](http://www.maydaymystery.org/mayday/texts/89-feb8.html) extended the district reading. The district identifies the issuing bank, which need not be where a note was printed or handled. I found no matching note for either 1989 number.
* A person looking for 625 will also find it at the end of the digits in **K90370625A** in [1987](http://www.maydaymystery.org/mayday/offsite/87-may1.jpg). The other 1989 string ends its digits with 0928, like the date of [the preceding September's deposit story](http://www.maydaymystery.org/mayday/offsite/88-sept28.jpg). The placements vary. **K74724881C** in [March 1990](http://www.maydaymystery.org/mayday/offsite/90-mar21.jpg) has neither feature.
* I have no independent account of the final **15B** or evidence that the writers in 1989 could have anticipated where Hance would receive mail. Anyone selecting an old string later already had decades of dates, addresses and numbers to choose from.

I would put Cleveland first among candidate districts for the gap and leave the gap open. A later reference back to a pre-existing detail and a coincidence remain credible explanations. A prediction of the recipient's future is unnecessary.
