import sys,os,re,difflib,subprocess
sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/v8')
from el import say
from tr import m,pcm
from voice7 import L as O
O=dict(O);U=lambda k,v,t,x:O.__setitem__(k,(v,t,x,.5))
U(1,'Will','[softly] [voice breaking]','แม่โทรมา... ตอนที่ผมรับสายไม่ได้แล้ว');U(3,'Matilda','[warmly]','นที กินข้าวหรือยังลูก');U(6,'Will','[quietly] [hopeful]','อีกสี่ร้อยบาท แม่ก็จะไม่ต้องซักผ้าด้วยมืออีก')
U(8,'Will','[shocked] [laughing]','ห้าพันบาท! ให้ไปส่งช้างเหรอวะ');U(9,'Liam','[hesitant] [quietly]','แต่... นายไม่รับก็ได้นะ')
U(10,'Will','[nervous] [whispers]','โรงแรมนี้ร้างมาสิบปี... แล้วใครเปิดไฟ');U(21,'Will','[gasps] [scared]','แหวนนั่น...');U(16,'Will','[crying] [voice breaking]','แม่... ผมขอโทษนะ')
U(19,'Bella','[worried] [calling out]','เรน! ตื่นได้แล้ว เรน!')
c=lambda s:re.sub(r'[^\u0e00-\u0e7f0-9]','',s)
if __name__=='__main__':
    for k in sorted(O):
        v,tag,t,st=O[k]
        for n,mo in(('a','eleven_v3'),('b','eleven_v4')):
            f=f'../v9/el/{k}{n}.mp3'
            if os.path.exists(f):continue
            if not say(v,(tag+' ' if n=='a' or k in(4,7,8,11,13,15,16,21) else '')+t,f,mo,st):continue
            q=pcm(f);h=''.join(x.text for x in m.transcribe(q,language='th',beam_size=3)[0]);print(k,n,v,round(len(q)/16000,2),round(difflib.SequenceMatcher(None,c(t),c(h)).ratio(),2),h,flush=True)
