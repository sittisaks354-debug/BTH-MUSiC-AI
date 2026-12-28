// MOTION 3 — ชั้น "การแสดงธรรมชาติ" ซ้อนบน motion.js (ไม่แก้ motion.js / avatar.js เดิม) — ใช้เมื่อช็อตแรกมี v.v3
// ทุกฟังก์ชันคำนวณจาก "เวลา" อย่างเดียว (deterministic) เพราะเรนเดอร์แยก 3 ส่วนพร้อมกัน/กระโดดเวลาได้
//  1) gaze: คนฟังหันหัว(+เอว)ไปหาผู้พูด หลังผู้พูดเริ่ม 0.15-0.3 วิ (reaction delay) แล้วค่อยๆ หัน 0.35 วิ
//     ผู้พูดหันไปหาผู้ฟังตามช่อง "to" ในบท (ALL = กลางกลุ่ม, VIEWER/SELF = ไม่บังคับ)
//  2) idle: ถ่ายน้ำหนักซ้าย-ขวา + หายใจ (อก/ไหล่) ไม่มีท่าค้างนิ่งสนิท
//  3) listener: พยักหน้าเบาๆ ตามจังหวะเสียงผู้พูด, สะดุ้ง/เอนหนี เมื่อผู้พูด shock/panic/angry
//  4) anticipation + follow-through: ก่อนเปลี่ยนท่าย่อ/เอนสวนทางนิดหนึ่ง, หลังเปลี่ยนเลยไปเล็กน้อยแล้วกลับ (easeOutBack)
//  5) walk: ก้าวขาตาม "ระยะที่เดินจริง" (stride) -> เท้าไม่ไถล, หยุดเดินค่อยๆ วางขา 0.3 วิ
          // วัดจริง: เท้าที่แตะพื้นเลื่อนถอยหลังกี่หน่วยต่อ 1 รอบท่า (/tmp stride.js) -> ตัวเดินหน้าเท่านี้ = เท้าไม่ไถล
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const ease = k => { k = cl(k); return k * k * (3 - 2 * k); };
export const easeBack = k => { k = cl(k); const s = 1.6; return 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2); };
const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
const hash = s => { let h = 7; for (const c of s) h = (h * 31 + c.charCodeAt(0)) % 997; return h / 997; };

