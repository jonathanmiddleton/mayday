# Can White win against every legal defense?

[1988-04-27 · Entry 20](http://www.maydaymystery.org/mayday/offsite/88-may1.gif) · **Verified** · **Extension**

**1.Rb7!** forces mate in at most nine White moves. The position is Konrad Bayer's *Immortal Problem*, published on August 16, 1851.

## Check

Compare [the original position and its later variants](https://www.chesshistory.com/winter/extra/bayer.html). The longest line in the supplied proof tree is

`1.Rb7 Qxb7 2.Bxg6+ Kxg6 3.Qg8+ Kxf5 4.Qg4+ Ke5 5.Qh5+ Rf5 6.f4+ Bxf4 7.Qxe2+ Bxe2 8.Re4+ dxe4 9.d4#`

The [tree](../../evidence/mate.txt) covers all 34 legal opening replies and all legal Black continuations after each chosen White move, with 126 endings, one reaching move nine. The tempting shortcut 1.Bxg6+ allows 1…Kxg6, spoiling the five-move claim.

## Prior work and limits

[Bob found the first move and tiresias identified the composition](http://www.maydaymystery.org/mayday/texts/88-may1.html). The chess problem is well known. The separate contribution here is a machine-checkable proof covering all replies and a test of the competing short line. The proof establishes an upper bound without claiming uniqueness of the first move.

[Full analysis](../../chapters/games.md) · [Verifier](../../scripts/check_chess.py) · [Solution index](../README.md)
