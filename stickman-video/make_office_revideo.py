"""เรื่องออฟฟิศ EP1 ด้วย Revideo: Python ทำเสียง/จังหวะ -> Revideo วาดภาพ -> ffmpeg รวม + เร่ง 1.5x + บีบไฟล์มือถือ
ใช้:  python3 make_office_revideo.py            (ครั้งแรกให้ cd revideo && npm install ก่อน)
"""
import json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); RV = os.path.join(HERE, "revideo")
subprocess.run(["python3", os.path.join(RV, "export_timeline.py")], check=True)
subprocess.run(["npx", "tsx", "render.ts"], cwd=RV, check=True, env={**os.environ, "DISABLE_TELEMETRY": "true"})
sp = json.load(open(os.path.join(RV, "src", "timeline.json")))["speed"]
dst = os.path.join(HERE, "output", "office_rush_revideo_9x16.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(RV, "out", "office_visual.mp4"), "-i", os.path.join(RV, "public", "mix.wav"),
                "-filter_complex", f"[0:v]noise=alls=5:allf=t,setpts=PTS/{sp},fps=30[v];[1:a]atempo={sp},loudnorm=I=-15:TP=-1.5:LRA=9[a]",
                "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "24", "-maxrate", "6M", "-bufsize", "12M",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", dst], check=True)
print("final ->", dst)
