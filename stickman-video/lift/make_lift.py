"""เสียงพากย์ + มิกซ์ + ไทม์ไลน์ สำหรับซีรีส์ "ถ้า... ใครจะรอด?" (ภาพวาดด้วย lift/engine.js)
ใช้:  python3 lift/make_lift.py <ชื่อ> episodes/<ชื่อ>.py
ผล:   lift/out/<ชื่อ>.json + lift/out/<ชื่อ>_mix.wav  แล้ว node lift/render.js <ชื่อ>
"""
import importlib.util, json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); os.chdir(ROOT)
import make_office_v3 as O

NAME, EP = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("ep", os.path.abspath(EP)); ep = importlib.util.module_from_spec(spec); spec.loader.exec_module(ep)
O.SHOTS = ep.SHOTS; O.SPEEDUP = getattr(ep, "SPEED", 1.0)
if hasattr(ep, "setup"): ep.setup(O)
O.BUILD = os.path.join(ROOT, "build_lift_" + NAME); os.makedirs(O.BUILD, exist_ok=True)
total = O.build(); O.SHOTS[-1]["end"] = total
wav = O.mix_audio(O.SHOTS, total)
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
shutil.copy(wav, os.path.join(OUT, NAME + "_mix.wav"))
tl = dict(total=total, shots=[dict(name=S["name"], start=S["start"], D=S["D"], v=S.get("v", {}), lines=[
    dict(spk=L["spk"], a=L["a"], b=L["b"], txt=L["txt"], env=[round(float(e), 2) for e in L["env"]]) for L in S["L"]]) for S in O.SHOTS])
json.dump(tl, open(os.path.join(OUT, NAME + ".json"), "w"), ensure_ascii=False)
print(f"timeline {total:.1f}s -> lift/out/{NAME}.json")
