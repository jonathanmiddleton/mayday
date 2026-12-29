"""Verify the assignments and alternatives in signs.md, Python 3.10+.

Use only the two hand-read pentagon orders and the already published
transcriptions. O means Oliver Cromwell. The colors of the PRINTED NAMES
and of the two sets of diagram numbers have different functions.
"""

from collections import Counter
from itertools import permutations

from blue_pair import COLOURS, LEVELS, NUMBERS, PAGES, TIPS, VIEWS

BLUE = (1, 2, 3, 4, 5)
RED = (1, 3, 5, 2, 4)


def neighbours(cycle, n):
    k = cycle.index(n)
    return tuple(sorted((cycle[k-1], cycle[(k+1) % len(cycle)])))


def columns(order):
    # Globes before/after. Both strings are top left, top right, bottom
    # left, bottom right. The two symbols in each column exchange places.
    assert order[0][2:] + order[0][:2] == order[1]
    return tuple(tuple(sorted((order[0][i], order[1][i]))) for i in range(2))


def projected(named, numbers=NUMBERS):
    return tuple(tuple(numbers[named[x]] for x in view) for view in VIEWS)


def show(label, named):
    assert sorted(named.values()) == sorted(NUMBERS)
    a, b = projected(named)
    cells = ["".join(named[x] for x in v) for v in VIEWS]
    print(label, *cells, a, b, "columns", columns((a, b)))


def main():
    red, blue = neighbours(RED, 5), neighbours(BLUE, 5)
    assert (red, blue) == ((2, 3), (1, 4))
    print("adjacent to 5 on red and blue cycles", red, blue)
    print("numbers", NUMBERS, "levels", LEVELS)
    print("changed from ranks to levels", [x for x in NUMBERS if NUMBERS[x] != LEVELS[x]])
    both = {"L": "red", "C": "red", "G": "blue", "O": "blue"}
    print("changed from earlier colors", [x for x in NUMBERS if COLOURS[x] != both[x]])
    print("color changes at outer tips in 2004 layout",
          [x for x, (_, c) in zip("LGCO", TIPS) if COLOURS[x] != c])
    direct = {str(k): dict(zip(symbols, names)) for k, (names, symbols) in PAGES.items()}
    for k, table in direct.items():
        show(k, table)
    may = direct["102"]
    autumn = direct["103"]
    assert columns(projected(may)) == (red, blue)
    assert columns(projected(autumn)) == ((2, 4), (1, 3))
    assert columns(projected(may, LEVELS)) == (red, blue)
    stars = {"L": 1, "C": 2, "G": 4, "O": 3}
    assert columns(projected(may, stars)) == ((2, 4), (1, 3))
    # Alternative names in 2024, repeated 2019 boundary, two conventions
    # for the side and corner mismatch in June 2019.
    show("121.2 beside 121.4", dict(zip(";!#★", "LCGO")))
    show("105 borrowing 104", autumn)
    show("105 first mention", dict(zip("★#;!", "LGCO")))
    show("106 first corner", dict(zip("★;#!", "LOGC")))
    show("106 next corner", dict(zip(";#!★", "LOGC")))
    all24 = [dict(zip(VIEWS[0], n)) for n in permutations(NUMBERS)]
    counts = Counter(columns(projected(n)) for n in all24)
    print("ordered columns", counts)
    print("either order", counts[red, blue] + counts[blue, red])
    assert len(counts) == 6 and set(counts.values()) == {4}
    # Reversing the names in one color group does not change that
    # group's color on the corresponding row.
    top_read = [x for x in all24 if [COLOURS[x[s]] for s in VIEWS[0]]
                == ["red", "red", "blue", "blue"]]
    print("red top, blue bottom", len(top_read),
          Counter(columns(projected(n)) for n in top_read))
    assert len(top_read) == 4
    # Same letters as in the 2021 diagram give different pair numbers.
    print("2017 mapping, but 2021 rank", projected(may, stars))
    # If 1<->4 is fixed in advance the partition is already forced.
    assert all(red in group for group in counts if blue in group)


if __name__ == "__main__":
    main()
