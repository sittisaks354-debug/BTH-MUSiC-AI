"""เสียงพากย์สะอาด: ตัดเสียงซ่า (กระซิบ), เสียงสั่น, เสียงสะท้อนซ้อน, ลมหายใจสังเคราะห์ ของ voice_director
เวลาเท่าเดิมทุกประโยค จึงใช้กับภาพที่เรนเดอร์แล้วได้ · ไม่แก้ voice_director.py (ปรับเฉพาะตอนรัน)"""
import numpy as np


def patch(VD):
    def breath(sec, rng):                           # ยังสุ่มเท่าเดิม (คงจังหวะและ cache) แต่คืนความเงียบ
        n = int(sec * VD.SR); rng.standard_normal(n); return np.zeros(n)
    VD._breath = breath
    VD._fx = lambda a, kind, rng: a


def resample(a, sr0, sr1):                          # แปลงความถี่แบบ FFT ไม่เกิดเสียงแหลมปลอม
    n = int(len(a) * sr1 / sr0); F = np.fft.rfft(a); G = np.zeros(n // 2 + 1, complex); k = min(len(F), len(G)); G[:k] = F[:k]
    return (np.fft.irfft(G, n) * n / len(a)).astype(np.float32)


def install(O):
    import re, voice_director as VD
    patch(VD)
    def voice(spk, say):
        m = re.match(r"\[(\w+)(?:@(\w+))?\](.*)", say, re.S); emo, who, txt = (m.group(1), m.group(2), m.group(3)) if m else ("calm", None, say)
        return resample(VD.act(who or spk, txt, emo), VD.SR, O.SR)
    O.neural_voice.voice = voice
