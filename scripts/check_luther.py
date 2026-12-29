"""Read the 1534 Luther Bible IIIF catalog, export a short table of facsimile links.
Requires requests. This checks the page references. The visual comparisons are manual.
"""
from pathlib import Path
import csv,json,requests,sys
record='4135911218'
library='https://haab-digital.klassik-stiftung.de/viewer'
url=f'{library}/api/v1/records/{record}/manifest/'
targets=[
 (965,'Bottom left, E','Märtyrer unter dem Altar','Revelation 6:9–11','White robes, altar and kneeling figure'),
 (971,'Top right, no seal','vierte Posaune','Revelation 8:12–13','Three VE signs, trumpet, stars and bridge'),
 (981,'Top left, A','Getreideernte','Revelation 14:14–20','Reapers, crowned figure, sickle and temple'),
 (907,'Bottom right, L','An Philemon','Philemon','Crimson and gold P, child, pole, chain and bear'),
 (906,'Context','An Philemon','Luther’s preface to Philemon','Explanation of substitution in terms of faith'),
 (898,'Comparison','Timothe','2 Timothy','Same decorated P picked out in gold'),
 (909,'Comparison','Peters','1 Peter','Same decorated P picked out in grey'),
 (822,'Comparison','Corinthern','1 Corinthians','Different P with an animal running to the right')]
def run():
    cache=Path('.research/ext/weimar2.json')
    if cache.exists() and '--refresh' not in sys.argv:
        obj=json.loads(cache.read_bytes())
    else:
        r=requests.get(url,timeout=60)
        r.raise_for_status()
        obj=r.json()
    canvases={int(c['@id'].split('/')[-3]):c for c in obj['sequences'][0]['canvases']}
    structures={}
    for s in obj['structures']:
        if s.get('canvases'):
            n=int(s['canvases'][0].split('/')[-3])
            structures.setdefault(n,[]).append(s['label'])
    Path('evidence').mkdir(exist_ok=True)
    with Path('evidence/luther-1534.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['Panel','Passage','Page identifier','Folio in catalog','Catalog title','Feature to check by eye','Weimar viewer','Direct facsimile','Catalog'])
        for num,role,word,passage,feature in targets:
            c=canvases[num]
            name=next((s for s in structures[num] if word in s),str(structures[num]))
            src=c['images'][0]['resource']['service']['@id'].rstrip('/')
            image=f'{src}/full/!780,780/0/default.jpg'
            print(num,c['label'],name[:84],word in name)
            if word not in name:raise ValueError(f"check catalog label for {num}")
            w.writerow([role,passage,num,c['label'],name,feature,f'{library}/image/{record}/{num}/',image,url])
if __name__=='__main__':run()
