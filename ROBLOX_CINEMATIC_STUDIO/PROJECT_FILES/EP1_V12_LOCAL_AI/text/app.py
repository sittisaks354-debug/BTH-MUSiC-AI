"""app.py: the delivery app screens (all real text). states of the one-star rating"""
import json
def screen(stars,pop,txt,tw=0.):
    st=''.join(f'<svg width="78" height="78" viewBox="0 0 24 24" style="margin:0 3px;{"filter:drop-shadow(0 0 14px rgba(255,190,40,.9));transform:scale(%.3f)"%pop if i<stars else ""}"><path d="M12 1.8l3.1 6.5 7.1.9-5.2 4.9 1.3 7.1L12 17.7l-6.3 3.5L7 14.1 1.8 9.2l7.1-.9z" fill="{"#ffc531" if i<stars else "#2b3a63"}" stroke="{"#fff0b8" if i<stars else "#40507e"}" stroke-width=".9" stroke-linejoin="round"/></svg>' for i in range(5))
    return f'''<div style="position:absolute;inset:0;background:linear-gradient(180deg,#101a3d 0%,#0a1130 55%,#0c0f28 100%);font-family:Mitr;color:#fff;overflow:hidden">
<div style="position:absolute;left:34px;right:34px;top:22px;display:flex;justify-content:space-between;font:500 24px 'IBM Plex Sans Thai';color:#aebbe6"><span>18:42</span><span>▮▮▮ ▰</span></div>
<div style="position:absolute;left:0;right:0;top:84px;height:112px;display:flex;align-items:center;gap:20px;padding:0 34px;background:linear-gradient(90deg,#ff7a1a,#ffa62b)"><div style="width:72px;height:72px;border-radius:20px;background:#fff;display:flex;align-items:center;justify-content:center"><svg width="48" height="48" viewBox="0 0 24 24"><path d="M3 7l9-5 9 5v10l-9 5-9-5z" fill="#ff8a1f"/><path d="M3 7l9 5 9-5M12 12v10" stroke="#fff" stroke-width="1.6" fill="none"/></svg></div><div style="font:600 50px Mitr;line-height:1">ถึงมือ</div></div>
<div style="position:absolute;left:0;right:0;top:246px;text-align:center"><div style="width:150px;height:150px;margin:0 auto;border-radius:44px;background:#1b2856;border:4px solid #35488d;display:flex;align-items:center;justify-content:center"><div style="width:96px;height:96px;border-radius:50%;background:#1fc98a;display:flex;align-items:center;justify-content:center"><svg width="60" height="60" viewBox="0 0 24 24"><path d="M4 12.5l5.2 5.2L20 7" stroke="#fff" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>
<div style="font:600 46px Mitr;margin-top:26px">ส่งสำเร็จ</div><div style="font:400 31px Mitr;color:#9fb0e4;margin-top:4px">ผู้รับให้คะแนนคุณ</div></div>
<div style="position:absolute;left:0;right:0;top:640px;display:flex;justify-content:center">{st}</div>
<div style="position:absolute;left:44px;right:44px;top:768px;opacity:{txt:.3f};transform:translateY({(1-txt)*36:.1f}px) scale({.94+.06*txt:.3f});background:#fff;color:#26180a;border-radius:34px;padding:22px 26px;text-align:center;font:600 56px Mitr;line-height:1.25">“ยิ้มน้อยไป”</div>
<div style="position:absolute;left:44px;right:44px;bottom:44px;height:92px;border-radius:30px;background:#ff8a1f;display:flex;align-items:center;justify-content:center;font:600 36px Mitr">รับงานต่อไป</div></div>'''
def e(u):u=min(max(u,0),1);u-=1;return 1+2.7*u**3+1.7*u**2
J=[]
for k in range(36):
    t=k/30;a=t>=.35;J.append(dict(id=f'app{k:02d}',w=570,h=1160,html=screen(1 if a else 0,e((t-.35)/.28) if a else 1,min(max((t-.72)/.22,0),1))))
json.dump(J,open('app.json','w'),ensure_ascii=False)
