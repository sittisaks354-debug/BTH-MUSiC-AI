"""สร้าง lift3d/story_mv7.html จาก story_mv5.html (ไม่แก้ของเดิม): ฉาก/ชุด/ท่าใหม่จาก mv7world.js · จังหวะตามเพลงจริง (TL.bt) · คู่เต้นหมุนรอบกัน (ch.orb) · รูปปั้นหิน (ch.stone)
ชุดเสริม ch.wear · เนื้ออังกฤษไล่คำตามเสียงร้องจริง + แปลไทย (v.lyr2) · เครดิตเพลงบนจอ (v.cred) — รัน build_mv5_page.py ก่อน"""
from pathlib import Path
D = Path(__file__).resolve().parents[2] / 'lift3d'; s = (D / 'story_mv5.html').read_text()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
rep("import * as NY from './nyprops.js';", "import * as NY from './nyprops.js'; import * as W7 from './mv7world.js';")
rep("[...CLIPS, ...DANCES]", "[...CLIPS, ...DANCES, ...W7.MOVES]")
rep("['lobby', NY.lobby]]", "['lobby', NY.lobby], ...Object.entries(W7.SETS)]")
rep("// แสงต่อห้วงเวลา", "Object.assign(REFL, {ballroom: .34, chapel: 0, suburb: 0}); LIFE.ballroom = [[-5.2, 12.5, 7, 0]];\n// แสงต่อห้วงเวลา")
rep("const GLOW = v =>", "Object.assign(PT, {ballroom: [[-8, 9, 1], [7, 11, -3], [0, 11, 9], [0, 7, -5]], chapel: [[-7, 8, 3], [7, 8, 3], [0, 9, 9], [0, 8, -6]], suburb: [[-7, 8, 3], [7, 8, 3], [0, 9, 9], [0, 8, -6]]});\nconst GLOW = v =>")
rep("if (X) X3.dress(w, a);", "if (X) X3.dress(w, a); W7.costume(w, a);")
rep("  if (NY.has(k)) { NY.build(it, g);", "  if (W7.has(k)) { W7.build(it, g); g.position.set(...p); g.userData.s = it.s || 1; }\n  if (NY.has(k)) { NY.build(it, g);")
rep("  if (P.has(it.k)) P.anim(g, it, S);", "  if (W7.has(it.k)) { if (it.ry && !it.way) g.rotation.y = it.ry; W7.anim(g, it, S); }\n  if (P.has(it.k)) P.anim(g, it, S);")
rep("bp = ((T - ph + 10) % .5) / .5;", "bt = TL.bt || .5, bp = ((T - ph + 24 * bt) % bt) / bt;"); rep("beat: (T - ph) / .5,", "beat: (T - ph) / bt,")
rep("t = dance ? S.T + 2 - (TL.ph || 0) + (c.ph || 0) :", "t = dance ? (c.hold !== undefined && S.u >= c.hold ? S.s.start + c.hold - (TL.ph || 0) : S.T - (TL.ph || 0)) * .5 / (TL.bt || .5) + 2 + (c.ph || 0) :")
rep("if (wy) { h.position.x = wy.x; h.position.z = wy.z; }", "if (wy) { h.position.x = wy.x; h.position.z = wy.z; } let ory; if (c.orb) { const [ox, oz, r, p0, n] = c.orb, an = p0 + S.u / (TL.bt || .5) / n * Math.PI * 2; h.position.x = ox + r * Math.sin(an); h.position.z = oz + r * Math.cos(an); ory = an + Math.PI; }")
rep("(wy.go || c.ry === undefined) ? wy.ry : c.ry || 0,", "(wy.go || c.ry === undefined) ? wy.ry : ory !== undefined ? ory : c.ry || 0,")
i = s.index("    if (!!c.sil !== !!h.userData.sil)"); j = s.index("\n", i)
s = s[:i] + """    for (const q in a.userData.wear) { const on = (c.wear || []).includes(q); a.userData.wear[q].forEach(g => g.visible = on); }
    const md = c.sil ? 1 : c.stone !== undefined && S.u < c.stone ? 2 : 0; if (md !== (h.userData.sil || 0)) { h.userData.sil = md; h.traverse(o => { if (!o.isMesh) return; if (o.userData.m0) { o.material = o.userData.m0; o.userData.m0 = null; } if (md && !(md === 2 && o === a.userData.faceMesh)) { o.userData.m0 = o.material; o.material = md === 2 ? W7.STONE : o === a.userData.faceMesh ? NOMAT : SIL; } }); }""" + s[j:]
