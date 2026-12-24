"""AUDIO_SYNC / BEAT_ANALYSIS (ฟรี รันในเครื่อง): แยกเสียงร้อง + ถอดคำร้องไทยพร้อมเวลา + BPM + เฟสจังหวะ + ความดังเสียงร้องต่อเฟรม (ลิปซิงก์)
    python3 studio/ROBLOX_MUSICVERSE_STUDIO/analyze_song.py เพลง.mp3 ชื่องาน [--beat-only]
ผล: 01_MUSIC/BEAT_ANALYSIS/<ชื่องาน>.json + <ชื่องาน>_env.npy · โมเดลดาวน์โหลดครั้งแรกจาก GitHub release ของ sherpa-onnx เก็บใน ~/.cache/musicverse
"""
import json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.path.expanduser("~/.cache/musicverse"); SR = 44100
REL = "https://github.com/k2-fsa/sherpa-onnx/releases/download/"; TH = "sherpa-onnx-zipformer-thai-2024-06-20"

def load(f, sr=SR):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "2", "-ar", str(sr), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
def beat(x):
    m, h = x.mean(1), 441; fps = SR / h; W = np.hanning(2048)
    F = np.stack([np.abs(np.fft.rfft(m[i:i + 2048] * W))[1:8].sum() for i in range(0, len(m) - 2048, h)]); on = np.maximum(0, np.diff(F)); t = (np.arange(len(on)) * h + 1024) / SR
    P = lambda b: (on * np.exp(-2j * np.pi * t * b / 60)).sum()
    b = max(np.arange(70, 180, .05), key=lambda b: abs(P(b))); ph = float((-np.angle(P(b)) / (2 * np.pi) * 60 / b) % (60 / b))
    return round(float(b), 2), round(ph, 3)
def fetch(p, name):
    os.makedirs(C, exist_ok=True); f = os.path.join(C, name)
    if not os.path.exists(f): subprocess.run(["curl", "-fsSL", "-o", f + ".part", REL + p], check=True); os.rename(f + ".part", f)
    return f
def vocals(x):
    import sherpa_onnx as so
    mdl = fetch("source-separation-models/UVR-MDX-NET-Voc_FT.onnx", "voc_ft.onnx"); out = np.zeros(len(x), np.float32); n = 38 * SR; pad = 2 * SR
    s = so.OfflineSourceSeparation(so.OfflineSourceSeparationConfig(model=so.OfflineSourceSeparationModelConfig(uvr=so.OfflineSourceSeparationUvrModelConfig(model=mdl), num_threads=4)))
    for a in range(0, len(x), n):                                                     # ทีละท่อน 38 วิ: ทำพร้อมกันหลายท่อนความจำไม่พอ
        a0 = max(0, a - pad); d = np.array(s.process(sample_rate=SR, samples=np.ascontiguousarray(x[a0:a + n + pad].T)).stems[0].data).mean(0); e = min(len(x), a + n); out[a:e] = d[a - a0:a - a0 + e - a]
        print("แยกเสียงร้อง %d/%d วิ" % (e / SR, len(x) / SR), flush=True)
    return out
def words(v):
    import sherpa_onnx as so
    t = fetch("asr-models/" + TH + ".tar.bz2", TH + ".tar.bz2"); D = os.path.join(C, TH) + "/"
    if not os.path.isdir(D): subprocess.run(["tar", "xjf", t, "-C", C], check=True)
    f = lambda k, q=".int8": D + k + "-epoch-12-avg-5" + q + ".onnx"; r = so.OfflineRecognizer.from_transducer(encoder=f("encoder"), decoder=f("decoder", ""), joiner=f("joiner"), tokens=D + "tokens.txt", num_threads=4, decoding_method="modified_beam_search")
    W = []
    for a in range(0, int(len(v) / SR), 8):                                           # หน้าต่าง 11 วิ ซ้อนกัน เก็บเฉพาะช่วงกลางของแต่ละหน้าต่าง
        s = r.create_stream(); a0 = max(0, a - 1.5); s.accept_waveform(SR, v[int(a0 * SR):int((a + 9.5) * SR)]); r.decode_stream(s); R = s.result
        W += [[round(a0 + q, 2), k] for k, q in zip(R.tokens, R.timestamps) if a <= a0 + q < a + 8 and k.strip() and q > .05]
    return W
if __name__ == "__main__":
    src, name = sys.argv[1:3]; x = load(src); b, ph = beat(x); O = os.path.join(HERE, "01_MUSIC/BEAT_ANALYSIS", name); os.makedirs(os.path.dirname(O), exist_ok=True)
    J = dict(source=os.path.basename(src), duration=round(len(x) / SR, 2), bpm=b, beat_phase=ph); print(J)
    if "--beat-only" not in sys.argv:
        v = vocals(x); J["words"] = words(v); n = int(len(v) / SR * 30); e = np.array([np.sqrt((v[int(i / 30 * SR):int((i + 1) / 30 * SR)] ** 2).mean()) for i in range(n)])
        np.save(O + "_env.npy", np.clip(e / np.percentile(e[e > .02], 85), 0, 1).astype(np.float32)); print(len(J["words"]), "คำ")
    json.dump(J, open(O + ".json", "w"), ensure_ascii=False, indent=0)
