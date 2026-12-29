# Inputs for the spreadsheet comparison

These two small archives let the three [spreadsheet checks](../gestalt.md) run offline. The first contains references and vote counts. The second contains the locations of two word families. Neither contains a Bible translation or a reader’s workbook.

## Cross references

[OpenBible.info, *Bible Cross References*](https://www.openbible.info/labs/cross-references/), [full file](https://a.openbible.info/data/cross-references.zip), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [The copy here](cross-references-2026-12-28.zip) is unmodified except for the name. Its internal heading dates it December 28, 2026. The upstream file changes. SHA-256 of the ZIP is `3885875828b7211fe31c3f7a08fe310a4b866e21a1a534c492b37c4882e72358`.

The scripts filter references, expand ranges, count pairs and relate them to this particular list. The derived reference tables are also available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The site credits the *Treasury of Scripture Knowledge* as a principal source. Compare the [printed volume](https://archive.org/details/treasuryofscript0000rato). Directions, target boundaries and individual references can differ.

## Word counts

[gestalt-senses.tsv.gz](gestalt-senses.tsv.gz) records two bits per verse and translation. The rows cover 31,102 verses in the Protestant canon. A 1 indicates an eye or sight word, 2 an ear or hearing word, 3 both, 0 neither. [The script](../../scripts/check_gestalt.py) spells out the English forms and can rebuild the table with `--rebuild-census`. The raw flags include the two hint verses. The search turns those off only for the window comparisons.

To verify the underlying inputs, save the following [eBible](https://ebible.org/Scriptures/) verse-per-line archives to `.research/ext/` under the local names shown and add `--verify-texts` to the first command in [the procedure](../gestalt.md). For the optional `--check-sheet` put [the workbook](http://www.maydaymystery.org/mayday/texts/Scriptures.xls) in `.research/texts/`. A newer file with the same name may have a different hash. The word check compares the data produced.

| Source | Local name | SHA-256 of the input used |
| --- | --- | --- |
| [King James Version](https://ebible.org/Scriptures/eng-kjv_vpl.zip) | `eng-kjv-vpl.zip` | `ada5db37d5fd3e6010d8c85fe60a4c88d52b19e2b0e67c082e5e31842df8ac17` |
| [American Standard Version](https://ebible.org/Scriptures/eng-asv_vpl.zip) | `eng-asv-vpl.zip` | `8e6cf021ebc18e10865fbd53a908950ea3992f9e63060d835dd65b35a20389ca` |
| [Jessica’s spreadsheet](https://web.archive.org/web/20040725184651id_/http://www.maydaymystery.org:80/mayday/texts/Scriptures.xls) | `Scriptures.xls` | `5aa499dd9dd8dcac911412621bc38da7821d8ea78c1ff00e19326e40db24d0b2` |
