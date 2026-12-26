// AI MOTION & ACTING DIRECTOR — คลังท่าทาง/การแสดงของตัวบล็อก (ใช้ avatar.js เดิม ไม่แก้ไฟล์เดิม)
// Rig R6 = avatar() เดิม (หัว ลำตัว แขน 2 ขา 2) · Rig R15 = avatar() + ข้อศอก ข้อมือ เอว เข่า ข้อเท้า (สร้างเพิ่มที่นี่)
// หน่วย: เท้าแตะพื้น y=0 · ตัวละครหันหน้า +z · มุมเป็นเรเดียน · pitch ติดลบ = แขน/ขาไปข้างหน้า
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {CAST, avatar, setFace} from './avatar.js';

// ---------------- Rig ----------------
const ELBOW = -.8, WRIST = -1.52, KNEE = -.85, ANKLE = -1.5;
function splitLimb(G, cut, cut2, jointMat) {
  const j = new THREE.Group(); j.position.y = cut; G.add(j);
  const e = new THREE.Group(); e.position.y = cut2 - cut; j.add(e);
  for (const c of [...G.children]) {
    if (c === j || !c.isMesh) continue;
    const h = c.geometry.parameters && c.geometry.parameters.height ? c.geometry.parameters.height * c.scale.y : 0;
    const top = c.position.y + h / 2, bot = c.position.y - h / 2;
    if (h > 1.2 && top > cut && bot < cut) {                  // ชิ้นยาว (แขนเสื้อ/ขากางเกง/แถบ) -> ตัดเป็นท่อนบน + ท่อนล่าง
      const lo = c.clone(); const k = c.scale.y / h;
      c.scale.y = k * (top - cut); c.position.y = (top + cut) / 2;
      lo.scale.y = k * (cut - bot); lo.position.y = (cut + bot) / 2 - cut; j.add(lo);
    } else if (c.position.y < cut2) { G.remove(c); c.position.y -= cut2; e.add(c); }
    else if (c.position.y < cut) { G.remove(c); c.position.y -= cut; j.add(c); }
  }
  const pad = new THREE.Mesh(new RoundedBoxGeometry(.9, .5, .9, 2, .2), jointMat); pad.castShadow = true; j.add(pad);   // ข้อต่อกันช่องโหว่ตอนงอ
  return [j, e];
}
export function rig(who, o = {}) {
  const a = avatar(who, Object.assign({pose: 'stand'}, o)); const u = a.userData; u.rig = o.rig || 'R6';
  if (u.rig === 'R15') {
    const upper = new THREE.Group(); upper.position.y = 2; u.body.add(upper);           // เอว (UpperTorso/LowerTorso pivot)
    for (const c of [...u.body.children]) if (c !== upper && !u.legs.includes(c)) { u.body.remove(c); c.position.y -= 2; upper.add(c); }
    u.upper = upper;
    u.elbows = []; u.hands = []; u.knees = []; u.feet = [];
    u.arms.forEach(A => { const [j, e] = splitLimb(A, ELBOW, WRIST, A.children.find(c => c.isMesh).material); u.elbows.push(j); u.hands.push(e); });
    u.legs.forEach(L => { const [j, e] = splitLimb(L, KNEE, ANKLE, L.children.find(c => c.isMesh).material); u.knees.push(j); u.feet.push(e); });
  } else {
    u.hands = u.arms.map(A => { const h = new THREE.Object3D(); h.position.y = -1.8; A.add(h); return h; });
  }
  return a;
}

// ---------------- Pose ----------------
export const BASE = {la: [0, .06], ra: [0, .06], ll: [0, 0], rl: [0, 0], le: 0, re: 0, lk: 0, rk: 0, lf: 0, rf: 0, waist: [0, 0], hd: [0, 0, 0],
  lean: 0, twist: 0, side: 0, air: 0, x: 0, z: 0, ry: 0, y: 0, expr: 'normal', talk: 0, ground: true};
const P = o => Object.assign({}, BASE, o);
const lerp = (a, b, k) => a + (b - a) * k, ease = k => k * k * (3 - 2 * k);
export function mix(A, B, k) {
  const o = {};
  for (const key in BASE) { const a = A[key] ?? BASE[key], b = B[key] ?? BASE[key];
    o[key] = Array.isArray(a) ? a.map((v, i) => lerp(v, b[i], k)) : typeof a === 'number' ? lerp(a, b, k) : (k < .5 ? a : b); }
  return o;
}
// คีย์เฟรม: [[เวลา, ท่า], ...] เชื่อมด้วย ease-in-out ให้ไม่กระตุก
const KF = list => t => { if (t <= list[0][0]) return P(list[0][1]);
  for (let i = 1; i < list.length; i++) if (t <= list[i][0]) { const [t0, A] = list[i - 1], [t1, B] = list[i]; return mix(P(A), P(B), ease((t - t0) / (t1 - t0))); }
  return P(list[list.length - 1][1]); };
const S = (t, f, ph = 0) => Math.sin((t * f + ph) * Math.PI * 2);

export function apply(a, Q, extra = 0) {
  const u = a.userData, R15 = u.rig === 'R15';
  u.legs.forEach((L, i) => { const p = i ? Q.rl : Q.ll; L.rotation.set(p[0], 0, p[1]); });
  u.arms.forEach((A, i) => { const s = i ? 1 : -1, p = i ? Q.ra : Q.la; A.rotation.set(p[0], 0, s * p[1]); });
  if (R15) {
    u.elbows[0].rotation.x = -Q.le; u.elbows[1].rotation.x = -Q.re;
    u.knees[0].rotation.x = Q.lk; u.knees[1].rotation.x = Q.rk;
    u.feet[0].rotation.x = Q.lf; u.feet[1].rotation.x = Q.rf;
    u.upper.rotation.set(Q.waist[0], Q.waist[1], 0);
  }
  u.head.rotation.set(...Q.hd);
  u.body.rotation.set(Q.lean, Q.twist, Q.side);
  a.position.set(Q.x, 0, Q.z); a.rotation.y = Q.ry;
  if (Q.ground) { a.updateMatrixWorld(true); const b = new THREE.Box3().setFromObject(a); a.position.y = -b.min.y + Q.air; }  // ไม่ลอย ไม่จมพื้น
  else a.position.y = Q.y + Q.air;
  setFace(a, Q.expr, Q.talk ? 1 + ((extra * 7 | 0) % 2) : 0, 0);
}
export function handPos(a, i) { a.updateMatrixWorld(true); return a.userData.hands[i].getWorldPosition(new THREE.Vector3()); }

