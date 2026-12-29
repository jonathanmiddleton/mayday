"""Which nearby verses carry the terms printed together in the margin?

This is a descriptive vocabulary check after inspecting the references.
Use the two local eBible verse-per-line archives described in check_mirror.
Report references only. Include the controls that separate a stem from a word.
"""
import csv
import re
from pathlib import Path
from check_mirror import verses

# These match the accent-free, case-folded tokens produced by check_mirror.words.
# Extend the search to compounds as a check on the choice of exact forms.
terms = {
    'right': r'δεξι.*',
    'father': r'πατ(?:ηρ|ερ.*|ρ.*)',
    'prepare': r'[εη]τοιμα.*',
    'cup': r'ποτηρι.*',
    'eye': r'οφθαλμ.*',
    'foundation': r'καταβολ.*',
    'kingdom': r'βασιλει.*',
}
queries = (
    'right father', 'right prepare', 'right father prepare', 'right kingdom',
    'right cup', 'eye prepare', 'father foundation',
)


def locate(tag):
    data = verses(tag)
    hits = {k: {ref for ref, line in data.items()
                if any(re.fullmatch(pattern, tok) for tok in line)}
            for k, pattern in terms.items()}
    for q in queries:
        refs = set.intersection(*(hits[name] for name in q.split()))
        yield [tag, len(data), q, len(refs), ', '.join(r for r in data if r in refs)]


if __name__ == '__main__':
    with Path('evidence/right.csv').open('w', encoding='utf-8', newline='') as file:
        out = csv.writer(file, lineterminator='\n')
        out.writerow(['edition', 'verses', 'search', 'count', 'references'])
        for tag in ['grcsbl', 'grcbyz']:
            out.writerows(locate(tag))
