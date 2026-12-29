# Letters, deliveries and records of the investigation

[The source register](witnesses.tsv) identifies **427 distinct files**. A number beginning with W is our reference for a public source outside [the publication index](index.md). A file can contain several messages, an exchange, a collection of clippings or a single photograph. It can also be a reader’s own contribution. These numbers count neither authors nor letters.

Try [the letter to Repubgirl](http://www.maydaymystery.org/mayday/texts/friend12.html). It is **W019**, called **friend12** on disk, listed **thirteenth** in [Hance’s earlier index](https://web.archive.org/web/20011006230747id_/http://www.maydaymystery.org:80/mayday/recent.html). That last number is a sequence position. We have no exact date from that line. The [October 22, 2000 capture](https://web.archive.org/web/20001022220519id_/http://azstarnet.com:80/~bhance/mayday/texts/friend12.html) and the file used here agree in all 1,574 bytes. The separate WordPerfect download was empty. Read [the paired letters and later reply](../chapters/game.md).

[Browse the questions by file](mail.md) · [Search with the publication records](../explore/readers.html) · [Check the invitations](../chapters/recruitment.md) · [Notes on all 427 files](../evidence/participation.md)

## Where to start

| Question | Sources | Analysis |
| --- | --- | --- |
| Who is at the meeting if a visitor sees nobody? | [W003](http://www.maydaymystery.org/mayday/texts/hance.html) | [The assembly](../chapters/assembly.md) |
| Did people really meet over the notices? | [W393](http://www.maydaymystery.org/mayday/meeting.html) and [W394, WordPerfect](http://www.maydaymystery.org/mayday/texts/HanceHowtodothemeeting.wpd) | [Meetings](../chapters/meeting.md) |
| Did the writers use material their readers supplied? | [W087](http://www.maydaymystery.org/mayday/texts/freaks94.html) and [the April 2000 list](https://web.archive.org/web/20000423192341id_/http://azstarnet.com/~bhance/mayday/texts/index.html) | [The two margins](../chapters/margins.md) |
| What did they ask Jessica to do? | [W136](http://www.maydaymystery.org/mayday/texts/repub021401.html) and [W146](http://www.maydaymystery.org/mayday/texts/freaks128.html) | [The workbooks](../chapters/workbooks.md) |
| What was sent from Chicago? | [W208](http://www.maydaymystery.org/mayday/texts/freaks165.html), [W209](http://www.maydaymystery.org/mayday/texts/delivery04162004.html) and [W210](http://www.maydaymystery.org/mayday/texts/delivery04232004.html) | [The envelope and the coins](../chapters/postmark.md) |

## Which page did a message come through?

[Look up the original page labels](../evidence/replies.tsv), including misspellings, in 212 of the 427 files. [Compare the replies within each day](../evidence/reply-days.tsv) or [read the examples](../chapters/forms.md). A page named in a form can identify a clue and still tell us very little about who wrote the reply.

## How to read the dates

The [news index](http://www.maydaymystery.org/mayday/recent.html) links directly to 393 of these files. Its calendar labels and the dates inside the files are different observations. We retain them separately, including mistakes.

* **index_labels** keeps the distinct numeric dates in the first field of the enclosing table row for a direct link. 234 files have such a label. If a URL is reused the labels run from the bottom of the page upward. The field does not supply dates by inference from filenames, narrative dates or a heading higher on the page.
* **header_dates** keeps each parseable mail-style Date, Sent or Fecha line with a clock time in a text or HTML file. There are 225 occurrences on 212 files. We include hidden comments, displayed headers, replies and forwarded material in file order. The calendar day stays in the stated time zone. [W136](http://www.maydaymystery.org/mayday/texts/repub021401.html) has February 20 before February 14, 2001, because of forwarding.
* [W075](http://www.maydaymystery.org/mayday/texts/freaks85.html) actually says **Thu, 23 Mar 100**. The literal calendar parse is 0100-03-23. [The sequence of letters and postmarks](../chapters/envelopes.md) puts this in March 2000. March 23 was a Thursday that year. We retain the literal reading in the source register and leave the sort date blank.
* **98 files have both kinds of date**. At least one pair of dates agrees on 87. The other eleven are W165, W166, W183, W193, W246, W256, W274, W286, W290, W334 and W335. [W290](http://www.maydaymystery.org/mayday/texts/email06222008.html) has June 22 in a header and May 14 in the index. A posting delay cannot account for every discrepancy.
* **79 files have neither field filled**. A blank can mean the evidence is on a picture, in surrounding prose or even on a separate page. W209 is an example. For claims about availability, look for a dated capture, a reader quoting the page or a contemporary print source.

The numbering follows our initial pass through the site, with later additions kept at the end to preserve existing references. The nine files [W399](http://www.maydaymystery.org/mayday/texts/freaks64.html) through [W407](http://www.maydaymystery.org/mayday/texts/freaks72.html) fit between messages 63 and 73 in early 2000. The index sends both February 2 and February 8, 2005 to [message 175](http://www.maydaymystery.org/mayday/texts/freaks175.html). The comparative researcher found [the actual 176, W409](http://www.maydaymystery.org/mayday/texts/freaks176.html). See [the advance notices study](../comparative/warnings.md).

## Keeping a checkable copy

Every source in the register has a nonempty local copy in this investigation. The 427 files total **2,061,215 bytes**. The repository keeps the URLs, byte counts and SHA-256 digests alongside our findings. The research cache stays local. An HTML file can link to many enclosures. A match for that file alone says nothing about changes to the separate scans. Additional copies and [dated comparisons](../evidence/captures.csv) are recorded where used.

From the repository root, [the checker](../scripts/check_witnesses.py) uses Python with requests, beautifulsoup4 and lxml.

```sh
python scripts/check_witnesses.py --fetch W019
python scripts/check_witnesses.py --fetch --dates
python scripts/check_witnesses.py --dates
```

The first fetches a missing copy of the named page. The second requests missing files across the full register, including the separate news index. The last works offline and reports date mismatches. Existing copies are preserved. A changed digest calls for a comparison with the archived version. An edit may be as simple as another reader leaving a comment.

This is a fixed set for reviewing prior work. There are missing attachments, places where a mailing is only described, and discussions elsewhere. A gap in this list cannot establish that nobody had an answer.
