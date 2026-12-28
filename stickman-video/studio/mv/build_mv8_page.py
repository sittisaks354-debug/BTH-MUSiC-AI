"""สร้าง lift3d/story_mv8.html จาก story_mv7.html (ไม่แก้ของเดิม): โลก MV08/MV09 จาก mv8world.js · โหมดซอมบี้ (ch.zom) · ท่าเต้นเดินตามบีตจริงทีละบีต (TL.beats) สำหรับเพลงเล่นสดที่จังหวะไหล"""
from pathlib import Path
D = Path(__file__).resolve().parents[2] / 'lift3d'; s = (D / 'story_mv7.html').read_text()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
rep("import * as W7 from './mv7world.js';", "import * as W7 from './mv7world.js'; import * as W8 from './mv8world.js';")
rep("...W7.MOVES]", "...W7.MOVES, ...W8.MOVES]"); rep("...Object.entries(W7.SETS)]", "...Object.entries(W7.SETS), ...Object.entries(W8.SETS)]")
rep("Object.assign(REFL, {ballroom: .34,", "Object.assign(REFL, {grave: 0, home9: .1, home9n: .1, ballroom: .34,")
rep("Object.assign(PT, {ballroom:", "Object.assign(PT, {grave: [[-8, 8, 4], [8, 8, 4], [0, 10, 9], [0, 7, -9]], home9: [[-8, 9, 2], [8, 9, 2], [0, 11, 9], [0, 3, -4]], home9n: [[-8, 9, 2], [8, 9, 2], [0, 11, 9], [0, 3, -4]], ballroom:")
rep("W7.costume(w, a);", "W7.costume(w, a); W8.costume(w, a);")
rep("  if (W7.has(k)) { W7.build(it, g);", "  if (W8.has(k)) { W8.build(it, g); g.position.set(...p); g.userData.s = it.s || 1; }\n  if (W7.has(k)) { W7.build(it, g);")
rep("  if (W7.has(it.k)) { if (it.ry", "  if (W8.has(it.k)) { if (it.ry && !it.way) g.rotation.y = it.ry; W8.anim(g, it, S); }\n  if (W7.has(it.k)) { if (it.ry")
rep("function stateAt(T) {", "const BP = T => { const b = TL.beats; if (!b) return (T - (TL.ph || 0)) / (TL.bt || .5); let i = 0; while (i < b.length - 2 && b[i + 1] <= T) i++; return i + (T - b[i]) / (b[i + 1] - b[i]); };\nfunction stateAt(T) {")
rep("bp = ((T - ph + 24 * bt) % bt) / bt;", "bb = BP(T), bp = bb - Math.floor(bb);"); rep("beat: (T - ph) / bt,", "beat: bb,")
rep("S.s.start + c.hold - (TL.ph || 0) : S.T - (TL.ph || 0)) * .5 / (TL.bt || .5) + 2", "BP(S.s.start + c.hold) : S.beat) * .5 + 8")
rep("an = p0 + S.u / (TL.bt || .5) / n", "an = p0 + (S.beat - BP(S.s.start)) / n")
rep("S.u < c.stone ? 2 : 0;", "S.u < c.stone ? 2 : c.zom !== undefined && S.u >= c.zom ? 3 : 0;")
rep("if (md && !(md === 2 && o === a.userData.faceMesh))", "if (md && !(md >= 2 && o === a.userData.faceMesh))"); rep("o.material = md === 2 ? W7.STONE", "o.material = md === 3 ? W8.ZOMB(o.userData.m0) : md === 2 ? W7.STONE")
(D / 'story_mv8.html').write_text(s); print('ok', len(s))
