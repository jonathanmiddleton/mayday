# What were readers asked to do?

[The question before the search](participation-plan.md) · [Reading notes for every file](participation.tsv) · [Word counts](participation-screen.tsv) · [URLs and dates](../prior/witnesses.tsv)

The clearest offer of paid work turns up **four times**. All four messages belong to one conversation in June 2000. [A February 2002 message](http://www.maydaymystery.org/mayday/texts/freaks134.html) comes closer to saying that Bryan Hance belonged. It qualifies that statement twice. It reports the view of the Dallas section, and even they consider Hance **practically** one of their own. The same message promises a reward to anyone who helps.

## How to use the files

Look up a W number in the notes and use the same number in the [source register](../prior/witnesses.tsv). The register distinguishes the date on the index from dates in the documents. For instance, [W019](http://www.maydaymystery.org/mayday/texts/friend12.html) suggests an assignment to Repubgirl. [W122](http://www.maydaymystery.org/mayday/texts/jessica_xls.html) records a different reader, Jessica, doing both sorts. Check [the history of the assignment](../chapters/workbooks.md) for the reader’s own report.

Each line in the notes picks one reason to consult a file. The main labels are *prompt* for something to try, *reply* for evidence about what happened, *claim* for a report from or about the supposed association, *theory* for a proposed explanation, and *incidental* for other material. Three narrower labels flag a *welcome* or discussion of inclusion, an *offer* of paid work to Hance, and a *reward* or gift. For example W155, the Dallas reference above, is under *reward*. The labels overlap in meaning. Read the note and source before drawing an inference. A news report, a translated message and two versions of the same letter can all have individual rows.

## How much a keyword search would miss

I first collected passages containing language connected with belonging, work, organization or publication. After missing, among other things, [the door](http://www.maydaymystery.org/mayday/texts/hance2.html) and [the risk of losing a chance to participate](http://www.maydaymystery.org/mayday/texts/friend28.html), I added a second group of terms. I kept the results separate and reviewed material outside both lists too.

| Files reached | Count | Marked *welcome* | Marked *offer* |
| --- | ---: | ---: | ---: |
| First four lists, with or without other matches | 142 | 6 | 3 |
| Additional terms only | 60 | 3 | 1 |
| Other text files | 219 | 9 | 0 |
| Images as the primary file | 6 | 0 | 0 |
| Total | 427 | 18 | 4 |

The search alone misses half the places I marked for a welcome, including the question of meeting on the right side of a future judgment. It also picks up historical societies, job titles in a story and words inside a reader’s own theory. Numbers in the five search columns count matches, including repetitions. A blank means the file was an image.

The [script](../scripts/screen_participation.py) gives the exact expressions. It checks the 427 file hashes, reads HTML as visible text, handles the WordPerfect document with `wpd2text`, and checks the counts and the one-to-one join. Run `python scripts/check_witnesses.py --fetch` to fill a missing cache, then `python scripts/screen_participation.py` from the repository root with Beautiful Soup, lxml and libwpd installed. Set `WPD2TEXT` to the program path if necessary. A changed source will need a version check.

I used extracts, the files themselves and the separate reviewers’ work for the notes, with closer reading where membership was in question. The automatic counts cover the primary files only. A scan, a recording or a spreadsheet linked from an HTML page can contain the most important evidence. I have not attempted a word count for all such attachments. Other readers’ correspondence, private responses and files lost during changes of host could change the picture considerably. These are pointers into the surviving public archive. No inference about the number of members, the number of authors or the frequency of recruitment follows from the totals.
