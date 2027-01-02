C[97]=['พัสดุใหม่ {\\c&H4DB4FF&}กำลังเดินทางมาค่ะ'];PS[('parcel',0)]='{\\an5\\pos(540,1800)}'
PS[('mine',1)]='{\\an5\\pos(540,1760)}';TP[('lick',1)]='{\\an5\\pos(540,1560)}';TH['choose']=[TH['choose'][0],(1.92,3.34,'แต่ชื่อพวกนี้ {RD}เดินเองไม่ได้','')];TP[('choose',1)]='{\\an5\\pos(540,1690)}'
# 2 Jan: captions off the case's own label and the name tags on the pack
_p=lambda y,x=540:'{\\an5\\pos(%d,%d)}'%(x,y)
PS.update({'lean':_p(1740),'decoy':_p(1760),('hug',0):_p(1600),('hug',1):_p(1800)})
TP.update({('lost',0):_p(1560)})
TP[('sweep',1)]=_p(1800);PS[('wheel',0)]=_p(1800)
import sys;sys.path.insert(0,'..')
from redmix import redmix
redmix(TH,['ผู้ส่ง|ตัวใหญ่มาก','ตัวหนังสือ|หายไป!','ผู้ส่ง... |มาเอง','มันหายใจ|รดหัวผม','รองเท้า|ของอิน!','ตัวใหญ่|ข้ามได้'])
for _k in C:C[_k]=[c.replace('อีกนิดเดียวนะ\\N','อีกนิดเดียวนะ ') for c in C[_k]]
PS[('dead',0)]=_p(1700)
TP[('choose',0)]=_p(1796)
PS[('ask',0)]=_p(1688)
PS['always']=_p(1652)
TP[('press',1)]=_p(1752,655)
