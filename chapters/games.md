# Two chess sacrifices and four Go boards

One detail distinguishes the games from the invented assemblies and voyages. With a board we can often reconstruct what happened, independently of what anybody thinks it means. These checks yield three particularly strong results, and a warning about a tempting fourth.

## 1988 · White can force mate

The lower right of the [first full page](http://www.maydaymystery.org/mayday/offsite/88-may1.gif) reproduces **Konrad Bayer's Immortal Problem**. Bob found the first move in 2001 and tiresias supplied the identification in [Hance's discussion](http://www.maydaymystery.org/mayday/texts/88-may1.html). [Edward Winter and Peter Anderberg's documentation](https://www.chesshistory.com/winter/extra/bayer.html) corrects the often repeated date to **August 16, 1851**. The ad agrees square by square with Winter's opening diagram, right down to the absence of the extra pawn on b2 seen in *The Era* in 1856.

The solution begins **1.Rb7!** White puts a rook where Black's queen can take it. In the long line the rook, bishop, knight, f-pawn, queen and other rook all go. The last pawn delivers mate on d4 with help from its king. That gives a remarkably literal picture of the smallest survivor deciding the issue. The comparison with the adjacent talk of sacrifice, multitudes lost and a few saved is an interpretation.

| White move | Black reply in the long line |
| --- | --- |
| 1. Rb7 | Qxb7 |
| 2. Bxg6+ | Kxg6 |
| 3. Qg8+ | Kxf5 |
| 4. Qg4+ | Ke5 |
| 5. Qh5+ | Rf5 |
| 6. f4+ | Bxf4 |
| 7. Qxe2+ | Bxe2 |
| 8. Re4+ | dxe4 |
| 9. d4# | Mate |

**Does the solution depend on Black cooperating?** The file `evidence/mate.txt` gives one choice for White at each turn and covers every legal reply by Black. There are 34 first replies. In the selected tree, 26 lose on move two and only one of 126 complete lines runs to move nine. I used [Stockfish](https://github.com/official-stockfish/Stockfish/releases/tag/sf_19) to help find alternatives and checked the entire tree with [python-chess](https://python-chess.readthedocs.io/en/latest/). The first test in `scripts/check_chess.py` needs no engine. It proves the upper bound of nine moves. It makes no claim of uniqueness among possible starting moves.

The proposed five-move solution in the same discussion begins 1.Bxg6+ Qxg6. It does finish in five against the stated replies. **1…Kxg6** spoils the shortcut. I checked all White options to the proposed deadline, allowing Black to choose a defense each turn. Run the checker with `--short` to repeat that test.

## 1998 · Why 54 stones mean 50 moves

The second level of [December 2, 1998](http://www.maydaymystery.org/mayday/offsite/98-dec2.gif) shows 27 black and 27 white stones. [D. Thomasson](http://www.maydaymystery.org/mayday/texts/letter12102005.html) counted 50 moves in 2006. Both counts are correct.

I transcribed the position and screened two collections of game records. There is an exact match in [Joe's Go Database](https://www.pjreddie.com/projects/jgdb/), training records **00057384** and **00348618**. The records begin with four stones already placed on the four corner star points, same colors diagonally opposite. White then plays first, as in [traditional Chinese play](https://docraft.art/go/games/danghu-8/). After 50 moves the records match the entire published board, including the empty points. The two records share the same opening and should count as one match. JGDB removed player names. The comparison establishes a played sequence underlying the illustration. The date and players remain open.

## 2006 · A different game

[The February 2006 letter](http://www.maydaymystery.org/mayday/offsite/delivery02032006/letter02032006.jpg) shows 29 stones apiece. White's 58 is at J10, immediately left of the central point. As on the later labeled diagram, the columns omit I. The single black stone immediately above it at J11 has only one liberty, J12. A white stone at C13 is also in danger. The [older diagram](http://www.maydaymystery.org/mayday/offsite/98-dec2.gif) has four occupied corner star points. This one has two. More decisively, at least 23 of the black stones in the 1998 position would have to be absent, even allowing every rotation and reflection. It cannot be the same game eight moves later.

## 2009 · Two dates for one clipping

A [correspondent](http://www.maydaymystery.org/mayday/texts/delivery06252009.html) asked readers to identify both the publication and the game. The front and back give separate checks.

* **Game, April 2, 2009.** The [front](http://www.maydaymystery.org/mayday/offsite/delivery06252009/scan001.jpg) is from the 57th Ōza, Black 矢田直己 (Yata Naoki) versus White 王立誠 (Ō Rissei, Wang Licheng). See group 4 in the Kansai and Chubu final preliminaries of the [Nihon Ki-in results](https://www.nihonkiin.or.jp/match/oza/057.html). White won by 2½ points in [Brouwer's game record P15](https://homepages.cwi.nl/~aeb/go/games/games/Oza/57/P15.sgf). All **33 moves** from 124 through 156 agree. Add 100 to the numbers on the stones. The repeated captures listed under the diagram agree too. The underlined 47 repeats 35, so 147 returns to the point of 135. The two circled stones at the top are 151 and 152. The other red marks group 130–134 and 153–156.
* **Newspaper, June 24, 2009.** Reader jc reported the *Nihon Keizai Shimbun* (*Nikkei*) and that date, suggesting a morning issue. The [reverse](http://www.maydaymystery.org/mayday/offsite/delivery06252009/scan002.jpg) discusses accepting help in old age and the fear of inconveniencing others. The [Nihon Fukushi University newspaper index](http://library2.n-fukushi.ac.jp/fnews/fnews2009/fnews200906.htm) lists the strikingly close headline 高齢者　助けられ上手の勧め under 6月24日, 日経, **夕15**, page 15 of the evening issue. The [Go association lists the paper](https://www.nihonkiin.or.jp/match/media.html). A [2014 column](https://book.mynavi.jp/978store/detail/id=49269) records the later change of the Ōza reports from evening to morning. This strongly supports the date and favors the evening edition. The clipping itself lacks a masthead.

Hance logged receipt **around June 25**, the series' recurring anniversary. It would be easy to mistake the date of the game, the date of publication and an approximate arrival date for one another. The clipping demonstrates the difference.

## January 2025 · What Alekhine must play

The diagram on [page 5 of the January letter](http://www.maydaymystery.org/mayday/offsite/letter01182025/mm005.JPG) gives White to Alekhine and credit to Euwe. The precise position appears in the [MESON chess problem database, record 22404](https://bstephen.me.uk/meson/pidsearch.pl?pid=22404), credited to Max Euwe in *Kikeriki*, 1927. It is a **composition**. Assigning White to another world champion is a way of making him play in the story.

I checked all 35 legal first moves. Exactly one forces mate in two, **1.Qd6!** The offer of White's queen makes the solution memorable. Black can accept with the pawn from c7, opening the c-file to **2.Rc1#**. A push of the same pawn to c6 or c5 allows **2.Qb8#**. Any of the four legal rook moves allows **2.Qxd7#**. Some allow a second mate. The chess checker lists them all. Starting with the tempting 1.Rc1 immediately fails the two-move test because of 1…d6.

## December 2025 · Six moves for Ireton

[December 2025, page 4](http://www.maydaymystery.org/mayday/offsite/letter12072025/004.png) marks Black at O17, P16 and O14 and White at P13. The caption names Ireton and gives a length. A dot often marks the last play. **Assume Black to play** and use the coordinates on the page. I tested the same board of 155 stones under two common settings in [KataGo](https://github.com/lightvector/KataGo/blob/master/docs/Analysis_Engine.md).

| Rules and White compensation | One preferred continuation of six plays |
| --- | --- |
| Chinese, 7½ | **O15 N16 M18** Q19 N19 F12 |
| Japanese, 6½ | **O15 N16 M18** N19 O19 B1 |

The first move joins the two black stones at N14–O14 to the group containing P16. The second joins the white stones at M16 and N15. **M18 then puts two separate white stones in atari.** Both M19 and N18 have only N19 left. In the first line, Black takes the two on move five. In the second, White connects them on N19 but leaves just one liberty. Black takes all three on O19, again on move five. The sixth play goes elsewhere in each case. The first three moves held up in shorter runs. Even another starting move, M18, scored close. The sixth move in the Chinese line changed when I restarted the search at the fifth move.

Two cautions matter. The diagram does not supply an explicit side, prior captures or a full ruleset. And a search engine's preferred continuation cannot establish what the writer meant by six moves. I found no comparable record for this position or 2006. The game, players and intended sequence are still open.

## How to repeat the board tests

The transcriptions in `evidence/go` use X for Black and O for White. `scripts/find_go.cpp` screened 535,721 JGDB and 100,007 [CWI archive](https://homepages.cwi.nl/~aeb/go/games/games/) records in eight orientations. This preliminary search tolerates extra moves and a limited number of missing points. It can miss complex records and heavily captured games. The collections overlap. The count measures files searched.

`scripts/check_go.py` independently replays the 1998 opening with capture rules and checks the 2009 coordinates against `comparison.csv`. The optional `--refresh` uses the original game records. For 2025 the engine used 3,800 visits per position with a [b18 network](https://katagotraining.org/networks/) and four search threads. `scripts/analyze_go.py` identifies the exact network and settings. Search variation is expected. The saved continuations in `engine.csv` can be checked for legality without the engine.
