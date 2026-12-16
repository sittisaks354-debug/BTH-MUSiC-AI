"""ปัญหาเชาว์ ภาค 3 — "ต้น vs พลอย แซวกันเดือด" (แพ้เลี้ยงหมูกระทะ) คลิปเดียวจบ แนวเกมโชว์ตลกหยอกล้อ
    python3 make_revideo_episode.py riddles4 episodes/riddles4.py --hq
แต่ละข้อ = 2 ช็อต: q (พิธีกรถาม + นับถอยหลัง 5 วิ) -> a (ตอบ + เฉลย + อีกคนแซว)
คะแนนจบ 2-2 เสมอ -> ข้อ 10 ไม่เฉลย ให้คนดูตัดสินในคอมเมนต์ (เฉลยปักหมุด: "11 วินาที — ตี 6 ครั้งมี 5 ช่วง ช่วงละ 1 วิ, ตี 12 ครั้งมี 11 ช่วง")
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
        ("HOST", "ปัญหาเชาว์ภาคสาม! ต้นกับพลอย แข่งกันสิบข้อ ใครแพ้ เลี้ยงหมูกระทะ!", "ภาค 3: ต้น vs พลอย\nใครแพ้ เลี้ยงหมูกระทะ!", TOP_R, R),
        ("WORK", "พลอย เตรียมเงินไว้เลย!", "พลอย\nเตรียมเงินไว้เลย!", TOP_L, L),
        ("PLOY", "ต้นแพ้มาสองภาคแล้วนะ ยังกล้าอีกเหรอ", "แพ้มา 2 ภาคแล้ว\nยังกล้าอีกเหรอ?", TOP_C, L)],
         sfx=[(0.1, "sting2"), ("a0+0.4", "sparkle"), ("a1", "pop"), ("a2", "swish")]),

    Q(1, "ข้อหนึ่ง อะไรเอ่ย มีตา แต่มองไม่เห็น?", "ข้อ 1: อะไรเอ่ย\nมีตา แต่มองไม่เห็น?"),
    A(1, [("WORK", "ผมตอนประชุมเช้าครับ! ตาเปิด แต่ไม่เห็นอะไรเลย", "ผมตอนประชุมเช้า!\nตาเปิด แต่ไม่เห็นอะไร", TOP_L, L),
          ("HOST", "ผิด! คำตอบคือ เข็ม! ตาเข็มไง", "ผิด! คำตอบคือ\n\"เข็ม\" (ตาเข็ม)", TOP_R, R),
          ("PLOY", "ประชุมบ่ายก็หลับเหมือนกันค่ะ", "ประชุมบ่าย\nก็หลับเหมือนกันค่ะ", TOP_C, L)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle"), ("a2", "swish")]),

    Q(2, "ข้อสอง อะไรเอ่ย มีรูเต็มตัว แต่ยังเก็บน้ำได้?", "ข้อ 2: อะไรเอ่ย\nมีรูเต็มตัว\nแต่ยังเก็บน้ำได้?"),
    A(2, [("PLOY", "ฟองน้ำ!", "ฟองน้ำ!", TOP_C, L),
          ("HOST", "ถูกต้อง! ฟองน้ำ!", "ถูกต้อง!!\n\"ฟองน้ำ\"", TOP_R, R),
          ("WORK", "โกง! พลอยแอบดูโพยแน่ๆ!", "โกง!\nพลอยแอบดูโพยแน่ๆ!", TOP_L, L),
          ("PLOY", "โพยอะไร ใช้สมองค่ะ ลองดูบ้างนะ", "ใช้สมองค่ะ\nลองดูบ้างนะ", TOP_C, L)],
      [("a0", "pop"), ("a1", "sparkle"), ("a2", "swish"), ("a3", "pop")]),

    Q(3, "ข้อสาม มีแอปเปิ้ลสามลูก หยิบไปสองลูก คุณมีแอปเปิ้ลกี่ลูก?", "ข้อ 3: มีแอปเปิ้ล 3 ลูก\nหยิบไป 2 ลูก\nคุณมีกี่ลูก?"),
    A(3, [("WORK", "หนึ่งลูกครับ! เด็กป.หนึ่งก็ตอบได้", "1 ลูกครับ!\nเด็ก ป.1 ก็ตอบได้", TOP_L, L),
          ("HOST", "ผิด! คุณหยิบไปสองลูก ก็มีสองลูก!", "ผิด! หยิบไป 2 ลูก\nก็มี \"2 ลูก\"!", TOP_R, R),
          ("PLOY", "เด็กป.หนึ่งตอบได้ แต่ต้นตอบไม่ได้", "เด็ก ป.1 ตอบได้\nแต่ต้นตอบไม่ได้", TOP_C, L),
          ("WORK", "ป.หนึ่งผมได้ที่หนึ่งนะ นับจากท้าย", "ป.1 ผมได้ที่ 1 นะ\n...นับจากท้าย", TOP_L, L)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle"), ("a2", "swish"), ("a3", "pop")]),

    Q(4, "ข้อสี่ แมวสามตัว จับหนูสามตัว ในสามนาที แมวร้อยตัว จับหนูร้อยตัว ใช้กี่นาที?", "ข้อ 4: แมว 3 ตัว จับหนู 3 ตัว\nใน 3 นาที\nแมว 100 จับหนู 100 ใช้กี่นาที?"),
    A(4, [("PLOY", "ร้อยนาที!", "100 นาที!", TOP_C, L),
          ("HOST", "ผิด! ใช้แค่สามนาที! ต่างตัวต่างจับพร้อมกัน", "ผิด! แค่ \"3 นาที\"\nต่างตัวต่างจับพร้อมกัน", TOP_R, R),
          ("WORK", "พลอยผิด! โลกนี้ยังมีความยุติธรรม!", "พลอยผิด!\nโลกยังมีความยุติธรรม!", TOP_L, L)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle"), ("a2", "swish")]),

    Q(5, "ข้อห้า ทำยังไง ให้ไข่ตกลงพื้นคอนกรีต แล้วไม่แตก?", "ข้อ 5: ทำยังไงให้ไข่\nตกพื้นคอนกรีต\nแล้วไม่แตก?"),
    A(5, [("WORK", "ต้มให้สุกก่อนครับ!", "ต้มให้สุกก่อนครับ!", TOP_L, L),
          ("HOST", "ผิด! พื้นคอนกรีตแข็งจะตาย ไม่แตกหรอก!", "ผิด! \"พื้นคอนกรีต\"\nแข็งจะตาย ไม่แตกหรอก!", TOP_R, R),
          ("PLOY", "ต้นห่วงแต่ของกิน ไม่เคยห่วงพื้น", "ต้นห่วงแต่ของกิน\nไม่เคยห่วงพื้น", TOP_C, L)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle"), ("a2", "swish")]),

    Q(6, "ข้อหก อะไรเอ่ย เป็นของเรา แต่คนอื่นใช้มากกว่าเรา?", "ข้อ 6: อะไรเอ่ย เป็นของเรา\nแต่คนอื่นใช้มากกว่า?"),
    A(6, [("WORK", "ชื่อครับ! ทั้งวันมีแต่คนเรียก ต้น งานเสร็จยัง", "ชื่อครับ! ทั้งวันมีแต่\n\"ต้น งานเสร็จยัง?\"", TOP_L, L),
          ("HOST", "ถูกต้อง! ต้นได้คะแนนแล้ว!", "ถูกต้อง!!\n\"ชื่อ\"", TOP_R, R),
          ("PLOY", "ถูกเพราะโดนตามงานทุกวันสินะ", "ถูกเพราะโดน\nตามงานทุกวันสินะ", TOP_C, L)],
      [("a0", "pop"), ("a1", "sparkle"), ("a1+0.3", "impact"), ("a2", "swish")]),

    Q(7, "ข้อเจ็ด อะไรเอ่ย ยิ่งร้อน ยิ่งสั้น?", "ข้อ 7: อะไรเอ่ย\nยิ่งร้อน ยิ่งสั้น?"),
    A(7, [("PLOY", "เทียน! ยิ่งจุดนาน ยิ่งละลาย", "เทียน!\nยิ่งจุดนาน ยิ่งละลาย", TOP_C, L),
          ("HOST", "ถูกต้อง!", "ถูกต้อง!!\n\"เทียน\"", TOP_R, R),
          ("WORK", "ผมนึกว่าความอดทนผม ตอนรถติด", "ผมนึกว่า\nความอดทนผมตอนรถติด", TOP_L, L)],
      [("a0", "pop"), ("a1", "sparkle"), ("a2", "swish")]),

    Q(8, "ข้อแปด สัตว์อะไร ตอนเช้าเดินสี่ขา ตอนกลางวันเดินสองขา ตอนเย็นเดินสามขา?", "ข้อ 8: เช้าเดิน 4 ขา\nกลางวัน 2 ขา\nเย็น 3 ขา คืออะไร?"),
    A(8, [("WORK", "หมาผมครับ! กลางวันยืนสองขาขอขนม", "หมาผมครับ!\nกลางวันยืน 2 ขาขอขนม", TOP_L, L),
          ("HOST", "ผิด! คำตอบคือ คน! เด็กคลาน โตเดิน แก่ถือไม้เท้า", "ผิด! คำตอบคือ \"คน\"\nเด็กคลาน โตเดิน แก่ถือไม้เท้า", TOP_R, R),
          ("PLOY", "ต้นกลับจากปาร์ตี้ปีใหม่ ก็เดินสี่ขาค่ะ", "ต้นกลับจากปาร์ตี้ปีใหม่\nก็เดิน 4 ขาค่ะ", TOP_C, L)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle"), ("a2", "swish")]),

    Q(9, "ข้อเก้า อะไรเอ่ย พูดได้ทุกภาษา โดยไม่เคยเรียนเลย?", "ข้อ 9: อะไรเอ่ย พูดได้ทุกภาษา\nโดยไม่เคยเรียน?"),
    A(9, [("WORK", "เสียงสะท้อนครับ! ผมตะโกนในห้องน้ำทุกเช้า", "เสียงสะท้อนครับ!\nผมตะโกนในห้องน้ำทุกเช้า", TOP_L, L),
          ("HOST", "ถูกต้อง! เสมอกันสองต่อสอง!", "ถูกต้อง!!\nเสมอกัน 2 : 2", TOP_R, R),
          ("PLOY", "ต้นไปกินอะไรมาเนี่ย ฉลาดขึ้นผิดปกติ", "ต้นไปกินอะไรมา?\nฉลาดขึ้นผิดปกติ!", TOP_C, L)],
      [("a0", "pop"), ("a1", "sparkle"), ("a1+0.3", "impact"), ("a2", "swish")]),

    # ข้อ 10 ไม่เฉลย -> ตัดสินผู้ชนะ (เฉลยปักหมุด: 11 วินาที)
    dict(name="q10", min=4.0, lead=0.5, hold=HOLD, lines=[
        ("HOST", "ข้อตัดสิน! นาฬิกาตีหกครั้ง ใช้เวลาห้าวินาที ถ้าตีสิบสองครั้ง ใช้กี่วินาที?", "ข้อ 10 (ข้อตัดสิน!)\nนาฬิกาตี 6 ครั้ง ใช้ 5 วินาที\nตี 12 ครั้ง ใช้กี่วินาที?", TOP_R, R)],
         sfx=[(0.1, "sting2")] + TICK),
    dict(name="r_cliff", min=6.0, lead=0.3, lines=[
        ("WORK", "สิบวินาทีครับ! หมูกระทะรอผมอยู่!", "10 วินาทีครับ!\nหมูกระทะรอผมอยู่!", TOP_L, L),
        ("PLOY", "ต้นตอบเร็วแบบนี้ พลอยว่าได้กินฟรีแล้วล่ะ", "ต้นตอบเร็วแบบนี้\nพลอยได้กินฟรีแล้วล่ะ", TOP_C, L),
        ("HOST", "เสมอกัน! ใครชนะ ให้คนดูตัดสิน พิมพ์คำตอบในคอมเมนต์เลย", "เสมอ 2 : 2!\nคนดูตัดสิน พิมพ์คำตอบเลย!", TOP_R, R)],
         sfx=[("a0", "pop"), ("a1", "swish"), ("a2", "impact")]),
    dict(name="outro", min=6.0, lines=[("NARR", "คุณตอบถูกกี่ข้อ? แล้วข้อสิบตอบว่าอะไร? คอมเมนต์ตัดสินเลยว่า ใครต้องเลี้ยงหมูกระทะ!", None, None, None)], sfx=[(0.0, "pop")]),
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
