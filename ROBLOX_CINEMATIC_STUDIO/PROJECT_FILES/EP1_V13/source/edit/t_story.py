import sys,cv2,numpy as np,json;sys.path.insert(0,'.');import edl,fxl
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/';N=[]
def label(fr,l,t):
    q=np.float32(l['quad'])*1.875;T=l['draw'](t,int(t*30));h,w=T.shape[:2];M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q);r=w/np.linalg.norm(q[1]-q[0]);T=cv2.GaussianBlur(T,(0,0),r*.42)
    o=cv2.warpPerspective(T,M,(1080,1920),flags=cv2.INTER_LINEAR);a=o[...,3:];c=o[...,:3]/np.maximum(a,1e-3);li=np.clip(cv2.GaussianBlur(fr,(0,0),9)/235.,.05,1.2);sp=np.clip(fr-cv2.GaussianBlur(fr,(0,0),7)-7,0,120);return fr*(1-a)+(c*li+sp)*a
for i,(c,p,t) in enumerate((('A1','S01',1.2),('A2','S02',1.7),('A3','S03',.75),('A4','S04',1.6))):
    a=cv2.resize(cv2.imread(E+f'v13/o/{p}.png'),(1080,1920),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);d=edl.D[c];u=t*30/(d['n']-1)
    for l in d.get('locks',[]):a=label(a,l,t)
    for g in d.get('under',[]):a=g(a,t,int(t*30),u)
    k=d['fx'][0][1];a=fxl.rain(a,d['t0']+t,k['k'],near=k['near']);a=fxl.cam(a,**d['cam'](t,u))
    for s in edl.captions(d['t0']+t):a=fxl.over(a,*s)
    cv2.imwrite(E+f'v13/w/story{i}.jpg',np.clip(a,0,255).astype('u1'),[1,94]);N.append(f'file://{E}v13/w/story{i}.jpg')
T=['1  ดาดฟ้า ฝนตก','2  กล่องมีชื่อตัวเอง','3  ฟ้าผ่า เขาเพิ่งเข้าใจ','4  ชื่อเรื่อง']
h='<div style="position:absolute;inset:0;background:#12101f"></div><div style="position:absolute;left:34px;top:22px;width:1010px;color:#fff"><div style="font:800 58px/1.25 Kanit">ฉากเปิดใหม่ V13 (ภาพนิ่ง 4 ช็อต)</div><div style="font:400 31px/1.4 Mitr;color:#b9b4d8">กำลังทำให้ขยับและใส่เสียง ความยาว 8 วินาที</div></div>'
for i,(n,t) in enumerate(zip(N,T)):
    x=34+(i%2)*516;y=150+(i//2)*884;h+=f'<div style="position:absolute;left:{x}px;top:{y}px;width:496px;height:868px;border-radius:24px;overflow:hidden"><img src="{n}" style="width:496px;height:882px;display:block"><div style="position:absolute;left:12px;top:12px;font:700 32px/1 Kanit;color:#fff;background:rgba(10,8,24,.78);padding:11px 15px;border-radius:13px">{t}</div></div>'
json.dump([dict(id='story13',w=1080,h=1920,html=h)],open(E+'vs/story.json','w'))
