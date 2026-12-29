"""label.py: the shipping label printed on the box (real Thai print) + the handwritten name as its own layer"""
import json
bar=''.join(f'<rect x="{x}" y="0" width="{w}" height="110" fill="#1a1620"/>' for x,w in __import__('functools').reduce(lambda a,w:a+[(a[-1][0]+a[-1][1]+w[0],w[1])] if a else [(0,w[1])],[(5,4),(4,9),(7,4),(4,4),(9,13),(5,4),(4,8),(8,4),(4,12),(5,5),(6,4),(4,9),(9,4),(5,4),(4,13),(7,5),(4,4),(6,9),(5,4),(8,4),(4,10),(5,4),(7,12),(4,4),(6,5),(5,9),(4,4),(8,4),(5,12),(4,5),(7,4),(4,9),(5,4)],[]))
J=[dict(id='lab_print',w=1100,h=1000,html=f'''<div style="position:absolute;inset:34px 40px;font-family:Mitr;color:#1a1620">
<div style="display:flex;align-items:center;justify-content:space-between;border-bottom:9px solid #1a1620;padding-bottom:20px"><div style="display:flex;align-items:center;gap:22px"><svg width="104" height="104" viewBox="0 0 24 24"><path d="M3 7l9-5 9 5v10l-9 5-9-5z" fill="#d8641a"/><path d="M3 7l9 5 9-5M12 12v10" stroke="#fff" stroke-width="1.7" fill="none"/></svg><div style="font:600 92px Mitr">ถึงมือ</div></div><div style="font:600 62px Mitr;color:#fff;background:#b3261c;border-radius:14px;padding:8px 34px">ด่วน</div></div>
<div style="font:500 66px Mitr;margin-top:22px">ผู้รับ</div>
<div style="position:absolute;left:66px;right:52px;top:640px;border-top:7px dashed #57505f"></div>
<svg style="position:absolute;left:66px;bottom:22px" width="560" height="200" viewBox="0 0 390 110" preserveAspectRatio="none">{bar}</svg><div style="position:absolute;right:52px;bottom:18px;text-align:right;font:500 58px Mitr;line-height:1.3">โรงแรม<br>จันทรา</div></div>'''),
 dict(id='lab_name',w=1100,h=1000,html='''<div style="position:absolute;left:150px;right:20px;top:205px;height:470px;display:flex;align-items:center;justify-content:center;font:400 360px Sriracha;color:#1b2a6b;-webkit-text-stroke:9px #1b2a6b">นที</div>''')]
json.dump(J,open('label.json','w'),ensure_ascii=False)
