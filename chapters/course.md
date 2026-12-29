# Where the smiley points

The red stroke across the familiar face in [Winter 2026, page 2](http://www.maydaymystery.org/mayday/offsite/mayday12062026/MM12062026-002.jpg) comes with an approximate bearing and distance, northeast at 54° for 2,399 nautical miles. It does not name a departure point. The most compelling answer is **Mumbai Harbour**, with a separate clue to the **Bombay Stock Exchange**. The two claims have different precision.

## Read the three installments together

1. [May 2026, page 7](http://www.maydaymystery.org/mayday/offsite/mayday05012026/MDM_%205_1_26__%20Complete.pdf#page=7) sends *The City of Richmond* from Cape Town via Zanzibar to Kilindini, Mombasa. It gives a position in decimal degrees and a rendezvous in degrees, minutes and seconds. Convert both and they are just 20.5 metres apart. This double marking singles out the last stop, where the Brasher doubloon is to change hands.
2. [June 2026, page 2, I](http://www.maydaymystery.org/mayday/offsite/mayday06222026/002.png) says Endecott will bring a bulletin from “The Towers, 400001.” The [Indian government's listing for the Bombay Stock Exchange](https://www.dipam.gov.in/bombay-stock-exchange-ltd-bse) gives Phiroze Jeejeebhoy Towers, Dalal Street, Mumbai 400001. This is an independent way to nominate a destination before drawing the line.
3. [December](http://www.maydaymystery.org/mayday/texts/26-dec6.html) returns to the maritime Brethren of the Coast, refers to the third level of May 1989, and supplies the vector. In that older ad, item 3 is labeled the place.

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

The [Jawaharlal Nehru Port master plan, section 2.3.2.1](https://sagarmala.gov.in/sites/default/files/4.Final_Master_Plan_JNPT.pdf#page=22) lists three tidal stations. I looked these up **after** projecting the course. Here is what a traveler starting at the printed Kilindini position would need to reach each published position.

| Station | Listed position | Initial angle | Distance | Miss from projected point |
| --- | --- | ---: | ---: | ---: |
| **Mora** | 18°55′ N, 72°56′ E | **53.993°** | **2,399.15 NM** | **0.31 NM** |
| Apollo Bandar | 18°55′ N, 72°50′ E | 53.916° | 2,394.30 NM | 5.71 NM |
| Trombay | 19°02′ N, 72°57′ E | 53.852° | 2,403.61 NM | 7.34 NM |

**Both ways of rounding work for Mora.** Project the ad forward and round to minutes of latitude and longitude. You get the port's published coordinates. Go the other way and round the bearing and distance from Mombasa to Mora. You get the ad's numbers. Neither the [location code for Mumbai](https://unlocode.net/INBOM) nor the [Mumbai Port Authority's own position](https://www.mumbaiport.gov.in/show_content.php?lang=1&level=1&lid=54&ls_id=1055) matches as closely on WGS84.

The harbour is a substantially stronger finding than the particular station. The ad includes an approximation sign. Just half a degree on either side of 54° spans a **38.5 NM** arc at that range. A spherical Earth also shifts the endpoint about seven miles. In fact the spherical distance to Mora is 2,401.37 NM. The calculation can discriminate among specific proposed positions under stated assumptions. It cannot identify the author's mapping software or exclude a different destination nearby. See [the harbour comparison](../evidence/harbour.csv).

## The question about the compass

In a [comment signed Robert Hungerford on January 6, 2026](http://www.maydaymystery.org/mayday/texts/25-dec7.html) the suggested starting point is to classify the compass historically. [December 2025, last page](http://www.maydaymystery.org/mayday/offsite/letter12072025/005.png) places a brass-colored instrument above the same face, then without the red diagonal. It looks like a fixed-dial **magnetic needle compass** with a pivot at the center, an eight-point rose, a fleur-de-lis at north and a clockwise degree circle. Compare this [dry compass at Greenwich](https://www.rmg.co.uk/collections/objects/rmgc-object-7499). The photo doesn't establish a date, an antique origin or whether the case contains liquid.

There is a nice reason for a needle on the last page. The [first page](http://www.maydaymystery.org/mayday/offsite/letter12072025/001.png) names the Agulhas Current in Dutch and the [Brouwer route to Java](https://mass.cultureelerfgoed.nl/routes/brouwer-route). *Agulhas* means **needles**. One [historical explanation](https://utmsi.utexas.edu/science-and-the-sea/radio-program/agulhas-current/) connects the name with the agreement of compass and true north once observed there. [NASA](https://science.nasa.gov/earth/earth-observatory/the-treacherous-and-productive-seas-of-southern-africa-89535/) also reports the explanation involving needle-like rocks. The *Arbella* takes this southern route, while the *City of Richmond* calls at East African ports in May. They have different orders.

A needle angled slightly away from zero in a photograph measures nothing about Earth's field unless we know how the case was oriented. I checked a literal magnetic reading anyway. [World Magnetic Model 2025](https://www.ncei.noaa.gov/products/world-magnetic-model) estimates about 1.51° west at Mombasa in December 2026. Taking 54° magnetic as the initial course puts the endpoint near 19.74° N, 72.39° E, well to the northwest. True north better fits the other clues.

## An earlier itinerary checks the result

[May 2025, page 4](http://www.maydaymystery.org/mayday/offsite/mayday05012025/004.JPG) already puts the *City of Richmond*, the Brasher doubloon, the Cape route, INBOM and **Navi Mumbai** in sequence. That last name is particularly apt for the east side of the harbour. Thomas Cranmer is to meet the ship there. The trip goes on to the [Golden Gate and 101 Market Street](http://www.maydaymystery.org/mayday/offsite/mayday05012025/006.JPG). That is the [San Francisco Federal Reserve Bank](https://www.federalreserve.gov/supervisionreg/afi/res_cont_sf.htm). The chartroom matches [London Gateway](https://transportintelligence.com/ports/london-gateway), and the itinerary couples the [United Seamen's Club in Casablanca](https://www.itfseafarers.org/en/directories/seafarers-welfare-centre-index/united-seamens-service-casablanca) with [the West African central bank's address in Dakar](https://www.bceao.int/fr/contact).

There is a much earlier hint. [February 1989, item 3](http://www.maydaymystery.org/mayday/offsite/89-feb8.gif) gives 19° N, 72.48° E. [Juls in 2005](http://www.maydaymystery.org/mayday/texts/89-feb8.html) noted Bombay. Reading 48 as minutes in the manner of the 1988 sword handles puts the point **9.3 NM** from the endpoint. Decimal degrees give 26.3 NM. The earlier coordinate suits the region but does not fix the endpoint.

The writers have made a voyage out of ports, money, a precious coin and historical Protestants. Two different methods recover the same region. The financial addresses give the story an economic subject. A fictional voyage does not establish a real transfer of funds, the complicity of any named institution or a future market event.

## The two Banks of England

The [unscheduled January 2025 mailing, page 1](http://www.maydaymystery.org/mayday/offsite/letter01182025/mm001.JPG), brings the *Arbella* and the *City of Richmond* together and sends Morphy from Havana to 51.5142° N, 0.0885° W. A [reader](http://www.maydaymystery.org/mayday/texts/25-jan18.html) followed this to a ghost story about the Bank of England. The point is inside the [mapped outline of the Bank of England](https://www.openstreetmap.org/relation/553472/history/43) on [Threadneedle Street, London](https://www.bankofengland.co.uk/explainers/who-is-the-old-lady-of-threadneedle-street).

Now look up the routing number printed beside the doubloon in [May 2025, page 4](http://www.maydaymystery.org/mayday/offsite/mayday05012025/004.JPG). The [American routing directory](https://wise.com/us/routing-number/082902139) returns **Bank of England**, the [bank established in England, Arkansas](https://banks.data.fdic.gov/bankfind-suite/bankfind/details/13303). The voyage and the emphatic London chartroom on that page favor intentional wordplay. Two entirely different institutions answer to one name.

January's cargo number, 986, is less conclusive. [September 2000](http://www.maydaymystery.org/mayday/offsite/00-sept20.jpg) explicitly used ISO 4217 for the same ship's transfers. In that standard, [986 is the Brazilian real](https://www.bcb.gov.br/content/config/Documents/BR_Code_MANUAL_Version_2_May_2020.pdf#page=10). On the other hand, [the Austrian Mint](https://www.muenzeoesterreich.at/anlegen/anlagemuenzen/dukaten) lists a fineness of 986 parts per thousand for a gold ducat. The [1986 notice](http://www.maydaymystery.org/mayday/offsite/86-may1.gif) mentions ducats. Neither reading by itself explains a voyage from London to Singapore. I leave the cargo open.
