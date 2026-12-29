"""Test W194's two Greek readings and the adjacent words, without printing a Bible.

Use the same eBible SBL and Byzantine NT archives and normalization as check_mirror.
The final comparison is taken from the Greek of Matthew 22:14 in each edition.
The letter has the English, so preserve the alternative placement in Matthew 20.
"""
from pathlib import Path
import csv
from check_mirror import contains, verses, words


def tests(tag):
    data = verses(tag)
    for label, passage in (
        ('last six letters alone', 'ΕΧΩΜΕΝ'),
        ('last six and genitive of endurance somewhere in verse', 'ΕΧΩΜΕΝ'),
        ('first two letters restored', 'ΤΡΕΧΩΜΕΝ'),
        ('substitute omicron for omega', 'ΤΡΕΧΟΜΕΝ'),
        ('with perseverance', 'δι’ ὑπομονῆς'),
        ('with perseverance let us run', 'δι’ ὑπομονῆς τρέχωμεν'),
        ('right hand of throne', 'ἐν δεξιᾷ τε τοῦ θρόνου τοῦ θεοῦ'),
        ('words of Matthew 22:14', None),
    ):
        tokens = words(passage) if passage else data['MAT 22:14']
        hits = [ref for ref, verse in data.items() if contains(verse, tokens)
                and ('genitive' not in label or contains(verse, words('ὑπομονῆς')))]
        yield tag, len(data), label, len(hits), ', '.join(hits)


if __name__ == '__main__':
    with Path('evidence/pony.csv').open('w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(['edition', 'references', 'test', 'count', 'verses'])
        for tag in ['grcsbl', 'grcbyz']:
            out.writerows(tests(tag))