// ---------------- คลังท่า ----------------
// แต่ละท่า: id, en, th, cat, dur, loop, f(t, rig) -> ท่า (หรือ {A,B} สำหรับท่าคู่), key = เวลาของภาพ Pose Reference
// m = [ท่าเริ่ม, ท่าจบ, ตำแหน่งตัว, หัว, ตา, แขน, มือ, ขา, อารมณ์, ความเร็ว, มุมกล้อง, ทรานสิชัน]
const R6 = (rig, r15, r6) => rig === 'R15' ? r15 : Object.assign({}, r15, r6);
const CROSS = r => r === 'R15' ? {la: [-.45, -.38], ra: [-.4, -.38], le: 1.75, re: 1.65} : {la: [-1.45, -.82], ra: [-1.4, -.82]};
const walkCyc = (t, f, amp, arm, lean, knee, elb, spd, rig, expr = 'normal') => {
  const s = S(t, f), c = S(t, f, .25);
  return P({ll: [-amp * s, 0], rl: [amp * s, 0], la: [arm * s, .08], ra: [-arm * s, .08], le: elb, re: elb,
    lk: knee * Math.max(0, c), rk: knee * Math.max(0, -c), lean, air: .06 * Math.abs(c) * amp, z: spd * t, hd: [-lean * .4, 0, 0], expr});
};
export const CLIPS = [
// ===== BODY ANIMATION =====
{id: 'idle', en: 'Idle', th: 'ยืนหายใจ', cat: 'body', dur: 3, loop: 1, key: .8, f: t => P({la: [0, .07 + .02 * S(t, .33)], ra: [0, .07 + .02 * S(t, .33)], hd: [.02 * S(t, .33), .04 * S(t, .17), 0], lean: .01 * S(t, .33), le: .1, re: .1}),
 m: ['ยืนตรง', 'ยืนตรง (วนได้)', 'ยืนกับที่ น้ำหนักกลาง', 'ตรง โยกเบา ±0.04', 'มองตรง กะพริบทุก 3.6 วิ', 'ห้อยข้างตัว แกว่งตามลมหายใจ', 'ผ่อนคลาย', 'ตรง ขนานกัน', 'normal', 'นิ่ง', 'Medium / Eye level', 'blend 0.4 วิ']},
{id: 'walk', en: 'Walking', th: 'เดิน', cat: 'body', dur: 2, loop: 1, key: .25, f: (t, r) => walkCyc(t, 1, .5, .4, .04, .6, .25, 2.4, r),
 m: ['ยืนตรง', 'ก้าวเท้าซ้ายหน้า (วน)', 'เคลื่อนไปข้างหน้า 2.4 หน่วย/วิ', 'ตรง ขยับตามจังหวะ', 'มองทางข้างหน้า', 'แกว่งสลับกับขา 0.4 rad', 'กำหลวม', 'ก้าวสลับ 0.5 rad (R15 งอเข่าตอนยก)', 'normal', 'ปกติ 1 ก้าว/0.5 วิ', 'Side tracking / Front 3/4', 'blend 0.3 วิ จาก idle']},
{id: 'run', en: 'Running', th: 'วิ่ง', cat: 'body', dur: 1.2, loop: 1, key: .15, f: (t, r) => walkCyc(t, 1.7, .9, 1.0, .25, 1.3, 1.4, 6, r, 'determined'),
 m: ['ยืน/เดิน', 'วิ่ง (วน)', 'โน้มตัวไปหน้า 0.25', 'ก้มเล็กน้อย', 'มองไกลข้างหน้า', 'แกว่งแรง 1.0 rad (R15 งอศอก 80°)', 'กำ', 'ก้าวยาว 0.9 rad (R15 ยกเข่าสูง)', 'determined', 'เร็ว 6 หน่วย/วิ', 'Tracking side / Low angle', 'blend 0.25 วิ']},
{id: 'sprint', en: 'Sprinting', th: 'วิ่งสุดแรง', cat: 'body', dur: .9, loop: 1, key: .12, f: (t, r) => walkCyc(t, 2.2, 1.2, 1.3, .45, 1.7, 1.6, 10, r, 'scared'),
 m: ['วิ่ง', 'วิ่งสุดแรง (วน)', 'โน้มตัวมาก 0.45', 'ก้มต่ำ หน้าไปหน้า', 'ตาเบิก มองหน้า', 'แกว่งสุด 1.3 rad', 'มือแบนตัดลม', 'ก้าวสุด 1.2 rad', 'scared', 'เร็วมาก 10 หน่วย/วิ', 'Low tracking / Handheld', 'cut หรือ blend 0.2 วิ']},
{id: 'jump', en: 'Jumping', th: 'กระโดด', cat: 'body', dur: 1.3, loop: 0, key: .6, f: (t, r) => KF([[0, {}], [.25, R6(r, {lk: 1.2, rk: 1.2, ll: [-.6, 0], rl: [-.6, 0], la: [.7, .1], ra: [.7, .1], waist: [.35, 0]}, {lean: .2, la: [.7, .1], ra: [.7, .1]})],
  [.45, {la: [-.4, 2.6], ra: [-.4, 2.6], air: 1.2, ll: [-.3, 0], rl: [.2, 0], expr: 'happy'}], [.65, {la: [-.3, 2.5], ra: [-.3, 2.5], air: 1.6, ll: [-.6, 0], rl: [.35, 0], lk: .9, expr: 'happy'}],
  [.95, R6(r, {lk: .9, rk: .9, ll: [-.5, 0], rl: [-.5, 0], la: [-.6, .5], ra: [-.6, .5], waist: [.25, 0]}, {lean: .15})], [1.3, {}]])(t),
 m: ['ยืน', 'ยืน', 'ย่อ → ลอย 1.6 หน่วย → ลงพื้น', 'เงยตอนลอย', 'มองจุดลงพื้น', 'เหวี่ยงหลัง → ชูขึ้น → กางรับตัว', 'แบมือ', 'ย่อ (R15 งอเข่า) → พับขา → ย่อรับแรง', 'happy', 'เร็ว 1.3 วิ', 'Low angle / Slow motion ได้', 'cut ที่จุดสูงสุด หรือ blend']},
{id: 'crouch', en: 'Crouching', th: 'ย่อตัว/หมอบ', cat: 'body', dur: 1.2, loop: 0, key: 1.1, f: (t, r) => KF([[0, {}], [.6, R6(r, {ll: [-1.2, -.12], rl: [-1.2, .12], lk: 2.1, rk: 2.1, waist: [.45, 0], la: [-.6, .15], ra: [-.6, .15], le: .7, re: .7, hd: [-.2, 0, 0], expr: 'scared'},
  {ll: [-.9, -.25], rl: [-.9, .25], lean: .35, hd: [-.25, 0, 0]})], [1.2, R6(r, {ll: [-1.2, -.12], rl: [-1.2, .12], lk: 2.1, rk: 2.1, waist: [.45, .1], la: [-.6, .15], ra: [-.6, .15], le: .7, re: .7, hd: [-.2, .3, 0], expr: 'scared'}, {ll: [-.9, -.25], rl: [-.9, .25], lean: .35, hd: [-.25, .3, 0]})]])(t),
 m: ['ยืน', 'หมอบนิ่ง', 'ตัวต่ำลง ~40%', 'เงยมอง แล้วหันขวา', 'เหลือบมองรอบ', 'ยื่นหน้าเพื่อทรงตัว', 'แบมือแตะเข่า', 'R15 งอเข่า 120° · R6 กางขาไปหน้า (ไม่มีเข่า)', 'scared', 'ช้า 0.6 วิ', 'Eye level ต่ำ / Over shoulder', 'blend 0.4 วิ']},
{id: 'sit', en: 'Sitting', th: 'นั่งเก้าอี้', cat: 'body', dur: 1.2, loop: 0, key: 1.15, prop: 'chair', f: (t, r) => KF([[0, {ground: false}], [.5, {ground: false, lean: .15, la: [-.4, .1], ra: [-.4, .1], y: -.3}],
  [1.2, R6(r, {ground: false, y: -.8, ll: [-1.57, -.05], rl: [-1.57, .05], lk: 1.57, rk: 1.57, la: [-.55, .05], ra: [-.55, .05], le: .9, re: .9, expr: 'smile'}, {})]])(t),
 m: ['ยืนหน้าเก้าอี้', 'นั่ง', 'สะโพกบนเบาะ สูง 1.2', 'ตรง', 'มองตรง', 'วางบนตัก', 'วางบนต้นขา', 'R15 ต้นขาขนานพื้น เข่า 90° เท้าแตะพื้น · R6 ขายื่นตรง เท้าลอย (ลักษณะของ R6)', 'smile', 'ช้า 1.2 วิ', 'Medium side / Front', 'blend 0.5 วิ']},
{id: 'standup', en: 'Standing', th: 'ลุกขึ้นยืน', cat: 'body', dur: 1.2, loop: 0, key: .6, prop: 'chair', f: (t, r) => KF([[0, R6(r, {ground: false, y: -.8, ll: [-1.57, 0], rl: [-1.57, 0], lk: 1.57, rk: 1.57, la: [-.55, .05], ra: [-.55, .05], le: .9, re: .9}, {})],
  [.5, R6(r, {ground: false, y: -.45, ll: [-.9, 0], rl: [-.9, 0], lk: 1.1, rk: 1.1, waist: [.5, 0], la: [-.3, .1], ra: [-.3, .1]}, {lean: .35})], [1.2, {ground: false, y: 0}]])(t),
 m: ['นั่ง', 'ยืนตรง', 'ดันตัวขึ้นจากเก้าอี้', 'ก้มตอนดันตัว แล้วตั้งตรง', 'มองหน้า', 'ดันจากตัก', 'ยันต้นขา', 'เหยียดเข่าจาก 90° เป็น 0°', 'normal', 'ปกติ 1.2 วิ', 'Medium side', 'blend 0.3 วิ']},
{id: 'turn', en: 'Turning', th: 'หันหลัง/หมุนตัว', cat: 'body', dur: 1.2, loop: 0, key: .55, f: t => KF([[0, {}], [.3, {hd: [0, .5, 0], ll: [0, -.05], expr: 'doubt'}], [.9, {ry: Math.PI * .9, hd: [0, .15, 0], ll: [-.25, 0], rl: [.1, 0], expr: 'doubt'}], [1.2, {ry: Math.PI, expr: 'doubt'}]])(t),
 m: ['หันหน้ากล้อง', 'หันหลังให้กล้อง', 'หมุน 180° กับที่', 'หัวนำ 0.5 rad ก่อนตัว', 'มองไปทางที่จะหัน', 'ตามตัว', 'ผ่อน', 'ก้าวหมุน 2 จังหวะ', 'doubt', 'ปกติ 1.2 วิ', 'Front medium', 'blend 0.3 วิ']},
{id: 'fall', en: 'Falling', th: 'ตกจากที่สูง', cat: 'body', dur: 1.6, loop: 0, key: .45, f: (t, r) => KF([[0, {air: 4, la: [-.5, 2.4], ra: [-.5, 2.4], expr: 'shock'}], [.35, {air: 3, la: [-.9, 1.6], ra: [.4, 2.8], ll: [-.6, 0], rl: [.4, 0], lk: .8, hd: [-.25, 0, .2], expr: 'shock'}],
  [.7, {air: 1.2, la: [.3, 2.6], ra: [-1, 1.4], ll: [.3, 0], rl: [-.6, 0], rk: .9, expr: 'shock'}], [.95, R6(r, {air: 0, ll: [-.7, -.2], rl: [-.7, .2], lk: 1.4, rk: 1.4, waist: [.4, 0], la: [-.5, .7], ra: [-.5, .7], expr: 'dizzy'}, {lean: .3, ll: [-.5, -.3], rl: [-.5, .3]})],
  [1.6, {expr: 'dizzy', hd: [0, 0, .15]}]])(t),
 m: ['ลอยกลางอากาศ', 'ยืนมึน', 'ตกจากสูง 4 หน่วย ลงพื้น', 'สะบัดไปมา', 'ตาเบิก → มึน', 'ตะกุยอากาศสลับ', 'กางนิ้ว', 'ถีบสลับ → ย่อรับแรง', 'shock → dizzy', 'เร็ว (แรงโน้มถ่วง)', 'Low angle / Top down', 'cut + shake ตอนลงพื้น']},
{id: 'crawl', en: 'Crawling', th: 'คลาน', cat: 'body', dur: 2.4, loop: 1, key: .3, f: (t, r) => { const s = S(t, .8); return R6(r, {lean: 1.35, la: [-1.35 + .35 * s, .1], ra: [-1.35 - .35 * s, .1], ll: [-1.15 - .3 * s, -.05], rl: [-1.15 + .3 * s, .05], lk: 1.5, rk: 1.5, hd: [-1.1, 0, 0], z: .8 * t, expr: 'scared'},
  {la: [-1.35 + .35 * s, .1], ra: [-1.35 - .35 * s, .1], ll: [-.15 * s, -.08], rl: [.15 * s, .08], hd: [-1.0, 0, 0]}); },
 m: ['หมอบ', 'คลาน (วน)', 'ลำตัวขนานพื้น เคลื่อน 0.8 หน่วย/วิ', 'เงยหน้ามองไปข้างหน้า', 'มองหน้า', 'ยันพื้นสลับ', 'วางราบกับพื้น', 'R15 คุกเข่าสลับ · R6 ลากขาตรง (ท่าคลานแบบ R6)', 'scared', 'ช้า', 'Low angle front / Side', 'blend 0.5 วิ ผ่าน crouch']},
{id: 'climb', en: 'Climbing', th: 'ปีนบันได', cat: 'body', dur: 2.4, loop: 1, key: .35, prop: 'ladder', f: (t, r) => { const s = S(t, .83), c = Math.max(0, s), d = Math.max(0, -s);
  return P({ground: false, y: .75 * t, la: [-2.7 - .3 * s, .05], ra: [-2.7 + .3 * s, .05], le: .9 * d, re: .9 * c, ll: [-.9 * c, 0], rl: [-.9 * d, 0], lk: 1.4 * c, rk: 1.4 * d, hd: [-.35, 0, 0], expr: 'determined'}); },
 m: ['ยืนหน้าบันได', 'ปีน (วน)', 'ขึ้น 0.75 หน่วย/วิ ชิดบันได', 'เงยมองขั้นถัดไป', 'มองขึ้น', 'เอื้อมจับขั้นสลับ', 'จับขั้นบันได', 'ยกเข่าเหยียบขั้นสลับ (R6 ยกขาตรง)', 'determined', 'ช้า', 'Low angle / Back', 'blend 0.4 วิ']},
{id: 'wave', en: 'Waving', th: 'โบกมือ', cat: 'body', dur: 1.6, loop: 1, key: .2, f: (t, r) => P({ra: [-.2, r === 'R15' ? 2.55 : 2.55 + .25 * S(t, 1.25)], re: .45 + .45 * S(t, 1.25), hd: [0, -.1, .1], la: [0, .08], expr: 'happy', talk: 1}),
 m: ['ยืน', 'ยืน', 'กับที่', 'เอียง 0.1 ไปทางมือ', 'มองคนที่ทัก', 'ยกแขนขวาเหนือหัว', 'R15 โบกปลายแขนจากศอก · R6 โบกทั้งแขน', 'ตรง', 'happy', 'ปกติ 1.25 ครั้ง/วิ', 'Medium front', 'blend 0.3 วิ']},
{id: 'point', en: 'Pointing', th: 'ชี้นิ้ว', cat: 'body', dur: 1.2, loop: 0, key: 1.1, f: t => KF([[0, {}], [.35, {ra: [-1.6, .2], hd: [0, -.2, 0], lean: .05, expr: 'surprised'}], [1.2, {ra: [-1.55, .12], hd: [0, -.25, 0], lean: .05, expr: 'determined', talk: 1}]])(t),
 m: ['ยืน', 'ชี้ค้าง', 'โน้มไปทางที่ชี้เล็กน้อย', 'หันตามนิ้ว', 'มองปลายนิ้ว', 'เหยียดแขนขวาตรงไปหน้า', 'ชี้นิ้วเดียว', 'ตรง ถ่ายน้ำหนักไปหน้า', 'surprised → determined', 'เร็ว 0.35 วิ', 'Over shoulder ตามทิศชี้', 'cut ไปสิ่งที่ถูกชี้']},
{id: 'gesture', en: 'Hand Gestures', th: 'ท่ามือประกอบการพูด', cat: 'body', dur: 2.4, loop: 1, key: .5, f: t => P({la: [-.6 - .2 * S(t, .8), .3], ra: [-.7 + .2 * S(t, .8), .3], le: .9 + .2 * S(t, .8, .3), re: .9 - .2 * S(t, .8, .3), hd: [0, .08 * S(t, .4), .05 * S(t, .8)], talk: 1, expr: 'smile'}),
 m: ['ยืน', 'ยืน', 'กับที่', 'พยักตามจังหวะพูด', 'มองผู้ฟัง', 'ยกหน้าท้องสลับขึ้นลง', 'แบมือหงาย (R15 ข้อศอกงอ)', 'ตรง', 'smile', 'ปกติตามเสียง', 'Medium / Two shot', 'ตามบทพูด']},
{id: 'head', en: 'Head Movement', th: 'พยักหน้า/ส่ายหน้า', cat: 'body', dur: 2.4, loop: 0, key: .3, f: t => P({hd: t < 1.1 ? [.25 * Math.max(0, S(t, 1.8)), 0, 0] : [0, .35 * S(t - 1.1, 1.6), 0], expr: t < 1.1 ? 'smile' : 'doubt'}),
 m: ['ยืน', 'ยืน', 'กับที่', 'พยัก 2 ครั้ง → ส่าย 2 ครั้ง', 'ตามหัว', 'นิ่ง', 'ผ่อน', 'ตรง', 'smile → doubt', 'ปกติ', 'Close up', 'cut']},
{id: 'look', en: 'Looking Around', th: 'มองรอบตัว', cat: 'body', dur: 3, loop: 0, key: .9, f: t => KF([[0, {}], [.8, {hd: [-.05, .75, 0], twist: .15, expr: 'scared'}], [1.7, {hd: [-.05, -.75, 0], twist: -.15, expr: 'scared'}], [2.4, {hd: [-.35, 0, 0], expr: 'doubt'}], [3, {hd: [0, 0, 0], expr: 'doubt'}]])(t),
 m: ['ยืน', 'ยืน', 'กับที่ บิดตัวตามหัว', 'ซ้าย → ขวา → เงย', 'กวาดตาตามหัว', 'ชิดตัว', 'กำ', 'ตรง', 'scared → doubt', 'ช้า', 'Close up / POV', 'cut ไปสิ่งที่เห็น']},
// ===== EMOTIONAL ACTING =====
{id: 'happy', en: 'Happy', th: 'ดีใจ', cat: 'emotion', dur: 2, loop: 1, key: .25, f: t => P({air: .25 * Math.max(0, S(t, 1.5)), la: [-.3, .5], ra: [-.3, .5], le: .5, re: .5, hd: [-.08, 0, .1 * S(t, .75)], expr: 'happy'}),
 m: ['ยืน', 'ยืน', 'เด้งกับที่', 'เงย โยกซ้ายขวา', 'ตาโค้ง ^^', 'กางออกเล็กน้อย', 'แบมือ', 'เด้งปลายเท้า', 'happy', 'ปกติ', 'Medium', 'blend 0.3 วิ']},
{id: 'sad', en: 'Sad', th: 'เศร้า', cat: 'emotion', dur: 3, loop: 1, key: 1, f: t => P({lean: .1, hd: [.38, .05 * S(t, .3), 0], la: [.05, -.02], ra: [.05, -.02], le: .15, re: .15, twist: .03 * S(t, .3), expr: 'sad'}),
 m: ['ยืน', 'ยืน', 'ไหล่ตก หลังค่อม', 'ก้ม 0.38', 'มองพื้น', 'ห้อยชิดตัว', 'ปล่อยหลวม', 'ตรง น้ำหนักหลัง', 'sad', 'ช้ามาก', 'High angle', 'blend 0.6 วิ']},
{id: 'angry', en: 'Angry', th: 'โกรธ', cat: 'emotion', dur: 2, loop: 1, key: .55, f: (t, r) => P({la: [.1, .3], ra: [.1, .3], le: 1.0, re: 1.0, lean: .12, hd: [.08, 0, 0], ll: [t % 1 < .2 ? -.4 : 0, -.06], lk: t % 1 < .2 ? .6 : 0, side: .02 * S(t, 6), expr: 'angry', talk: 1}),
 m: ['ยืน', 'ยืน', 'โน้มเข้าหาคู่กรณี', 'ก้มคางลง จ้อง', 'จ้องเขม็ง', 'กางศอก (R15 งอ 60°)', 'กำหมัด', 'กระทืบเท้าซ้ายทุก 1 วิ', 'angry', 'เร็ว สั่น', 'Low angle', 'cut']},
{id: 'scared', en: 'Scared', th: 'กลัว', cat: 'emotion', dur: 2, loop: 1, key: .5, f: (t, r) => R6(r, {la: [-1.5, -.45], ra: [-1.5, -.45], le: 1.7, re: 1.7, lk: .45, rk: .45, ll: [-.25, -.05], rl: [-.25, .05], waist: [.15, 0], hd: [.15, 0, 0], side: .025 * S(t, 9), expr: 'scared'},
  {la: [-2.0, -.35], ra: [-2.0, -.35], lean: .08, side: .025 * S(t, 9), hd: [.15, 0, 0]}),
 m: ['ยืน', 'ยืนตัวสั่น', 'ห่อตัว ย่อเล็กน้อย', 'ก้มหลบ', 'ตาโต ม่านตาเล็ก', 'ยกแขนบังหน้า', 'กำแน่น', 'งอเข่า (R15) ตัวสั่น', 'scared', 'สั่นเร็ว 9 Hz', 'High angle / Close up', 'blend 0.2 วิ']},
{id: 'shocked', en: 'Shocked', th: 'ตกใจ', cat: 'emotion', dur: 1.4, loop: 0, key: .3, f: t => KF([[0, {}], [.15, {la: [-.8, 2.3], ra: [-.8, 2.3], air: .45, z: -.4, lean: -.15, hd: [-.15, 0, 0], expr: 'shock'}], [.5, {la: [-.7, 2.2], ra: [-.7, 2.2], z: -.5, lean: -.1, expr: 'shock'}], [1.4, {la: [-.5, .9], ra: [-.5, .9], z: -.5, expr: 'shock'}]])(t),
 m: ['ยืน', 'ค้างตกใจ', 'สะดุ้งถอยหลัง 0.5 หน่วย', 'เงยหงาย', 'ตาเบิกสุด', 'ชูขึ้นทันที', 'กางนิ้ว', 'กระโดดถอย', 'shock', 'ทันที 0.15 วิ', 'Snap zoom close up', 'cut + SFX']},
{id: 'nervous', en: 'Nervous', th: 'ประหม่า', cat: 'emotion', dur: 2.4, loop: 1, key: .7, f: t => P({la: [-.55, -.4], ra: [-.55, -.4], le: .9, re: .9, side: .04 * S(t, .8), hd: [.1, .22 * Math.sign(S(t, 1.25)), 0], ll: [0, -.02], rl: [0, .02], expr: 'scared'}),
 m: ['ยืน', 'ยืน', 'ถ่ายน้ำหนักซ้ายขวา', 'สะบัดมองซ้ายขวาเร็ว', 'ตาไม่นิ่ง', 'มือประสานหน้าท้อง', 'บีบนิ้ว', 'ชิดกัน', 'scared (+เหงื่อ)', 'กระตุกเร็ว', 'Medium close up', 'blend 0.3 วิ']},
{id: 'confused', en: 'Confused', th: 'งง', cat: 'emotion', dur: 2, loop: 0, key: 1.2, f: (t, r) => KF([[0, {}], [.6, R6(r, {ra: [-2.3, -.35], re: 1.6, la: [-.3, -.3], hd: [0, 0, -.2], expr: 'doubt'}, {ra: [-2.4, -.4]})], [1.4, {la: [-.4, .7], ra: [-.4, .7], hd: [0, 0, .2], expr: 'doubt'}], [2, {la: [-.4, .7], ra: [-.4, .7], hd: [0, 0, .2], expr: 'doubt'}]])(t),
 m: ['ยืน', 'ยักไหล่', 'กับที่', 'เอียงหัว', 'มองบน', 'เกาหัว → ยักไหล่', 'แบมือหงาย', 'ตรง', 'doubt', 'ปกติ', 'Medium', 'blend 0.3 วิ']},
{id: 'crying', en: 'Crying', th: 'ร้องไห้', cat: 'emotion', dur: 2.4, loop: 1, key: .6, f: (t, r) => R6(r, {la: [-2.0, -.55], ra: [-2.0, -.55], le: 1.9, re: 1.9, hd: [.35, 0, 0], lean: .1 + .04 * S(t, 2.5), waist: [.15, 0], expr: 'cry'},
  {la: [-2.4, -.5], ra: [-2.4, -.5], hd: [.35, 0, 0], lean: .12 + .04 * S(t, 2.5)}),
 m: ['ยืน', 'ยืน', 'ไหล่สะอื้นขึ้นลง', 'ก้ม', 'ตาปิด น้ำตาไหล', 'ยกมือปิดหน้า', 'ปิดตา', 'ชิด', 'cry', 'สะอื้น 2.5 Hz', 'Close up / High angle', 'blend 0.6 วิ']},
{id: 'laughing', en: 'Laughing', th: 'หัวเราะ', cat: 'emotion', dur: 2, loop: 1, key: .3, f: t => P({lean: -.15 - .06 * Math.abs(S(t, 2)), ra: [-.5, -.2], re: 1.4, la: [-.2, .2], hd: [-.25, 0, .05 * S(t, 2)], expr: 'laugh', talk: 1}),
 m: ['ยืน', 'ยืน', 'เอนหลังเด้ง', 'แหงนหัว', 'ตาปิดโค้ง', 'มือกุมท้อง', 'กุมท้อง', 'ตรง', 'laugh', 'เด้ง 2 Hz', 'Medium', 'blend 0.3 วิ']},
{id: 'smiling', en: 'Smiling', th: 'ยิ้ม', cat: 'emotion', dur: 2, loop: 1, key: .5, f: t => P({hd: [-.04, .1, .1], la: [0, .08], ra: [0, .08], le: .15, re: .15, lean: .01 * S(t, .5), expr: 'smile'}),
 m: ['ยืน', 'ยืน', 'ผ่อนคลาย', 'เอียงเล็กน้อย', 'หนังตาลง อ่อนโยน', 'ห้อย', 'ผ่อน', 'ตรง', 'smile', 'นิ่ง', 'Close up', 'blend 0.4 วิ']},
{id: 'suspicious', en: 'Suspicious', th: 'สงสัย/จับผิด', cat: 'emotion', dur: 2.4, loop: 0, key: 1.6, f: (t, r) => KF([[0, {}], [.8, Object.assign({hd: [0, .35, -.05], lean: .08, expr: 'smug'}, CROSS(r))], [2.4, Object.assign({hd: [.05, .4, -.1], lean: .12, z: .2, expr: 'smug'}, CROSS(r))]])(t),
 m: ['ยืน', 'กอดอกจ้อง', 'โน้มเข้าหา 0.2 หน่วย', 'หันข้าง เหลือบมอง', 'หรี่ตา ยิ้มมุมปาก', 'กอดอก', 'ซ่อนใต้แขน', 'ตรง', 'smug', 'ช้า', 'Close up 45°', 'blend 0.5 วิ']},
{id: 'determined', en: 'Determined', th: 'มุ่งมั่น', cat: 'emotion', dur: 1.6, loop: 0, key: 1.3, f: (t, r) => KF([[0, {}], [.6, {la: [.2, .3], ra: [-1.3, .1], re: 1.6, ll: [0, -.16], rl: [0, .16], hd: [-.05, 0, 0], expr: 'determined'}], [1.6, {la: [.25, .35], ra: [-1.55, .05], re: .2, ll: [0, -.16], rl: [0, .16], hd: [-.05, .1, 0], expr: 'determined'}]])(t),
 m: ['ยืน', 'ท่าฮีโร่', 'กางขา ยืนมั่น', 'เชิดคาง', 'มองไกล', 'กำหมัดยกขึ้นแล้วชี้ไปหน้า', 'กำ → ชี้', 'กางกว้างไหล่', 'determined', 'ปกติ', 'Low angle', 'cut']},
// ===== INTERACTION (ท่าคู่ A/B) =====
{id: 'handshake', en: 'Handshake', th: 'จับมือ', cat: 'interact', dur: 2, loop: 0, key: 1, pair: ['WORK', 'BOSS'], f: t => { const p = .12 * S(t, 2) * (t > .6 && t < 1.6 ? 1 : 0), k = Math.min(1, t / .6);
  return {A: P({x: -1.25, ry: Math.PI / 2, ra: [-1.25 * k + p, .02], re: .2, expr: 'smile', talk: t > .6 ? 1 : 0}), B: P({x: 1.25, ry: -Math.PI / 2, la: [-1.25 * k - p, .02], le: .2, expr: 'smile'})}; },
 m: ['ยืนหันหน้าเข้าหากัน ห่าง 2.5', 'จับมือค้าง', 'A ซ้าย B ขวา', 'มองหน้ากัน', 'สบตา', 'ยื่นแขนไปหน้า', 'จับมือเขย่า 2 ครั้ง', 'ตรง', 'smile', 'ปกติ', 'Two shot side', 'cut']},
{id: 'hug', en: 'Hugging', th: 'กอด', cat: 'interact', dur: 2.4, loop: 0, key: 1.6, pair: ['PLOY', 'MINT'], f: t => { const k = ease(Math.min(1, t / 1.2)), sw = .05 * S(t, .6) * k;
  const g = s => ({ry: s * Math.PI / 2, la: [-1.25 * k, .15 - .7 * k], ra: [-1.25 * k, .15 - .7 * k], le: .9 * k, re: .9 * k, hd: [.1 * k, 0, .15 * k * s], twist: sw, expr: k > .5 ? 'cry' : 'happy'});
  return {A: P(Object.assign(g(1), {x: -1.9 + .7 * k})), B: P(Object.assign(g(-1), {x: 1.9 - .7 * k}))}; },
 m: ['ยืนห่างกัน', 'กอดกันโยกเบาๆ', 'เดินเข้าหากันจนชิด', 'เอียงหัวพิง', 'ปิดตา (ดีใจจนน้ำตาไหล)', 'โอบรอบตัวอีกฝ่าย', 'แตะหลัง', 'ก้าวเข้าหา', 'happy → cry', 'ช้า', 'Two shot / Orbit', 'blend 0.5 วิ']},
{id: 'talking', en: 'Talking', th: 'คุยกัน', cat: 'interact', dur: 4, loop: 1, key: .8, pair: ['WORK', 'PLOY'], f: t => { const a = (t % 4) < 2;
  return {A: P({x: -1.6, ry: Math.PI / 2 - .25, la: a ? [-.6, .3] : [0, .08], ra: a ? [-.7 + .2 * S(t, .8), .3] : [0, .08], le: a ? .9 : .1, re: a ? .9 : .1, talk: a ? 1 : 0, hd: [0, 0, a ? .05 * S(t, .8) : .08], expr: a ? 'smile' : 'normal'}),
    B: P({x: 1.6, ry: -Math.PI / 2 + .25, la: !a ? [-.6, .3] : [0, .08], ra: !a ? [-.6 + .2 * S(t, .8), .3] : [0, .08], le: !a ? .9 : .1, re: !a ? .9 : .1, talk: !a ? 1 : 0, hd: [!a ? 0 : .05, 0, 0], expr: !a ? 'smile' : 'normal'})}; },
 m: ['ยืนเยื้อง 30° เข้าหากัน', 'วนผลัดกันพูด', 'ห่าง 3.2', 'คนพูดขยับหัว คนฟังพยัก', 'มองหน้าคู่สนทนา', 'คนพูดใช้มือประกอบ', 'แบมือ', 'ตรง', 'smile / normal', 'ปกติ', 'Two shot / Shot-reverse-shot', 'cut ตามผู้พูด']},
{id: 'arguing', en: 'Arguing', th: 'ทะเลาะกัน', cat: 'interact', dur: 3, loop: 1, key: .4, pair: ['BOSS', 'PLOY'], f: (t, r) => { const a = (t % 3) < 1.5;
  return {A: P({x: -1.75, ry: Math.PI / 2, ra: a ? [-1.5, .1] : [.1, .3], la: [.1, .3], re: a ? 0 : 1, le: 1, lean: a ? .18 : 0, talk: a ? 1 : 0, expr: 'angry'}),
    B: P(Object.assign({x: 1.75, ry: -Math.PI / 2, lean: !a ? .18 : -.05}, !a ? {la: [-1.5, .1], ra: [.1, .3]} : CROSS(r), { talk: !a ? 1 : 0, expr: 'angry'}))}; },
 m: ['ยืนประจันหน้า', 'วนผลัดกันชี้', 'ห่าง 2.6 โน้มเข้าหาตอนพูด', 'ยื่นหน้า', 'จ้องกัน', 'ชี้หน้า / กอดอก', 'ชี้นิ้ว / กำหมัด', 'ยืนมั่น', 'angry', 'เร็ว', 'Two shot low angle', 'cut ถี่ทุก 1.5 วิ']},
{id: 'helping', en: 'Helping', th: 'ช่วยพยุงลุก', cat: 'interact', dur: 3, loop: 0, key: .9, cam: [.12, .25, 1], pair: ['WORK', 'MINT'], f: (t, r) => { const k = ease(Math.max(0, Math.min(1, (t - 1) / 1.6)));
  const down = R6(r, {ll: [-1.2, -.12], rl: [-1.2, .12], lk: 2.1, rk: 2.1, waist: [.3, 0]}, {ll: [-1.0, -.25], rl: [-1.0, .25], lean: .3});
  return {A: P({x: -2.4, ry: Math.PI / 2, lean: .2 * (1 - k), ra: [-1.15 - .3 * k, .05], re: .1, hd: [.3 * (1 - k), 0, 0], expr: 'determined'}),
    B: mix(P(Object.assign({x: 2.3, ry: -Math.PI / 2, la: [-1.5, .05], expr: 'sad'}, down)), P({x: 2.3, ry: -Math.PI / 2, la: [-1.4, .05], expr: 'smile'}), k)}; },
 m: ['B นั่งยองบนพื้น A ยืนก้ม', 'ยืนทั้งคู่', 'A ดึง B ขึ้น', 'A ก้มมอง B เงยมอง', 'สบตา', 'ยื่นแขนจับกัน', 'จับมือดึง', 'B เหยียดเข่าลุก', 'sad → smile', 'ช้า', 'Two shot side', 'blend 0.5 วิ']},
{id: 'holdhands', en: 'Holding Hands', th: 'จูงมือเดิน', cat: 'interact', dur: 2, loop: 1, key: .25, pair: ['WORK', 'PLOY'], f: (t, r) => { const w = walkCyc(t, 1, .45, .3, .03, .55, .2, 2.2, r, 'smile');
  return {A: P(Object.assign({}, w, {x: -1.55, ra: [-.15, -.22], re: .3, hd: [0, .25, 0]})), B: P(Object.assign({}, w, {x: 1.55, la: [-.15, -.22], le: .3, ll: w.rl, rl: w.ll, lk: w.rk, rk: w.lk, hd: [0, -.25, 0]}))}; },
 m: ['ยืนเคียงกัน', 'เดินจูงมือ (วน)', 'คู่กัน เดินหน้า 2.2 หน่วย/วิ', 'หันมองกันเป็นระยะ', 'มองกัน', 'แขนในจับกัน แขนนอกแกว่ง', 'จับมือกัน', 'เดินจังหวะเดียวกัน', 'smile', 'ปกติ', 'Front tracking', 'blend 0.3 วิ']},
{id: 'door', en: 'Opening Door', th: 'เปิดประตู', cat: 'interact', dur: 3, loop: 0, key: 1.4, prop: 'door', f: (t, r) => KF([[0, {z: -2.2}], [1, Object.assign(walkCyc(.5, 1, .3, .2, 0, .4, .2, 0, r), {z: -.8})], [1.4, {z: -.8, ra: [-1.35, .15], re: .3, expr: 'doubt', hd: [0, -.1, 0]}],
  [2.2, {z: -.8, ra: [-1.0, .7], re: .2, lean: .05, expr: 'doubt'}], [3, Object.assign({}, walkCyc(.25, 1, .4, .3, .03, .5, .2, 0, r), {z: .8, expr: 'surprised'})]])(t),
 m: ['ยืนห่างประตู 2 ก้าว', 'ก้าวผ่านประตู', 'เดินเข้า → หยุด → ผลัก → เดินผ่าน', 'มองลูกบิด → มองช่องประตู', 'ตามมือ', 'เอื้อมจับลูกบิด ผลักออก', 'จับลูกบิด', 'เดิน → หยุด → ก้าว', 'doubt → surprised', 'ช้า', 'Over shoulder / Behind', 'cut ไปอีกฝั่ง']},
{id: 'pickup', en: 'Picking Up Objects', th: 'หยิบของจากพื้น', cat: 'interact', dur: 2.6, loop: 0, key: 1.0, prop: 'box', f: (t, r) => { const down = R6(r, {ll: [-1.1, -.12], rl: [-1.1, .12], lk: 1.9, rk: 1.9, waist: [.75, 0], la: [-.75, -.15], ra: [-.75, -.15], le: .2, re: .2, hd: [.4, 0, 0], expr: 'determined'},
  {lean: 1.0, la: [-.55, -.18], ra: [-.55, -.18], hd: [.2, 0, 0]});
  return KF([[0, {}], [1, down], [1.4, down], [2.6, {la: [-1.2, -.18], ra: [-1.2, -.18], le: .9, re: .9, expr: 'happy'}]])(t); },
 m: ['ยืนหน้ากล่อง', 'ถือกล่องระดับอก', 'ย่อ → ยกขึ้น', 'ก้มมองกล่อง → มองหน้า', 'มองของ', 'สองมือจับข้างกล่อง', 'ประคอง', 'R15 ย่อเข่า หลังตรง · R6 ก้มทั้งตัว', 'determined → happy', 'ช้า', 'Medium side', 'blend 0.4 วิ']},
{id: 'sittogether', en: 'Sitting Together', th: 'นั่งด้วยกัน', cat: 'interact', dur: 3, loop: 1, key: .5, prop: 'bench', pair: ['PLOY', 'MINT'], f: (t, r) => { const s = R6(r, {ground: false, y: -.8, ll: [-1.57, -.05], rl: [-1.57, .05], lk: 1.57, rk: 1.57, la: [-.55, .05], ra: [-.55, .05], le: .9, re: .9}, {});
  const a = (t % 3) < 1.5; return {A: P(Object.assign({}, s, {x: -1.15, hd: [0, .45, .05], talk: a ? 1 : 0, expr: 'smile'})), B: P(Object.assign({}, s, {x: 1.15, hd: [0, -.45, -.05], talk: !a ? 1 : 0, expr: a ? 'laugh' : 'smile'}))}; },
 m: ['นั่งข้างกันบนม้านั่ง', 'นั่ง (วน)', 'ไหล่ห่าง 2.3', 'หันเข้าหากัน', 'มองหน้ากัน', 'วางบนตัก', 'วางบนต้นขา', 'นั่ง (R15 เข่า 90°)', 'smile / laugh', 'นิ่ง', 'Front wide', 'cut']},
{id: 'lookeach', en: 'Looking At Each Other', th: 'มองหน้ากัน', cat: 'interact', dur: 3, loop: 0, key: 1.2, pair: ['WORK', 'PLOY'], f: t => { const k = ease(Math.min(1, t / 1)), sh = ease(Math.max(0, Math.min(1, (t - 2) / .6)));
  return {A: P({x: -1.5, ry: .2 + 1.2 * k, hd: [-.05, 0, .1 * k], expr: sh > .5 ? 'smile' : 'surprised', la: [-.3 * sh, -.3 * sh]}), B: P({x: 1.5, ry: -.2 - 1.2 * k + .9 * sh, hd: [.1 * sh, 0, -.1 * k], expr: sh > .5 ? 'smile' : 'surprised'})}; },
 m: ['ยืนหันหน้ากล้อง', 'B หันหลบ (เขิน)', 'ห่าง 3', 'ค่อยๆ หันมาเจอกัน', 'สบตา 1 วิ → หลบตา', 'ห้อย → A เกาหัว', 'ผ่อน', 'ตรง', 'surprised → smile', 'ช้า', 'Two shot / Close up สลับ', 'cut ตอนสบตา']},
// ===== CINEMATIC ACTION =====
{id: 'chase', en: 'Chase', th: 'ไล่ล่า', cat: 'cine', dur: 1.2, loop: 1, key: .15, pair: ['MINT', 'SHADE'], f: (t, r) => ({A: P(Object.assign(walkCyc(t, 2.2, 1.2, 1.3, .4, 1.7, 1.6, 0, r, 'scared'), {z: 1.6, hd: [-.1, .5, 0]})),
  B: P(Object.assign(walkCyc(t, .9, .5, .2, -.05, .5, .1, 0, r, 'normal'), {z: -2.6, x: .5, hd: [0, 0, .25], la: [-1.4, .1], ra: [-1.4, .1]}))}),
 m: ['A วิ่งนำ B เดินตาม', 'วน', 'A หน้า B หลัง ระยะเท่าเดิม (B ไม่เคยวิ่ง)', 'A เหลียวหลัง · B เอียงหัว', 'A มองหลัง', 'A แกว่งสุด · B ยื่นมือมา', 'A กางนิ้ว · B นิ้วงอ', 'A วิ่งสุดแรง · B ก้าวช้า', 'A scared · B ไร้หน้า', 'เร็ว / ช้า (ตัดกัน)', 'Low tracking / Front dolly', 'cut สลับหน้า-หลัง']},
{id: 'dodge', en: 'Dodge', th: 'หลบ', cat: 'cine', dur: 1.2, loop: 0, key: .35, f: (t, r) => KF([[0, {}], [.3, R6(r, {side: .55, x: -1.1, air: .3, la: [-.6, 1.2], ra: [-.4, .5], ll: [-.3, -.3], lk: .9, hd: [0, .4, .2], expr: 'shock'}, {side: .5, x: -1.1, air: .3})],
  [.7, R6(r, {side: .25, x: -1.6, lk: .9, rk: .9, ll: [-.5, -.15], rl: [-.5, .15], waist: [.3, 0], expr: 'determined'}, {side: .2, x: -1.6, lean: .25})], [1.2, {x: -1.6, expr: 'determined'}]])(t),
 m: ['ยืน', 'ย่อพร้อมสู้', 'เอียงตัวหลบไปซ้าย 1.6 หน่วย', 'หันตามสิ่งที่พุ่งมา', 'ตาตามวัตถุ', 'กางทรงตัว', 'กางนิ้ว', 'กระโดดเฉียง → ย่อ', 'shock → determined', 'เร็ว 0.3 วิ', 'Front + Slow motion', 'speed ramp 1x→0.25x→1x']},
{id: 'defend', en: 'Defensive Pose', th: 'ตั้งการ์ด/ป้องกัน', cat: 'cine', dur: 1, loop: 0, key: .9, f: (t, r) => KF([[0, {}], [.3, R6(r, {la: [-1.7, -.6], ra: [-1.6, -.65], le: 1.5, re: 1.4, lk: .5, rk: .5, ll: [-.3, -.15], rl: [-.1, .15], lean: -.08, hd: [.15, 0, 0], expr: 'scared'}, {la: [-1.9, -.5], ra: [-1.8, -.55]})],
  [1, R6(r, {la: [-1.7, -.6], ra: [-1.6, -.65], le: 1.5, re: 1.4, lk: .5, rk: .5, ll: [-.3, -.15], rl: [-.1, .15], lean: -.08, hd: [.15, 0, 0], expr: 'determined'}, {la: [-1.9, -.5], ra: [-1.8, -.55]})]])(t),
 m: ['ยืน', 'การ์ดค้าง', 'ถอยน้ำหนักไปหลัง', 'ก้มหลังแขน', 'มองผ่านแขน', 'ไขว้แขนบังหน้า', 'กำ', 'ย่อ ขาหน้าขาหลัง', 'scared → determined', 'เร็ว', 'Low angle front', 'cut']},
{id: 'fight', en: 'Fight Choreography', th: 'ท่าคาราเต้ (ไม่มีการปะทะจริง)', cat: 'cine', dur: 3.2, loop: 0, key: .8, f: (t, r) => { const g = {la: [-1.3, -.3], ra: [-1.1, -.3], le: 1.7, re: 1.6, ll: [-.35, -.15], rl: [.25, .15], lk: .4, rk: .3, expr: 'determined'};
  return KF([[0, {}], [.4, g], [.8, Object.assign({}, g, {ra: [-1.57, 0], re: 0, twist: -.3, lean: .1, talk: 1})], [1.2, g], [1.8, Object.assign({}, g, {rl: [-1.45, .05], rk: 0, lean: -.25, la: [-.6, .8], ra: [-.6, .8]})], [2.3, g], [3.2, {la: [.2, .3], ra: [.2, .3], expr: 'smug'}]])(t); },
 m: ['ยืน', 'ยืนผ่อน (จบท่า)', 'กับที่ หันหน้าคู่ต่อสู้', 'จ้องหน้า', 'มองเป้า', 'การ์ด → ต่อยตรงขวา → การ์ด', 'กำหมัด', 'เตะหน้าขวา → กลับการ์ด', 'determined → smug', 'เร็ว เป็นจังหวะ', 'Wide 45° (ไม่โชว์การปะทะ)', 'cut ตามจังหวะท่า']},
{id: 'surprise', en: 'Surprise Reaction', th: 'หันขวับตกใจ', cat: 'cine', dur: 1.2, loop: 0, key: .4, f: t => KF([[0, {ry: Math.PI * .6, expr: 'normal'}], [.25, {ry: .1, hd: [-.1, .2, 0], la: [-.9, 2.0], ra: [-.9, 2.0], air: .35, expr: 'shock'}], [.5, {ry: 0, la: [-.8, 2.2], ra: [-.8, 2.2], expr: 'shock'}], [1.2, {la: [-.5, 1.2], ra: [-.5, 1.2], expr: 'shock'}]])(t),
 m: ['หันข้าง', 'ตกใจหันหน้ากล้อง', 'หมุนขวับ 100°', 'หัวนำก่อนตัว', 'ตาเบิก', 'ชูมือ', 'กางนิ้ว', 'กระโดดเล็กน้อย', 'shock', 'ทันที 0.25 วิ', 'Snap zoom / Whip pan', 'cut + hit SFX']},
{id: 'slowmo', en: 'Slow Motion', th: 'กระโดดพุ่งสโลว์', cat: 'cine', dur: 3, loop: 0, key: 1.5, timeScale: .25, f: t => { const k = t / 3;
  return P({air: 2.2 * Math.sin(Math.PI * k), z: 3 * k, lean: 1.1 * Math.sin(Math.PI * Math.min(1, k * 1.2)), la: [-2.7, .2], ra: [-2.7, .2], ll: [.4, 0], rl: [.1, 0], hd: [-.9 * Math.sin(Math.PI * k), 0, 0], expr: 'shock'}); },
 m: ['ย่อพร้อมพุ่ง', 'ลงพื้น', 'พุ่งไปหน้า 3 หน่วย สูง 2.2', 'เงยมองเป้า', 'ตาเบิก', 'เหยียดไปหน้า', 'กางนิ้ว', 'เหยียดตรงไปหลัง', 'shock', 'สโลว์ 0.25x (เรนเดอร์จริง 12 วิ)', 'Side tracking + speed ramp', 'ramp เข้า-ออก']},
{id: 'reveal', en: 'Dramatic Reveal', th: 'เผยตัว', cat: 'cine', dur: 3, loop: 0, key: 2.6, who: 'BOSS', f: t => KF([[0, {ry: Math.PI, hd: [.1, 0, 0]}], [1.6, {ry: Math.PI * .35, hd: [.1, -.3, 0], expr: 'normal'}], [2.6, {ry: 0, hd: [-.05, 0, 0], ra: [-1.3, -.2], re: 1.5, expr: 'smug'}], [3, {ry: 0, ra: [-1.3, -.2], re: 1.5, expr: 'smug'}]])(t),
 m: ['หันหลังให้กล้อง', 'หันหน้า ยิ้มมุมปาก', 'หมุนช้า 180°', 'หัวหันทีหลังตัว (ยั่วให้รอ)', 'มองกล้อง', 'ยกมือขยับแว่น', 'แตะกรอบแว่น', 'ยืนนิ่ง', 'smug', 'ช้ามาก', 'Slow push in / Rim light', 'hold + music hit']},
{id: 'hero', en: 'Hero Entrance', th: 'ฮีโร่มาถึง', cat: 'cine', dur: 3, loop: 0, key: 2.8, f: (t, r) => t < 2 ? P(Object.assign(walkCyc(t, .8, .45, .3, -.03, .5, .2, 0, r, 'determined'), {z: -3 + 1.5 * t})) :
  KF([[2, {z: 0, expr: 'determined'}], [2.6, {z: 0, la: [.25, .35], ra: [-1.55, .05], ll: [0, -.16], rl: [0, .16], hd: [-.08, .1, 0], expr: 'determined'}], [3, {z: 0, la: [.25, .35], ra: [-1.55, .05], ll: [0, -.16], rl: [0, .16], hd: [-.08, .1, 0], expr: 'determined'}]])(t),
 m: ['เดินมาจากหลังฉาก', 'ท่าฮีโร่', 'เดินช้า 3 หน่วย หยุดกลางเฟรม', 'เชิด', 'มองไกล', 'แกว่งช้า → ชี้ไปหน้า', 'กำ → ชี้', 'ก้าวมั่น → กางขา', 'determined', 'ช้า 1.5 หน่วย/วิ', 'Low angle front + backlight', 'slow-mo ตอนหยุด']},
{id: 'villain', en: 'Villain Entrance', th: 'ตัวร้ายปรากฏ', cat: 'cine', dur: 4, loop: 0, key: 3.6, who: 'SHADE', f: (t, r) => t < 2.6 ? P(Object.assign(walkCyc(t, .6, .3, .05, -.04, .3, 0, 0, r), {z: -2.6 + t, la: [0, .02], ra: [0, .02], hd: [0, 0, .1 * t]})) :
  KF([[2.6, {z: 0, hd: [0, 0, .26]}], [3.4, {z: 0, hd: [-.1, 0, .45], la: [-.3, .05]}], [4, {z: 0, hd: [-.1, 0, .45], la: [-.3, .05], expr: 'smile'}]])(t),
 m: ['ออกจากความมืด', 'ยืนนิ่ง ยิ้มกว้าง', 'เดินช้ามาก ไม่แกว่งแขน', 'หัวค่อยๆ เอียงจนสุด', 'ไม่มีตา (ไร้หน้า)', 'ห้อยนิ่ง แล้วยกนิดเดียว', 'นิ้วงอ', 'ก้าวสั้น เงียบ', 'blank → smile', 'ช้ามาก 1 หน่วย/วิ', 'Front low + fog + flicker', 'cut to black']},
];
export const CATS = {body: 'BODY ANIMATION', emotion: 'EMOTIONAL ACTING', interact: 'INTERACTION', cine: 'CINEMATIC ACTION'};
CLIPS.forEach((c, i) => { c.aid = 'MO-' + String(i + 1).padStart(3, '0'); });

