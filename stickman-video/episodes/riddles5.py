"""ปัญหาเชาว์ ภาค 4 — "ต้น vs พลอย ศึกล้างแค้น" (แพ้ห่อของขวัญปีใหม่) คลิปเดียวจบ แนวเกมโชว์ตลกหยอกล้อ
    python3 make_revideo_episode.py riddles5 episodes/riddles5.py --hq
แต่ละข้อ = 2 ช็อต: q (พิธีกรถาม + นับถอยหลัง 5 วิ) -> a (ตอบ + เฉลย + อีกคนแซว)
ต้นคลิป: เฉลยข้อ 10 ภาค 3 (11 วินาที -> ต้นตอบ 10 = แพ้). คะแนนจบ 3-3 -> ข้อ 10 ไม่เฉลย (เฉลยปักหมุด: "9 ตัว — ตายหมด ยกเว้น 9 ตัว")
ผู้พูด: HOST (พิธีกร), WORK (ต้น), PLOY (พลอย), NARR
"""
SPEED = 1.22                    # เร็วขึ้น = พลังมากขึ้น
HOLD = 6.4                      # นับถอยหลัง 5 วินาทีจริง (5 x 1.22 = 6.1) + เผื่อ
TICK = [("b0+%.2f" % (0.15 + k * SPEED), "clock") for k in range(5)] + [("b0+%.2f" % (0.15 + 5 * SPEED), "ding")]

L, R = (-1, 1), (1, 1)
TOP_L, TOP_R, TOP_C = (420, 330), (660, 330), (540, 330)
BOX = (540, 300)


def Q(n, say, txt):
    return dict(name=f"q{n}", min=4.0, lead=0.5, hold=HOLD, lines=[("HOST", say, txt, TOP_R, R)],
                sfx=[(0.1, "whoosh"), ("a0", "pop")] + TICK)


def A(n, lines, sfx):
    hi = [i for i, L in enumerate(lines) if L[0] == "HOST"][0]
    ok = any(x[1] in ("sparkle",) and x[0] == f"a{hi}" for x in sfx)            # เฉลยถูก = มี sparkle ตรงจังหวะพิธีกร
    crowd = [(f"a{hi}-0.9", "drumroll"), (f"a{hi}+0.15", "applause" if ok else "trombone")]
    return dict(name=f"a{n}", min=5.0, lead=0.3, lines=lines, sfx=sfx + crowd + [(f"a{hi}+0.7", "whoosh"), (f"a{hi}+0.9", "sparkle")])


