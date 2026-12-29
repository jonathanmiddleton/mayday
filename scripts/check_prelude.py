"""Check the specific word families in chapters/prelude.md and epic.md.
Run python scripts/check_prelude.py. The shared parser in check_republic
verifies the pinned public Greek edition. No translation is input.
"""
from collections import Counter
from check_republic import parse, plain


def main():
    books = parse()
    rows = [(k, w, plain(w)) for book in books for k, words in book.items() for w in words]
    assert sum(map(len, books)) == 1355
    print(len(rows), 'words in', len(books), 'books')
    # Prefixes, in edition order. Allow nominative in -ης for οἰκειότης.
    for prefix, expected in {
        'προοιμ': '357a 432e 531d 531d 532d',
        'προπαιδ': '536d 536d',
        'συνοψ': '537c',
        'συνοπ': '537c',
        'οικειοτη': '402a 537c',
        'διαλεκτικ': '531d 532b 533c 534b 534e 536d 537c 537c',
        'ορφαν': '495c 554c',
        'δαιμονιον': '382e 496c 531c 614c',
    }.items():
        found = [(k, w) for k,w,u in rows if u.startswith(prefix)]
        print(prefix, found)
        assert [k for k,w in found] == expected.split()
    # The reporting verb is common. Only the entire sentence locates the passage.
    print('exact normalized εφη', Counter(s for _,s,u in rows if u == 'εφη'))
    words = [u for _,_,u in rows]
    quote = 'δαιμονιον γαρ εφη πραγμα λεγεις'.split()
    hits = [rows[i][0] for i in range(len(rows)) if words[i:i+len(quote)] == quote]
    print('complete wording', hits)
    assert hits == ['531c']


if __name__ == '__main__':
    main()
