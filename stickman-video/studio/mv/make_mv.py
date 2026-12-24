"""ทำไทม์ไลน์ MV: python3 studio/mv/make_mv.py [เวลาเนื้อเพลง.json = [[เริ่ม,จบ],..] เรียงตามบรรทัด] -> lift/out/mv01.json"""
import importlib.util, json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT); LINE = 3.0; END = 147.0
sp = importlib.util.spec_from_file_location("mv", "episodes/mv01.py"); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
TM = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else None; k = 0; t = 0.0; out = []
n = sum(len(s["mv"]["lyr"]) for s in M.SHOTS); assert not TM or len(TM) == n, (len(TM), n)
for i, s in enumerate(M.SHOTS):
    L = s["mv"]["lyr"]; times = TM[k:k + len(L)] if TM else [[t + j * LINE, t + (j + 1) * LINE - .1] for j in range(len(L))]; k += len(L)
    end = (TM[k][0] if k < len(TM) else END) if TM else t + LINE * len(L); a0 = t; D = round((end - a0) * 30) / 30
    v = s["v"]; v["lyr"] = [[max(0, a - a0), min(D, max(b, a + .8) - a0), l] for (a, b), l in zip(times, L)]
    lines = [dict(spk=s["mv"]["spk"], a=a, b=b, txt="", env=[.3 + .5 * abs(math.sin(q * .42)) for q in range(max(1, int((b - a) * 30)))]) for a, b, _ in v["lyr"]] if s["mv"]["spk"] else []
    v["act"] = [dict(emo="calm", to="VIEWER") for _ in lines]; out.append(dict(name=s["name"], start=t, D=D, v=v, lines=lines)); t += D
json.dump(dict(total=t, shots=out), open("lift/out/mv01.json", "w"), ensure_ascii=False); print(round(t, 2), "วิ", len(out), "ช็อต", n, "บรรทัด")
