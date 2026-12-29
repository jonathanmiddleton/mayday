"""Check selected archive readings and their order against dated captures.
The snapshots remain at the Internet Archive. Local copies use the research cache.
"""
from pathlib import Path
import csv, requests, time
from collect import get
captures = [
 ('20010703110709','texts/00-sept20.html',[b'42.3508002 W 71.062206 W',b'Dunkin']),
 ('20010703110348','texts/00-oct10.html',[b'42.3508002 W 71.062206 W']),
 ('20010707152418','texts/01-may1.html',[b'42.358002 N 71.062206 W',b'mistyped',b'Dunkin']),
 ('20000307125811','texts/97-may1.html',[b'From Koen',b'Virtual photons',b'Urech (Univ of Bern)']),
 ('20010719164104','texts/99-dec1.html',[b'Carlos',b'University of Bern, Switzerland',b'A wink is as good as a nod']),
 ('20010728000358','texts/feb1torepub.html',[]),
 ('20020726100336','texts/88-jan20.html',[b'jessica',b'radio frequencies',b'equal temperament']),
 ('20020424071305','texts/01-may1.html',[b'Bobby',b'09.20.01',b'Regarding the number 114',b'1/f noise']),
 ('20010628102925','recent.html',[b'5/22/01',b'texts/freaks125.html',b'texts/freaks124.html']),
 ('20010709192752','texts/01-apr4.html',[b'heather',b'melts at 114',b'246.293']),
 ('20010718103827','texts/93-may1.html',[b'Jessica',b'meet virtually',b'Foucault',b'dave',b'Virtual Time and the Global States',b'corrected version']),
 ('20020510182753','texts/freaks124.html',[]),
 ('20020703191907','texts/freaks125.html',[]),
 ('20020507221530','texts/dreams120501.html',[]),
 ('20020511085226','texts/freaks128.html',[]),
 ('20030510220433','texts/freaks129.html',[]),
 ('20040120125826','texts/delivery11182003.html',[b'pencil_pony.jpg',b'letter_3.jpg',b'Exomen',b'old horses']),
 ('20040511002234','offsite/delivery11182003/letter_3.jpg',[]),
 ('20050516165335','offsite/delivery11182003/pencil_pony.jpg',[]),
 ('20050209052438','texts/freaks154.html',[]),
 ('20040428090232','texts/87-april8.html',[b'Juls',b'04.20.2003',b'Les Morts Dansant',b'24th path',b'Netzach and Tiphareth']),
 ('20040603114130','texts/87-april8.html',[b'Juls',b'04.20.2003',b'Les Morts Dansant',b'24th path',b'Netzach and Tiphareth']),
 ('20050512090711','offsite/05-april29_big.jpg',[]),
 ('20010519200702','texts/freaks115.html',[]),
 ('20010703104941','texts/00-dec6.html',[b'wedding_in_cana.html',b'apologete',b'Nathanael']),
 ('20020830200505','texts/wedding_in_cana.html',[]),
 ('20050405154624','texts/delivery04232004.html',[b'06.24.2004',b'153',b'351',b'triangular']),
 ('20050408202239','texts/freaks164.html',[]),
 ('20050408202243','texts/freaks165.html',[]),
 ('20040626020943','texts/delivery04162004.html',[b'Rich',b'determine the date',b'Mike',b'June 19, 2006',b'Beacon']),
 ('20050516151824','offsite/delivery04162004/outerenvelope1.jpg',[]),
 ('20050516153740','offsite/delivery04162004/page1.jpg',[]),
 ('20071031075810','offsite/delivery04232004/thing2.jpg',[]),
 ('20071031075836','offsite/delivery04232004/page.jpg',[]),
 ('20050405153635','texts/delivery03012005.html',[b'Sent from Nevada',b'Constellation',b'Juls'])]
def run():
    path=Path('.research/ext/cdx')
    path.mkdir(exist_ok=True,parents=True)
    Path('evidence').mkdir(exist_ok=True)
    with Path('evidence/captures.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['UTC_timestamp','url','bytes','test','result'])
        for t,k,checks in captures:
            loc=path/(t+'_'+k.split('/')[-1])
            port='' if k in ('texts/87-april8.html','offsite/delivery04232004/thing2.jpg','offsite/delivery04232004/page.jpg') else ':80'
            url=f'https://web.archive.org/web/{t}id_/http://www.maydaymystery.org{port}/mayday/{k}'
            if t=='20000307125811':
                url=f'https://web.archive.org/web/{t}id_/http://azstarnet.com:80/~bhance/mayday/{k}'
            if not loc.exists():
                r=requests.get(url,timeout=60)
                r.raise_for_status()
                if t not in r.url:raise ValueError('Unexpected redirection '+r.url)
                loc.write_bytes(r.content)
                time.sleep(2)
            snapshot=loc.read_bytes()
            if checks:
                test='contains '+' and '.join(a.decode() for a in checks)
                ok=all(a in snapshot for a in checks)
            else:
                test='byte for byte equal to live archive file in local cache'
                ok=snapshot==get(k).read_bytes()
            print(t,k,ok)
            w.writerow([t,url,len(snapshot),test,ok])
            assert ok
if __name__=='__main__':run()
