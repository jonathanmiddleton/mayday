# The hand outside the frame

The [December 2010 announcement](http://www.maydaymystery.org/mayday/offsite/10-dec8.jpg) puts a white arrow over an arm. The camera has its own operator behind it. A person at the edge of the scene points toward the camera, and the page ends before we see who that is.

**The arm belongs to cinematographer Sam Leavitt.** The [Cinémathèque française has a full print](https://www.cinematheque.fr/objet/1156.html) and identifies him on the right in his hat. Compare [the photograph at full size](https://www.cinematheque.fr/storage/file_manager_files/nos/objets-des-collections/tournage-de-the-crimson-kimono-samuel-fuller-1959.jpg). Follow the white sleeve back from the pointing finger. Right where the Wildcat image cuts out, the sleeve turns up to the shoulder of the man in the hat. Farther down at the right a different man is partially visible.

## Who is doing what?

| In the production still | Independent check |
| --- | --- |
| Sunglasses, facing the camera | Director **Samuel Fuller**. The [credit in *L.A. Noir*, by Alain Silver and James Ursini](https://fliphtml5.com/nphfv/nwcj/L.A._Noir%3A_The_City_As_Character/) specifies the film, district and sunglasses. |
| In front of the camera | The Cinémathèque identifies **Fuji**, playing **Shuto** in *The Crimson Kimono* (1959). The institution describes the setup for a shot in the 28th minute. He flees after taking cover near the white truck. |
| At the right in a hat | **Sam Leavitt**, director of photography. See the [AFI credits](https://catalog.afi.com/Film/53600-THE-CRIMSON-KIMONO). He won an [Academy Award that year](https://www.oscars.org/oscars/ceremonies/1959) for his black and white work on *The Defiant Ones*. |
| Directly behind the camera | I have no identification for this operator. A film credit alone does not establish which person is standing in which place. |

This corrects two tentative attributions. [Tiresias and Mr. Wyatt in December 2010](http://www.maydaymystery.org/mayday/texts/10-dec1.html) had already found the film, the director and the book. Tiresias suggested a character called George Yoshinaga for the arm. Ken later compared the gesture to a statue of Richard Baxter. [Hyacinth's April 2017 account](https://www.maydaymystery.com/index.php?title=12/1/10&oldid=275) explicitly left the arm unidentified and suggested Leavitt for the man in plaid. The museum's January 2018 catalogue entry fills the gap.

Hyacinth also offered a **specific scene** before that catalogue entry. The [source of the later April 2017 edit](https://www.maydaymystery.com/index.php?title=12/1/10&oldid=279&action=edit) sets the start at 451 seconds. The [title metadata](https://www.youtube.com/oembed?url=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3Dkytt0_cfYIA&format=json) identify part **three**. Seven minutes and 31 seconds into a third installment after two roughly ten-minute installments would fall in the 28th minute. Our early reviewer established that the duration of part one is 9 minutes and 57 seconds. The exact break after part two remains unverified. I give Hyacinth credit for pointing to the likely scene separately from identifying Leavitt.

## Is it the very same photograph?

The versions have different tilts, shading and visible edges. I checked streetscape and equipment in both pictures, masking out the arrow and the arm. With one affine transform to account for cropping, rotation and stretch, **403 of 432** tentative feature matches fit within the chosen 2.9-pixel threshold. The median residual among those 403 is 0.53 pixel in the ad. Feature matches need not be independent. A sign or a wheel can supply many of them.

Measure pixels from the top left of each original file. The last white pixel of the arrow is at **(1081, 577)** on the 1140 × 851 page. On the 1887 × 2390 print this falls at about **(1572, 1444)**. Change the match threshold for descriptors and allow perspective as well. All six fits put the tip between x = 1568 and 1573, y = 1442 and 1447. Go ten pixels lower in the small image and the corresponding point is on the hand. The tip itself stops just above a pale line on the road that visually runs into the index finger. Hyacinth's other question about the intended target survives the check.

[Reproduce the fit](../scripts/check_camera.py) · [Six comparisons](../evidence/camera.csv), made with OpenCV 5.1.0. Small numerical changes with software versions are possible.

## Which direction are we looking?

Look for **Hotel New Palace** just above the van on the right. The [1938 postcard in the Weller Street section of the Water and Power Associates collection](https://www.waterandpower.org/museum/Early_City_Views%20%281925%20%2B%29_5_of_8.html) looks up the same block. It identifies the hotel at 118 Weller Street. The [*Pacific Citizen*, June 22, 1984, p. 2](https://pacificcitizen.org/wp-content/uploads/archives-menu/Vol.098_%2324_Jun_22_1984.pdf#page=2), independently places it at 118. The street today honors astronaut Ellison Onizuka. The white tower behind it is **Los Angeles City Hall**.

[Hyacinth's 2018 revision](https://www.maydaymystery.com/index.php?title=12/1/10&oldid=829) locates the view near Second and San Pedro and calls the direction northeast. The street is right. Check the compass with the public junctions on today's map. From [Second and San Pedro](https://www.openstreetmap.org/node/11332606249/history/3) to [Onizuka at First](https://www.openstreetmap.org/node/279049413/history/3) the bearing is **3.7° west of north**. To the [City Hall coordinates printed with Jenny Geddes in 2023](jenny.md) it is **13.6° west of north**. The tower is to the left of the street's vanishing point, just where we would expect it. The modern junctions constrain direction without fixing exactly where the photographer stood. Map points © OpenStreetMap contributors, [ODbL](https://www.openstreetmap.org/copyright).

## What the eye misses

Two earlier readings are especially helpful here.

* Just a nobody recognized [the White Queen, chapter V of *Through the Looking-Glass*](https://www.gutenberg.org/cache/epub/12/pg12-images.html#chap05). Memory can run forward. Her example involves a man in prison before his trial, with the crime itself still to come. She then cries out before she has pricked her finger.
* Beacon identified [the opening of episode 3 of Joyce's *Ulysses*](https://www.gutenberg.org/cache/epub/4300/pg4300-images.html). Stephen closes his eyes and tests what he can tell about his surroundings. Search for **ineluctable modality of the visible** a second time in episode 15. This time he moves a lit match toward his eye and away from it. The eye gets a flat picture. The mind has to infer distance. Both scenes help with a deliberately incomplete photograph.

There is a reason to check the hypothesis against a later page. [May 2024, item 8](http://www.maydaymystery.org/mayday/offsite/mayday05012024/001.JPG) refers back to December 1, 2010, level I. At the top of that very page is the [Tacitus quotation about two conspicuously absent portraits](absent.md). The only identifying mark the December page leaves of Leavitt is his gesture. This is a possible payoff for restoring the picture. The later page gives a date and level. It never spells out the connection to the gesture.

For another kind of presence on this page, see [the last sentence and its reply](speaker.md).
