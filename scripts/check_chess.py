"""Verify the proof tree for Bayer's problem in April 1988 with python-chess.
Also compare Euwe's three settings and replay the 1964 correspondence score.
The tree provides one winning choice on White's turn and includes every legal
choice on Black's turn. The extra --short test exhausts a proposed shortcut.
"""
import chess, sys
from pathlib import Path
from collections import Counter
fen='3Q4/5q1k/4ppp1/2Kp1N1B/RR6/3P1r2/4nP1b/3b4 w - - 0 1'
def check(b,node,counter):
    if b.ply()==0: assert set(node)=={'Rb7'}
    if not node:
        assert b.is_checkmate() and b.turn==chess.BLACK
        assert b.ply()<=17
        counter[b.fullmove_number]+=1
        return
    if b.turn==chess.BLACK:
        assert set(node)=={b.san(m) for m in b.legal_moves}
    else: assert len(node)==1
    for san,v in node.items():
        b.push_san(san)
        check(b,v,counter)
        b.pop()
def reachable(b,n):
    # n plies left. Black tries to avoid mate. White tries to force it.
    if n==0: return b.is_checkmate() and not b.turn
    if n==1:
        for m in b.legal_moves:
            if b.gives_check(m):
                b.push(m)
                won=b.is_checkmate()
                b.pop()
                if won:return True
        return False
    if b.turn:
        for m in b.legal_moves:
            b.push(m)
            won=reachable(b,n-1)
            b.pop()
            if won:return True
        return False
    legal=list(b.legal_moves)
    if not legal:return b.is_check()
    # Move ordering does not affect the result.
    for m in sorted(legal,key=lambda m:(not b.gives_check(m),not b.is_capture(m))):
        b.push(m)
        won=reachable(b,n-1)
        b.pop()
        if not won:return False
    return True
def euwe(position='2kr4/K1pp4/8/8/8/8/7Q/3R4', key='Qd6', defences=7, total=None):
    b=chess.Board(position+' w - - 0 1')
    assert b.is_valid()
    def mates():
        return [b.san(m) for m in b.legal_moves if b.gives_check(m) and b.san(m).endswith('#')]
    assert not mates()
    assert len(list(b.legal_moves))==35
    solved={}
    for m in b.legal_moves:
        choice=b.san(m)
        b.push(m)
        replies={}
        for n in b.legal_moves:
            r=b.san(n)
            b.push(n)
            replies[r]=mates()
            b.pop()
        if replies and all(replies.values()):solved[choice]=replies
        b.pop()
    assert list(solved)==[key] and len(solved[key])==defences
    if total is not None:
        assert sum(map(len,solved[key].values())) == total
    print(position,'Only key among 35',solved)
def freitag():
    # Audio Chess, episode 20. Compare the play record with the 2005 diagram.
    b = chess.Board()
    for san in ('d4 e6 e4 d5 Be3 dxe4 f3 exf3 Nxf3 Nf6 Bc4 Bd6 Nc3 Nbd7 Qd2 Nb6 '
                'Bd3 Bd7 O-O h6 Ne5 Qe7 Ne4 Bxe5 dxe5 Nxe4 Bxe4 Nc4 Qc3 Nxe3 '
                'Qxe3 c6 Rf3 O-O Raf1 Kh8').split():
        b.push_san(san)
    assert b.fen() == "r4r1k/pp1bqpp1/2p1p2p/4P3/4B3/4QR2/PPP3PP/5RK1 w - - 4 19"
    assert b.legal_moves.count() == 47
    b.push_san('Rf6')
    assert not b.is_check() and b.legal_moves.count() == 28
    immediate, within_two = set(), set()
    for n in list(b.legal_moves):
        label = b.san(n)
        b.push(n)
        if reachable(b, 1):
            immediate.add(label)
        if reachable(b, 3):
            within_two.add(label)
        b.pop()
    assert not immediate and within_two == {'gxf6', 'Rg8'}
    print('After 19.Rf6 only gxf6 and Rg8 permit forced mate by 21.')
    for line in ['gxf6 Qxh6+ Kg8 Qh7#', 'Rg8 Rxh6+ gxh6 Qxh6#']:
        c = b.copy()
        for san in line.split():
            c.push_san(san)
        assert c.is_checkmate()

if __name__=='__main__':
    freitag()
    euwe(total=9)
    euwe('2kr4/K1pp4/1p6/8/8/8/7Q/3R4', defences=8)
    euwe('2kr4/K1pp4/8/8/8/7Q/8/3R4', key='Rd6')
    tree={}
    lines=Path('evidence/mate.txt').read_text().splitlines()
    for seq in lines:
        node=tree
        for s in seq.split():node=node.setdefault(s,{})
    count=Counter()
    check(chess.Board(fen),tree,count)
    assert sum(count.values())==len(lines)
    print(len(tree['Rb7']),'first replies. Lines by mating move',sorted(count.items()),flush=True)
    if '--short' in sys.argv:
        b=chess.Board(fen)
        for san in 'Bxg6+ Kxg6'.split():b.push_san(san)
        assert not reachable(b,7)
        print('No forced mate by White move 5 after 1.Bxg6+ Kxg6.')
