"""Verify the proof tree for Bayer's problem in April 1988 with python-chess.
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
def euwe():
    b=chess.Board('2kr4/K1pp4/8/8/8/8/7Q/3R4 w - - 0 1')
    def mates():
        return [b.san(m) for m in b.legal_moves if b.gives_check(m) and b.san(m).endswith('#')]
    assert not mates()
    assert len(list(b.legal_moves))==35
    solved={}
    for m in b.legal_moves:
        key=b.san(m)
        b.push(m)
        replies={}
        for n in b.legal_moves:
            r=b.san(n)
            b.push(n)
            replies[r]=mates()
            b.pop()
        if replies and all(replies.values()):solved[key]=replies
        b.pop()
    assert list(solved)==['Qd6'] and len(solved['Qd6'])==7
    print('Euwe. Only key among 35',solved)
if __name__=='__main__':
    euwe()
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