SHOTS = [
    dict(name="r_hook", min=8.0, lead=0.4, lines=[
        ("HOST", "เฉลยข้อสิบภาคที่แล้ว นาฬิกาตีสิบสองครั้ง ใช้สิบเอ็ดวินาที! ต้นตอบสิบ ต้นแพ้ เลี้ยงหมูกระทะ!", "เฉลยภาคที่แล้ว: \"11 วินาที\"\nต้นตอบ 10 = แพ้! 🥓", TOP_R, R),
        ("WORK", "ภาคนี้ผมขอล้างแค้น! ใครแพ้ ห่อของขวัญปีใหม่ให้อีกคน!", "ภาค 4 ขอล้างแค้น!\nแพ้ = ห่อของขวัญปีใหม่!", TOP_L, L),
        ("PLOY", "ได้เลย ขอของขวัญแพงๆ นะต้น", "ได้เลย\nขอของแพงๆ นะต้น 🎁", TOP_C, L)],
         sfx=[(0.1, "sting2"), ("a0+0.4", "sparkle"), ("a1", "pop"), ("a2", "swish")]),

    Q(1, "ข้อหนึ่ง อะไรเอ่ย ยิ่งล้าง ยิ่งสกปรก?", "ข้อ 1: อะไรเอ่ย\nยิ่งล้าง ยิ่งสกปรก?"),
    A(1, [("WORK", "จานในซิงค์ผมครับ! ล้างวันนี้ พรุ่งนี้เต็มอีก", "จานในซิงค์ผม!\nล้างวันนี้ พรุ่งนี้เต็มอีก", TOP_L, L),
          ("HOST", "ผิด! คำตอบคือ น้ำ! ยิ่งล้างของ น้ำยิ่งสกปรก", "ผิด! คำตอบคือ \"น้ำ\"\nยิ่งล้าง น้ำยิ่งขุ่น", TOP_R, R),
          ("PLOY", "แล้วทำไมไม่ล้างจานทุกวันล่ะต้น", "แล้วทำไม\nไม่ล้างทุกวันล่ะต้น", TOP_C, L)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle"), ("a2", "swish")]),

    Q(2, "ข้อสอง อะไรเอ่ย มีคอ แต่ไม่มีหัว?", "ข้อ 2: อะไรเอ่ย\nมีคอ แต่ไม่มีหัว?"),
    A(2, [("PLOY", "ขวด!", "ขวด!", TOP_C, L),
          ("HOST", "ถูกต้อง! ขวด!", "ถูกต้อง!!\n\"ขวด\"", TOP_R, R),
          ("WORK", "ผมจะตอบเสื้อ ช้าไปวิเดียว!", "ผมจะตอบเสื้อ!\nช้าไปวิเดียว!", TOP_L, L)],
      [("a0", "pop"), ("a1", "sparkle"), ("a2", "swish")]),

    Q(3, "ข้อสาม รถเมล์มีคนสิบคน ป้ายแรกลงสาม ขึ้นห้า ป้ายที่สองลงสี่ ขึ้นสอง ถามว่ารถเมล์จอดกี่ป้าย?", "ข้อ 3: รถเมล์ 10 คน\nป้ายแรก ลง 3 ขึ้น 5\nป้ายสอง ลง 4 ขึ้น 2\nถาม: จอดกี่ป้าย?"),
    A(3, [("WORK", "สิบคนครับ! ผมนับคนมาตลอด!", "10 คนครับ!\nผมนับคนมาตลอด!", TOP_L, L),
          ("HOST", "ผิด! ถามว่าจอดกี่ป้าย คำตอบคือ สองป้าย!", "ผิด! ถาม \"จอดกี่ป้าย\"\nคำตอบ \"2 ป้าย\"!", TOP_R, R),
          ("PLOY", "ฟังโจทย์ให้จบก่อนนะคะ", "ฟังโจทย์ให้จบ\nก่อนนะคะ", TOP_C, L)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle"), ("a2", "swish")]),

    Q(4, "ข้อสี่ อะไรเอ่ย เดินได้ทั้งวันทั้งคืน แต่ไม่มีขา?", "ข้อ 4: อะไรเอ่ย\nเดินได้ทั้งวันทั้งคืน\nแต่ไม่มีขา?"),
    A(4, [("WORK", "นาฬิกาครับ! นาฬิกาเดิน!", "นาฬิกาครับ!\n\"นาฬิกาเดิน\"!", TOP_L, L),
          ("HOST", "ถูกต้อง! ต้นได้คะแนนแรก!", "ถูกต้อง!!\n\"นาฬิกา\"", TOP_R, R),
          ("PLOY", "จำได้เพราะโดนนาฬิกาตีเมื่อภาคที่แล้วสินะ", "จำได้เพราะแพ้\nนาฬิกาภาคที่แล้วสินะ", TOP_C, L)],
      [("a0", "pop"), ("a1", "sparkle"), ("a1+0.3", "impact"), ("a2", "swish")]),

    Q(5, "ข้อห้า อะไรเอ่ย ต้องทำให้แตกก่อน ถึงจะใช้ได้?", "ข้อ 5: อะไรเอ่ย\nต้องทำให้แตกก่อน\nถึงจะใช้ได้?"),
    A(5, [("PLOY", "ไข่!", "ไข่! 🥚", TOP_C, L),
          ("HOST", "ถูกต้อง! ไข่!", "ถูกต้อง!!\n\"ไข่\"", TOP_R, R),
          ("WORK", "ผมนึกว่าแบงก์พัน ต้องแตกก่อนถึงใช้ได้", "ผมนึกว่าแบงก์พัน\nต้องแตกก่อนถึงใช้ได้", TOP_L, L)],
      [("a0", "pop"), ("a1", "sparkle"), ("a2", "swish")]),

    Q(6, "ข้อหก อะไรเอ่ย ยิ่งแบ่งให้คนอื่น ยิ่งเพิ่มขึ้น?", "ข้อ 6: อะไรเอ่ย\nยิ่งแบ่งให้คนอื่น\nยิ่งเพิ่มขึ้น?"),
    A(6, [("WORK", "ความรู้ครับ! ยิ่งสอน ยิ่งเก่ง", "ความรู้ครับ!\nยิ่งสอน ยิ่งเก่ง", TOP_L, L),
          ("HOST", "ถูกต้อง! เสมอกันสองต่อสอง!", "ถูกต้อง!!\nเสมอ 2 : 2", TOP_R, R),
          ("PLOY", "แต่ต้นแบ่งแต่ขนมฉัน ไม่เคยแบ่งของตัวเอง", "แต่ต้นแบ่งแต่ขนมฉัน\nไม่เคยแบ่งของตัวเอง", TOP_C, L)],
      [("a0", "pop"), ("a1", "sparkle"), ("a1+0.3", "impact"), ("a2", "swish")]),

    Q(7, "ข้อเจ็ด ถ้าพรุ่งนี้ของเมื่อวาน คือวันศุกร์ วันนี้วันอะไร?", "ข้อ 7: ถ้า \"พรุ่งนี้ของเมื่อวาน\"\nคือวันศุกร์\nวันนี้วันอะไร?"),
    A(7, [("PLOY", "วันศุกร์! พรุ่งนี้ของเมื่อวาน ก็คือวันนี้", "วันศุกร์!\nพรุ่งนี้ของเมื่อวาน = วันนี้", TOP_C, L),
          ("HOST", "ถูกต้อง!", "ถูกต้อง!!\n\"วันศุกร์\"", TOP_R, R),
          ("WORK", "ผมรู้แค่ว่า วันนี้ยังไม่ใช่วันเงินเดือนออก", "ผมรู้แค่ว่า\nวันนี้เงินเดือนยังไม่ออก", TOP_L, L)],
      [("a0", "pop"), ("a1", "sparkle"), ("a2", "swish")]),

    Q(8, "ข้อแปด หมอให้ยามาสามเม็ด กินทุกครึ่งชั่วโมง กินหมดใช้เวลากี่นาที?", "ข้อ 8: ยา 3 เม็ด\nกินทุกครึ่งชั่วโมง\nกินหมดใช้กี่นาที?"),
    A(8, [("PLOY", "เก้าสิบนาที!", "90 นาที!", TOP_C, L),
          ("HOST", "ผิด! แค่หกสิบนาที! เม็ดแรกกินทันที", "ผิด! แค่ \"60 นาที\"\nเม็ดแรกกินทันที!", TOP_R, R),
          ("WORK", "พลอยผิด! ผมอยากได้ยินคำนี้มาทั้งชีวิต!", "พลอยผิด!\nรอคำนี้มาทั้งชีวิต!", TOP_L, L)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle"), ("a2", "swish")]),

    Q(9, "ข้อเก้า อะไรเอ่ย มีทั้งขึ้นและลง แต่ไม่เคยขยับไปไหนเลย?", "ข้อ 9: อะไรเอ่ย\nมีทั้งขึ้นและลง\nแต่ไม่เคยขยับไปไหน?"),
    A(9, [("WORK", "บันไดครับ! ผมเดินขึ้นทุกวันเพราะลิฟต์เสีย", "บันไดครับ!\nเดินทุกวันเพราะลิฟต์เสีย", TOP_L, L),
          ("HOST", "ถูกต้อง! เสมอกันสามต่อสาม!", "ถูกต้อง!!\nเสมอ 3 : 3", TOP_R, R),
          ("PLOY", "ภาคนี้ต้นเก่งขึ้นผิดปกติจริงๆ", "ภาคนี้ต้น\nเก่งขึ้นผิดปกติ!", TOP_C, L)],
      [("a0", "pop"), ("a1", "sparkle"), ("a1+0.3", "impact"), ("a2", "swish")]),

    # ข้อ 10 ไม่เฉลย (เฉลยปักหมุด: 9 ตัว)
    dict(name="q10", min=4.0, lead=0.5, hold=HOLD, lines=[
        ("HOST", "ข้อตัดสิน! คนเลี้ยงแกะ มีแกะสิบเจ็ดตัว ตายหมด ยกเว้นเก้าตัว เหลือแกะกี่ตัว?", "ข้อ 10 (ตัดสิน!)\nแกะ 17 ตัว ตายหมด\nยกเว้น 9 ตัว เหลือกี่ตัว?", TOP_R, R)],
         sfx=[(0.1, "sting2")] + TICK),
    dict(name="r_cliff", min=6.0, lead=0.3, lines=[
        ("WORK", "แปดตัวครับ! สิบเจ็ดลบเก้า ผมคิดเลขเร็ว!", "8 ตัวครับ!\n17 - 9 ผมคิดเร็ว!", TOP_L, L),
        ("PLOY", "ต้นคิดเร็ว แต่ไม่เคยคิดถูกเลย", "ต้นคิดเร็ว\nแต่ไม่เคยคิดถูก", TOP_C, L),
        ("HOST", "เสมอสามต่อสาม! ใครต้องห่อของขวัญ ให้คนดูตัดสิน พิมพ์คำตอบในคอมเมนต์เลย", "เสมอ 3 : 3!\nคนดูตัดสิน พิมพ์คำตอบเลย!", TOP_R, R)],
         sfx=[("a0", "pop"), ("a1", "swish"), ("a2", "impact")]),
    dict(name="outro", min=6.0, lines=[("NARR", "คุณตอบถูกกี่ข้อ? แล้วข้อสิบตอบว่าอะไร? คอมเมนต์ตัดสินเลยว่า ใครต้องห่อของขวัญปีใหม่!", None, None, None)], sfx=[(0.0, "pop")]),
]

def setup(O):
    import importlib.util, os
    sp = importlib.util.spec_from_file_location("ghost03_training", os.path.join(os.path.dirname(__file__), "ghost03_training.py"))
    g3 = importlib.util.module_from_spec(sp); sp.loader.exec_module(g3)
    m0 = O.music
    g3.setup(O)                                   # ชุดเสียงเอฟเฟกต์ (clock/ding/slide/...)
    import numpy as np
    def music(dur):                               # เพลงเกมโชว์ 132 bpm: กลอง + ไฮแฮต + เบสดีด + คอร์ดสดใส
        SR = O.SR; beat = 60 / 132; n = int(dur * SR); out = np.zeros(n)
        t = np.arange(int(0.25 * SR)) / SR
        kick = np.sin(2 * np.pi * (55 + 90 * np.exp(-t * 30)) * t) * np.exp(-t * 14) * 0.9
        hat = np.random.default_rng(3).standard_normal(int(0.05 * SR)) * np.exp(-np.arange(int(0.05 * SR)) / SR * 90) * 0.18
        clap = np.random.default_rng(5).standard_normal(int(0.12 * SR)) * np.exp(-np.arange(int(0.12 * SR)) / SR * 30) * 0.3
        prog = [(130.8, 261.6, 329.6, 392.0), (110.0, 220.0, 261.6, 329.6), (87.3, 174.6, 220.0, 261.6), (98.0, 196.0, 246.9, 293.7)]
        cache = {}
        def note(f, d, a):
            k = (round(f, 1), d, a)
            if k not in cache: cache[k] = O.ks(f, d, a)
            return cache[k]
        def put(x, t0):
            s0 = int(t0 * SR)
            if s0 < n: out[s0:s0 + len(x)] += x[: n - s0]
        b = 0
        while b * beat < dur:
            t0 = b * beat; root, a, c, e = prog[(b // 4) % 4]
            put(kick, t0); put(hat, t0 + beat / 2)
            if b % 2 == 1: put(clap, t0)
            put(note(root if b % 2 == 0 else root * 2, 0.3, 0.3), t0)
            put(note([a, c, e, c][b % 4] * 2, 0.22, 0.10), t0 + beat / 2)
            if b % 4 == 0:                            # v3: แตรสแตบต้นห้อง (คอร์ดสว่าง) ให้ฟีลเกมโชว์
                tt = np.arange(int(0.32 * SR)) / SR; st = np.zeros(len(tt))
                for f in (root * 2, a * 2, c * 2, e * 2):
                    ph = 2 * np.pi * f * tt; st += np.tanh(2 * sum(np.sin(h * ph) / h for h in range(1, 6)))
                put(0.05 * st * np.minimum(1, tt / 0.01) * np.exp(-tt * 7), t0)
            tb = np.arange(int(beat * SR)) / SR      # v3: ซับเบสตามรากคอร์ด
            put(0.10 * np.sin(2 * np.pi * root / 2 * tb) * np.exp(-tb * 3), t0)
            b += 1
        pump = 0.75 + 0.25 * np.minimum(1, ((np.arange(n) / SR) % beat) / (beat * 0.45))   # ปั๊มตามจังหวะกลอง
        return out * 0.9 * pump
    O.music = music                               # เพลงเกมโชว์จังหวะเร็ว (แทนเพลงตลกเบาๆ)
    # v3: แคสต์เสียงผสม — พิธีกร = Brian (หลายภาษา มีอารมณ์ขึ้นลงแบบพิธีกร), ต้น = นิวัฒน์ (ไทยธรรมชาติ),
    #     พลอย = Ava (สดใส), ผู้บรรยายตอนจบ = Emma
    PRES = "equalizer=f=180:t=q:w=1:g=2,equalizer=f=5000:t=q:w=1.5:g=3,acompressor=threshold=-18dB:ratio=3:attack=3:release=60"
    O.neural_voice.CAST["HOST"] = ("en-US-BrianMultilingualNeural", "+0Hz", "+10%", PRES + ",aecho=0.8:0.6:28:0.10")
    O.neural_voice.CAST["WORK"] = ("th-TH-NiwatNeural", "+4Hz", "+8%", PRES)
    O.neural_voice.CAST["PLOY"] = ("en-US-AvaMultilingualNeural", "+0Hz", "+8%", PRES)
    O.neural_voice.CAST["NARR"] = ("en-US-EmmaMultilingualNeural", "+0Hz", "+6%", PRES)

    # v3: เสียงคนดูในสตูดิโอ + กลองรัว + ทรอมโบนเศร้า
    M = O.M; SR = O.SR; base = M.SFX; rng = np.random.default_rng(21)
    def env(n, a, d):
        t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))
    def lp(x, k):                                  # โลว์พาสง่ายๆ
        return np.convolve(x, np.ones(k) / k, "same")
    def sfx(name):
        if name == "applause":                     # ปรบมือ + เฮ: คลิกเสียงมือหลายร้อยครั้ง + เสียงเฮนุ่มๆ
            dur = 2.6; n = int(dur * SR); out = np.zeros(n); t = np.arange(n) / SR
            shape = np.minimum(1, t / 0.15) * np.exp(-np.maximum(0, t - 1.0) * 1.6)
            for _ in range(int(dur * 260)):
                s0 = int(rng.random() * (n - 800)); m = int(SR * 0.012)
                c = rng.standard_normal(m) * env(m, 0.0004, 0.003)
                c = c - lp(c, 6) * rng.uniform(0.3, 0.9)
                out[s0:s0 + m] += c * rng.uniform(0.4, 1.0)
            cheer = lp(rng.standard_normal(n), 18) * (0.6 + 0.4 * np.sin(2 * np.pi * 3.1 * t))
            out = out * shape + 0.35 * cheer * shape * np.exp(-t * 0.8)
            return 0.30 * out / (np.abs(out).max() + 1e-9)
        if name == "trombone":                     # "วา วา วา ว้าาา" เศร้าขำๆ
            out = np.zeros(int(2.4 * SR)); notes = [(311.1, 0.38), (293.7, 0.38), (277.2, 0.38), (261.6, 1.1)]; t0 = 0
            for k, (f, d) in enumerate(notes):
                n = int(d * SR); t = np.arange(n) / SR
                vib = 1 + (0.025 * np.sin(2 * np.pi * 6 * t) * (t > 0.3) if k == 3 else 0)
                ph = 2 * np.pi * np.cumsum(f * vib * (1 - 0.03 * t)) / SR
                x = sum(np.sin(h * ph) / h ** 0.9 for h in range(1, 8))
                x = np.tanh(1.6 * x) * env(n, 0.03, d * 0.9) * (np.minimum(1, (d - t) / 0.08))
                s0 = int(t0 * SR); out[s0:s0 + n] += x; t0 += d
            return 0.16 * lp(out, 3)
        if name == "drumroll":                     # กลองแสนร์รัวก่อนเฉลย (ดังขึ้นเรื่อยๆ)
            dur = 0.9; n = int(dur * SR); out = np.zeros(n + SR // 5)
            hits = np.arange(0, dur, 1 / 26.0)
            for h in hits:
                m = int(0.05 * SR); s0 = int(h * SR)
                x = rng.standard_normal(m) * env(m, 0.0005, 0.02) + 0.5 * np.sin(2 * np.pi * 190 * np.arange(m) / SR) * env(m, 0.0005, 0.03)
                out[s0:s0 + m] += x * (0.35 + 0.65 * h / dur)
            m = int(0.2 * SR); out[n:n + m] += 1.4 * np.sin(2 * np.pi * 70 * np.arange(m) / SR) * env(m, 0.001, 0.08)
            return 0.20 * out / (np.abs(out).max() + 1e-9) * 1.6
        return base(name)
    M.SFX = sfx
