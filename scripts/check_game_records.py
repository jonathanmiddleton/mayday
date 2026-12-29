"""Reproduce the W153 board and, with --sources, check the named records.

Required for --sources in .research/go/named (or a directory given after
--sources): FlyGo.zip, TwoAnthologies.zip and 309.sgf from chapters/games.md.
Also supply the two JGDB files used in check_go.py under .research/go/jgdb,
or the JGDB tar archive described there. No network required.
"""
import argparse
import csv
from pathlib import Path
import re
import tarfile
from zipfile import ZipFile

from sgfmill import boards, sgf

COLUMNS = 'ABCDEFGHJKLMNOPQRST'
GO = Path('evidence/go')
CACHE = Path('.research/go')
# From CWI Shusaku/309.sgf, in usual board coordinates.
OPENING = """BC4 WQ3 BD17 WE3 BR16 WC15 BD5 WP17 BF4 WG3 BC11 WF17 BE16 WF16 BE15
WG14 BD13 WR14 BQ14 WQ13 BP16 WQ17 BP14 WQ16 BR15 WR13 BQ15 WO16 BR17 WP13
BO14 WM16 BQ5 WR7 BP6 WN3 BQ8 WR8 BQ10 WQ7 BP7 WQ9 BP9 WP8 BO8 WP10 BQ8""".split()
RECORDS = ['jgdb/sgf/train/0057/00057384.sgf', 'jgdb/sgf/train/0348/00348618.sgf']


def show(c, point):
    row, col = point
    return c.upper() + COLUMNS[col] + str(row + 1)


def play(line):
    b = boards.Board(19)
    forbidden = None
    for move in line:
        p = int(move[2:]) - 1, COLUMNS.index(move[1])
        assert p != forbidden and b.get(*p) is None
        forbidden = b.play(*p, move[0].lower())
        assert b.get(*p) == move[0].lower()
        yield frozenset(show(c, pt) for c, pt in b.list_occupied_points()), forbidden


def picture(text):
    lines = re.findall(r'(?m)^[XO.]{19}$', text)
    assert len(lines) == 19
    return {show('B' if cell == 'X' else 'W', (18 - i, j))
            for i, line in enumerate(lines) for j, cell in enumerate(line) if cell != '.'}


def photograph():
    image = picture(Path('prior/mail-middle-notes.md').read_text(encoding='utf8'))
    frames = list(play(OPENING))
    assert [i for i, (p, _) in enumerate(frames, 1) if p == image] == [46]
    assert len(image) == 45 and sum(s[0] == 'B' for s in image) == 22
    assert frames[42][0] - frames[43][0] == {'BQ8'}
    assert image - frames[46][0] == {'WP8'}
    assert frames[46][0] - image == {'BQ8'}
    assert show('W', frames[46][1]) == 'WP8'
    print('W153 matches 46. Only point forbidden by simple ko after 47 is P8.')


def parse(raw):
    game = sgf.Sgf_game.from_bytes(raw)
    assert game.get_size() == 19
    setup, moves = [], []
    for n in game.get_main_sequence():
        black, white, empty = n.get_setup_stones()
        assert not empty and not (moves and (black or white))
        setup.extend(show(c, p) for c, stones in [('B', black), ('W', white)] for p in stones)
        c, p = n.get_move()
        if c:
            moves.append(show(c, p))
    return game.get_root(), sorted(setup), moves


def member(archive, name):
    with ZipFile(archive) as z:
        f, = [i for i in z.namelist() if i.split('/')[-1].lower() == name]
        return z.read(f)


def jgdb():
    if all((CACHE / n).exists() for n in RECORDS):
        return [(CACHE / n).read_bytes() for n in RECORDS]
    raw = {}
    with tarfile.open(CACHE / 'jgdb.tar.gz', 'r|gz') as f:
        for m in f:
            if m.name in RECORDS:
                raw[m.name] = f.extractfile(m).read()
                if len(raw) == 2:
                    break
    return [raw[n] for n in RECORDS]


def sources(path):
    root, setup, game = parse((path / '309.sgf').read_bytes())
    assert not setup and game[:47] == OPENING and len(game) == 154
    assert [root.get(k) for k in ('PB', 'PW', 'RE')] == ['Ito Showa', 'Honinbo Shusaku', 'W+R']
    assert root.get_raw('DT') == b'1851-12-01,1852-07-28'
    print('W153 dates and players agree with CWI.')

    with (GO / 'comparison.csv').open() as f:
        printed = [show(r['colour'], (19-int(r['row_from_top']), int(r['column_from_left'])-1))
                   for r in csv.DictReader(f) if r['diagram'] == '1998']
    readings = []
    for idx, (name, data) in enumerate(zip(['jst53.sgf', 'jqxg0157.sgf'], jgdb())):
        r, s, moves = parse(member(path / 'TwoAnthologies.zip', name))
        players = [r.get_raw(k).decode('gb18030').strip() for k in ('PB', 'PW')]
        assert players == ['黄龙士', '张继芳']
        if not idx:
            primary, corners, first = parse(member(path / 'FlyGo.zip', name))
            assert (corners, first) == (s, moves)
            assert [primary.get_raw(k).decode('gb18030').strip() for k in ('PB', 'PW')] == players
        assert (s, moves) == parse(data)[1:] and len(moves) == 217
        assert s == sorted(printed[:4]) and moves[:50] == printed[4:]
        assert list(play(s + moves[:50]))[-1][0] == picture((GO / '1998.txt').read_text())
        readings.append(moves)
        print(name, *players, 'matches', Path(RECORDS[idx]).name)

    a, b = readings
    assert [i + 1 for i in range(1, len(a)) if a[i - 1][0] == a[i][0]] == [107, 115, 118, 216]
    assert all(prev[0] != curr[0] for prev, curr in zip(b, b[1:]))
    assert a[:106] == b[:106] and a[106] != b[106]
    assert [[m.index(stone)+1 for stone in ('WF6', 'WS2')] for m in readings] == [[117,115],[107,215]]
    reduced = [[x for x in m if x not in ('WF6', 'WS2')] for m in readings]
    assert len(reduced[0]) == 215 and reduced[0] == reduced[1]
    # Reconstruct the recorded placements even when colors fail to alternate.
    x, y = [list(play(s + m))[4:] for m in readings]
    assert [i for i, (p, q) in enumerate(zip(x, y), 1) if p[0] != q[0]] == list(range(107, 215))
    assert len(x[-1][0]) == 211
    print('Only White F6 and S2 need to move in the list. The positions agree again at 215.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sources', type=Path, nargs='?', const=CACHE / 'named')
    args = parser.parse_args()
    photograph()
    if args.sources:
        sources(args.sources)
