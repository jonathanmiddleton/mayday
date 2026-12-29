# Where the smiley points

The red stroke across the familiar face in [Winter 2026, page 2](http://www.maydaymystery.org/mayday/offsite/mayday12062026/MM12062026-002.jpg) comes with an approximate bearing and distance, northeast at 54° for 2,399 nautical miles. It does not name a departure point. The most compelling answer is **Mumbai Harbour**, with a separate clue to the **Bombay Stock Exchange**. The two claims have different precision.

[The manual's second section](https://mayday-manual.tfcastro.chatgpt.site/corpus#winter-pagina-2) identifies Washington's observatory and tests an obvious possibility, departing from there. Its [results](https://mayday-manual.tfcastro.chatgpt.site/corpus#winter-resultados) compare three models. The suggestion below changes the **starting point** using a port in the preceding itinerary. No choice of route depends on solving the separate instructions to Ireton.

## Read the three installments together

1. [May 2026, page 7](http://www.maydaymystery.org/mayday/offsite/mayday05012026/MDM_%205_1_26__%20Complete.pdf#page=7) sends *The City of Richmond* from Cape Town via Zanzibar to Kilindini, Mombasa. It gives a position in decimal degrees and a rendezvous in degrees, minutes and seconds. Convert both and they are just 20.5 metres apart. This double marking singles out the last stop, where the Brasher doubloon is to change hands.
2. [June 2026, page 2, I](http://www.maydaymystery.org/mayday/offsite/mayday06222026/002.png) says Endecott will bring a bulletin from “The Towers, 400001.” The [Indian government's listing for the Bombay Stock Exchange](https://www.dipam.gov.in/bombay-stock-exchange-ltd-bse) gives Phiroze Jeejeebhoy Towers, Dalal Street, Mumbai 400001. This is an independent way to nominate a destination before drawing the line.
3. [December](http://www.maydaymystery.org/mayday/texts/26-dec6.html) returns to the maritime Brethren of the Coast, refers to the third level of May 1989, and supplies the vector. In that older ad, item 3 is labeled the place.

![Two courses of 2,399 nautical miles from Mombasa, with an enlarged view of the endpoint and alternate bearings in Mumbai Harbour](../figures/course.svg)

[Rebuild the map](../scripts/figure_course.py) with [Natural Earth land at 1:50 million](https://www.naturalearthdata.com/downloads/50m-physical-vectors/50m-land/) and [1:10 million](https://www.naturalearthdata.com/downloads/10m-physical-vectors/10m-land/). Both views have north at the top. The shoreline is generalized. The dots and squares use the published positions.

## What the two starting points mark

**An Anglican cathedral.** “Kilindini” might suggest a dock. The named party awaiting the handover is a choir, and the notice specifies **after Compline**, the [office of night prayer](https://www.churchofengland.org/liturgy/common-worship/daily-prayer/night-prayer-compline). [Card 307 of the May Day Mystery manual](https://mayday-manual.tfcastro.chatgpt.site/editorial-late-2026.js) identifies the site. The second position is an exact match down to the tenth of a second of longitude for [Mombasa Memorial Cathedral](https://commons.wikimedia.org/wiki/Category:ACK_Mombasa_Memorial_Cathedral). The [diocese](https://ackmombasadiocese.org/mombasa-memorial-cathedral) gives the dedication to St John the Baptist.

Two independent dates help check that identification. The [coordinate entered on December 5, 2025](https://www.wikidata.org/w/index.php?title=Q137217691&oldid=2438392198) was public before the notice. An [OpenStreetMap building outline from 2011](https://www.openstreetmap.org/way/114008282/history/1) contains the choir position. The point printed as Kilindini is about **1.6 metres outside** the same outline, well within the uncertainty of the map. The check identifies the building. The [test script](../scripts/check_ports.py) accepts [the OpenStreetMap outline](https://api.openstreetmap.org/api/0.6/way/114008282/full) with its optional `--church` argument. The [Kilindini Harbour tide station](https://tideslegacy.mobilegeographics.com/locations/5096.html) is nearly two nautical miles away. The second printed position tells us why the *first* one is on land.

The choice of recipient also has a long history. In [May 1992, right item 5](http://www.maydaymystery.org/mayday/offsite/92-may1.gif) the coin was already stored at the choir's rehearsal address. [The 1990 and 1993 comparisons](../comparative/trustee.md) connect Mombasa, the choir and the ship. In May 2026 the order stops at the handover. It never says the same ship must carry the coin on to India.

## Check both ways

I interpreted the bearing as an initial azimuth clockwise from true north and used a geodesic on the WGS84 ellipsoid. One nautical mile is 1,852 metres. From **4.06370° S, 39.67606° E**, the stated course arrives at **18.91145° N, 72.93359° E** on the [harbour's eastern side](https://www.openstreetmap.org/?mlat=18.91145&mlon=72.93359#map=11/18.91145/72.93359). The [exchange](https://www.geonames.org/6619701/bombay-stock-exchange.html) is about **5.8 nautical miles** away. Solving in reverse, the course from Kilindini to the exchange starts at **53.898°** and covers **2,394.71 nautical miles**. The bearing rounds correctly. The distance misses by 4.29 nautical miles, or 0.18%. A 6,371 km sphere gives 53.72° and 2,396.95 nautical miles.

| Candidate start from the notices | Endpoint at 54° and 2,399 NM | Distance from exchange |
| --- | --- | ---: |
| Kilindini | 18.91° N, 72.93° E | 5.8 NM |
| Second rendezvous in May | 18.91° N, 72.93° E | 5.8 NM |
| Zanzibar | 17.12° N, 72.08° E | 116 NM |
| Cape Town | 6.45° S, 49.88° E | 2,036 NM |
| Washington coordinates in December | 50.87° N, 21.88° W | 4,708 NM |

These checks use [GeographicLib](https://geographiclib.sourceforge.io/html/python/interface.html). See `scripts/check_course.py` and `evidence/course.csv`. The two Mombasa rows represent one location. The December coordinates themselves point to the [US Naval Observatory grounds](https://www.openstreetmap.org/?mlat=38.921389&mlon=-77.066944#map=16/38.921389/-77.066944), a natural reference for [time and celestial positions](https://maia.usno.navy.mil/). Taking those coordinates as the departure point leads into the open North Atlantic. The choice of Mombasa is an inference supported by the other installments. No exact building can be read off the rounded bearing and approximate distance.

## An exact rounding match on the east side

The [Kolaba district gazetteer](https://www.gazetteers.maharashtra.gov.in/cultural.maharashtra.gov.in/english/gazetteer/KOLABA/comm_ports.html) puts Mora on the opposite shore of the harbour, with a pier and launches to Bombay. The [Jawaharlal Nehru Port master plan, section 2.3.2.1](https://sagarmala.gov.in/sites/default/files/4.Final_Master_Plan_JNPT.pdf#page=22) lists three tidal stations. I looked these up **after** projecting the course. Here is what a traveler starting at the printed Kilindini position would need to reach each published position.

| Station | Listed position | Initial angle | Distance | Miss from projected point |
| --- | --- | ---: | ---: | ---: |
| **Mora** | 18°55′ N, 72°56′ E | **53.993°** | **2,399.15 NM** | **0.31 NM** |
| Apollo Bandar | 18°55′ N, 72°50′ E | 53.916° | 2,394.30 NM | 5.71 NM |
| Trombay | 19°02′ N, 72°57′ E | 53.852° | 2,403.61 NM | 7.34 NM |

**Both ways of rounding work for Mora.** Project the ad forward and round to minutes of latitude and longitude. You get the port's published coordinates. Go the other way and round the bearing and distance from Mombasa to Mora. You get the ad's numbers. Neither the [location code for Mumbai](https://unlocode.net/INBOM) nor the [Mumbai Port Authority's own position](https://www.mumbaiport.gov.in/show_content.php?lang=1&level=1&lid=54&ls_id=1055) matches as closely on WGS84.

The harbour is a substantially stronger finding than the particular station. The ad includes an approximation sign. Just half a degree on either side of 54° spans a **38.5 NM** arc at that range. A spherical Earth also shifts the endpoint about seven miles. In fact the spherical distance to Mora is 2,401.37 NM. The calculation can discriminate among specific proposed positions under stated assumptions. It cannot identify the author's mapping software or exclude a different destination nearby. See [the harbour comparison](../evidence/harbour.csv).

### The other shore rounds correctly too

Hold the start and the same three candidate stations fixed. [The Google Maps JavaScript geometry library](https://developers.google.com/maps/documentation/javascript/reference/geometry) defaults to a sphere with radius 6,378,137 metres. In that model **Apollo Bandar**, on the opposite shore, takes **53.741° and 2,399.22 NM**. Mora takes 2,404.06 NM. On the 6,371 km sphere none of the three stations rounds to both numbers. This is why the apparently exact result for Mora carries little weight for the identity of the pier. I have no evidence of which tool was used.

The [legacy tide index](https://tideslegacy.mobilegeographics.com/index.html) offers a useful comparison because two of its positions match the [December 2005 notice](http://www.maydaymystery.org/mayday/offsite/05-Dec7.jpg) exactly, as the prior-work survey found. Take its printed decimal coordinates for [Kilindini](https://tideslegacy.mobilegeographics.com/locations/5096.html) and [Bombay](https://tideslegacy.mobilegeographics.com/locations/1085.html). The latter coincides to four decimal places with Apollo Bandar. From that **different start** the distance on the 6,371 km sphere is 2,398.494 NM, just below the threshold. The WGS84 distance is 2,396.25 NM. The spherical rhumb line gives 2,399.18 NM, but the heading rounds to 55°.

## Which ports fit if we let the distance choose?

The [Kenya Ports Authority tables for 2026, printed p. 54](https://www.kpa.co.ke/web-uploads/documents/2026%20-%20KPA%20Tide%20Tables%20and%20Port%20Information.pdf#page=56) give distances from Mombasa to **31 destinations**. The closest in distance alone is **Bombay, 2,392 NM**, followed by **Kandla, 2,411 NM**. The page offers a useful independent check of scale. It gives no exact match and does not specify the precise harbour points used.

For a broader test I took every port in the [UN/LOCODE production release 2025-1](https://unlocode.unece.org/publications/) with usable coordinates. The [function field](https://unlocode.unece.org/docs/data-attributes/) must begin with 1. After dropping deletions and duplicate codes, **11,728 of 17,520** have usable coordinates. The missing entries include **INNSA**, the Jawaharlal Nehru port. Different codes can also share a point. The test covers **11,553 distinct positions**.

Use the printed starting position in Kilindini. No port code in this set rounds to both numbers exactly. Keep a bearing that rounds to 54° and allow 1% error in distance. **Only four pass**, all around Mumbai. They are also the four closest to the projected point. Widening the distance tolerance to 50 NM leaves the same four.

| Port in the directory | Code | Initial angle | Distance | Miss |
| --- | --- | ---: | ---: | ---: |
| Uran | INURA | 54.037° | 2,398.11 NM | 1.68 NM |
| Nhave | INNHV | 53.975° | 2,401.81 NM | 2.97 NM |
| Mumbai | INBOM | 53.837° | 2,395.06 NM | 7.42 NM |
| Thane | INTHN | 53.645° | 2,409.64 NM | 17.35 NM |

**INBOM is printed in May 2025.** This is why a ranked list of alternatives helps more than the spectacularly small miss at one tidal station. The earlier notice supplies a check on the identity of the harbour. Without an earlier clue picking out the particular station, an exact site remains doubtful. The 1% tolerance is illustrative. It was chosen after seeing the Mumbai result.

### Two ways this comparison can fail

1. [September 1989](http://www.maydaymystery.org/mayday/offsite/89-sept27.gif) distinguishes a great circle from a rhumb line. On the same 6,371 km sphere, a constant heading from Kilindini to Mora takes **54.942° and 2,402.06 NM**. The exchange takes **54.845° and 2,397.63 NM**. Both bearings round to 55°.
2. Use the diagonal as a ruler. [The manual](https://mayday-manual.tfcastro.chatgpt.site/corpus#winter-pagina-2) reports about **51.17°**, not quite the printed 54°. The prior-work reviewer measured the red pixels of PDF image 28. Repeating the calculation with the **placed dimensions** of the image gives 51.155° to 51.157° as the color threshold varies. At 51.157° the endpoint is **106 NM from the exchange**. The numerical label gives a much better match.

[Ranked ports for each starting point](../evidence/port-check.csv) · [Reproduce the tests](../scripts/check_ports.py) with the [2025-1 ZIP](https://opensource.unicc.org/un/unece/uncefact/vocab-locode/-/jobs/artifacts/2025-1/download?job=package-release). The `--art` option takes the [three-page original](http://www.maydaymystery.org/mayday/offsite/mayday12062026/MDM_%20WINTER_2026.pdf). No inference about navigation at sea follows from the fictional itinerary.

## The question about the compass

In a [comment signed Robert Hungerford on January 6, 2026](http://www.maydaymystery.org/mayday/texts/25-dec7.html) the suggested starting point is to classify the compass historically. [December 2025, last page](http://www.maydaymystery.org/mayday/offsite/letter12072025/005.png) places a brass-colored instrument above the same face, then without the red diagonal. It looks like a fixed-dial **magnetic needle compass** with a pivot at the center, an eight-point rose, a fleur-de-lis at north and a clockwise degree circle. Compare this [dry compass at Greenwich](https://www.rmg.co.uk/collections/objects/rmgc-object-7499). The photo doesn't establish a date, an antique origin or whether the case contains liquid.

There is a nice reason for a needle on the last page. The [first page](http://www.maydaymystery.org/mayday/offsite/letter12072025/001.png) names the Agulhas Current in Dutch and the [Brouwer route to Java](https://mass.cultureelerfgoed.nl/routes/brouwer-route). *Agulhas* means **needles**. One [historical explanation](https://utmsi.utexas.edu/science-and-the-sea/radio-program/agulhas-current/) connects the name with the agreement of compass and true north once observed there. [NASA](https://science.nasa.gov/earth/earth-observatory/the-treacherous-and-productive-seas-of-southern-africa-89535/) also reports the explanation involving needle-like rocks. The *Arbella* takes this southern route, while the *City of Richmond* calls at East African ports in May. They have different orders.

A needle angled slightly away from zero in a photograph measures nothing about Earth's field unless we know how the case was oriented. I checked a literal magnetic reading anyway. [World Magnetic Model 2025](https://www.ncei.noaa.gov/products/world-magnetic-model) estimates about 1.51° west at Mombasa in December 2026. Taking 54° magnetic as the initial course puts the endpoint near 19.74° N, 72.39° E, well to the northwest. True north better fits the other clues.

## An earlier itinerary checks the result

[May 2025, page 4](http://www.maydaymystery.org/mayday/offsite/mayday05012025/004.JPG) already puts the *City of Richmond*, the Brasher doubloon, the Cape route, INBOM and **Navi Mumbai** in sequence. That last name is particularly apt for the east side of the harbour. Thomas Cranmer is to meet the ship there. The trip goes on to the [Golden Gate and 101 Market Street](http://www.maydaymystery.org/mayday/offsite/mayday05012025/006.JPG). That is the [San Francisco Federal Reserve Bank](https://www.federalreserve.gov/supervisionreg/afi/res_cont_sf.htm). The chartroom matches [London Gateway](https://transportintelligence.com/ports/london-gateway), and the itinerary couples the [United Seamen's Club in Casablanca](https://www.itfseafarers.org/en/directories/seafarers-welfare-centre-index/united-seamens-service-casablanca) with [the West African central bank's address in Dakar](https://www.bceao.int/fr/contact).

The [May Day Mystery workbook](https://mayday-manual.tfcastro.chatgpt.site/downloads/May_Day_CONSOLIDADO_MESTRE_126_SEGUNDA_REVISAO_E_APROFUNDAMENTO_6_2026-09-28.xlsx) already identifies Shell Haven, the Casablanca and Dakar addresses, and the Arkansas bank below. A [Spanish discussion](https://persiguiendoazafatas.wordpress.com/2025/05/04/el-misterio-del-1-de-mayo-2/) also has the city names. See [the credit audit](../prior/external-long.md) for what each source supplies.

There is a much earlier hint. [February 1989, item 3](http://www.maydaymystery.org/mayday/offsite/89-feb8.gif) gives 19° N, 72.48° E. [Juls in 2005](http://www.maydaymystery.org/mayday/texts/89-feb8.html) noted Bombay. Reading 48 as minutes in the manner of the 1988 sword handles puts the point **9.3 NM** from the endpoint. Decimal degrees give 26.3 NM. The earlier coordinate suits the region but does not fix the endpoint.

The writers have made a voyage out of ports, money, a precious coin and historical Protestants. Two different methods recover the same region. The financial addresses give the story an economic subject. A fictional voyage does not establish a real transfer of funds, the complicity of any named institution or a future market event.

## The two Banks of England

The [unscheduled January 2025 mailing, page 1](http://www.maydaymystery.org/mayday/offsite/letter01182025/mm001.JPG), brings the *Arbella* and the *City of Richmond* together and sends Morphy from Havana to 51.5142° N, 0.0885° W. A [reader](http://www.maydaymystery.org/mayday/texts/25-jan18.html) followed this to a ghost story about the Bank of England. The point is inside the [mapped outline of the Bank of England](https://www.openstreetmap.org/relation/553472/history/43) on [Threadneedle Street, London](https://www.bankofengland.co.uk/explainers/who-is-the-old-lady-of-threadneedle-street).

Now look up the routing number printed beside the doubloon in [May 2025, page 4](http://www.maydaymystery.org/mayday/offsite/mayday05012025/004.JPG). The [American routing directory](https://wise.com/us/routing-number/082902139) returns **Bank of England**, the [bank established in England, Arkansas](https://banks.data.fdic.gov/bankfind-suite/bankfind/details/13303). The voyage and the emphatic London chartroom on that page favor intentional wordplay. Two entirely different institutions answer to one name.

January's cargo number, 986, is less conclusive. [September 2000](http://www.maydaymystery.org/mayday/offsite/00-sept20.jpg) explicitly used ISO 4217 for the same ship's transfers. In that standard, [986 is the Brazilian real](https://www.bcb.gov.br/content/config/Documents/BR_Code_MANUAL_Version_2_May_2020.pdf#page=10). On the other hand, [the Austrian Mint](https://www.muenzeoesterreich.at/anlegen/anlagemuenzen/dukaten) lists a fineness of 986 parts per thousand for a gold ducat. The [1986 notice](http://www.maydaymystery.org/mayday/offsite/86-may1.gif) mentions ducats. Neither reading by itself explains a voyage from London to Singapore. I leave the cargo open.
