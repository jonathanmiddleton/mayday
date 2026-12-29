# The word after *et*

At row 3, column 3 on the [April 2004 newspaper page](http://www.maydaymystery.org/mayday/texts/04_may1.pdf), Η ends in mid-sentence. Its last word means **and**. It sends the eye right to a map. What has been left out?

A close source is [Gordon Thiessen, governor of the Bank of Canada, at La Conférence de Montréal on May 27, 1998](https://www.oar-rao.bank-banque-canada.ca/record/1947/files/BOC_Review_Revue_BdC_1998_03.pdf#page=75). In the Summer 1998 *Bank of Canada Review*, [printed page 73, right column](https://www.oar-rao.bank-banque-canada.ca/record/1947/files/BOC_Review_Revue_BdC_1998_03.pdf#page=77), the paragraph starts

> Ainsi, dans un monde où les marchés financiers sont ouverts et **intégrés** …

The grid has the first eleven words with **one letter missing**. The tenth is *ouvert* without the plural *s*. It underlines *marchés*, markets. The financial meaning corrects [a misleading machine translation in Charlie Piggott’s notes, page 182](https://raw.githubusercontent.com/nimaid/maydaymystery/c3b28ee69ce4575a4922606503e9d2e2b649f94f/misc/exdat_notes.pdf#page=182), as the [prior work register](../prior/by-notice/071.md#q-social-markets) points out. The next word in the speech is **integrated**.

## What else travels with those words?

* Look one paragraph **up**. The [French text](https://www.banqueducanada.ca/1998/05/mondialisation-marches-financiers-politique/) discusses the transfer of monetary powers to the European Central Bank. At exactly the same place on the left the [English version](https://www.bankofcanada.ca/1998/05/globalized-financial-markets-and-monetary-policy/) prints **ECB**. On the grid, one cell left of Η is the Frankfurt exchange address. Four cells below that, Β₂ asks for Frankfurt **(ECB)** data, citing [69.1](http://www.maydaymystery.org/mayday/offsite/03-may1.jpg) and [56.1](http://www.maydaymystery.org/mayday/offsite/99-may1.gif). [Two distinct institutions](longitude.md) are involved. The ECB is the strongest extra correspondence I see.
* Look one letter ahead in the Greek alphabet. Θ dates its credit derivatives **5/1/98**, 26 days before the speech. Following the proposed combination of Θ, Κ and Λ, the Asylum Choir is to **integrate** a paper. [Bard and Eri, July 2004](http://www.maydaymystery.org/mayday/texts/04-may1.html), [Piggott](../chapters/mandate.md) and the [TF Castro manual](https://mayday-manual.tfcastro.chatgpt.site/ridley-latimer.js) are prior guides to the financial material. The connection to the French is looser. The notice uses a verb with a different object, Θ and Κ repeat *are*, and Ι intervenes. No printed instruction says to restore Thiessen’s word or translate it.
* Look diagonally up and right, at the bottom of the next map. It **does** say *Montreal*. [sjwk, October 19, 2004](http://www.maydaymystery.org/mayday/texts/04-may1.html), [located the streets in Cape Town](../prior/by-notice/071.md#q-map-hilton). The arrow in Η actually points toward the tower of Belém in Lisbon. I give the venue coincidence little weight.

## How close?

[The check](montreal.py) uses unaccented and accented letters as printed, ignores case and punctuation, and slides the eleven words across each page of the 242-page issue. Of **103,202** windows, one agrees in ten positions. None of the rest exceeds four. Only this one page has both parenthesized abbreviations, BCE and ECB. This is a test **inside a volume selected for the hit**. A web search for the fuller clause led me to this speech but gives no measure of its rarity across other authors or reprints.

There is a mundane reason the *s* could be absent. In Η the third line ends at 373.13 points from the left of the sheet. Another lowercase *s* in 9.8 point Helvetica adds about 4.90 points of advance, to 378.03. The gray rule begins near 377.67. A complete word on the same line would be tight. The advance includes space beyond the ink, and a typesetter could simply have broken the line elsewhere. This cannot distinguish a deliberate shortening from a copying mistake.

I would accept the speech as a likely textual source, directly or through a quotation. I would leave open the route of transmission and any intended use of the next word. The ECB paragraph needs no reconstruction. The wordplay does.

Run `python3 -B comparative/montreal.py .research/texts/04_may1.pdf BOC_Review_Revue_BdC_1998_03.pdf` with PyMuPDF and the two linked PDFs. The grid check uses the readable PDF text. Some other cells have unusable font mappings. The size and position checks use the original type and the rendered background separately.
