"""เรนเดอร์ทีละท่อนสั้น ทำต่อได้ถ้าเครื่องรีสตาร์ต: python3 studio/mv/render_chunks.py mv08 mv09 (4 ท่อนพร้อมกัน) เสร็จแล้วรวมเป็น lift/out/<ชื่อ>_p0_9x16.mp4 ให้ finalize ใช้ต่อ"""
import json, os, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT); O = "lift/out/"; PAGE = os.environ.get("PAGE", "story_mv8"); LEN = 8; srv = None
def up():
    try: return urllib.request.build_opener(urllib.request.ProxyHandler({})).open("http://127.0.0.1:8766/lift3d/%s.html" % PAGE, timeout=5).status == 200
    except OSError: return False
if not up(): srv = subprocess.Popen([sys.executable, "-m", "http.server", "8766", "--bind", "127.0.0.1"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(2)
def frames(f): return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",") or 0)
def one(a):
    n, i, f0, f1 = a; dst = O + "%s_c%02d.mp4" % (n, i); tmp = O + "%s_t%02d_9x16.mp4" % (n, i)
    if os.path.exists(dst) and frames(dst) == f1 - f0: return
    for k in range(3):
        r = subprocess.run(["node", "lift3d/render3d.js", n], env={**os.environ, "PAGE": PAGE, "T0": repr(f0 / 30), "T1": repr(f1 / 30), "PART": "_t%02d" % i}, capture_output=True, text=True); bad = [l for l in r.stdout.splitlines() if l.startswith(("ERR", "CON"))]
        if r.returncode == 0 and not bad and frames(tmp) == f1 - f0: os.replace(tmp, dst); print(time.strftime("%H:%M"), n, i, "ok", flush=True); return
        print(n, i, "พลาด", bad[:2], r.stderr[-200:], flush=True)
    raise SystemExit("%s ท่อน %d ไม่ผ่าน" % (n, i))
try:
    for n in sys.argv[1:]:
        if os.path.exists(O + n + "_p0_9x16.mp4"): print(n, "มีแล้ว"); continue
        d = json.load(open(O + n + ".json")); end = round(d["total"] * 30); cut = [0]
        for s in d["shots"][1:]:
            f = round(s["start"] * 30)
            if f - cut[-1] >= LEN * 30 and end - f > 60: cut.append(f)
        cut.append(end); J = [(n, i, a, b) for i, (a, b) in enumerate(zip(cut, cut[1:]))]; print(n, len(J), "ท่อน", flush=True)
        with ThreadPoolExecutor(4) as ex: list(ex.map(one, J))
        L = O + n + "_chunks.txt"; open(L, "w").write("".join("file '%s_c%02d.mp4'\n" % (n, j[1]) for j in J)); t = O + n + "_join.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", L, "-c", "copy", t], check=True); assert frames(t) == end; os.replace(t, O + n + "_p0_9x16.mp4"); print("done", n, end, flush=True)
finally:
    if srv: srv.terminate()
