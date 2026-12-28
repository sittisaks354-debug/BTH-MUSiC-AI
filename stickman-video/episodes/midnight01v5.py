"""EP.01 v5 = v4 ทุกอย่าง เปลี่ยนเฉพาะเสียงพากย์ให้สะอาด (ใช้ภาพ v4 เดิม)"""
import importlib.util, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
_s = importlib.util.spec_from_file_location("m1v4", os.path.join(H, "midnight01v4.py")); B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
import clean_voice
SPEED, SHOTS = B.SPEED, B.SHOTS
def setup(O): B.setup(O); clean_voice.install(O)
