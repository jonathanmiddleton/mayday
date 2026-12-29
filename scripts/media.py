"""Resolve the index entries to the advertisements, keeping reader illustrations separate."""
from collect import *
import json

def items():
    for ix,(k,t) in enumerate(ad_pages()):
        name=k[6:-5]
        files=media(k)
        if name in ['26-jun22','26-may1','26-dec6']:chosen=files[-1:]
        elif int(name[:2]) in range(21,26):chosen=files
        elif name=='01-may1':chosen=files[:2]
        elif name=='92-sep1':chosen=files[:2]
        else:chosen=files[:1]
        yield {'n':ix+1,'id':name,'label':t,'page':k,'files':chosen}

if __name__=='__main__':
    ads=list(items())
    (cache/'ads.json').write_text(json.dumps(ads,ensure_ascii=False,indent=2))
    for item in reversed(ads):
        for file in item['files']:
            if not get(file): print('MISSING',item['id'],file)
