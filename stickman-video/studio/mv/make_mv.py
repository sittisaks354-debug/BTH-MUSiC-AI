"""ไทม์ไลน์ + เสียง MV: python3 studio/mv/make_mv.py -> lift/out/mv01.json + lift/out/mv01_mix.wav (เพลงแบบ A + เสียงกริ๊งท้ายคลิป)"""
import importlib.util, json, os, subprocess
import numpy as np, wave
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT)
sp = importlib.util.spec_from_file_location("mv", "episodes/mv01.py"); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
FPS, SR, SONG = 30, 48000, "studio/mv/audio/song_A.mp3"; fr = lambda t: round(t * FPS) / FPS
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", SONG, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout
song = np.frombuffer(raw, np.float32).reshape(-1, 2)
voc = np.load("studio/mv/audio/vocal_env.npy")                                     # ความดังเสียงร้องต่อเฟรม (จากการแยกเสียงร้อง) ไว้ขยับปาก
at = [s["mv"]["at"] for s in M.SHOTS] + [M.END]; assert all(b > a + .8 for a, b in zip(at, at[1:])); out = []
for i, s in enumerate(M.SHOTS):
    a, b, mv, v = fr(at[i]), fr(at[i + 1]), s["mv"], s["v"]; D = b - a; L = []; v["act"] = []
    if mv["lyr"]:
        e = min((mv["until"] or b - .1) - a, D); v["lyr"] = [[0, D if D - e < 1.2 else e + .3, mv["lyr"], e]]
        if mv["spk"]: f0 = round(a * FPS); L = [dict(spk=mv["spk"], a=0, b=e, txt="", env=[float(q) for q in voc[f0:f0 + int(e * FPS)]])]; v["act"] = [dict(emo="calm", to="VIEWER")]
    out.append(dict(name=s.get("scene") or s["name"], start=a, D=D, v=v, lines=L))
json.dump(dict(total=fr(M.END), bar0=1.0, shots=out), open("lift/out/mv01.json", "w"), ensure_ascii=False)
mix = np.zeros((int(M.END * SR), 2), np.float32); n = min(len(mix), len(song)); mix[:n] = song[:n]
f = int(.25 * SR); k = int(146.55 * SR); mix[k - f:k] *= np.linspace(1, 0, f)[:, None]; mix[k:] = 0
t = np.arange(SR) / SR; ring = (np.sin(2 * np.pi * 1180 * t) + .7 * np.sin(2 * np.pi * 1480 * t)) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 22 * t))) * np.minimum(1, t * 80) * np.exp(-t * 1.6) * .16
o = [s for s in M.SHOTS if s["mv"]["at"] > 146][0]
for a, _ in o["v"]["dring"]: j = int((o["mv"]["at"] + a) * SR); m = min(len(ring), len(mix) - j); mix[j:j + m] += ring[:m, None].astype(np.float32)
w = wave.open("lift/out/_mv.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix * .7, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "lift/out/_mv.wav", "-af", "loudnorm=I=-15.2:TP=-1.5:LRA=11", "-ar", "48000", "lift/out/mv01_mix.wav"], check=True); os.remove("lift/out/_mv.wav")
print("%.2f วิ %d ช็อต" % (M.END, len(out)))
