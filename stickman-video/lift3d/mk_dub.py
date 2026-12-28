"""สร้าง story_dub.html จาก story_mv8.html (ไม่แก้ไฟล์ MV): ของประกอบ dubworld + ปากขยับแยกคน (envs) + ภาพกล้องวงจรปิด (v.cctv)"""
import os; D = os.path.dirname(os.path.abspath(__file__)); s = open(D + "/story_mv8.html").read()
def r(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
r("import * as W8 from './mv8world.js';", "import * as W8 from './mv8world.js'; import * as DB from './dubworld.js';")
r("  if (W8.has(k)) {", "  if (DB.has(k)) { DB.build(it, g); g.position.set(...p); g.userData.s = it.s || 1; }\n  if (W8.has(k)) {")
r("W8.costume(w, a);", "W8.costume(w, a); DB.costume(w, a);")
r("if (c.sing && S.s.env) { const v = S.s.env[Math.min(S.s.env.length - 1, Math.floor(S.u * 30))] || 0;", "const EV = (S.s.envs || {})[w] || (c.sing ? S.s.env : null); if (EV) { const v = EV[Math.min(EV.length - 1, Math.floor(S.u * 30))] || 0;")
r("  (v.lyr || []).forEach(", """  if (v.cctv) { x.fillStyle = 'rgba(20,60,40,.28)'; x.fillRect(0, 0, W, H); x.fillStyle = 'rgba(0,0,0,.20)'; for (let y = 0; y < H; y += 8) x.fillRect(0, y, W, 3); x.fillStyle = 'rgba(200,255,220,.07)'; x.fillRect(0, (S.T * 420) % (H + 200) - 200, W, 160); x.strokeStyle = 'rgba(255,255,255,.75)'; x.lineWidth = 6; [[60, 250, 1, 1], [W - 60, 250, -1, 1], [60, 1330, 1, -1], [W - 60, 1330, -1, -1]].forEach(([X, Y, a, b]) => { x.beginPath(); x.moveTo(X + a * 110, Y); x.lineTo(X, Y); x.lineTo(X, Y + b * 110); x.stroke(); });
    x.font = `800 58px ${F}`; x.textAlign = 'left'; x.fillStyle = '#fff'; x.fillText('กล้อง 2', 100, 340); x.textAlign = 'right'; x.fillText(v.cctv, W - 100, 340); if (S.T % 1 < .6) { x.fillStyle = '#ff3040'; x.beginPath(); x.arc(118, 400, 17, 0, 7); x.fill(); } }
  (v.lyr || []).forEach(""")
r("const z = fit(s, sz, 960), w = x.measureText(s).width, X", "const z = fit(s, sz, 960); x.font = `800 ${z}px ${F}`; const w = x.measureText(s).width, X")   # จัดกลางหลังย่อ
r("const L = {hemi:", "{ const G = SET.lobby; G.userData.bulbs[0].parent.visible = false; G.children.forEach(o => { const p = o.position; if (p.z < -3 && p.z > -3.6 && Math.abs(p.x) < 3 && p.y < 1.1) o.visible = false; }); }   // ไม่เอาต้นไม้/ของขวัญปีใหม่\nconst L = {hemi:")
open(D + "/story_dub.html", "w").write(s); print("ok", len(s))
