"""คลิปสั้นแนว "คู่หูคุยกันบนม้านั่ง" (มุกเล่นคำ เออ จริงด้วย) 20-25 วิ — ต้น (สายซื่อ) vs พลอย (สายหงุดหงิด)
ใช้ร่วมกับ revideo/src/lib/duo.tsx: 1 ประโยค = 1 ช็อต (ตัดเร็ว)
"""
SPEED = 1.0


def shots(lines):
    out = []
    for i, ln in enumerate(lines):
        spk, say, txt = ln[:3]
        sfx = list(ln[3]) if len(ln) > 3 else []
        out.append(dict(name=f"s{i}", min=0.55, lead=0.12, lines=[(spk, say, txt, None, None)], sfx=sfx))
    out[-1]["min"] = 0; out[-1]["hold"] = 1.2                  # ค้างมุกสุดท้ายนิดเดียวแล้วตัดจบ
    return out


def setup(O):
    O.GAP, O.TAIL = 0.20, 0.15                                 # พูดต่อกันไว ไม่เว้นช่อง
    PRES = "equalizer=f=180:t=q:w=1:g=2,equalizer=f=4500:t=q:w=1.5:g=3,acompressor=threshold=-18dB:ratio=3:attack=3:release=60"
    O.neural_voice.CAST["WORK"] = ("th-TH-NiwatNeural", "+8Hz", "+2%", PRES)
    O.neural_voice.CAST["PLOY"] = ("th-TH-PremwadeeNeural", "+0Hz", "+4%", PRES)
    O.neural_voice.CAST["PLOY_R"] = ("th-TH-PremwadeeNeural", "+18Hz", "+22%", PRES + ",volume=1.6,alimiter=limit=0.95")
    O.neural_voice.CAST["WORK_R"] = ("th-TH-NiwatNeural", "+20Hz", "+22%", PRES + ",volume=1.6,alimiter=limit=0.95")
    m0 = O.music
    O.music = lambda dur: m0(dur) * 0.55                       # เพลงเบาลง ให้เสียงพูดเด่น
