"""Index the individual Markdown answers without rewriting them. Run from the repo root."""
import csv
import re
from datetime import date
from pathlib import Path
from collections import Counter

def read():
    for p in sorted(Path('solutions').glob('[12]???/*.md')):
        s = p.read_text(encoding='utf8')
        head = re.match(r'^# (.+)\n\n\[([\d-]+) · (.+?)\]\(([^\n]+)\) · \*\*(.+?)\*\* · \*\*(.+?)\*\*\n\n(.+)\n\n## Check\n\n',s)
        assert head,p
        title,d,entry,source,status,credit,answer = head.groups()
        assert str(date.fromisoformat(d)) == p.name[:10] and d[:4] == p.parent.name, p
        assert re.fullmatch(r'\d{4}-\d\d-\d\d-[a-z0-9-]+\.md',p.name), p
        assert source.startswith(('https://','http://')), p
        assert status in ('Verified','Conditional','Partial','Interpretation','Refuted'), p
        assert credit in ('Prior answer','Extension','No earlier match found','Correction'),p
        assert '## Prior work and limits\n\n' in s and '(@' not in s, p
        args = re.findall(r'\[Full analysis\]\(../../chapters/([a-z0-9-]+)\.md\)',s)
        assert len(args) == 1 and Path('chapters',args[0]+'.md').is_file(), p
        assert '|' not in title, p
        yield dict(source_date=d,entry=entry,puzzle=title,answer=answer,status=status,credit=credit,
                   path=str(p),chapter=args[0],source=source)
def write():
    rows = list(read())
    with open('evidence/solutions.tsv','w',encoding='utf-8',newline='') as out:
        writer=csv.DictWriter(out,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    cs=Counter(r['credit'] for r in rows)
    lines=['# Individual solutions','',
           f'{len(rows)} questions with separate records. The first column is the **source date** used to find the ad or mailing. It can differ from the day a newspaper printed it. See the [calendar](../chapters/calendar.md) for the editions, reprints and uncertain dates. The [external Ridley and Latimer page](../chapters/mandate.md) uses a catalogue date. Questions on the same page share its date. Open a question for the answer, evidence, prior credit and limits. The [sortable table](../evidence/solutions.tsv) also includes the answers.',
           '',
           'For the **date a reader reported an answer**, see the `when` field in the [prior work register](../prior/). A dated post gives a latest possible date for that discovery. Someone else could have solved it earlier. The dates in this index give no information about when I did the work.',
           '',
           '| Credit | Records | Meaning |','| --- | ---: | --- |']
    for label,explanation in [
        ('Prior answer', 'A public contributor already gave this answer. This file checks it.'),
        ('Extension', 'Earlier work supplied part of the answer. This file adds a material result or a new proof.'),
        ('Correction','An apparent solution has a specific error. The check explains what changes.'),
        ('No earlier match found','I found no earlier public answer to this particular question in the material examined. Priority remains open.')]:
        lines.append(f'| {label} | {cs[label]} | {explanation} |')
    lines+=['','**Verified** means a direct check works. **Conditional** depends on a stated assumption, such as the choice of an optimization rule. **Partial** leaves a material part of the answer unsettled. **Interpretation** identifies an argument about significance or intention. **Refuted** identifies an answer that fails a test. These labels apply only to the question at the head of each file.','']
    years=sorted(set(str(r['source_date'][:4]) for r in rows))
    lines+=[' · '.join(f'[{year}](#{year})' for year in years),'']
    for year in years:
        lines+=['## '+year,'','| Source date | Question | Result | Earlier work |','| --- | --- | --- | --- |']
        for r in rows:
            if not r['source_date'].startswith(year):continue
            lines.append("| {source_date} | [{puzzle}]({link}) | {status} | {credit} |".format(
                  link=r['path'].split('/',1)[1], **r))
        lines+=['']
    Path('solutions/README.md').write_text('\n'.join(lines),encoding='utf-8')
    print(len(rows),'answers',cs)
if __name__=='__main__':
    write()