rep("function overlay(S) {", r"""// เนื้อ 2 ภาษา: [a, b, อังกฤษ, ไทย, [เวลาเริ่มแต่ละคำ], จบ]
function duo(l, S) {
  const [a, b, en, th, W0, e] = l; if (S.u < a || S.u > b) return; const pal = LCOL[S.md] || LCOL.day, ws = en.split(' '), FE = '"Inter Display","DejaVu Sans"'; x.font = `800 100px ${FE}`; const z = Math.min(92, 100 * 1000 / x.measureText(en).width), Y = 1500; x.save(); x.globalAlpha = cl((S.u - a) / .1) * cl((b - S.u) / .1); x.font = `800 ${z}px ${FE}`; x.textAlign = 'left'; x.lineJoin = 'round';
  const tw = x.measureText(en).width; let X = W / 2 - tw / 2, pre = ''; x.lineWidth = z * .3; x.strokeStyle = '#140a2c'; x.strokeText(en, X + 3, Y + 7); x.strokeText(en, X, Y);
  ws.forEach((w, i) => { const px = X + x.measureText(pre).width, ww = x.measureText(w).width, t0 = W0[i], t1 = Math.min(W0[i + 1] ?? e, t0 + .5), q = cl((S.u - t0) / Math.max(.08, t1 - t0)), hot = S.u >= t0 && S.u < (W0[i + 1] ?? e); x.save(); const k = hot ? 1 + .13 * Math.exp(-(S.u - t0) * 6) : 1; x.translate(px + ww / 2, Y - z * .3 - (hot ? 9 * Math.exp(-(S.u - t0) * 5) : 0)); x.scale(k, k); x.translate(-ww / 2, z * .3); if (hot) { x.lineWidth = z * .3; x.strokeText(w, 0, 0); } x.fillStyle = '#fff'; x.fillText(w, 0, 0); const g = x.createLinearGradient(0, -z * .8, 0, z * .1); g.addColorStop(0, pal[0]); g.addColorStop(1, pal[1]); x.beginPath(); x.rect(-8, -z * 1.3, (ww + 16) * q, z * 2); x.clip(); x.fillStyle = g; x.fillText(w, 0, 0); x.restore(); pre += w + ' '; });
  const zt = fit(th, 104, 960), k = back((S.u - a) / .28); x.translate(W / 2, Y + 128); x.scale(Math.max(.01, k), Math.max(.01, k)); x.font = `800 ${zt}px ${F}`; x.textAlign = 'center'; x.lineWidth = zt * .3; x.strokeStyle = '#140a2c'; x.strokeText(th, 3, 7); x.strokeText(th, 0, 0); x.fillStyle = '#fff'; x.fillText(th, 0, 0); x.restore();
}
function overlay(S) {""")
rep("  (v.txt || []).forEach(", "  (v.lyr2 || []).forEach(l => duo(l, S)); if (v.cred) { x.font = `700 34px ${F}`; x.textAlign = 'center'; x.lineJoin = 'round'; x.lineWidth = 9; x.strokeStyle = '#140a2c'; v.cred.forEach((q, i) => { x.strokeText(q, W / 2, 1745 + i * 44); x.fillStyle = 'rgba(255,255,255,.95)'; x.fillText(q, W / 2, 1745 + i * 44); }); }\n  (v.txt || []).forEach(")
(D / 'story_mv7.html').write_text(s); print('ok', len(s))
