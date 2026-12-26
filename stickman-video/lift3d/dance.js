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
  // MV02: จิ้มจอ 2 ครั้ง (จังหวะ 1-2) แล้วกุมอก 2 จังหวะ
  D('mv_tap', 2, t => { const u = t % 2, k = es((u - .92) / .16) * (1 - es((u - 1.86) / .14)), f = (u % B) / B, poke = u < 1 ? Math.sin(Math.min(1, f * 1.6) * Math.PI) : 0;
    return Object.assign(groove(t), {ra: mixv([-1.3 - .12 * poke, .16], [-.5, -.34], k), re: mixv(1.15 - .95 * poke, 1.75, k), la: mixv([-.3, .5], [-.55, -.34], k), le: mixv(1.1, 1.68, k), hd: [.05 + .06 * k, .1 * (1 - k), -.12 * k]}); }),
  // เคาะกระจกหาคนดู
  D('mv_knock', 1, t => { const f = (t % B) / B, q = Math.sin(Math.min(1, f * 1.7) * Math.PI); return {ra: [-1.75 - .1 * q, .3], re: .9 - .6 * q, la: [-.5, .3], le: .9, ll: [0, .1], rl: [0, .1], lean: .08 + .03 * q, ground: 1}; }),
  D('mv_heart', 1, t => { const q = Math.pow(.5 + .5 * Math.cos(t / B * TAU), 3); return {la: [-.55, -.34], ra: [-.5, -.34], le: 1.68, re: 1.75, lk: .12 * q, rk: .12 * q, ll: [-.06 * q, .06], rl: [-.06 * q, .06], lean: -.03 * q, hd: [-.05, 0, .06 * Math.sin(t * Math.PI)], ground: 1}; }),
  D('mv_beg', 2, t => { const w = .05 * Math.sin(t * 14); return {ra: [-1.35 + w, -.3], la: [-1.35 + w, -.3], re: .5, le: .5, lk: .5, rk: .5, ll: [-.28, .1], rl: [-.28, .1], lean: .1, hd: [-.12, .08 * Math.sin(t * Math.PI), 0], ground: 1}; }),
  D('mv_fall', 1, t => ({la: [-.3, 2.2 + .25 * Math.sin(t * 20)], ra: [-.3, 2.2 - .25 * Math.sin(t * 20)], le: .4, re: .4, ll: [-.5 + .3 * Math.sin(t * 13), .15], rl: [.2 - .3 * Math.sin(t * 13), .15], lk: .5, rk: .6, hd: [-.1, 0, 0]})),
  // MV03 ท่าฮุก "เธอมา-แค่วันเดียว": อ้าแขนรับ 2 จังหวะ แล้วชูหนึ่งนิ้วสูงกระแทก 2 จังหวะ
  D('mv_oneday', 2, t => { const u = t % 2, k = es((u - .9) / .16) * (1 - es((u - 1.88) / .12)), f = (u % B) / B, hit = Math.exp(-f * 5);
    return Object.assign(groove(t), {la: mixv([-.75, 1.25 + .12 * hit], [-.35, .45], k), le: mixv(.3, 1.5, k), ra: mixv([-.75, 1.25 + .12 * hit], [-.2, 2.8 + .1 * hit], k), re: mixv(.3, .1, k), hd: [-.06, .12 * (1 - k), .1 * k]}); }),
  D('mv_bye', 2, t => { const w = Math.sin(t / B * Math.PI * 2) * .32; return Object.assign(groove(t, .7), {ra: [-.25, 2.35 + w], re: .35, la: [-.2, .3], le: .5, hd: [0, .1, .1]}); }),
  D('mv_hug', 1, t => { const q = Math.pow(.5 + .5 * Math.cos(t / B * TAU), 2); return {la: [-1.35, -.25 - .12 * q], ra: [-1.35, -.25 - .12 * q], le: .75 + .2 * q, re: .75 + .2 * q, hd: [.02, 0, .14], lean: .05 + .03 * q, ll: [0, .08], rl: [0, .08], ground: 1}; }),
  D('mv_run', 1, t => { const s = Math.sin(t / B * TAU); return {la: [.9 * s - .3, .15], ra: [-.9 * s - .3, .15], le: 1.4, re: 1.4, ll: [-.8 * s, .05], rl: [.8 * s, .05], lk: .5 + .5 * s, rk: .5 - .5 * s, lean: .16, air: .12 * Math.abs(s)}; }),
];
