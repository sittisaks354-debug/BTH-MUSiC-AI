"""สร้างเพลงด้วย ACE-Step 1.5 (Hugging Face Space ฟรี) : python3 studio/mv/make_song.py ออก.mp3 seed [วินาที] [เพลง.md A|B|C [คีย์]]
เพลงใหม่: ใส่ไฟล์ .md ที่มีหัวข้อ ## Tags A และ ## Lyrics"""
import json, os, re, subprocess, sys, uuid
H = "https://yuknassty-ace-step-1-5-song-maker.hf.space"; HERE = os.path.dirname(os.path.abspath(__file__))
out, seed = sys.argv[1], int(sys.argv[2]); dur = float(sys.argv[3]) if len(sys.argv) > 3 else 150
md = open(HERE + "/mv01_ya_rub_sai.md").read()
ly = md.split("## Lyrics\n")[1].split("\n## ")[0].strip().replace("\n[End]", "").replace("[Verse 2]\n[Male Rap]", "[Verse 2 - Male Rap]").replace("[Bridge]\n[Soft, music box only]", "[Bridge - Soft, music box]").replace("[Final Chorus]\n[Group Chant]", "[Final Chorus - Group Chant]")
ly = re.sub(r"\[Drop\]\n.*?\n\n", "", ly, flags=re.S)
tags = "Thai spooky electro-pop, catchy playful haunted mood, music box melody, plucky synth bass, punchy four-on-the-floor drums, retro phone ring hook, bright clear female Thai lead vocal, male Thai rap verse, group chant chorus, polished modern pop production"
key = "A minor"
if len(sys.argv) > 5:
    md = open(sys.argv[4]).read(); sec = lambda h: md.split(f"## {h}\n")[1].split("\n## ")[0].strip()
    tags, ly, key = sec("Tags " + sys.argv[5]), sec("Lyrics"), sys.argv[6] if len(sys.argv) > 6 else "C major"
data = [tags, ly, dur, seed, False, 120, key, "4", "th", True, 8, 1, 3]
def curl(*a, t=60): return subprocess.run(["curl", "-sS", "-m", str(t), *a], capture_output=True, text=True)
info = json.loads(curl(H + "/gradio_api/info").stdout)["named_endpoints"]["/generate"]["parameters"]
byname = dict(zip(["tags","lyrics","duration","seed","randomize_seed","bpm","keyscale","timesignature","language","plan_song","steps","cfg","shift"], data))
data = [byname.get(p["parameter_name"], p["parameter_default"]) for p in info]
sh = uuid.uuid4().hex[:11]                                                    # ช่องทางคิวแบบเดียวกับหน้าเว็บ
print(curl("-X", "POST", H + "/gradio_api/queue/join", "-H", "Content-Type: application/json", "-d", json.dumps(dict(data=data, fn_index=2, session_hash=sh, event_data=None, trigger_id=None))).stdout[:200])
s = curl("-N", H + "/gradio_api/queue/data?session_hash=" + sh, t=540).stdout
done = [l for l in s.splitlines() if "process_completed" in l]; print(done[-1][:700] if done else s[-500:])
m = re.search(r'"url":\s*"([^"]+)"', done[-1]) if done else None
if m:
    u = m.group(1).replace("http://", "https://"); out += os.path.splitext(u)[1]
    print(u, curl("-o", out, u, t=120).stderr, os.path.getsize(out))
