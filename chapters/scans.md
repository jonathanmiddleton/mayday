# Which day did the newspaper print?

Bryan Hance preserved the notices that reached him and his readers. Years later **nimaid** scanned copies of the *Arizona Daily Wildcat* at the University of Arizona's Special Collections. The [collector’s account and inventory](https://github.com/nimaid/maydaymystery/blob/2bc34341b92f4c8989779b4bb744833912bfdc50/texts/My%20Scans/README.md#L1-L42) distinguish the bound and loose copies and lead to the [high resolution scans](https://archive.org/download/MayDayMystery/scans/). Our review of earlier work outside Hance's archive located this set and flagged the conflicts for 1993, 1994 and 1999. We checked every PDF against the corresponding notice.

All **26 pages** match the expected ad. **Thirteen** actually show a complete issue date and page number. This matters when the story uses a different date. Look just above the heading of the ad in each of the following.

| Library copy | Printed date | What changes |
| --- | --- | --- |
| [1988, p. 16](https://archive.org/download/MayDayMystery/scans/1988-04-27_page16.pdf) | Wed, April 27 | The day promised twice in advance. The same piece is dated both April 27 and May 1 in later ads. |
| [1989, p. 24](https://archive.org/download/MayDayMystery/scans/1989-05-01_page24.pdf) | Mon, May 1 | The damaged digits at the end of the date in [Hance’s clipping](http://www.maydaymystery.org/mayday/offsite/89-may1.gif) survive here. |
| [1994, p. 16](https://archive.org/download/MayDayMystery/scans/1994-04-29_page16.pdf) | Fri, April 29 | Confirms a [delivery list from 2000](http://www.maydaymystery.org/mayday/texts/box022300.html) that linked the Friday date to the page for Sunday. |
| [2005, p. 11](https://archive.org/download/MayDayMystery/scans/2005-04-29_page11.pdf) | Fri, April 29 | A second Friday issue for a Sunday May Day. |

The other complete headers give May 1 in 1990, 1992, 1995, 1996, 2000, 2002, 2007, 2008 and 2009. The [1998 paper](https://archive.org/download/MayDayMystery/scans/1998-05-01_page20.pdf) preserves Friday, May 1, 19… by the fold and page 20 on the left. Its own ad supplies 1998. I kept this corroboration separate from the thirteen.

## Where the file label is the evidence

**May 1993.** In [the first inventory](https://github.com/nimaid/maydaymystery/blob/9e4c4f522af07f3a4f0d8eb5eef8f7aee8c37831/texts/My%20Scans/README.md#L23-L54) Saturday the 1st and Monday the 3rd both occur. [An edit minutes later](https://github.com/nimaid/maydaymystery/blob/08173aeef7d8716d01c435f9ebc0d3c2245eff89/texts/My%20Scans/README.md#L23) retains Monday. The [page 16 scan](https://archive.org/download/MayDayMystery/scans/1993-05-03_page16.pdf) carries an advertisement label and a May Day heading, with no running date. I would look in the Monday paper first. Counting both the inventory and its PDF name as two independent witnesses would exaggerate the case.

**May 1999.** The collector labels [page 24](https://archive.org/download/MayDayMystery/scans/1999-04-30_page24.pdf) Friday, April 30. Again the scan starts below the date. [Hance's contemporary log](https://web.archive.org/web/19991002203507id_/http://www.azstarnet.com/~bhance/mayday/update.html) reports Thursday, April 29 and identifies the story on the page. Keep Thursday as the stronger report. A reader starting with only the name of the later file would get a different answer.

The [page inventory](../evidence/bound.tsv) records the copy, its checksum and page within the PDF, the collector's day and folio and what I actually read. Blank fields in the last two readings mean no complete date or folio seen. For the two most recent entries an [independent set of complete issues](calendar.md) establishes the publication dates. There is a [separate study of the handwriting](hilt.md) in two copies twenty years apart.

## Can a piece of one notice pass for another?

The danger is real. The [2008 May page](https://archive.org/download/MayDayMystery/scans/2008-05-01_page13.pdf) gives **580** matching points in the wrong candidate, [December 2016](http://www.maydaymystery.org/mayday/texts/16-dec7.html). As [Sarah T noticed](../prior/by-notice/101.md#q-corner), the illustration of the souls under the altar is in both. The full 2008 match has 2,246 points. A small region of a genuine page can give a quite convincing wrong answer to a question about the whole.

I compared every library page to **all 26** corresponding archive pictures in a single search, without supplying the year or the text to the matcher. The [full results](../evidence/bound-matches.tsv) show the winner, the next best identification and the number and spread of the points. The weakest winner still has 133 inliers. Even after merging points rounded to the same pixel it has 106 locations. Every winning group spans at least 42% of its archive picture by convex hull area. This tests identification within a known set. The scan labels supplied the expected results in advance. Identifying a picture can never supply a date missing from the paper.

To repeat, save the 25 original PDFs by their decoded names under `.research/ext/scans/` and the corresponding [Hance images](../evidence/sources.tsv) at `.research/offsite/` with the same path below `offsite/`. Use [check_bound.py](../scripts/check_bound.py) from the repository root with PyMuPDF, Pillow, NumPy and OpenCV. The script verifies the files against the PDF checksums. It renders a gray page at 1,250 pixels wide, compares local SIFT features, keeps nearest distances below 80% of the runner-up distance and fits an affine map per candidate with a five-pixel tolerance. The recorded run used PyMuPDF 2.3, NumPy 2.5.5 and OpenCV 5.1.0. Counts can vary across builds. Run with `--write` to save fresh measurements. The wider [calendar](../evidence/calendar.tsv) retains the original entry dates.
