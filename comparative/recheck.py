"""Post-test checks. Run next to score.py with Python 3.10+."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from statistics import mean

from score import (BLOCKS, CODES, EXPOSED, FRAME, HERE, block, load, occasion,
                   pairs, summary)

CHANGES = {45: ("", "M"), 48: ("P", ""), 76: ("", "F"), 104: ("", "HL")}


def revised(marks):
    m = {i: s.copy() for i, s in marks.items()}
    for i, (add, subtract) in CHANGES.items():
        if not m[i].issuperset(subtract) or m[i].intersection(add):
            raise ValueError(f"Revisit the original entry {i} before applying corrections")
        m[i].update(add)
        m[i].difference_update(subtract)
    return m


def similar(s, t):
    return Fraction(len(s & t), len(s | t)) if s | t else None


def typical(target, pool, m, drop):
    """Score all resolutions of a tie at the frequency cutoff."""
    counts = Counter(c for i in pool for c in m[i] - drop)
    size = int(Fraction(sum(counts.values()), len(pool)) + Fraction(1, 2))
    if not size:
        return [similar(target, set())]
    cutoff = counts.most_common(size)[-1][1]
    core = {c for c in counts if counts[c] > cutoff}
    tied = {c for c in counts if counts[c] == cutoff}
    return [similar(target, core.union(t)) for t in combinations(tied, size - len(core))]


def comparisons(sample, dates, m, drop, against):
    # Use the exact same subset as the main comparison. Omit any newly exposed
    # or empty-union references. Frequency baselines ignore all four exposures.
    out, same, bounds = [], [], []
    for p in sample:
        score = p.scores(m, drop)
        if isinstance(score, str):
            continue
        i = p.target
        prior = list(dates)[:list(dates).index(i)]
        if isinstance(against, int):
            if len(prior) < against or prior[-against] in EXPOSED:
                continue
            j = prior[-against]
            scores = [similar(m[i] - drop, m[j] - drop)]
            if j == p.annual:
                same.append(i)
        else:
            pool = [j for j in prior if j not in EXPOSED]
            if against == "same occasion":
                pool = [j for j in pool if occasion(dates[i]) == occasion(dates[j])]
            if against == "last ten":
                pool = pool[-10:]
            if not pool:
                continue
            scores = typical(m[i] - drop, pool, m, drop)
        if scores[0] is not None:
            out.append((score[0], mean(scores)))
            bounds.append((score[0] - max(scores), score[0] - min(scores)))
    return out, same, tuple(mean(col) for col in zip(*bounds))


def year_controls(sample, dates, m, drop):
    """Keep the eligible outcomes and their assigned prior-year sources.

    Both sides of the comparison use every source in a year equally often.
    The permutations only rank assignments, without a sampling model.
    """
    by_year = {}
    for p in sample:
        if isinstance(p.scores(m, drop), str):
            continue
        year = dates[p.target].year
        if dates[p.annual].year == year - 1:
            by_year.setdefault(year, []).append(p)
    groups, all_pairs, totals = [], [], [Fraction(0)]
    for year, subset in by_year.items():
        if len(subset) < 2:
            continue
        sources = [p.annual for p in subset]
        if len(set(sources)) != len(sources):
            raise ValueError(f"Two targets use the same source for {year}")
        grid, comparisons = [], []
        for row, p in enumerate(subset):
            scores = [similar(m[p.target] - drop, m[j] - drop) for j in sources]
            if None in scores:
                raise ValueError(f"Empty union in the {year} comparison")
            grid.append(scores)
            comparisons.append((scores[row], mean(scores[:row] + scores[row+1:])))
            print(f"  {year} {p.target} <- {sources}", *(str(x) for x in scores))
        print(f"  same vs others {year}        {summary(comparisons)}")
        groups.append(year)
        all_pairs.extend(comparisons)
        choices = [sum(row[j] for row, j in zip(grid, order))
                   for order in permutations(range(len(sources)))]
        totals = [prev + new for prev in totals for new in choices]
    if all_pairs:
        aligned = sum(x for x, _ in all_pairs)
        print(f"  years {groups} {summary(all_pairs)}")
        print(f"  {len(totals)} assignments, {sum(t > aligned for t in totals)} higher,"
              f" {totals.count(aligned)} equal including alignment")


def run():
    dates, registered = load(HERE / "observations.tsv", HERE.parent / "evidence" / "sources.tsv")
    m = revised(registered)
    cases = list(pairs(dates))
    for drop in (set(), FRAME):
        print(f"\n{len(CODES) - len(drop)} labels")
        changes = [p for p in cases if p.scores(m, drop) != p.scores(registered, drop)]
        for p in changes:
            print("changed", p.target, p.scores(registered, drop), "to", p.scores(m, drop))
        print("occasion vs comparator           n   >  <  =      mean A   mean B    A minus B")
        for group in ("all", *BLOCKS):
            sample = [p for p in cases if group == "all" or block(dates[p.target]) == group]
            if group in BLOCKS:
                year_controls(sample, dates, m, drop)
            for against in (1, 2, 3, "last ten", "all earlier", "same occasion"):
                result, same, bounds = comparisons(sample, dates, m, drop, against)
                label = f"lag {against}" if isinstance(against, int) else against
                extra = f"same IDs {same}" if isinstance(against, int) else (
                    f"cutoff range {float(bounds[0]):+.6f} to {float(bounds[1]):+.6f}")
                print(f"{group:12} {label:17} {summary(result)}", extra)
            good = [p for p in sample if not isinstance(p.scores(m, drop), str)]
            diffs = [a - b for p in good for a, b in [p.scores(m, drop)]]
            loo = [mean(diffs[:j] + diffs[j+1:]) for j in range(len(diffs))]
            print(f"  omit any case: {float(min(loo)):+.6f} to {float(max(loo)):+.6f}")
            for n in (1, 2):
                keep = [p for p in good if min(len(m[k] - drop)
                        for k in (p.target, p.annual, p.previous)) >= n]
                print(f"  minimum per notice {n:>2}         {summary([p.scores(m, drop) for p in keep])}")
            for slot in ("spring", "June", "December"):
                keep = [p for p in good if occasion(dates[p.target]) == slot]
                print(f"  {slot:28} {summary([p.scores(m, drop) for p in keep])}")


if __name__ == "__main__":
    run()
