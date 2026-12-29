"""Check selected archive readings and their order against dated captures.
The snapshots remain at the Internet Archive. Local copies use the research cache.
"""
from pathlib import Path
import csv, requests, time
from collect import get
captures = [
 ('20020705043128','texts/freaks134.html',[]),
 ('20040511012759','offsite/delivery11182003/letter_4.jpg',[]),
 ('20040601214753','offsite/delivery11182003/letter_2.jpg',[]),
 ('20021107190434','offsite/XX-mar8.gif',[]),
 ('20030421152715','texts/02-dec4.html',[b'name="url" value="02-dec4.html"',b'<b>Jessica</b> - 03.24.03',b'Loci citati vel allegati']),
 ('20030520035826','offsite/letter1_032000/032000campusnote.jpg',[]),
 ('20031215095544','offsite/88-sept28.jpg',[]),
 ('20040725184651','texts/Scriptures.xls',[]),
 ('20060112150633','offsite/02-dec4.jpg',[]),
 ('20030324050743','texts/freaks146.html',[]),
 ('20030324044217','texts/freaks147.html',[]),
 ('20030409221056','texts/delivery02042003.html',[b'A tea tin containing 1 gold coin',b'Kierkegaard',b'purity of heart is to will one thing',b'banner spliced together']),
 ('20030506033921','texts/bob063102.html',[]),
 ('20030826100648','offsite/delivery02042003/005.jpg',[]),
 ('20030826101436','offsite/delivery02042003/006.jpg',[]),
 ('20030826125916','offsite/delivery02042003/012.jpg',[]),
 ('20040221120647','offsite/delivery02042003/009.jpg',[]),
 ('20010711122134','texts/87-sept14.html',[b'<b>jessica</b> 05.22.01', b'I Corinthians 13:1-13', b'as in a mirror']),
 ('20040307103057','texts/freaks156.html',[]),
 ('20040307104132','texts/freaks157.html',[]),
 ('20040307103411','texts/freaks158.html',[]),
 ('20040307103905','texts/freaks159.html',[]),
 ('20040529230450','texts/freaks161.html',[]),
 ('20040428071521','texts/00-oct10.html',[b'NAME="subject" VALUE="new clue"',b'name="url" value="00-oct10.html"']),
 ('20040502084353','texts/delivery01162004.html',[b'around Jan 16th or Jan 17th',b"stamp on key is 'H33'",b'freaks159.html',b'new clue delivery11162004.html',b'name="url" value="delivery11162004.html"']),
 ('20050504173056','offsite/delivery01162004/page1.jpg',[]),
 ('20050504173852','offsite/delivery01162004/page2.jpg',[]),
 ('20071020191422','offsite/90-oct24.gif',[]),
 ('20071020191827','offsite/00-oct10.jpg',[]),
 ('20020725153336','texts/02-may1.html',[b'Vulgate version of Isaiah 63:3',b'quotation from Romans 2:5', b'year of my redemption']),
 ('20021109025920','offsite/89-feb8.gif',[]),
 ('20040202202851','texts/03-dec3.html',[b'<b>sjwk</b>: 12.05.03',b'Wells Fargo',b'delivery11182003.html']),
 ('20040214141004','texts/02-may1.html',[b'matandis']),
 ('20041102202116','offsite/91-may1.gif',[]),
 ('20050307144726','offsite/03-dec3.jpg',[]),
 ('20051111190110','offsite/02-may1-stupid-huge.jpg',[]),
 ('20060112154242','offsite/04-may1-huge.jpg',[]),
 ('20070217160457','offsite/02-may1.jpg',[]),
 ('20100825175347','texts/freaks227.html',[]),
 ('20010703110709','texts/00-sept20.html',[b'42.3508002 W 71.062206 W',b'Dunkin']),
 ('20010703110348','texts/00-oct10.html',[b'42.3508002 W 71.062206 W']),
 ('20010707152418','texts/01-may1.html',[b'42.358002 N 71.062206 W',b'mistyped',b'Dunkin']),
 ('20000307125811','texts/97-may1.html',[b'From Koen',b'Virtual photons',b'Urech (Univ of Bern)']),
 ('20010719164104','texts/99-dec1.html',[b'Carlos',b'University of Bern, Switzerland',b'A wink is as good as a nod']),
 ('20010728000358','texts/feb1torepub.html',[]),
 ('20020726100336','texts/88-jan20.html',[b'jessica',b'radio frequencies',b'equal temperament']),
 ('20010718103410','texts/95-may1.html',[b'12/1/00',b'email=mogul',b'607 is the 111th prime',b'111  112  113  114']),
 ('20011006230747','recent.html',[b'07.01.01-09.20.01',b'Hance goes AWOL',b'freaks126.html',b'freaks125.html']),
 ('20020511084621','texts/freaks126.html',[]),
 ('20020305170400','texts/91-jan16.html',[b'<b>cynic2</b>: 09.20.01',b'Wedding in Cana']),
 ('20020319055224','texts/99-may1.html',[b'<b>cynic2</b>: 09.20.01',b'communicatio idiomatum']),
 ('20020820055706','texts/freaks130.html',[]),
 ('20041026101010','texts/04-may1.html',[b'<b>Hazard J Simpson</b>: 06.13.2004',b'Federal Reserve Bank']),
 ('20020414124136','recent.html',[b'03.25.02',b'freaks135.html']),
 ('20020831021740','offsite/letter060400/page2.jpg',[]),
 ('20011221114446','texts/01-may1.html',[b'<b>Bobby</b>: 09.20.01',b'Regarding the number 114',b'Sum of the divisors is 240',b'harmonic mean is 19/5']),
 ('20020602050557','recent.html',[b'05.18.02',b'freaks137.html',b'05.14.02',b'delivery051402.html',b'04.30.02',b'freaks136.html']),
 ('20020628233722','texts/delivery051402.html',[b'05.14.02',b'04.28.02',b'Mayday 2001',b'00-sept20.html',b'19 regular',b'95 Sacajewea',b'$114',b'1995',b'Kabbala']),
 ('20020706103038','texts/freaks136.html',[]),
 ('20020706103653','texts/freaks137.html',[]),
 ('20020709062201','offsite/cashbag051402/paperscrap.jpg',[]),
 ('20020709060131','offsite/cashbag051402/liberty.jpg',[]),
 ('20020828070626','offsite/cashbag051402/savajewea.jpg',[]),
 ('20020424071305','texts/01-may1.html',[b'Bobby',b'09.20.01',b'Regarding the number 114',b'1/f noise']),
 ('20010628102925','recent.html',[b'5/22/01',b'texts/freaks125.html',b'texts/freaks124.html',b'6/4/00',b'texts/letter060400.html',b'texts/friend1.html',b'2/23/01',b'texts/freaks123.html']),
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
 ('20010723055238','texts/wedding_in_cana.html',[]),
 ('20020830200505','texts/wedding_in_cana.html',[]),
 ('20020510181907','texts/freaks123.html',[]),
 ('20040305065317','offsite/jessica022301/envfront1.jpg',[]),
 ('20071029061306','offsite/letters072000/letter7/stamps.jpg',[]),
 ('20050405154624','texts/delivery04232004.html',[b'06.24.2004',b'153',b'351',b'triangular']),
 ('20050408202239','texts/freaks164.html',[]),
 ('20050408202243','texts/freaks165.html',[]),
 ('20040626020943','texts/delivery04162004.html',[b'Rich',b'determine the date',b'Mike',b'June 19, 2006',b'Beacon']),
 ('20050516151824','offsite/delivery04162004/outerenvelope1.jpg',[]),
 ('20050516153740','offsite/delivery04162004/page1.jpg',[]),
 ('20071031075810','offsite/delivery04232004/thing2.jpg',[]),
 ('20071031075836','offsite/delivery04232004/page.jpg',[]),
 ('20050405153635','texts/delivery03012005.html',[b'Sent from Nevada',b'Constellation',b'Juls'])]