// ใครควรถูกมองโดย w ณ เวลา u (คืนชื่อตัวละคร / 'ALL' / null) + น้ำหนักการหัน k
function targetAt(w, u, lines, acts) {
  let cur = null, prev = null;
  for (let j = 0; j < lines.length; j++) {
    const L = lines[j], A = acts[j] || {}; const delay = L.spk === w ? 0 : .15 + .15 * hash(w + j);
    const tgt = L.spk === w ? (A.to && A.to !== 'VIEWER' && A.to !== 'SELF' ? A.to : null) : L.spk;
    if (u >= L.a + delay) { prev = cur; cur = {tgt, t0: L.a + delay}; }
  }
  return {cur, prev};
}
function yawTo(w, tgt, POS) {
  const me = POS[w]; if (!me || !tgt) return null;
  let tx, tz;
  if (tgt === 'ALL') { const o = Object.keys(POS).filter(k => k !== w && POS[k].vis); if (!o.length) return null;
    tx = o.reduce((s, k) => s + POS[k].x, 0) / o.length; tz = o.reduce((s, k) => s + POS[k].z, 0) / o.length; }
  else { const p = POS[tgt]; if (!p || !p.vis) return null; tx = p.x; tz = p.z; }
  if (Math.hypot(tx - me.x, tz - me.z) < .3) return null;
  return wrap(Math.atan2(tx - me.x, tz - me.z) - me.ry);
}
// หันหัว/เอวไปหาเป้า: คืน [yawหัว, yawเอว]
export function gaze(w, u, lines, acts, POS) {
  if (w === 'SHADE' || w === 'NARR') return [0, 0];
  const {cur, prev} = targetAt(w, u, lines, acts); if (!cur) return [0, 0];
  const y1 = yawTo(w, cur.tgt, POS) ?? 0, y0 = prev ? (yawTo(w, prev.tgt, POS) ?? 0) : 0;
  const y = y0 + wrap(y1 - y0) * ease((u - cur.t0) / .35);
  const head = cl(y, -.8, .8), waist = cl((Math.abs(y) - .55) * Math.sign(y) * .5, -.3, .3) * (Math.abs(y) > .55 ? 1 : 0);   // หันแค่ 3/4 (cheat to camera) ให้ยังเห็นหน้า
  return [head, waist];
}
// ชั้นการแสดงเสริม (บวกเพิ่มบนท่าจากคลัง)
export function layer(Q, o) {
  const {w, T, u, wi, moving, lines, acts, R15} = o; if (w === 'SHADE') return Q;
  const ph = wi * 1.37;
  if (!moving) {                                       // หายใจ + ถ่ายน้ำหนัก
    const br = Math.sin((T * .28 + ph) * Math.PI * 2), sw = Math.sin((T * .11 + ph) * Math.PI * 2);
    Q.side = (Q.side || 0) + .022 * sw; Q.ll = [Q.ll[0], Q.ll[1] + .03 * Math.max(0, sw)]; Q.rl = [Q.rl[0], Q.rl[1] - .03 * Math.max(0, -sw)];
    if (R15) Q.waist = [Q.waist[0] + .018 * br, Q.waist[1]];
    Q.la = [Q.la[0], Q.la[1] + .015 * br]; Q.ra = [Q.ra[0], Q.ra[1] + .015 * br];
    Q.hd = [Q.hd[0] - .012 * br, Q.hd[1], Q.hd[2] + .015 * sw];
  }
  lines.forEach((L, j) => {                             // ปฏิกิริยาคนฟัง
    if (L.spk === w || L.spk === 'NARR' || u < L.a) return;
    const A = acts[j] || {}, e = A.emo || 'calm', d = u - L.a;
    if (/shock|panic|angry/.test(e) && d < .9) {         // สะดุ้ง: เอนหนี + ไหล่ยก แล้วคืนตัว (follow-through)
      const k = d < .12 ? ease(d / .12) : 1 - ease((d - .12) / .78);
      Q.lean = (Q.lean || 0) - .09 * k; Q.la = [Q.la[0] - .12 * k, Q.la[1] + .1 * k]; Q.ra = [Q.ra[0] - .12 * k, Q.ra[1] + .1 * k];
    } else if (u <= L.b && /calm|happy|smug|suspicious|fear|sad/.test(e)) {   // พยักหน้า/รับฟัง เบาๆ
      const env = L.env && L.env.length ? L.env[Math.min(L.env.length - 1, Math.floor(d * 30))] : 0;
      Q.hd = [Q.hd[0] + .045 * env * Math.max(0, Math.sin(d * 2 * Math.PI * .8 + wi)), Q.hd[1], Q.hd[2]];
    }
  });
  return Q;
}
// เปลี่ยนท่าแบบมี anticipation (ก่อนเปลี่ยน 0.18 วิ) + follow-through (overshoot หลังเปลี่ยน 0.35 วิ)
export function segBlend(mix, Qa, Qb, dt) {
  if (dt < 0) { const k = ease((dt + .18) / .18); const Q = Object.assign({}, Qa);
    Q.lean = (Q.lean || 0) + .05 * k; Q.la = [Q.la[0] + .1 * k, Q.la[1]]; Q.ra = [Q.ra[0] + .1 * k, Q.ra[1]]; return Q; }
  return mix(Qa, Qb, easeBack(dt / .35));
}

// ท่าเดิน/วิ่งที่ถูกหลักชีวกล: ขาที่แตะพื้น (stance) เหยียดตรง และเท้าเลื่อนถอยหลัง "เป็นเส้นตรงตามเวลา" (z = s→-s)
// ส่วนขาที่ยก (swing) งอเข่าแล้วเหวี่ยงไปหน้า — ตัวเดินหน้า 4s ต่อรอบ = STRIDE -> เท้าที่แตะพื้นอยู่กับที่ในโลก (ไม่ไถล)
const LEG = 1.5;                                       // สะโพก -> ข้อเท้า (วัดจาก rig R15)
const GAIT = {walk: {s: .6, K: .9, ARM: .38, ELB: .3, LEAN: .05}, run: {s: .95, K: 1.6, ARM: .9, ELB: 1.4, LEAN: .22}};
export const STRIDE = {walk: 4 * GAIT.walk.s, run: 4 * GAIT.run.s};
function legAt(p, g) {                                  // p = เฟส 0..1 ของขาข้างนี้ (0-.5 แตะพื้น, .5-1 ยก)
  if (p < .5) { const z = g.s * (1 - 4 * p); return [-Math.asin(z / LEG), 0]; }
  const q = (p - .5) / .5, z = -g.s + 2 * g.s * ease(q); return [-Math.asin(z / LEG) - .25 * Math.sin(Math.PI * q), g.K * Math.sin(Math.PI * q)];
}
export function walkPose(ph, run = false) {
  const g = run ? GAIT.run : GAIT.walk, pL = ((ph % 1) + 1) % 1, pR = (pL + .5) % 1;
  const [l, lk] = legAt(pL, g), [r, rk] = legAt(pR, g), sw = Math.sin(pL * 2 * Math.PI);
  return {ll: [l, 0], rl: [r, 0], lk, rk, lf: -.3 * lk, rf: -.3 * rk, la: [g.ARM * sw, .08], ra: [-g.ARM * sw, .08], le: g.ELB, re: g.ELB,
    lean: g.LEAN, hd: [-g.LEAN * .5, 0, 0], waist: [0, .06 * sw], expr: run ? 'determined' : 'normal'};
}