// ฟังก์ชันกลาง: ท่า ณ เวลา t สำหรับ rig นั้น (ท่าเดี่ยวคืนค่าเป็น {A})
export function sample(c, t, rig) { const r = c.f(t, rig); return r.A ? {A: P(r.A), B: r.B && P(r.B)} : {A: P(r)}; }

// ---------------- อุปกรณ์ประกอบท่า ----------------
export function prop(name) {
  const g = new THREE.Group(), m = c => new THREE.MeshStandardMaterial({color: c, roughness: .7});
  const B = (w, h, d, c, x, y, z) => { const o = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 2, .06), m(c)); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; g.add(o); return o; };
  if (name === 'chair' || name === 'bench') { const w = name === 'bench' ? 5.4 : 2.4;
    B(w, .3, 2, '#8a5a36', 0, 1.05, -.1); B(w, 2.2, .3, '#8a5a36', 0, 2.3, -1.05); for (const x of [-w / 2 + .3, w / 2 - .3]) for (const z of [-.9, .7]) B(.25, 1, .25, '#5b3a22', x, .5, z); }
  if (name === 'ladder') { for (const x of [-1.3, 1.3]) B(.25, 12, .25, '#a77a43', x, 6, 1.1); for (let y = .6; y < 12; y += 1.1) B(2.6, .18, .22, '#c79a5a', 0, y, 1.1); }
  if (name === 'door') { B(.4, 7, .5, '#6c4a2f', -2.1, 3.5, 0); B(.4, 7, .5, '#6c4a2f', 2.1, 3.5, 0); B(4.6, .4, .5, '#6c4a2f', 0, 7.1, 0);
    const d = new THREE.Group(); d.position.set(1.9, 0, 0); g.add(d); const leaf = new THREE.Mesh(new RoundedBoxGeometry(3.8, 6.8, .25, 2, .05), m('#9a6b44')); leaf.position.set(-1.9, 3.4, 0); leaf.castShadow = true; d.add(leaf);
    const k = new THREE.Mesh(new THREE.SphereGeometry(.16), m('#e2c25a')); k.position.set(-3.4, 3.4, .25); d.add(k); g.userData.leaf = d; }
  if (name === 'box') { B(1.4, 1.1, 1.1, '#c98d4b', 0, .55, 1.7); g.userData.box = g.children[0]; }
  return g;
}
