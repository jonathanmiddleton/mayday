"""Check the surviving letter and workbook sequence without printing personal data.

Run with xlrd 2 after caching the public files shown in evidence/workbooks.tsv.
No network access by default. --compare also accepts raw Wayback captures,
named TIMESTAMP_filename in a separate directory. See chapters/workbooks.md.
"""
import argparse
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
import csv
import hashlib
from pathlib import Path
import re
import struct
import xlrd
from xlrd.compdoc import CompDoc

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / '.research/texts'
MANIFEST = ROOT / 'evidence/workbooks.tsv'
BASE = 'http://www.maydaymystery.org/mayday/texts/'
START = datetime(1601, 1, 1, tzinfo=timezone.utc)


def times(blob):
    """Read only PIDSI_CREATE_DTM and PIDSI_LASTSAVE_DTM, using file time in UTC."""
    raw = CompDoc(blob).get_named_stream('\x05SummaryInformation')
    assert raw[:2] == b'\xfe\xff'
    base = struct.unpack_from('<I', raw, 44)[0]
    size, count = struct.unpack_from('<II', raw, base)
    assert base + size <= len(raw) and count * 8 + 8 <= size
    clock = {}
    for i in range(count):
        name, offset = struct.unpack_from('<II', raw, base + 8 + 8 * i)
        if name in (12, 13):
            assert offset + 12 <= size
            kind, ticks = struct.unpack_from('<IQ', raw, base + offset)
            assert kind == 64  # VT_FILETIME
            clock[name] = START + timedelta(microseconds=ticks // 10)
    return clock[12], clock[13]


def check_sources(folder):
    with MANIFEST.open(encoding='utf-8') as src:
        rows = list(csv.DictReader(src, delimiter='\t'))
    checks = 0
    for row in rows:
        assert row['source'].startswith(BASE)
        name = row['source'][len(BASE):]
        assert '/' not in name
        content = (SOURCE / name).read_bytes()
        assert len(content) == int(row['bytes']), name
        assert hashlib.sha256(content).hexdigest() == row['sha256'], name
        if not content:
            assert name == 'friend12.wpd'
        if name.endswith('.xls'):
            got = [t.isoformat() for t in times(content)]
            assert got == [row['created_utc'], row['last_saved_utc']], name
        if folder and row['copy']:
            stamp = re.search(r'/web/(\d{14})id_/', row['copy'])[1]
            assert (folder / f'{stamp}_{name}').read_bytes() == content, name
            checks += 1
    print(len(rows), 'source checks.', checks, 'archived copies compared.')


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--compare', type=Path, help='directory of archived copies')
    check_sources(args.parse_args().compare)
    letter = (SOURCE / 'repub021401.html').read_bytes().decode('latin1')
    # Enclosed message, not the later forwarding header
    stamp = re.search(r'Date:\s*(Wed, 14 Feb 2001 [0-9:]+ -0700)', letter)[1]
    request = parsedate_to_datetime(stamp).astimezone(timezone.utc)
    names = (SOURCE / 'Jessica_MayDay.xls').read_bytes()
    verses = (SOURCE / 'Scriptures.xls').read_bytes()
    n0, n1 = times(names)
    v0, v1 = times(verses)
    assert datetime(2000, 10, 22, 22, 5, 19, tzinfo=timezone.utc) < n0 <= n1 < request
    assert (v0 - request) == timedelta(days=1, minutes=35, seconds=8)
    assert v0 <= v1 and v1.date().isoformat() == '2001-03-16'
    print('Second request to recorded creation', v0 - request)

    roster, birth, jobs = xlrd.open_workbook(file_contents=names).sheets()
    assert (birth.name, jobs.name) == ('Birth order', 'job categories')
    assert len(set(roster.col_values(2, 2))) == 46
    assert sum(bool(v) for v in birth.col_values(0, 2)) == 111
    assert sum(bool(v) for v in birth.col_values(1, 2)) == 110
    assert sum(bool(v) for j in range(6) for v in jobs.col_values(j, 2)) == 127
    books, quotes = xlrd.open_workbook(file_contents=verses).sheets()
    table = {r[c]:r[c+1] for r in (books.row_values(i) for i in range(2, books.nrows))
             for c in (0, 3) if r[c]}
    assert (table[39], table[59], table[85]) == ('Malachi', 'Matthew', 'Revelation')
    order = quotes.col_values(2, 1)
    assert len(order) == 63 and len(set(order)) == 26 and sorted(order) == order
    assert not any(40 <= i <= 58 for i in order)
    short = {'Psalms':'Psalm', 'Acts of the Apostles':'Acts'}
    for i, number in enumerate(order, start=1):
        key = table[number]
        assert short.get(key, key) == quotes.cell_value(i, 1)
    ref = {i+1:tuple(quotes.row_values(i)[1:2]+quotes.row_values(i)[3:5])
           for i in range(1, quotes.nrows)}
    for row, book, ch, v in [(18,'Jeremiah',12,12),(26,'Matthew',12,40),
                             (27,'Matthew',14,28),(33,'Luke',8,15),
                             (57,'Revelation',3,7),(58,'Revelation',4,1)]:
        assert ref[row] == (book, ch, v)
    assert all(q not in ref.values() for q in (('Matthew',13,13), ('Jeremiah',5,21)))
    print(len(order), 'ordered references to', len(set(order)), 'books. Neither hint is a numbered entry.')


if __name__ == '__main__':
    main()
