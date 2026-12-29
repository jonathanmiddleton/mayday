# What was already known

Each row records one independently checkable item of earlier public work. The unit is a question that could receive a different answer from the question on the next row. A translation, an attribution, a source identification, a proof and a proposed interpretation can have different histories, even on the same printed page. A complete solution to one such question need have no bearing on the authorship of the whole series.

The tab-separated files use UTF-8. The header is

```
entry	item	clue	result	standing	credit	when	source	check	note
```

| Field | Meaning |
| --- | --- |
| entry | ID of the notice, from [the cast index](../evidence/cast.tsv). S1–S4 are supplements. Additional witness collections are labelled separately. |
| item | Stable short identifier within the notice, using lowercase English words separated by hyphens. |
| clue | A short description of the question and where to find it. |
| result | What the prior reader or publication actually found, paraphrased. |
| standing | **solved** for a checkable local answer with a convincing match, **partial** for a real identification that leaves a material part of that question open, **proposed** for a consequential but unverified lead, **refuted** for a prior apparent answer that fails a concrete check, **none** if no qualifying result was located for the notice. |
| credit | Public display name or publication, never contact information. This credits an attested contributor. Several people can have reached the same answer. |
| when | Date of the contribution as recorded, ISO where unambiguous, otherwise the available precision or 'undated'. A later comment about an earlier ad keeps its own date. |
| source | Public URL where the prior claim was found. A comment on a different page can solve an earlier question. |
| check | An independent source URL, a primary image URL or a short reproducible check. |
| note | Limits, competing answers or additional credit, if needed. |

A reader may mention a name, transcribe a line, propose a resemblance, or document a genuine solution. The first two alone do not count as a solve. Each credit refers to publicly available material located during this investigation. Private exchanges, conversations in closed groups, lost pages and unindexed material can contain earlier work. Absence from this register cannot establish priority. The original site sometimes combines notices, letters and comments or gives inconsistent dates. Where necessary the publication index preserves these distinctions.

The scope is public interpretation of the printed puzzles, including their mathematical, historical, visual, linguistic, geographical and literary questions. This register does not publish personal contact details, secret messages, methods of attacking cryptographic protections, private source files or scans of copyrighted works.

## Review by period

| Publication records | Individual findings | Sources, corrections and tests |
| --- | --- | --- |
| 1–42, 1981 to 1992 | [Early register](early.tsv) | [Early notes](early-notes.md) · [nuclear diagram](cno.py) · [Iceland map](iceland.py) |
| 71–129 and S1–S4, 2004 to 2026 | [Late register](late.tsv) | [Late notes](late-notes.md) |

The first 42 records have 1,110 solved items, 108 partial answers, 157 proposals and 166 rejected readings. The 151 distinct source URLs often contain comments by many different readers. Counts refer to questions within records, so a repeated clue may count more than once. This includes the disputed 1988 entry and separate discussion of a second copy of a 1990 notice.

The 63 late records have 1,749 solved items, 229 partial answers, 229 proposals and 180 rejected readings. Readers commented on 55 of these on their own pages. Two more received substantive responses elsewhere. Six supply only previously identified material that recurs. The [scope note](late-notes.md#how-to-read-this-register) explains the coverage.

[Earlier catalogues](catalogues.md) identify important previous attempts at an overview. The [individual solution files](../solutions/) include new checks and corrections as well as earlier answers. The [register checker](../scripts/check_prior.py) verifies the columns, item IDs and references to the publication index. Run `python3 scripts/check_prior.py prior/early.tsv` from the repository root to inspect the first register. A structural check cannot establish that a claim is true.
