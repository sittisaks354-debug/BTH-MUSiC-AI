"""ทดสอบ motion3 (REBUILD V3 ขั้น 3) บนบท/เสียง v2 เดิม — ไม่ใช่ตอนจริง ใช้วัดเท้าไถล/การมองผู้พูด/ท่าค้าง เทียบกับ v2
    python3 lift/make_lift.py motiontest_v3 episodes/motiontest_v3.py
    node lift3d/motion_check.js motiontest_v3 <t0> <t1>
"""
import copy, importlib.util, os
_sp = importlib.util.spec_from_file_location("m2", os.path.join(os.path.dirname(__file__), "midnight01v2.py"))
_m2 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m2)
setup, SPEED = _m2.setup, _m2.SPEED
SHOTS = copy.deepcopy(_m2.SHOTS)
SHOTS[0]["v"]["v3"] = True
