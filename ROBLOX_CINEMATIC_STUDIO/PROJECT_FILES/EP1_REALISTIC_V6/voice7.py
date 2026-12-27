import sys,json,re,difflib,subprocess,os
from el import say
from concurrent.futures import ThreadPoolExecutor
# id: voice, acting direction, text, stability
L={1:('Will','[softly] [sad]','แม่โทรมา... ตอนที่ผมรับสายไม่ได้แล้ว',.5),2:('Will','[calm]','ผมเป็นคนส่งของ ที่ไม่เคยปฏิเสธใคร',.5),3:('Matilda','[warmly]','ลูก... กินข้าวหรือยัง',.5),4:('Will','[cheerfully]','กินแล้วแม่! อิ่มจนพุงจะแตก',.5),
5:('Matilda','[tenderly]','แม่ทำแกงจืดไว้นะ กลับบ้านเมื่อไหร่ก็ได้',.5),6:('Will','[hopeful]','อีกสี่ร้อยบาท แม่ก็จะได้ไม่ต้องซักผ้าด้วยมืออีก',.5),7:('Liam','[excited]','เฮ้ยเพื่อน! มีงานด่วน กล่องเดียว ห้าพันบาท',.5),8:('Will','[shocked]','ห้าพัน! ให้ไปส่งช้างเหรอวะ',.5),
9:('Liam','[softly]','แต่นายไม่รับก็ได้นะ',.5),10:('Will','[nervous]','นี่มันตึกร้างนี่... มาผิดที่หรือเปล่า',.5),11:('Will','[calling out]','มาส่งของครับ! มีใครอยู่ไหมครับ',.5),12:('Will','[whispers] [scared]','ชื่อผู้รับ... มันชื่อผมนี่',.5),
13:('Callum','[menacing] [slowly]','ของที่สั่ง... มาถึงแล้ว',.5),14:('Will','[pleading] [scared]','ผมมีเงินแปดพันหก เอาไปเลยครับ... ขอผมกลับบ้าน',.5),15:('Callum','[coldly] [slowly]','นายไม่ผิดหรอก... นายแค่ถูกเลือก',.5),16:('Will','[crying]','แม่... ผมขอโทษนะ',.5),
17:('River','[flat] [robotic]','ตรวจพบวิญญาณ... ไม่พบสกิล... ประเมินมูลค่า... ศูนย์',1.0),18:('Will','[exhausted] [sad]','ผมแค่อยาก... กลับบ้าน',.5),19:('Laura','[calling out]','เรน! ตื่นได้แล้ว เรน!',.5),20:('Will','[confused]','เรนเหรอ? เรนคือใคร',.5)}
if __name__=='__main__':
    ks=[int(x) for x in sys.argv[1:]] or list(L)
    ok=list(ThreadPoolExecutor(1).map(lambda k:say(L[k][0],L[k][1]+' '+L[k][2],f'el/{k}.mp3','eleven_v3',L[k][3]),ks))
    for k in ks:subprocess.run(f'ffmpeg -v error -y -i el/{k}.mp3 -af "silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse,highpass=f=70,loudnorm=I=-18:TP=-2,aresample=48000" -ac 1 el/{k}.wav',shell=True)
    from tr import m,pcm
    c=lambda s:re.sub(r'[^\u0e00-\u0e7f0-9]','',s)
    for k in ks:q=pcm(f'el/{k}.wav');h=''.join(x.text for x in m.transcribe(q,language='th',beam_size=2)[0]);print(k,L[k][0],round(len(q)/16000,2),round(difflib.SequenceMatcher(None,c(L[k][2]),c(h)).ratio(),2),h,flush=True)
