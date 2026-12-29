"""Compare the 63 rows with all 52 pairs of Sunday Communion lessons.

Python 3.10+, standard library only. See worksheet-plan.md and sundays.md.
"""
from collections import Counter, defaultdict
from datetime import date, timedelta

from score import HERE, read_tsv


# Chapter ends required for four lessons that cross a boundary.
LAST = {"John.15": 27, "1Cor.9": 27, "2Cor.11": 33, "Gal.5": 26}


def lesson(text):
    """Expand inclusive verse references in these two calendars."""
    left, right = text.split("-")
    book, chapter, verse = left.split(".")
    start = int(verse)
    if "." not in right:
        return [f"{book}.{chapter}.{n}" for n in range(start, int(right) + 1)]
    new, stop = right.split(".")
    assert int(new) == int(chapter) + 1
    return (lesson(f"{left}-{LAST[book + '.' + chapter]}") +
            lesson(f"{book}.{new}.1-{stop}"))


def compare(sundays, selected):
    hits, ends = [], []
    for sunday in sundays:
        readings = [lesson(sunday[k]) for k in ("epistle", "gospel")]
        hits.append(selected & set().union(*readings))
        ends.append(selected.intersection(r[-1] for r in readings))
    return hits, ends


def windows(sundays, hits, ends, wrap=0):
    scores = []
    for i in range(len(sundays) - 2 + wrap):
        refs = set().union(*(hits + hits[:2])[i:i+3])
        last = set().union(*(ends + ends[:2])[i:i+3])
        scores.append((len(refs), len(last)))
    return scores


def run(name):
    sundays = read_tsv(HERE / name)
    print(name)
    records = read_tsv(HERE.parent / "evidence" / "gestalt-list.tsv")
    assert [row["date"] for row in sundays] == [
        (date(2000, 12, 3) + timedelta(weeks=i)).isoformat() for i in range(52)]
    assert [r["service"] for r in sundays[10:13]] == [
        "Septuagesima", "Sexagesima", "Quinquagesima"]
    assert len(records) == 66 and len(set(row["row"] for row in records)) == 63
    by_verse = defaultdict(list)
    for row in records:
        by_verse[row["reference"]].append(row["row"])
    selected = set(by_verse)
    all_lessons = [lesson(row[k]) for row in sundays for k in ("epistle", "gospel")]
    print(len(selected), "distinct worksheet verses")
    print(len(all_lessons), "lessons,", sum(map(len, all_lessons)), "verse occurrences,",
          len(set().union(*all_lessons)), "distinct verses")
    hits, ends = compare(sundays, selected)
    print("Sunday, reference and sheet rows, * indicates final verse")
    for d, refs, last in zip(sundays, hits, ends):
        for ref in sorted(refs):
            print(d["date"], d["service"], ref, ",".join(by_verse[ref]),
                  "*" if ref in last else "")
    print("Unique verses and final verses", len(set().union(*hits)), len(set().union(*ends)))
    for wrap in (0, 2):
        scores = windows(sundays, hits, ends, wrap)
        print(len(scores), "windows. Named trio", scores[10])
        for j, label in enumerate(["Anywhere", "Last"]):
            print(label, sorted(Counter(p[j] for p in scores).items()))
        print("Windows as high on both measures",
              [sundays[i]["date"] for i, (a, b) in enumerate(scores)
               if a >= scores[10][0] and b >= scores[10][1]])
    print("Two hits (including wrap)", [sundays[i]["date"] for i, (a, _) in enumerate(scores) if a == 2])
    print()


if __name__ == "__main__":
    for file in ("sundays.tsv", "lutheran.tsv"):
        run(file)
