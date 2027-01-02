PS[('goal',1)]='{\\an5\\pos(540,1800)}';PS[('rule',1)]='{\\an5\\pos(540,1828)}'
C[74]=[C[74][0],C[74][1].replace('\\N',' ')]
TH['catch']=[TH['catch'][0],(1.45,2.74,'{RD}กระดาษเตือนผมแล้ว','')];TP[('catch',1)]='{\\an5\\pos(540,1360)}'
import re
def at(t,x,y):
    for k in C:
        for i,c in enumerate(C[k]):
            if re.sub(r'\{.*?\}','',c).replace('\\N','')==t:PS[(k,i)]='{\\an5\\pos(%d,%d)}'%(x,y);return
    raise SystemExit('no caption '+t)
at('อย่าบอกใครนะ',540,1712);at('ติ๊ง! คุณมีพัสดุใหม่ค่ะ',540,1790)
