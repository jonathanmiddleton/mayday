"""Verify the dated exhibits behind the cartridge comparison.
Run from the repository root. Last-Modified is a report by the origin server.
It is not a substitute for the independent date of capture.
"""
import csv
from email.utils import parsedate_to_datetime
from pathlib import Path
import re
import subprocess
import time
from collect import get

OLD = 'azstarnet.com:80/~bhance/mayday/'
NEW = 'www.maydaymystery.org:80/mayday/'
ROWS = [
    ('20000511211436', 'www.' + OLD, 'recent.html',
     ['4/08/00', 'texts/freaks91.html', '4/04/00', 'texts/freaks90.html', 'texts/letters032100.html']),
    ('20000516210450', 'www.' + OLD, 'texts/box022300.html',
     ['box_contents_4.jpg', '88-apr4.html', 'reclassify', '87-april8.html']),
    ('20001022055200', OLD, 'texts/freaks90.html', []),
    ('20001022063320', OLD, 'texts/freaks91.html', []),
    ('20001025124440', OLD, 'texts/letters032100.html',
     ['letter01/photo.jpg', 'same coin', 'two bullets', 'letter05/photo1.jpg', 'letter05/photo2.jpg']),
    ('20001102010650', OLD, 'texts/00-sept20.html',
     ['the swords', '88-apr4.html', 'href="87-april8.html"></a>']),
    ('20071030115830', NEW, 'offsite/letters032100/letter01/photo.jpg', []),
]


def read(url, file):
    headers = file.with_suffix('.hdr')
    if not file.exists() or not headers.exists():
        file.parent.mkdir(parents=True, exist_ok=True)
        data = subprocess.check_output(['curl', '--fail', '--silent', '--show-error', '--location',
                                        '--max-time', '90', '--dump-header', str(headers), url])
        if not data:
            raise ValueError(url)
        file.write_bytes(data)
        time.sleep(4)
    meta = headers.read_text(encoding='latin1')

    def stamp(field):
        value = re.findall('^' + field + r':\s*([^\r\n]+)', meta, re.M | re.I)[-1]
        return parsedate_to_datetime(value).strftime('%Y%m%d%H%M%S')

    return file.read_bytes(), stamp('memento-datetime'), stamp('x-archive-orig-last-modified')


def main():
    rows = []
    for t, host, key, words in ROWS:
        url = f'https://web.archive.org/web/{t}id_/http://{host}{key}'
        file = Path('.research/ext/cdx') / (t + '_' + Path(key).name)
        data, captured, modified = read(url, file)
        assert t == captured, (captured, url)
        if words:
            pos = 0
            for w in words:
                pos = data.index(w.encode('ascii'), pos) + len(w)
            check = 'ordered fragments · ' + ' | '.join(words)
        else:
            assert get(key).read_bytes() == data, key
            check = 'identical bytes to current archive file in cache'
        print(t, modified, len(data), key)
        rows.append([t, modified, len(data), key, check, url])
    with Path('evidence/swords.csv').open('w', newline='', encoding='utf-8') as dest:
        writer = csv.writer(dest, lineterminator='\n')
        writer.writerow(['capture_utc', 'origin_last_modified_utc', 'bytes', 'current_path', 'test_passed', 'source'])
        writer.writerows(rows)


if __name__ == '__main__':
    main()
