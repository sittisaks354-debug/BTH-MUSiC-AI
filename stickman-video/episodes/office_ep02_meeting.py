#!/usr/bin/env python3
"""มนุษย์เงินเดือน EP.2 — "ประชุมแป๊บเดียว" (ตัวอย่างไฟล์ตอนใหม่ ใช้ engine make_office_v3)

    python3 episodes/office_ep02_meeting.py --preview   # ภาพนิ่ง + contact sheet ตรวจงาน
    python3 episodes/office_ep02_meeting.py             # วิดีโอ -> output/office_ep02_meeting_9x16.mp4

ไฟล์ตอนใหม่ = SHOTS (บท+ลูกโป่ง+SFX) + ฉาก (ฟังก์ชันวาด) + SHOTCAM (มุมกล้อง) + IMPACT (เฟรมกระแทก) แล้วเรียก run()
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from make_office_v3 import *  # noqa: F401,F403  (character, office_bg, desk, POSES, sweat, bang, talking, ...)

SHOTS = [
    dict(name="m_call", min=3.6, lead=0.6, lines=[("BOSS", "ประชุมแป๊บเดียว ห้านาทีนะ!", "ประชุมแป๊บเดียว\n5 นาทีนะ!", (420, 330), (-1, 1))],
         sfx=[(0.1, "whoosh")]),
    dict(name="m_long", min=3.6, lines=[("NARR", "สามชั่วโมงต่อมา...", "3 ชั่วโมงต่อมา...", (540, 300), None)],
         sfx=[(0.2, "whoosh")]),
    dict(name="m_end", min=4.6, lines=[("BOSS", "เอาล่ะ เดี๋ยวพรุ่งนี้ประชุมต่อนะ!", "เอาล่ะ...\nพรุ่งนี้ประชุมต่อนะ!", (560, 320), (1, 1)),
                                       ("WORK", "ผม... ขอลาป่วยครับ", "ผม...\nขอลาป่วยครับ", (720, 700), (-1, 1))],
         sfx=[(1.0, "sting2")]),
    dict(name="outro", min=3.4, lines=[("NARR", "ใครเคยโดนประชุมแป๊บเดียวบ้าง? คอมเมนต์เลย!", None, None, None)], sfx=[(0.0, "pop")]),
]


def sc_call(ctx, t, S):
    office_bg(ctx, 0.0, t)
    character(ctx, 330, 1640, "boss", "point" if t > 0.5 else "stand", "happy", 1, 1.55, talking(S, "BOSS", t), t)
    character(ctx, 760, 1640, "work", "stand", "normal" if t < 1.2 else "deadpan", -1, 1.5, 0, t)


def sc_long(ctx, t, S):
    tod = smooth(seg(t, 0.3, S["D"] - 0.3))
    office_bg(ctx, tod, t)
    character(ctx, 330, 1640, "boss", "point" if int(t * 2) % 2 else "stand", "happy", 1, 1.55, 0.6 + 0.4 * math.sin(t * 13), t)
    character(ctx, 760, 1640, "work", "stand", "tired" if t < 1.5 else "dizzy", -1, 1.5, 0, t)
    sweat(ctx, 840, 870, 1.0, t)


def sc_end(ctx, t, S):
    office_bg(ctx, 1.0, t)
    character(ctx, 330, 1640, "boss", "arms_crossed", "grin", 1, 1.55, talking(S, "BOSS", t), t)
    fall = ease_out(seg(t, S["L"][1]["a"] - 0.4, S["L"][1]["a"]))
    character(ctx, 980, 1690, "work", "stand", "dizzy", -1, 1.3, talking(S, "WORK", t), t, rot=-88 * fall)


SHOTCAM = dict(
    m_call=[(0, 1.12, 540, 1150, 0, 0), ("a0", 1.7, 360, 1010, 0, 1), ("b0", 1.75, 360, 1010, 0, 0), ("b0+0.1", 1.8, 740, 1010, -5, 1), (1, 1.9, 740, 1010, -5, 0)],
    m_long=[(0, 1.15, 540, 1120, 0, 0), (1, 1.3, 560, 1100, 0, 0)],
    m_end=[(0, 1.15, 540, 1150, 0, 0), ("a0", 1.7, 360, 1010, 0, 1), ("b0", 1.75, 360, 1010, 0, 0), ("a1-0.4", 1.15, 640, 1350, 0, 1), (1, 1.3, 640, 1450, 6, 0)],
)

if __name__ == "__main__":
    run("office_ep02_meeting_9x16.mp4", SHOTS=SHOTS,
        SCENES=dict(m_call=sc_call, m_long=sc_long, m_end=sc_end),
        SHOTCAM=SHOTCAM, IMPACT=dict(m_end=[]))
