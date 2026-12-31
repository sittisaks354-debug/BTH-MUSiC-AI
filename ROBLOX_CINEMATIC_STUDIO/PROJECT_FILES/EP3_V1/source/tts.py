import certifi;certifi.where=lambda:'/root/.ccr/ca-bundle.crt'
import asyncio,edge_tts,sys,os
async def say(txt,v,fn,r='+0%',p='+0Hz'):
    for a in range(3):
        try:await asyncio.wait_for(edge_tts.Communicate(txt,v,rate=r,pitch=p).save(fn),25);return True
        except Exception as e:err=str(e)[:90];await asyncio.sleep(1.5)
    print('FAIL',v,err);return False
async def main():
    vs=[v['ShortName'] for v in await edge_tts.list_voices()];print([x for x in vs if x.startswith('th') or 'Multilingual' in x])
    T={'gork':('เฮ้ย! ผู้กล้าคุกเข่า ให้ไอ้ลบศูนย์เนี่ยนะ!',['th-TH-NiwatNeural','en-US-BrianMultilingualNeural','en-US-AndrewMultilingualNeural','en-AU-WilliamMultilingualNeural']),'ser':('ประตูนี้ เปิดให้เฉพาะคนมีเลขย่ะ',['th-TH-PremwadeeNeural','en-US-AvaMultilingualNeural','en-US-EmmaMultilingualNeural']),'liv':('อย่าขอบคุณฉันเลย',['th-TH-PremwadeeNeural','en-US-AvaMultilingualNeural','en-US-EmmaMultilingualNeural'])}
    await asyncio.gather(*[say(t,v,f'vo/{k}_{v[6:12]}.mp3') for k,(t,V) in T.items() for v in V])
if __name__=='__main__':asyncio.run(main())
