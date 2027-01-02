PS[('back',1)]='{\\an5\\pos(540,1800)}'
PS[('sorry',1)]='{\\an5\\pos(470,1790)}'
PS[('small',0)]=PS[('small',1)]='{\\an5\\pos(540,1700)}'
PS[('old',0)]='{\\an5\\pos(330,1640)}'

# 1 Jan: off the counter's sign and the black box's label
PS[('queue',0)]='{\\an5\\pos(540,1400)}';PS[('queue',1)]='{\\an5\\pos(540,1800)}';PS[('shut',0)]='{\\an5\\pos(540,1420)}'
import sys;sys.path.insert(0,'..')
from redmix import redmix
redmix(TH,['ฝูงเงา|มาแล้ว!','แซงคิว|กันหมดเลย!','เขาถูกสั่ง|ให้เฝ้าประตู','หมัดใหญ่|เท่าบ้าน','แต่เข่า|สั่นมากครับ','ระบบ|เขียนไม่ทัน','ยังมี|อีกกล่อง'])
for _k in TH:TH[_k]=[tuple('{W}'+x if x=='ผมยังแบกไว้อยู่' else x for x in q) for q in TH[_k]]
