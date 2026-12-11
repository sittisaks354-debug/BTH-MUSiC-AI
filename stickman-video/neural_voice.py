#!/usr/bin/env python3
"""นักพากย์ AI เสียงธรรมชาติ (ฟรี): Microsoft Edge neural TTS ภาษาไทย
เสียงไทยมี 2 ตัว: th-TH-NiwatNeural (ชาย) / th-TH-PremwadeeNeural (หญิง)
แยกบุคลิกตัวละครด้วย pitch/rate ฝั่งเซิร์ฟเวอร์ (ฟังเป็นธรรมชาติ ไม่เหมือนการบิดเสียงด้วย ffmpeg)
ต้องอนุญาตโฮสต์ speech.platform.bing.com ใน environment
"""
import os, sys, hashlib, subprocess, time
import numpy as np
import make_manga as M

# ตัวละคร: (เสียง, pitch, rate, ฟิลเตอร์เพิ่มหลังพากย์)
CAST = {
    "NARR": ("th-TH-NiwatNeural", "-8Hz", "-4%", "aecho=0.8:0.5:40:0.12"),
    "HERO": ("th-TH-NiwatNeural", "-3Hz", "+0%", ""),
    "RAIN": ("th-TH-NiwatNeural", "-3Hz", "+0%", ""),
    "KID": ("th-TH-PremwadeeNeural", "+45Hz", "+6%", ""),
    "GIRL": ("th-TH-PremwadeeNeural", "+45Hz", "+6%", ""),
    "MOM": ("th-TH-PremwadeeNeural", "-4Hz", "+0%", ""),
    "YAI": ("th-TH-PremwadeeNeural", "-14Hz", "-8%", ""),
    "MON": ("th-TH-NiwatNeural", "-38Hz", "-12%", "aecho=0.8:0.7:55|95:0.35|0.22,acrusher=bits=11:mix=0.18,bass=g=5:f=110"),
    "EYES": ("th-TH-NiwatNeural", "-28Hz", "-15%", "aecho=0.8:0.8:120|240:0.4|0.3"),
}


def tts(text, voice, pitch, rate, out):
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    cmd = [sys.executable, "-m", "edge_tts", "--voice", voice, "--pitch=" + pitch, "--rate=" + rate, "--text", text, "--write-media", out + ".part"]
    if proxy: cmd[3:3] = ["--proxy", proxy]
    for att in range(10):
        try:
            subprocess.run(cmd, check=True, capture_output=True, timeout=60)
            if os.path.getsize(out + ".part") > 1000: os.replace(out + ".part", out); return
        except Exception:
            pass
        time.sleep(4 * (att + 1))
    raise RuntimeError("edge-tts failed: " + text)


def voice(spk, text):
    v, pitch, rate, extra = CAST.get(spk, CAST["HERO"])
    h = hashlib.md5(f"{v}|{pitch}|{rate}|{text}".encode()).hexdigest()[:14]
    raw = os.path.join(M.BUILD, f"nv_{h}.mp3"); wav = os.path.join(M.BUILD, f"nv_{h}_{hashlib.md5(extra.encode()).hexdigest()[:6]}.wav")
    if not os.path.exists(raw): tts(text, v, pitch, rate, raw)
    if not os.path.exists(wav):
        chain = ("silenceremove=start_periods=1:start_threshold=-48dB,areverse,silenceremove=start_periods=1:start_threshold=-48dB,areverse,"
                 "highpass=f=70,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80")
        if extra: chain += "," + extra
        M.run(["ffmpeg", "-y", "-i", raw, "-af", chain, "-ac", "1", "-ar", str(M.SR), wav])
    a = M.read_wav(wav)
    return a * (10 ** (-17 / 20) / (np.sqrt(np.mean(a ** 2)) + 1e-9))


def install():
    """แทนที่เสียงพากย์เดิม (Google TTS) ทั้งระบบ"""
    M.voice = voice
