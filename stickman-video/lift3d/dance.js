// ท่าเต้น MV "อย่ารับสาย" 120 BPM (1 จังหวะ = 0.5 วิ, 1 ห้อง = 2 วิ) รูปแบบเดียวกับ CLIPS ใน motion.js · ช็อตต้องเริ่มตรงจังหวะ
const B = .5, TAU = Math.PI * 2, cl = k => Math.max(0, Math.min(1, k)), es = k => { k = cl(k); return k * k * (3 - 2 * k); };
const mixv = (a, b, k) => Array.isArray(a) ? a.map((v, i) => v + (b[i] - v) * k) : a + (b - a) * k;
// โยกตามจังหวะ: ย่อเข่าทุกจังหวะ + ส่ายสะโพกซ้ายขวาทุก 2 จังหวะ
const groove = (t, k = 1) => { const b = t / B, dip = .5 - .5 * Math.cos(b * TAU), sw = Math.sin(b * Math.PI); return {
  side: .1 * k * sw, lk: .34 * k * dip, rk: .34 * k * dip, ll: [-.17 * k * dip, .1], rl: [-.17 * k * dip, .1], waist: [.04 * dip, .16 * k * sw], hd: [.07 * k * dip, -.08 * sw, -.09 * k * sw], ground: 1}; };
const CALL = {ra: [-1.15, .95], re: 1.95}, NO = {la: [-1.1, .55], le: .95}, REST = {la: [-.15, .4], le: .5};
const D = (id, dur, f) => ({id, en: id, th: id, cat: 'dance', dur, loop: 1, key: 0, f});
export const DANCES = [
  D('mv_groove', 2, t => Object.assign(groove(t), {la: [-.45 - .25 * Math.sin(t / B * Math.PI), .22], ra: [-.45 + .25 * Math.sin(t / B * Math.PI), .22], le: 1.3, re: 1.3})),
  // ท่าฮุก: มือขวาทำโทรศัพท์แนบหู 2 จังหวะ แล้วมือซ้ายโบก "ห้าม" 2 จังหวะ
  D('mv_hook', 2, t => { const u = t % 2, k = es((u - .85) / .2) * (1 - es((u - 1.85) / .15)), wag = Math.sin(u / B * TAU) * .22;
    return Object.assign(groove(t), CALL, {la: mixv(REST.la, [NO.la[0], NO.la[1] + wag], k), le: mixv(REST.le, NO.le, k), hd: [0, .28 * Math.sin(u / B * TAU) * k, .16 * (1 - k)]}); }),
  // กริ๊ง กริ๊ง กริ๊ง: กระโดดชูมือสั่น 3 ครั้ง แล้วกดลง
  D('mv_ring', 2, t => { const u = t % 2, n = Math.floor(u / B), f = (u % B) / B, up = n === 0 ? es(u / .13) : n < 3 ? 1 : 1 - es(f * 2), sh = n < 3 ? .16 * Math.sin(t * 44) : 0, hop = n < 3 ? Math.sin(f * Math.PI) : 0;
    return Object.assign(groove(t, .5), {la: mixv([-.3, .3], [-.1, 2.75 + sh], up), ra: mixv([-.3, .3], [-.1, 2.75 - sh], up), le: .35, re: .35, air: .42 * hop, lk: .5 * (1 - hop), rk: .5 * (1 - hop), ll: [-.25 * (1 - hop), .14], rl: [-.25 * (1 - hop), .14]}); }),
  D('mv_stop', 2, () => ({la: [-1.5, .25], ra: [-1.5, .25], le: .1, re: .1, ll: [0, .16], rl: [0, .16], lean: -.06, ground: 1})),   // หยุดก่อน! ยื่นสองมือ นิ่งทั้งตัว
  D('mv_rap', 2, t => { const b = t / B, s = Math.sin(b * Math.PI); return Object.assign(groove(t, 1.2), {ra: [-1.0 - .3 * s, .6 + .2 * s], re: .75 + .4 * s, la: [-.6 + .4 * s, .35], le: 1.0, lean: .06}); }),
];
