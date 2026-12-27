import json,subprocess,sys,re,difflib
V=dict(Will='bIHbv24MWmeRgasZH58o',Liam='TX3LPaxmHKxFdv7VOQHJ',Charlie='IKne3meq5aSn9XLyUdCD',Chris='iP95p4xoKVk53GoZ742B',Callum='N2lVS1w4EtoT3dr4eOWO',Adam='pNInz6obpgDQGcFmaJgB',Brian='nPczCjzI2devNBz1zQrb',Sarah='EXAVITQu4vr4xnSDxMaL',Matilda='XrExE9yKIg1WjnnlVkGX',Bella='hpp4J3VqNfWAUOO0d1Us',Jessica='cgSgspJ2msm6clMCkdW9',Laura='FGY2WhTYpPnrIDTdsKH5',Alice='Xb7hH8MSUJpSbSDYk0k2',River='SAz9YHcvj6GT2YYXdXww',Harry='SOYHLrjzK2X1ezoPC6cr')
def say(voice,text,out,model='eleven_v3',stab=.5,speed=None):
    b=dict(text=text,model_id=model,language_code='th',voice_settings=dict(stability=stab,similarity_boost=.8))
    r=subprocess.run(['curl','-sS','-m','60','-o',out,'-w','%{http_code}','-H','Content-Type: application/json','-d',json.dumps(b),f'https://api.elevenlabs.io/v1/text-to-speech/{V[voice]}?output_format=mp3_44100_128'],capture_output=True,text=True).stdout
    if r!='200':print(out,r,open(out,'rb').read()[:300])
    return r=='200'
if __name__=='__main__':
    T=[]
    a='แม่โทรมา... ตอนที่ผมรับสายไม่ได้แล้ว'
    for v in('Will','Liam','Charlie'):
        for m in('eleven_v3','eleven_v4'):
            f=f'el/c_{v}_{m}.mp3'
            if say(v,a,f,m):T.append(f)
    for v,t in(('Sarah','ลูก กินข้าวหรือยัง แม่ทำแกงจืดไว้นะ'),('Matilda','ลูก กินข้าวหรือยัง แม่ทำแกงจืดไว้นะ'),('Callum','ของที่สั่ง... มาถึงแล้ว'),('Adam','ของที่สั่ง... มาถึงแล้ว'),('Chris','เพื่อน! มีงานด่วน กล่องเดียว ห้าพันบาท'),('River','ตรวจพบวิญญาณ... ไม่พบสกิล'),('Jessica','เรน! เรน! ตื่นได้แล้ว')):
        f=f'el/c_{v}.mp3'
        if say(v,t,f):T.append(f)
    from tr import m,pcm
    for f in T:q=pcm(f);print(f,round(len(q)/16000,2),''.join(x.text for x in m.transcribe(q,language='th',beam_size=2)[0]),flush=True)
