"""ปัญหาเชาว์ ภาค 2 v3 (บทคมขึ้น, เสียงผสมไทย+หลายภาษา, คนดูปรบมือ/ทรอมโบน, เพลงแน่นขึ้น) — คลิปเดียวจบ แนวเกมโชว์โต้ตอบกับคนดู (~2 นาทีครึ่งหลังเร่ง)
    python3 make_revideo_episode.py riddles3 episodes/riddles3.py
แต่ละข้อ = 2 ช็อต: q (พิธีกรถาม + นับถอยหลัง 5 วิให้คนดูคิด) -> a (ผู้เข้าแข่งขันตอบมั่ว/ถูก + เฉลย)
ข้อ 10 ไม่เฉลย -> ให้คนดูพิมพ์คำตอบในคอมเมนต์ (เฉลยในคอมเมนต์ปักหมุด: "60 นาที — กินเม็ดแรกทันที แล้วนาทีที่ 30 กับ 60")
ผู้พูด: HOST (พิธีกร), WORK (ต้น ตอบมั่วตลอด), PLOY (พลอย ตอบเก่ง), NARR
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
    dict(name="r_hook", min=7.0, lead=0.4, lines=[
        ("HOST", "ปัญหาเชาว์ภาคสอง! ตอบได้เกินเจ็ดข้อ ถือว่าฉลาดกว่าต้น!", "ตอบได้เกิน 7 ข้อ\n= ฉลาดกว่าต้น!", TOP_R, R),
        ("WORK", "เดี๋ยว! ทำไมเอาผมเป็นมาตรฐาน!", "เดี๋ยว! ทำไม\nเอาผมเป็นมาตรฐาน!", TOP_L, L)],
         sfx=[(0.1, "sting2"), ("a0+0.4", "sparkle"), ("a1", "pop")]),

    Q(1, "ข้อหนึ่ง อะไรเอ่ย มีขา แต่เดินไม่ได้?", "ข้อ 1: อะไรเอ่ย\nมีขา แต่เดินไม่ได้?"),
    A(1, [("WORK", "ผมตอนเช้าวันจันทร์ครับ!", "ผมตอนเช้า\nวันจันทร์ครับ!", TOP_L, L),
          ("HOST", "ผิด! คำตอบคือ โต๊ะ!", "ผิด!\nคำตอบคือ \"โต๊ะ\"", TOP_R, R)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle")]),

    Q(2, "ข้อสอง อะไรเอ่ย ยิ่งใช้ ยิ่งสั้น?", "ข้อ 2: อะไรเอ่ย\nยิ่งใช้ ยิ่งสั้น?"),
    A(2, [("WORK", "เงินเดือนครับ! ใช้ไม่ถึงสิ้นเดือน", "เงินเดือนครับ!\nใช้ไม่ถึงสิ้นเดือน", TOP_L, L),
          ("HOST", "ผิด! คำตอบคือ ดินสอ!", "ผิด!\nคำตอบคือ \"ดินสอ\"", TOP_R, R),
          ("WORK", "แต่เงินเดือนผมก็สั้นจริงนะ", "แต่เงินเดือนผม\nก็สั้นจริงนะ...", TOP_L, L)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle"), ("a2", "swish")]),

    Q(3, "ข้อสาม รถไฟฟ้าวิ่งไปทางเหนือ ลมพัดไปทางใต้ ควันจะลอยไปทางไหน?", "ข้อ 3: รถไฟฟ้าวิ่งไปเหนือ\nลมพัดไปทางใต้\nควันลอยไปทางไหน?"),
    A(3, [("PLOY", "ทางใต้! ตามลมไง", "ทางใต้!\nตามลมไง", TOP_C, L),
          ("HOST", "ผิด! รถไฟฟ้า ไม่มีควัน!", "ผิด! รถไฟฟ้า\nไม่มีควัน!", TOP_R, R),
          ("WORK", "ในที่สุด! พลอยก็ตอบผิด!", "ในที่สุด!\nพลอยก็ตอบผิด!", TOP_L, L)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle"), ("a2", "swish")]),

    Q(4, "ข้อสี่ ฝนตกหนัก ชายคนหนึ่งเดินตากฝน ไม่มีร่ม ไม่มีหมวก แต่ผมไม่เปียกสักเส้น เพราะอะไร?", "ข้อ 4: ฝนตก ไม่มีร่ม\nไม่มีหมวก แต่ผมไม่เปียก\nเพราะอะไร?"),
    A(4, [("WORK", "เขาวิ่งเร็วกว่าฝนครับ!", "เขาวิ่งเร็ว\nกว่าฝนครับ!", TOP_L, L),
          ("HOST", "ผิด! เพราะเขา หัวล้าน!", "ผิด! เพราะเขา\n\"หัวล้าน\"!", TOP_R, R),
          ("WORK", "พูดเบาๆ หัวหน้าผมดูอยู่", "พูดเบาๆ\nหัวหน้าผมดูอยู่...", TOP_L, L)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle"), ("a2", "swish")]),

    Q(5, "ข้อห้า อะไรเอ่ย มีเมือง แต่ไม่มีบ้าน มีแม่น้ำ แต่ไม่มีน้ำ?", "ข้อ 5: มีเมือง ไม่มีบ้าน\nมีแม่น้ำ แต่ไม่มีน้ำ\nคืออะไร?"),
    A(5, [("WORK", "เมืองบาดาลครับ!", "เมืองบาดาลครับ!", TOP_L, L),
          ("PLOY", "แผนที่! มีเมือง มีแม่น้ำ แต่เป็นแค่รูป", "แผนที่!\nมีเมือง มีแม่น้ำ แค่รูป", TOP_C, L),
          ("HOST", "ถูกต้อง! แผนที่!", "ถูกต้อง!\n\"แผนที่\"", TOP_R, R)],
      [("a0", "pop"), ("a1", "pop"), ("a2", "sparkle")]),

    Q(6, "ข้อหก อะไรเอ่ย ขึ้นแล้ว ไม่เคยลง?", "ข้อ 6: อะไรเอ่ย\nขึ้นแล้ว ไม่เคยลง?"),
    A(6, [("WORK", "ราคาหมูกระทะครับ!", "ราคาหมูกระทะครับ!", TOP_L, L),
          ("HOST", "ก็ไม่ผิดนะ... แต่คำตอบคือ อายุ!", "ก็ไม่ผิดนะ...\nแต่คำตอบคือ \"อายุ\"!", TOP_R, R)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle")]),

    Q(7, "ข้อเจ็ด หนึ่งปี คนเรามีวันเกิดกี่วัน?", "ข้อ 7: 1 ปี\nคนเรามีวันเกิดกี่วัน?"),
    A(7, [("WORK", "สามร้อยหกสิบห้าวันครับ! เกิดทุกวัน", "365 วันครับ!\nเกิดใหม่ทุกวัน", TOP_L, L),
          ("HOST", "ผิด! วันเกิดมีแค่วันเดียว!", "ผิด! วันเกิด\nมีแค่ 1 วัน!", TOP_R, R),
          ("WORK", "แต่วันเงินเดือนออก ผมเกิดใหม่ทุกเดือนนะ", "แต่วันเงินเดือนออก\nผมเกิดใหม่ทุกเดือน!", TOP_L, L)],
      [("a0", "pop"), ("a1", "thud"), ("a1+0.4", "sparkle"), ("a2", "swish")]),

    Q(8, "ข้อแปด ต้มไข่หนึ่งฟองใช้ห้านาที ถ้าต้มสามฟองพร้อมกัน ใช้กี่นาที?", "ข้อ 8: ต้มไข่ 1 ฟอง 5 นาที\nต้ม 3 ฟองพร้อมกัน\nใช้กี่นาที?"),
    A(8, [("WORK", "ห้านาทีครับ! ผมต้มมาม่าใส่ไข่ทุกคืน", "5 นาทีครับ! ผมต้ม\nมาม่าใส่ไข่ทุกคืน", TOP_L, L),
          ("HOST", "ถูกต้อง! ต้นได้คะแนนครั้งแรก!", "ถูกต้อง!!\nต้นได้คะแนนครั้งแรก!", TOP_R, R),
          ("PLOY", "ปาฏิหาริย์มีจริง!", "ปาฏิหาริย์มีจริง!", TOP_C, L)],
      [("a0", "pop"), ("a1", "sparkle"), ("a1+0.3", "impact"), ("a2", "swish")]),

    Q(9, "ข้อเก้า อะไรเอ่ย ยิ่งมาก ยิ่งมองไม่เห็น?", "ข้อ 9: อะไรเอ่ย\nยิ่งมาก ยิ่งมองไม่เห็น?"),
    A(9, [("PLOY", "ความมืด! ยิ่งมืดมาก ยิ่งมองไม่เห็น", "ความมืด!\nยิ่งมืด ยิ่งมองไม่เห็น", TOP_C, L),
          ("HOST", "ถูกต้อง!", "ถูกต้อง!!", TOP_R, R),
          ("WORK", "ผมกะจะตอบ หนี้ ไม่อยากมองเลย", "ผมกะจะตอบ \"หนี้\"\nไม่อยากมองเลย", TOP_L, L)],
      [("a0", "pop"), ("a1", "sparkle"), ("a2", "swish")]),

    # ข้อ 10 ไม่เฉลย -> ชวนคอมเมนต์ (เฉลยปักหมุด: 60 นาที — กินเม็ดแรกทันที)
    dict(name="q10", min=4.0, lead=0.5, hold=HOLD, lines=[
        ("HOST", "ข้อสุดท้าย ยากที่สุด! หมอให้ยาสามเม็ด กินทุกครึ่งชั่วโมง จะกินหมดในกี่นาที?", "ข้อ 10 (ยากสุด!)\nยา 3 เม็ด กินทุก 30 นาที\nกินหมดในกี่นาที?", TOP_R, R)],
         sfx=[(0.1, "sting2")] + TICK),
    dict(name="r_cliff", min=6.0, lead=0.3, lines=[
        ("WORK", "เก้าสิบนาทีครับ! ข้อนี้ผมชัวร์!", "90 นาทีครับ!\nข้อนี้ผมชัวร์!", TOP_L, L),
        ("PLOY", "ต้นชัวร์ แปลว่าผิดแน่นอน", "ต้นชัวร์\n= ผิดแน่นอน", TOP_C, L),
        ("HOST", "ข้อนี้ไม่เฉลย! พิมพ์คำตอบในคอมเมนต์เลย", "ข้อนี้ไม่เฉลย!\nพิมพ์คำตอบในคอมเมนต์!", TOP_R, R)],
         sfx=[("a0", "pop"), ("a1", "swish"), ("a2", "impact")]),
    dict(name="outro", min=6.0, lines=[("NARR", "คุณตอบถูกกี่ข้อ? ถ้าได้เกินหนึ่ง คุณชนะต้นแล้ว! พิมพ์คะแนน แล้วแท็กเพื่อนมาแข่งกัน!", None, None, None)], sfx=[(0.0, "pop")]),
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
