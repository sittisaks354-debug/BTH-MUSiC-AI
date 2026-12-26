#!/usr/bin/env python3
"""ทำตอนด้วย Revideo ครบวงจร: เสียงพากย์/มิกซ์ (Python) -> ภาพ (Revideo) -> รวม + เร่ง 1.5x + เกรน + บีบไฟล์มือถือ
    python3 make_revideo_episode.py office                                   # EP1 งานด่วน
    python3 make_revideo_episode.py meeting episodes/ep02_meeting.py         # EP2 ประชุมแป๊บเดียว
    เพิ่ม --clip 0,3 เพื่อเรนเดอร์ทดสอบเฉพาะช่วง (ไม่มีเสียง)
    เพิ่ม --hq = ไฟล์คุณภาพสูง (ภาพ ~8 Mbps, เสียงสเตอริโอ 48 kHz) | --encode-only = ใช้ภาพที่เรนเดอร์ไว้แล้ว แค่รวมไฟล์ใหม่
ตอนใหม่: 1) episodes/<ชื่อ>.py มี SHOTS  2) revideo/src/scenes/<ชื่อ>.tsx เรียก makeEpisode  3) revideo/src/projects/<ชื่อ>.ts
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RV = os.path.join(HERE, "revideo")
HQ = "--hq" in sys.argv; ENC_ONLY = "--encode-only" in sys.argv
args = [a for a in sys.argv[1:] if a not in ("--clip", "--hq", "--encode-only")]; clip = None
if "--clip" in sys.argv: clip = sys.argv[sys.argv.index("--clip") + 1]; args.remove(clip)
name = args[0] if args else "office"; ep = args[1] if len(args) > 1 else None
env = {**os.environ, "DISABLE_TELEMETRY": "true"}
if not ENC_ONLY:
  subprocess.run(["python3", os.path.join(RV, "export_timeline.py")] + ([ep, name] if ep else []), check=True)
  subprocess.run(["npx", "tsx", "render.ts", name] + ([clip] if clip else []), cwd=RV, check=True, env=env)
if clip: print("clip ->", os.path.join(RV, "out", name + "_clip.mp4")); sys.exit()
sp = json.load(open(os.path.join(RV, "src", "timelines", name + ".json")))["speed"]
OUTN = {"office": "office_rush_revideo_9x16.mp4"}.get(name, f"{name}_revideo_9x16.mp4")
dst = os.path.join(HERE, "output", OUTN)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(RV, "out", name + ".mp4"), "-i", os.path.join(RV, "public", name + "_mix.wav"),
                "-filter_complex", f"[0:v]noise=alls={3 if HQ else 5}:allf=t,setpts=PTS/{sp},fps={60 if HQ else 30}[v];[1:a]atempo={sp},loudnorm=I=-15:TP=-1.5:LRA=9"
                + (",aresample=48000,pan=stereo|c0=c0|c1=c0[a]" if HQ else "[a]"),
                "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow"]
               + (["-crf", "17", "-maxrate", "10M", "-bufsize", "20M", "-profile:v", "high", "-tune", "animation"] if HQ else ["-crf", "24", "-maxrate", "6M", "-bufsize", "12M"])
               + ["-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k" if HQ else "192k"] + (["-ar", "48000"] if HQ else [])
               + ["-shortest", "-movflags", "+faststart", dst], check=True)
print("final ->", dst)
