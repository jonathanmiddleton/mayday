"""Build the self-contained comparison of Jessica's Bible worksheet."""
import argparse
import csv
import json
from pathlib import Path
import re

from check_gestalt import CHECK_ROWS, ROW, ROOT
from check_neighbors import orders, records

# Short finding aids, not workbook quotations.
TOPICS = """Abram is called away from home
Jacob serves seven years for Rachel
Pharaoh wakes from a dream
The ages of Moses and Aaron
The warning about frogs
God as a consuming fire
Samson asks for strength
Judgment on Jeroboam’s household
Seven thousand have resisted Baal
Elisha tells his servant they outnumber the enemy
Jehu destroys the worshippers of Baal
Celebration and weeping sound alike
A guest who will soon be gone
Human anger serves a divine purpose
The rejected stone becomes the cornerstone
Mourning turns to joy
No one has peace
The allotted time of oppression
An oath about the end of the interval
The sun goes dark
A vision has its appointed time
The righteous live by faith
A door opens to a knock
Two blind men ask for mercy
Jonah and the three days
Peter asks to walk on the water
Herod listens to John
The disciples ask where to find bread
Peter reports a night of fishing
The same words again in blue
Wisdom and her children
Patience bears fruit
Power over the enemy
The greater gift brings a greater demand
The dead live to God
A teacher of Israel fails to understand
Peter quotes Joel on the darkened sun
The gate opens by itself
Every mouth falls silent
Foreknowledge and election
Life from the dead
God’s call stands
What is nothing undoes what is
Stewards must be faithful
God’s kingdom and power
A second rendering of the same contrast
One scent brings death or life
Who is equal to the task?
Redemption by blood
Wisdom toward outsiders
Knowing whom one has trusted
A warning against unbelief
A tent beyond human workmanship
Faith is necessary
Faith and the conquest of kingdoms
David’s key
An open door in heaven
The plea to the mountains
Three and a half times
A name on the forehead
A host as numerous as sand
All things made new
The pearl gates""".splitlines()

NAMES = dict(line.split(' ',1) for line in """Gen Genesis
Exod Exodus
Deut Deuteronomy
Judg Judges
1Kgs 1 Kings
2Kgs 2 Kings
Ps Psalm
Isa Isaiah
Jer Jeremiah
Dan Daniel
Hab Habakkuk
Matt Matthew
Rom Romans
1Cor 1 Corinthians
2Cor 2 Corinthians
Eph Ephesians
Col Colossians
2Tim 2 Timothy
Heb Hebrews
Rev Revelation""".splitlines())

# One useful public comparison per row. Full claims and caveats in
# comparative/rows.md and comparative/ink.md. No inference of authorship.
MAIL = {6:'W098',15:'W110',21:'W114',22:'W080',23:'W090',
        31:'W102',38:'W114',39:'W060',41:'W114',43:'W094'}


def sources():
    with (ROOT/'prior/witnesses.tsv').open(encoding='utf8') as f:
        mail = {r['entry']:r['source'] for r in csv.DictReader(f, delimiter='\t')}
    out = {i:[code,mail[code]] for i,code in MAIL.items()}
    base = 'http://www.maydaymystery.org/mayday/offsite/'
    for i,link in [(23,'letter060400/page1.jpg'),(31,'letters072000/letter7/page.jpg'),
                   (43,'letter061200/note.jpg')]:
        out[i][1] = base+link
    with (ROOT/'evidence/cast.tsv').open(encoding='utf8') as f:
        issues = {r['entry']:r for r in csv.DictReader(f, delimiter='\t')}
    for line in (ROOT/'comparative/rows.md').read_text(encoding='utf8').splitlines():
        cols = [v.strip() for v in line.strip(' |').split('|')]
        if len(cols)!=5 or not cols[1].isdigit():
            continue
        num,pg,url = re.match(r'\[(\d+)\.(\d+)\]\(([^)]+)\)',cols[3]).groups()
        assert url == issues[num]['pages'].split(' | ')[int(pg)-1], (url, num)
        title = 'Issue '+num + (', p. '+pg if pg!='1' else '')
        out[int(cols[1])] = [title,url]
    assert set(out) == set(ROW)
    return out


def rows():
    sheet = records()
    assert len(TOPICS)==len(ROW)==63
    assert set(MAIL)=={i for i,row in sheet.items() if row["style"]=="blue"}
    links = sources()
    out = {}
    for i,targets in ROW.items():
        abbr,ch,vs = targets[0].split('.')
        if len(targets)>1:
            vs += ',' + targets[-1].split('.')[-1]
        out[i] = dict(short=f"{abbr} {ch}:{vs}",
                      ref=f"{NAMES.get(abbr,abbr)} {ch}:{vs}",title=TOPICS[i-2],
                      index=int(sheet[i]['sst']),ink=sheet[i]['style'],
                      note=CHECK_ROWS.get(i,''),src=links[i])
    return {'passages':out, 'layout':orders(sheet,ROW)}


def make():
    template = (ROOT/'scripts/worksheet.template.html').read_text(encoding='utf8')
    data = json.dumps(rows(),separators=(',',':'),ensure_ascii=False).replace('<',r'\u003c')
    assert template.count('@@WORKSHEET@@')==1
    return template.replace('@@WORKSHEET@@', data)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    content = make()
    output = ROOT/'explore/worksheet.html'
    if parser.parse_args().check:
        if output.read_text(encoding='utf8')!=content:
            raise SystemExit(f'Out of date: {output}')
        print('Verified 63 entries, labels, orders and links.')
    else:
        output.write_text(content,encoding='utf8')
