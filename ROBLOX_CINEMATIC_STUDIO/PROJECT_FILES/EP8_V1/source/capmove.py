# captions off eyes, labels and tags (1 Jan, from the layout sheets)
import re
def at(t,x,y,new=None):
    for k in C:
        for i,c in enumerate(C[k]):
            if re.sub(r'\{.*?\}','',c).replace('\\N','')==t:
                PS[(k,i)]='{\\an5\\pos(%d,%d)}'%(x,y)
                if new:C[k][i]=new(c)
                return
    raise SystemExit('no caption '+t)
at('จอมมารแห่งก้นเหว!',540,1630);at('หมดอายุวันนี้ค่ะ',540,1760);at('กรุณาใส่ชื่อพัสดุค่ะ',330,620);at('ชื่อขนม!',540,1720)
at('เดี๋ยวผมส่งคุณ',300,1790);at('ให้ถึงมือเอง',300,1790);at('พูดแล้ว',540,430);at('ห้ามคืนคำนะ',540,430);at('แค่นี้เอง',540,1790)
at('เก็บไว้ทำไม',235,1560);at('คนพวกนี้',300,1560);at('ไม่มีใครจำได้แล้วนะ',250,1560,lambda c:c.replace('จำได้','\\Nจำได้'));at('แม้แต่แม่ของเขา',400,1540)
at('ขอบคุณจริง ๆค่ะ',540,1510,lambda c:c.replace('ๆ{','ๆ {'))
at('สามร้อยปีเอง',540,1800)
at('โมจิ!',470,1810);at('เขาบอกว่า...',420,1560)
TP[('stamp',0)]=TP['stamp']='{\\an5\\pos(540,560)}'
