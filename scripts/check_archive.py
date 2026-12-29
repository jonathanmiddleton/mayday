"""Read a short list of records in SMU Libraries' public CONTENTdm catalog.
Save references and match status only. Requires requests. Use from project root.
"""
import re,time,json,csv
from pathlib import Path
import requests
endpoint='https://server17242.contentdm.oclc.org/dmwebservices/index.php?q=dmGetItemInfo'
viewer='https://digitalcollections.smu.edu/digital/collection'
rows=[
 ('rtd',33660,33885,'1970, p. 228','THEOLOGY FIRST YEAR|HUNGERFORD, BOB T.|Phoenix, Ariz.'),
 ('rtd',33862,33885,'1970, index','Hungerford, Robert T. 228'),
 ('rtd',27107,27213,'1972, p. 451','SENIORS|Hungerford, Robert'),
 ('rtd',27192,27213,'1972, index','Hungerford, Robt. T|451'),
 ('smucc',90,90,'Perkins 1969–70, calendar','August 29-Friday: Beginning of Orientation'),
 ('smucc',179,179,'Perkins 1971–72, calendar','May 5, Friday: Classes end|May 21, Sunday: Baccalaureate|Commencement'),
 ('stud',3119,3119,'The Daily Campus, Aug. 28, 1969','Dallas International Motor Speedway|Aug. 30-31, Sept. 1|Interstate 35 E|$6 per day advance|Law and theology students have already completed all steps in their registration')]
def compact(x):return re.sub('[^a-z0-9]','',x.lower())
def run():
    out=Path('evidence')
    out.mkdir(exist_ok=True)
    with (out/'smu-records.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['Reference','Record name','ID','Matched all terms','Catalog','Library text record'])
        for collection,i,parent,reference,patterns in rows:
            path=Path('.research/smu')/f'{collection}{i}_item.json'
            url=f'{endpoint}/{collection}/{i}/json'
            link=f'{viewer}/{collection}/id/{parent}'
            if path.exists():doc=json.loads(path.read_bytes())
            else:
                time.sleep(1)
                r=requests.get(url,timeout=35)
                r.raise_for_status()
                doc=r.json()
            normalized=compact(doc.get('ocr') or doc['search'])
            matched=all(compact(x) in normalized for x in patterns.split('|'))
            print(reference,matched)
            w.writerow([reference,doc['title'],i,matched,link,url])
if __name__=='__main__':run()
