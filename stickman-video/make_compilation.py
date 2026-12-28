#!/usr/bin/env python3
"""ตัดต่อรวมหลายตอนเป็นคลิปยาว (2-5 นาที) แนวตั้ง 9:16
    python3 make_compilation.py            -> output/compilation_ep1-5_9x16.mp4
ขั้นตอน: การ์ดเปิด -> (การ์ดชื่อตอน + ตอนนั้นๆ ตัดท้าย "คอมเมนต์/ติดตาม" ซ้ำออก) x N -> การ์ดปิด
ภาพตอนใช้ revideo/out/<ชื่อ>.mp4 + เสียง revideo/public/<ชื่อ>_mix.wav (ความเร็วเดิม) แล้วเร่งตาม SPEED
การ์ดวาดด้วย Chromium (Playwright) เพื่อให้สระ/วรรณยุกต์ไทยถูกต้อง
"""
import json, os, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); RV = os.path.join(HERE, "revideo")
B = os.path.join(HERE, "build_compilation"); os.makedirs(B, exist_ok=True)
SPEED = float(os.environ.get("SPEED", "1.1"))
EPS = [("office", "EP.1", "งานด่วน"), ("meeting", "EP.2", "ประชุมแป๊บเดียว"), ("payday", "EP.3", "เงินเดือนออก"),
       ("raise", "EP.4", "ขอขึ้นเงินเดือน"), ("mic", "EP.5", "ลืมปิดไมค์")]
OUT = os.path.join(HERE, "output", "compilation_ep1-5_9x16.mp4")
SR = 48000


def run(cmd): subprocess.run(cmd, check=True)


def ff(*a): run(["ffmpeg", "-y", "-loglevel", "error", *a])


