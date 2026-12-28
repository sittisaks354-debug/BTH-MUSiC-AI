"""EP1 งานด่วน (Revideo) — ทางลัดของ make_revideo_episode.py office"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(HERE, "make_revideo_episode.py"), "office"] + sys.argv[1:], check=True)
