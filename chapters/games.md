# Three chess diagrams and five Go boards

One detail distinguishes the games from the invented assemblies and voyages. With a board we can often reconstruct what happened, independently of what anybody thinks it means. The photographs let us distinguish a historical game, an illustration borrowed from a website and a composed problem whose famous player was added later.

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

**Does the solution depend on Black cooperating?** The file `evidence/mate.txt` gives one choice for White at each turn and covers every legal reply by Black. There are 34 first replies. In the selected tree, 26 lose on move two and only one of 126 complete lines runs to move nine. I used [Stockfish](https://github.com/official-stockfish/Stockfish/releases/tag/sf_19) to help find alternatives and checked the entire tree with [python-chess](https://python-chess.readthedocs.io/en/latest/). The first test in `scripts/check_chess.py` needs no engine. It proves the upper bound of nine moves. It makes no claim of uniqueness among possible starting moves. The [Portuguese manual, chess-adversarial](https://mayday-manual.tfcastro.chatgpt.site/editorial-evidence.js) also reports the nine-move bound against all 34 replies.

The proposed five-move solution in the same discussion begins 1.Bxg6+ Qxg6. It does finish in five against the stated replies. **1…Kxg6** spoils the shortcut. I checked all White options to the proposed deadline, allowing Black to choose a defense each turn. Run the checker with `--short` to repeat that test.

## 1998 · Why 54 stones mean 50 moves

The second level of [December 2, 1998](http://www.maydaymystery.org/mayday/offsite/98-dec2.gif) shows 27 black and 27 white stones. [D. Thomasson](http://www.maydaymystery.org/mayday/texts/letter12102005.html) counted 50 moves in 2006. Both counts are correct.

I transcribed the position and screened two collections of game records. There is an exact match in [Joe's Go Database](https://www.pjreddie.com/projects/jgdb/), training records **00057384** and **00348618**. The records begin with four stones already placed on the four corner star points, same colors diagonally opposite. White then plays first, as in [traditional Chinese play](https://docraft.art/go/games/danghu-8/). After 50 moves the records match the entire published board, including the empty points. The two records share the same opening and should count as one match. JGDB gives us no names here. Two other copies do.

### The names and the difference between the records

Our middle reviewer traced both sequences to [Chinese anthologies](../prior/middle-notes.md#december-2-1998--the-game-has-names). Both say **Huang Longshi** played Black, **Zhang Jifang** White. [A Chinese biographer, under 張呂陳](https://zh.wikisource.org/zh/%E5%BC%88%E4%BA%BA%E5%82%B3/%E5%8D%B715), also records the pairing in the first anthology and doubts an identification of Zhang with another player. The year of the game remains open.

| Read these game records | Identical sequence | White F6 | White S2 |
| --- | --- | ---: | ---: |
| [兼山堂弈谱, jst53](https://cczzwq.cn/qipu/qipu_tree.php?sgf=jst53.sgf&mulu=qipu/jstyp) | 00057384 | 117 | 115 |
| [寄青霞馆弈选, jqxg0157 in volume 2](https://cczzwq.cn/qipu/more_qipu.php) | 00348618 | 107 | 215 |

I checked all 217 plays of each. Start with the same four stones, then take just the two white moves in the table out of each list. **All 215 others are in the same order**. One can now account for the repeat of the same color at 107, 115, 118 and 216 in the first score. The second alternates correctly. Placing the stones as recorded and removing captures, the diagrams differ after moves 107 through 214. From move 215 to the end they agree, down to all 211 stones left at the finish.

That difference is much too late to select a version from the picture. The 1998 page gives a further check on the orientation. The legible white **1** just above the bottom at **L3** agrees with both scores. The [manual, go-legality](https://mayday-manual.tfcastro.chatgpt.site/editorial-evidence.js) asks how many ways there are to reach the pattern. Without the numbers, legal placement by itself tells us very little. A complete recorded game gives us much more.

## 2002 · Just before a recapture becomes illegal

Look at the [photograph printed January 23, 2002](http://www.maydaymystery.org/mayday/offsite/letter013002/letter2_003.jpg). Beacon's identification of Martin Gomilschak led our reviewer to [the photograph on his site by December 24, 2001](https://web.archive.org/web/20011224122608id_/http://gomilschak.com:80/go/gr/goban.jpg). The [transcription from the photograph](../prior/mail-middle-notes.md#the-photograph-is-the-position-just-before-a-ko-capture) matches **Itō Shōwa** playing Black and **Honinbō Shūsaku** White in [record 309](https://homepages.cwi.nl/~aeb/go/games/games/Shusaku/309.sgf). The [index](https://homepages.cwi.nl/~aeb/go/games/games/Shusaku/index.html) gives two dates, December 1, 1851 and July 28, 1852.

Follow just four turns. At 44 White takes the black stone at Q8 by playing P8. Black plays O8. White plays P10. **This is the picture.** Now Black plays Q8, capturing P8. White could restore the position in the photograph by taking right back, precisely the immediate repetition the [ko rule](https://www.britgo.org/intro/intro2) forbids. The two positions differ by a single stone disappearing at one point and another appearing at the next. The [check](../scripts/check_game_records.py) verifies every intersection, including the empty ones, and the prohibited reply.

The coincidence of **1851** with the chess problem is real. But the letter reproduces an existing photograph and supplies no date for the game. The photographer chose the position before the sender did. This limits what we can say about any deliberate reference or the sender's skill.

## June 2005 · A game ends before checkmate

The [diagram](http://www.maydaymystery.org/mayday/offsite/05-jun22-big.jpg) catches **Freitag–Lilly, correspondence, 1964**, after Black's 18th turn. [Jason K](http://www.maydaymystery.org/mayday/texts/05-june22.html) supplied **19.Rf6** in November 2005 and Ian agreed in December. [Dan Thomasson in February 2006](https://web.archive.org/web/20060320094956id_/http://www.worldchessacademy.com/Freitag-Lilly.htm) supplied the game. In the [published score, game 20](https://www.podcasts-online.org/audio-chess-1565248687), replaying all 36 half-moves lands on this precise position. The next entry is 19.Rf6 and a White win. The rook move does not even give check.

What of Jason K’s further suggestion that mate follows very quickly however Black replies? The difference between the **two ways of taking the rook** illustrates the difficulty.

* With the **pawn**, 19…gxf6 20.Qxh6+ Kg8 21.Qh7# is forced after the queen check.
* With the **queen**, 19…Qxf6 leaves White **unable to force mate even by move 25**. Black gives up a queen for a rook after 20.exf6. The recorded result still makes sense.

Here is the full [calculation for all 28 replies](../evidence/freitag.tsv). Each reply occurs once, in the row for the earliest deadline by which White can force mate against all further defenses.

| White turn | Black's reply to 19.Rf6 |
| --- | --- |
| 20 | None |
| 21 | Rg8, gxf6 |
| 22 | No additional replies |
| 23 | Qb4, Qd6, Qe8 |
| 24 | Bc8, Be8, Qd8, Rab8, Rac8, Rad8, Rae8, a5, a6, b5, b6, c5, g6 |
| 25 | Qa3, g5 |
| Still no forced mate by 25 | Kg8, Qc5, Qxf6, Rfb8, Rfc8, Rfd8, Rfe8, h5 |

The [late review](../prior/late-notes.md#the-game-ended-one-move-later) tested 19…Kg8 through move 23. The [manual, cards 295 and 311](https://mayday-manual.tfcastro.chatgpt.site/editorial-late-2026.js), gives Polgár no. 4482 and the stronger bound through 24, for **all 47** legal White opening moves. My search confirmed it and went one turn further. **None of the 47 moves forces mate by move 25**, counting from the diagram. I treat 19…Kg8 as analysis. It is called historical in the manual, but I found no such move in the surviving score. We do not know which printing the artist used. And a limit on how fast a win can be forced does not disprove the win.

## 2006 · A different game

[The February 2006 letter](http://www.maydaymystery.org/mayday/offsite/delivery02032006/letter02032006.jpg) shows 29 stones apiece. White's 58 is at J10, immediately left of the central point. As on the later labeled diagram, the columns omit I. The single black stone immediately above it at J11 has only one liberty, J12. A white stone at C13 is also in danger. The [older diagram](http://www.maydaymystery.org/mayday/offsite/98-dec2.gif) has four occupied corner star points. This one has two. More decisively, at least 23 of the black stones in the 1998 position would have to be absent, even allowing every rotation and reflection. It cannot be the same game eight moves later. [Juls](http://www.maydaymystery.org/mayday/texts/letter12102005.html) had also given two ways of reaching the marked stone by spiraling inward. [All eight starts](../prior/mail-middle-notes.md#february-2006) confirm just those two, from either left corner moving right. The actual game remains unidentified.

## 2009 · Two dates for one clipping

A [correspondent](http://www.maydaymystery.org/mayday/texts/delivery06252009.html) asked readers to identify both the publication and the game. The front and back give separate checks.

* **Game, April 2, 2009.** The [front](http://www.maydaymystery.org/mayday/offsite/delivery06252009/scan001.jpg) is from the 57th Ōza, Black 矢田直己 (Yata Naoki) versus White 王立誠 (Ō Rissei, Wang Licheng). See group 4 in the Kansai and Chubu final preliminaries of the [Nihon Ki-in results](https://www.nihonkiin.or.jp/match/oza/057.html). White won by 2½ points in [Brouwer's game record P15](https://homepages.cwi.nl/~aeb/go/games/games/Oza/57/P15.sgf). All **33 moves** from 124 through 156 agree. Add 100 to the numbers on the stones. The repeated captures listed under the diagram agree too. The underlined 47 repeats 35, so 147 returns to the point of 135. The two circled stones at the top are 151 and 152. The other red marks group 130–134 and 153–156.
* **Newspaper, June 24, 2009.** Reader jc reported the *Nihon Keizai Shimbun* (*Nikkei*) and that date, suggesting a morning issue. The [reverse](http://www.maydaymystery.org/mayday/offsite/delivery06252009/scan002.jpg) discusses accepting help in old age and the fear of inconveniencing others. The [Nihon Fukushi University newspaper index](http://library2.n-fukushi.ac.jp/fnews/fnews2009/fnews200906.htm) lists the strikingly close headline 高齢者　助けられ上手の勧め under 6月24日, 日経, **夕15**, page 15 of the evening issue. The [Go association lists the paper](https://www.nihonkiin.or.jp/match/media.html). A [2014 column](https://book.mynavi.jp/978store/detail/id=49269) records the later change of the Ōza reports from evening to morning. This strongly supports the date and favors the evening edition. The clipping itself lacks a masthead.

Hance logged receipt **around June 25**, the series' recurring anniversary. It would be easy to mistake the date of the game, the date of publication and an approximate arrival date for one another. The clipping demonstrates the difference.

## January 2025 · What Alekhine must play

The diagram on [page 5 of the January letter](http://www.maydaymystery.org/mayday/offsite/letter01182025/mm005.JPG) gives White to Alekhine and credit to Euwe. The precise position appears in the [MESON chess problem database, record 22404](https://bstephen.me.uk/meson/pidsearch.pl?pid=22404), credited to Max Euwe in *Kikeriki*, 1927. It is a **composition**. Assigning White to another world champion is a way of making him play in the story.

I checked all 35 legal first moves. Exactly one forces mate in two, **1.Qd6!** The offer of White's queen makes the solution memorable. Black can accept with the pawn from c7, opening the c-file to **2.Rc1#**. A push of the same pawn to c6 or c5 allows **2.Qb8#**. Any of the four legal rook moves allows **2.Qxd7#**. Some allow a second mate. The chess checker lists them all. Starting with the tempting 1.Rc1 immediately fails the two-move test because of 1…d6.

**Credit and control.** The [manual, cards 310 and 312](https://mayday-manual.tfcastro.chatgpt.site/editorial-late-2026.js), also finds Qd6 and attributes the suggestion to Jon. I have not located the original signed comment. The early review found two versions in *Skakbladet*. The [1987 printing, p. 20](https://danbase.skak.dk/skakbladet/1987/1987-01.pdf#page=20) has this exact seven-piece arrangement. In [1976, p. 231](https://danbase.skak.dk/skakbladet/1976/1976-08-9.pdf#page=23) Black has an extra pawn on b6. The answer stays the same but Black gains a defense, 1…b5. In that case White plays 2.Qa6#. Move the queen from h2 to h3 instead on the seven-piece board and the unique first move changes to **1.Rd6!** I tested all three versions in [the checker](../scripts/check_chess.py).

## December 2025 · Six moves for Ireton

[December 2025, page 4](http://www.maydaymystery.org/mayday/offsite/letter12072025/004.png) marks Black at O17, P16 and O14 and White at P13. The caption names Ireton and gives a length. A dot often marks the last play. **Assume Black to play** and use the coordinates on the page. I tested the same board of 155 stones under two common settings in [KataGo](https://github.com/lightvector/KataGo/blob/master/docs/Analysis_Engine.md).

| Rules and White compensation | One preferred continuation of six plays |
| --- | --- |
| Chinese, 7½ | **O15 N16 M18** Q19 N19 F12 |
| Japanese, 6½ | **O15 N16 M18** N19 O19 B1 |

The first move joins the two black stones at N14–O14 to the group containing P16. The second joins the white stones at M16 and N15. **M18 then puts two separate white stones in atari.** Both M19 and N18 have only N19 left. In the first line, Black takes the two on move five. In the second, White connects them on N19 but leaves just one liberty. Black takes all three on O19, again on move five. The sixth play goes elsewhere in each case. The first three moves held up in shorter runs. Even another starting move, M18, scored close. The sixth move in the Chinese line changed when I restarted the search at the fifth move.

Two cautions matter. The diagram does not supply an explicit side, prior captures or a full ruleset. And a search engine's preferred continuation cannot establish what the writer meant by six moves. I found no comparable record for this position or 2006. The game, players and intended sequence are still open.

## How to repeat the board tests

[The Python chess check](../scripts/check_chess.py) replays Freitag–Lilly, compares all 64 squares and checks the first two rows of the mate table. For the longer search get [chess.hpp at the tested revision](https://raw.githubusercontent.com/Disservin/chess-library/19b1ba5988df79135383892bd9c5131a7d2ce7b8/include/chess.hpp). The [bounded search](../scripts/check_freitag.cpp) needs that header and a C++17 compiler. White only needs one winning move at each turn, Black one defense to disprove a deadline. The program checks the complete board before using a cached answer. The limit counts White turns **including 19**. Run the following from the repository root with the header in `.research/chess/`.

```sh
c++ -std=c++17 -O3 -I.research/chess scripts/check_freitag.cpp -o /tmp/freitag
/tmp/freitag 6
/tmp/freitag 7
for n in 2 3 4 5 6 7
do
  /tmp/freitag "$n" --rook
done
```

Run `python scripts/check_game_records.py` with sgfmill for the 2002 photograph. For the Chinese and Japanese sources add `--sources`, putting [FlyGo.zip](http://www.flygo.net/jdqp/oldchina/JianShanTangYiPu.zip), [TwoAnthologies.zip](https://cczzwq.cn/download/%E9%A3%9E%E7%87%95%E6%A3%8B%E8%B0%B1%E5%BA%93_01%E6%AD%BB%E6%B4%BB%E9%A2%98_03%E5%8F%A4%E8%B0%B1.zip) and [309.sgf](https://homepages.cwi.nl/~aeb/go/games/games/Shusaku/309.sgf) under `.research/go/named` and [JGDB's jgdb.tar.gz](https://www.pjreddie.com/projects/jgdb/) in `.research/go`. The script compares complete move lists without redistributing the source collections.

The transcriptions in `evidence/go` use X for Black and O for White. `scripts/find_go.cpp` screened 535,721 JGDB and 100,007 [CWI archive](https://homepages.cwi.nl/~aeb/go/games/games/) records in eight orientations. This preliminary search tolerates extra moves and a limited number of missing points. It can miss complex records and heavily captured games. The collections overlap. The count measures files searched.

`scripts/check_go.py` independently replays the 1998 opening with capture rules and checks the 2009 coordinates against `comparison.csv`. The optional `--refresh` uses the original game records. For 2025 the engine used 3,800 visits per position with a [b18 network](https://katagotraining.org/networks/) and four search threads. `scripts/analyze_go.py` identifies the exact network and settings. Search variation is expected. The saved continuations in `engine.csv` can be checked for legality without the engine.