# ---------------------------------------------------------------- การ์ด (HTML -> PNG)
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:Waree,sans-serif;font-weight:700;position:relative;background:#141826}
.bg{position:absolute;inset:-40px;background-size:cover;background-position:center;filter:blur(14px) brightness(.55) saturate(1.2)}
.c{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:34px}
.t{color:#fff;-webkit-text-stroke:12px #141418;paint-order:stroke fill;line-height:1.35}
.tag{background:#e8262f;color:#fff;padding:14px 38px;border-radius:999px;font-size:46px;border:6px solid #141418}
"""


def card_html(bg, body):
    return f"<html><head><style>{CSS}</style></head><body><div class='bg' style=\"background-image:url('file://{bg}')\"></div><div class='c'>{body}</div></body></html>"


def render_cards(cards):
    """ถ่ายภาพ HTML ด้วย Playwright ฝั่ง Node (มี Chromium ติดเครื่องอยู่แล้ว)"""
    jobs = []
    for path, html in cards:
        hp = path + ".html"; open(hp, "w").write(html); jobs.append([hp, path])
    js = os.path.join(B, "shot.cjs"); open(js, "w").write(
        "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
        "const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});"
        "for(const [h,o] of JSON.parse(process.argv[2])){await p.goto('file://'+h);await p.waitForTimeout(250);await p.screenshot({path:o});}"
        "await b.close();})();")
    run(["node", js, json.dumps(jobs)])


# ---------------------------------------------------------------- เสียงการ์ด (SFX จากชุดเดิม)
def card_audio(path, dur, names):
    sys.path.insert(0, HERE)
    import make_manga as M
    import make_manga_ink  # noqa: F401
    n = int(dur * SR); out = np.zeros(n)
    for t, nm, g in names:
        x = np.asarray(M.SFX(nm), float); sr0 = getattr(M, "SR", SR)
        if sr0 != SR: x = np.interp(np.arange(int(len(x) * SR / sr0)) * sr0 / SR, np.arange(len(x)), x)
        x = x * g / (np.abs(x).max() + 1e-9); s = int(t * SR); out[s:s + len(x)] += x[: max(0, n - s)]
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())


ENC = ["-c:v", "libx264", "-preset", "slow", "-crf", "23", "-maxrate", "6M", "-bufsize", "12M", "-pix_fmt", "yuv420p", "-r", "30",
       "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2"]


def card_clip(png, wav, dur, dst):
    fr = int(dur * 30)
    ff("-loop", "1", "-i", png, "-i", wav, "-filter_complex",
       f"[0:v]scale=1188:2112,zoompan=z='1+0.06*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps=30,"
       f"fade=in:0:6,fade=out:st={dur - 0.2:.2f}:d=0.2,format=yuv420p[v]",
       "-map", "[v]", "-map", "1:a", "-t", f"{dur:.2f}", *ENC, dst)


def ep_clip(name, dst):
    tl = json.load(open(os.path.join(RV, "src", "timelines", name + ".json")))
    cut = next(s["start"] for s in tl["shots"] if s["name"] == "outro")   # ตัดฉาก "คอมเมนต์/ติดตาม" ท้ายตอนออก
    dur = cut / SPEED
    ff("-i", os.path.join(RV, "out", name + ".mp4"), "-i", os.path.join(RV, "public", name + "_mix.wav"), "-filter_complex",
       f"[0:v]trim=0:{cut:.3f},setpts=(PTS-STARTPTS)/{SPEED},noise=alls=5:allf=t,fps=30,fade=out:st={dur - 0.15:.3f}:d=0.15,format=yuv420p[v];"
       f"[1:a]atrim=0:{cut:.3f},asetpts=PTS-STARTPTS,atempo={SPEED},afade=t=out:st={dur - 0.3:.3f}:d=0.3[a]",
       "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}", *ENC, dst)
    return dur


def main():
    # พื้นหลังการ์ด: เฟรมจากแต่ละตอน
    for name, _, _ in EPS:
        ff("-ss", "3.5", "-i", os.path.join(RV, "out", name + ".mp4"), "-frames:v", "1", os.path.join(B, f"bg_{name}.jpg"))
    office_bg = os.path.join(HERE, "office_bg", "ai", "office_day.jpg")
    cards = [(os.path.join(B, "intro.png"), card_html(office_bg,
              "<div class='tag'>รวมฮิต 5 ตอนรวด</div>"
              "<div class='t' style='font-size:150px;color:#ffdc3c'>มนุษย์<br>เงินเดือน</div>"
              "<div class='t' style='font-size:64px'>ใครทำงานออฟฟิศ<br>ดูแล้วจะรู้สึก...</div>"
              "<div class='t' style='font-size:52px;color:#7ee3ff'>ดูให้จบ ตอนไหนตรงกับคุณ?</div>"))]
    for name, ep, title in EPS:
        cards.append((os.path.join(B, f"ch_{name}.png"), card_html(os.path.join(B, f"bg_{name}.jpg"),
            f"<div class='t' style='font-size:190px;color:#ffdc3c'>{ep}</div>"
            f"<div class='t' style='font-size:120px'>{title}</div>")))
    cards.append((os.path.join(B, "end.png"), card_html(office_bg,
        "<div class='t' style='font-size:104px;color:#ffdc3c'>ชอบตอนไหน<br>ที่สุด?</div>"
        "<div class='t' style='font-size:84px'>คอมเมนต์เลข 1-5 เลย!</div>"
        "<div class='tag' style='font-size:52px;background:#2bb673'>กดติดตาม ตอนใหม่มาเรื่อยๆ</div>")))
    render_cards(cards)

    INTRO, CH, END = 3.6, 2.2, 5.0
    card_audio(os.path.join(B, "intro.wav"), INTRO, [(0.05, "sparkle", 0.45), (0.1, "whoosh", 0.3)])
    card_audio(os.path.join(B, "ch.wav"), CH, [(0.0, "whoosh", 0.35), (0.25, "pop", 0.3)])
    card_audio(os.path.join(B, "end.wav"), END, [(0.05, "pop", 0.4), (0.9, "sparkle", 0.35)])

    parts = []
    card_clip(os.path.join(B, "intro.png"), os.path.join(B, "intro.wav"), INTRO, os.path.join(B, "p00.mp4")); parts.append("p00.mp4")
    total = INTRO
    for i, (name, ep, title) in enumerate(EPS):
        card_clip(os.path.join(B, f"ch_{name}.png"), os.path.join(B, "ch.wav"), CH, os.path.join(B, f"p{i + 1}a.mp4"))
        total += CH + ep_clip(name, os.path.join(B, f"p{i + 1}b.mp4"))
        parts += [f"p{i + 1}a.mp4", f"p{i + 1}b.mp4"]
    card_clip(os.path.join(B, "end.png"), os.path.join(B, "end.wav"), END, os.path.join(B, "p99.mp4")); parts.append("p99.mp4"); total += END

    lst = os.path.join(B, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    ff("-f", "concat", "-safe", "0", "-i", lst, "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=9", "-c:a", "aac", "-b:a", "192k",
       "-ar", str(SR), "-movflags", "+faststart", OUT)
    print(f"compilation {total:.1f}s -> {OUT}")


if __name__ == "__main__":
    main()