# Dates and wording for the participation study. Archive host spellings
# (including :80) are taken directly from the capture records.
participation = [
 ('20020709054705', 'offsite/cashbag051402/cashbag.jpg', [], 'maydaymystery.org:80'),
 ('20071031141041', 'offsite/article05142003/006.jpg', [], 'www.maydaymystery.org'),
 ('20071031141025', 'offsite/article05142003/002.jpg', [], 'www.maydaymystery.org'),
 ('20001021105227', 'texts/feb1tokoen.html', [], 'azstarnet.com:80/~bhance'),
 ('20001118032000', 'texts/carlos081300.html', [], 'azstarnet.com:80/~bhance'),
 ('20020706102442', 'texts/freaks135.html', [], 'www.maydaymystery.org:80'),
 ('20040811110751', 'texts/freaks169.html', [], 'www.maydaymystery.org:80'),
 ('20041028083554', 'texts/freaks166.html', [], 'www.maydaymystery.org:80'),
 ('20050408202311', 'texts/freaks175.html', [], 'www.maydaymystery.org:80'),
 ('20051031210308', 'texts/freaks178.html', [], 'www.maydaymystery.org:80'),
 ('20071024204606', 'texts/freaks187.html', [], 'www.maydaymystery.org'),
 ('20071026212007', 'texts/freaks189.html', [], 'www.maydaymystery.org'),
 ('20071025131742', 'texts/freaks193.html', [], 'www.maydaymystery.org'),
 ('20071025211419', 'texts/freaks195.html', [], 'www.maydaymystery.org'),
 ('20071026052543', 'texts/freaks196.html', [], 'www.maydaymystery.org'),
 ('20080723212807', 'texts/freaks199.html', [], 'www.maydaymystery.org'),
 ('20080904225406', 'texts/freaks204.html', [], 'www.maydaymystery.org:80'),
 ('20081014032355', 'texts/freaks206.html', [], 'www.maydaymystery.org:80'),
 ('20090614065458', 'texts/freaks211.html', [], 'www.maydaymystery.org:80'),
 ('20090819074714', 'texts/freaks212.html', [], 'www.maydaymystery.org:80'),
 ('20120118135036', 'texts/freaks230.html', [], 'www.maydaymystery.org'),
 ('20131016055323', 'texts/email10162012.html', [], 'www.maydaymystery.org'),
 ('20180611043501', 'texts/freaks03152016.html', [], 'www.maydaymystery.org:80'),
 ('20120118154820', 'texts/freaks212.html', [], 'www.maydaymystery.org'),
 ('20001020095649', 'meeting.html', [b'18 Jan 2000', b'David had another good idea', b'HanceHowtodothemeeting.wpd', b'meeting went pretty good'], 'azstarnet.com:80/~bhance'),
 ('20001205002100', 'texts/HanceSchroedingerhadaCat.htm', [], 'www.azstarnet.com:80/~bhance'),
 ('19991111070516', 'history.html', [], 'www.azstarnet.com:80/~bhance'),
 ('20001020104209', 'promos.html', [], 'azstarnet.com:80/~bhance'),
 ('20001022135716', 'texts/freaks97.html', [], 'azstarnet.com:80/~bhance'),
 ('20001022164313', 'texts/freaks99.html', [], 'azstarnet.com:80/~bhance'),
 ('20001031012401', 'texts/freaks100.html', [], 'www.azstarnet.com:80/~bhance'),
 ('20001023175538', 'texts/friend26.html', [], 'azstarnet.com:80/~bhance'),
 ('20001011163426', 'texts/hance2.html', [b'5/1/98', b'welcomed inside.'], 'www.azstarnet.com:80/~bhance'),
 ('20020313103413', 'texts/94-dec7.html', [b'Johnny', b'01.11.02', b'the limit of human'], 'www.maydaymystery.org:80'),
 ('20020304191532', 'texts/89-sept27.html', [b'Johnny', b'01.11.02', b'#668'], 'www.maydaymystery.org:80'),
 ('20030118145032', 'texts/email11212002.html', [b'classwork', b'groups', b'our BDH'], 'www.maydaymystery.org:80'),
 ('20041027201454', 'texts/delivery10012004.html', [b'knit', b'spiral pattern'], 'www.maydaymystery.org:80'),
 ('20051031213852', 'texts/delivery03242005.html', [b'Beacon', b'05.26.2005'], 'www.maydaymystery.org:80'),
 ('20051031213755', 'texts/delivery02282005.html', [b'Beacon', b'03.11.2005'], 'www.maydaymystery.org:80'),
 ('20090918092229', 'texts/delivery05192009.html', [b'Beacon', b'06.02.09', b'Koeberg'], 'www.maydaymystery.org:80'),
 ('20120119024946', 'texts/carlos_letters_07052011.html', [], 'www.maydaymystery.org'),
 ('20140830025127', 'texts/13-jun19.html', [b'Sarah T.', b'51.352N 0.445W', b'submitclue.php?page=13-june19.html'], 'www.maydaymystery.org'),
 ('20120118130348', 'texts/freaks221.html', [], 'www.maydaymystery.org'),
 ('20071031140937', 'offsite/article05142003/005.jpg', [], 'www.maydaymystery.org'),
 ('20071031141057', 'offsite/article05142003/004.jpg', [], 'www.maydaymystery.org'),
 ('20071031141002', 'offsite/article05142003/003.jpg', [], 'www.maydaymystery.org'),
 ('20051111205431', 'offsite/delivery08_02_2003/tapemp3.mp3', [], 'www.maydaymystery.org:80'),
 ('20040603170027', 'texts/04-may1.html', [b'Is that meant to be us?', b'05.04.2004', b'from 1999 and NOT 1994'], 'www.maydaymystery.org:80'),
 ('20050405152900', 'texts/delivery02282005.html', [b'Beacon', b'03.11.2005', b'the gold rush'], 'www.maydaymystery.org:80'),
 ('20090918095034', 'recent.html', [b'08.24.2009', b'delivery08232009.html', b'freaks217.html', b'delivery06232009.html', b'delivery05202009.html', b'delivery05192009.html', b'09-may1.html'], 'www.maydaymystery.org:80'),
 ('20110716153351', 'recent.html', [b'08.29.2009', b'freaks218.html', b'freaks219.html', b'freaks220.html', b'freaks221.html', b'freaks222.html'], 'www.maydaymystery.org'),
 ('20090919061856', 'texts/delivery05202009.html', [b'sjwk', b'08.24.09', b'Sabra_liqueur'], 'www.maydaymystery.org:80'),
 ('20120118145533', 'texts/freaks218.html', [], 'www.maydaymystery.org'),
 ('20120119004833', 'texts/freaks219.html', [], 'www.maydaymystery.org'),
 ('20101117162609', 'texts/freaks220.html', [], 'www.maydaymystery.org:80'),
 ('20120119005132', 'texts/freaks222.html', [], 'www.maydaymystery.org'),
 ('20101117162529', 'texts/10-april30.html', [b'05.04.2010', b'knowledgable but unworthy', b'Beacon', b'submitclue.php?page=10-apr30.html'], 'www.maydaymystery.org:80'),
 ('20010718102915', 'texts/94-may1.html', [b'heather', b'05.13.01', b'to take up space and confuse people'], 'www.maydaymystery.org:80'),
 ('20010517165614', 'texts/freaks110.html', [], 'www.maydaymystery.org:80'),
 ('20040705080857', 'texts/freaks166.html', [], 'www.maydaymystery.org:80'),
 ('20150910160557', 'texts/freaks02072014.html', [], 'www.maydaymystery.org'),
 ('20010108010400', 'texts/lettertomartin.html', [], 'azstarnet.com:80/~bhance'),
 ('20040502091159', 'texts/delivery02162004.html', [b'new clue deilvery02162004.html', b'name="url" value="deilvery02162004.html"'], 'www.maydaymystery.org:80'),
 ('20140724050133', 'texts/14-june25.html', [b'submitclue.php?page=14-jun25.html'], 'www.maydaymystery.org:80'),
 ('19991002155854', 'texts/index.html', [b'89-mar8.html', b'RECLASSIFIED, corrected date as of 2/4/99'], 'www.azstarnet.com:80/%7Ebhance'),
 ('20150503214950', 'texts/freaks234.html', [], 'www.maydaymystery.org:80'),
 ('20150218230336', 'recent.html', [b'11.21.2013', b'texts/freaks234.html'], 'www.maydaymystery.org:80'),
 ('20240316030232', 'offsite/letter12032022/022.JPG', [], 'maydaymystery.org'),
 ('20040124035624', 'texts/freaks154.html', [], 'www.maydaymystery.org:80'),
 ('20040810060749', 'offsite/delivery11182003/black_envelope.jpg', [], 'www.maydaymystery.org:80'),
 ('20090729093209', 'texts/09-may1.html', [b'submitclue.php?page=09-may1.html'], 'www.maydaymystery.org:80'),
 ('19991023133738', 'texts/89-mar8.html', [b'XX-mar8.gif', b'Repubgirl', b'Barcelona'], 'www.azstarnet.com:80/~bhance'),
 ('20050307004248', 'texts/01-may1.html', [b'Burrito', b'Das Gedanke wird nicht genug', b'Das Gedanke wird nicht bewu', b'name="url" value="01-may1.html"'], 'www.maydaymystery.org:80'),
 ('20050307084447', 'texts/00-dec6.html', [b'present State House', b'old State House'], 'www.maydaymystery.org:80'),
 ('20101118235744', 'texts/85-may1.html', [b'Woodstock', b'Harvard is immediately', b'Mountain', b'in Sudan'], 'maydaymystery.org:80'),
 ('20120118155901', 'texts/freaks217.html', [], 'www.maydaymystery.org'),
 ('20050205121850', 'offsite/88-may1.gif', [], 'www.maydaymystery.org:80'),
 ('20090619090254', 'texts/08-april2.html', [b'sjwk', b'They are indeed mine'], 'www.maydaymystery.org:80'),
 ('20110716153729', 'offsite/08-april2.jpg', [], 'www.maydaymystery.org'),
]
def run():
    path=Path('.research/ext/cdx')
    path.mkdir(exist_ok=True,parents=True)
    Path('evidence').mkdir(exist_ok=True)
    with Path('evidence/captures.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['UTC_timestamp','url','bytes','test','result'])
        for t,k,checks,*host in captures + participation:
            loc=path/(t+'_'+k.split('/')[-1])
            port='' if k in ('texts/87-sept14.html','offsite/90-oct24.gif','offsite/00-oct10.jpg','texts/87-april8.html','offsite/delivery04232004/thing2.jpg','offsite/delivery04232004/page.jpg','offsite/letters072000/letter7/stamps.jpg') else ':80'
            url=f'https://web.archive.org/web/{t}id_/http://www.maydaymystery.org{port}/mayday/{k}'
            if k.startswith('offsite/cashbag051402/') or t in (
                    '20020831021740', '20021107190434', '20021109025920', '20050307144726'):
                url=url.replace('www.maydaymystery.org','maydaymystery.org')
            if t=='20000307125811':
                url=f'https://web.archive.org/web/{t}id_/http://azstarnet.com:80/~bhance/mayday/{k}'
            if host:
                url=f'https://web.archive.org/web/{t}id_/http://{host[0]}/mayday/{k}'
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
