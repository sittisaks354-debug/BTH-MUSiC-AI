// ตัวละครสไตล์เวกเตอร์ 2D (เส้นขอบโทนเดียวกับสี เงาด้านเดียว ตาโตมีประกาย)
// drawChar(ctx, who, {view:'front'|'three'|'back', pose, expr, T, mouth}) วาดที่จุดเท้า (0,0) สูงราว 640px
const VC = {
  WORK: {name: 'ต้น', tag: 'สายตื่นตูม', skin: '#f6c9a0', hair: '#2b2220', shirt: '#3fae7a', pants: '#2c3e5c', shoe: '#ffffff', s: 1},
  PLOY: {name: 'พลอย', tag: 'สายใจเย็น ฉลาด', skin: '#f9d3b4', hair: '#231a1c', shirt: '#e86a95', pants: '#4b3a6b', shoe: '#f4f0ea', s: .98},
  BOSS: {name: 'พี่บอส', tag: 'มั่นใจเกินร้อย', skin: '#eab98e', hair: '#1f1a1a', shirt: '#2f4372', pants: '#1e2538', shoe: '#6b4528', s: 1.08},
  MINT: {name: 'น้องมิ้น', tag: 'เด็กฝึกงาน ติดโซเชียล', skin: '#fad8bb', hair: '#2e2220', shirt: '#f1b93a', pants: '#6f93c7', shoe: '#ffffff', s: .93},
};
function vshade(hex, k) { const n = parseInt(hex.slice(1), 16); const f = c => Math.max(0, Math.min(255, Math.round(c * k))); return `rgb(${f(n >> 16)},${f((n >> 8) & 255)},${f(n & 255)})`; }
// เติมรูปทรง + เงาด้านขวา + เส้นขอบโทนเข้ม
function part(x, path, col, o = {}) {
  path(); x.fillStyle = col; x.fill();
  if (o.shade !== false) { x.save(); path(); x.clip(); x.fillStyle = vshade(col, .84); x.fillRect(-2000, -3000, 4000, 4000); x.translate(-(o.sd || 16), -(o.sdy || 4)); path(); x.fillStyle = col; x.fill(); x.restore(); }
  if (o.hi) { x.save(); path(); x.clip(); x.fillStyle = 'rgba(255,255,255,.18)'; x.translate(-o.hi, -o.hi); path(); x.translate(o.hi * 2.2, o.hi * 2.2); x.restore(); }
  if (o.line !== false) { path(); x.strokeStyle = vshade(col, .58); x.lineWidth = o.lw || 5; x.lineJoin = 'round'; x.stroke(); }
}
function limb(x, pts, w, col) {   // แขนขาเป็นหลอดมน มีขอบ
  const st = (c, lw) => { x.beginPath(); pts.forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.strokeStyle = c; x.lineWidth = lw; x.lineCap = x.lineJoin = 'round'; x.stroke(); };
  st(vshade(col, .58), w + 10); st(col, w);
  x.save(); x.translate(5, 2); st(vshade(col, .86), w * .35); x.restore();
}
function ell(x, cx, cy, rx, ry, rot = 0) { x.beginPath(); x.ellipse(cx, cy, rx, ry, rot, 0, Math.PI * 2); }
const ARMS = {   // [ซ้าย, ขวา] จุด ไหล่→ศอก→มือ  (sh = ระดับไหล่)
  stand: sh => [[[-84, sh], [-104, sh + 95], [-96, sh + 185]], [[84, sh], [104, sh + 95], [96, sh + 185]]],
  wave: sh => [[[-84, sh], [-104, sh + 95], [-96, sh + 185]], [[84, sh], [160, sh - 40], [150, sh - 150]]],
  point: sh => [[[-84, sh], [-104, sh + 95], [-96, sh + 185]], [[84, sh], [180, sh - 10], [270, sh - 40]]],
  cheer: sh => [[[-84, sh], [-150, sh - 60], [-140, sh - 170]], [[84, sh], [150, sh - 60], [140, sh - 170]]],
  panic: sh => [[[-84, sh], [-160, sh - 30], [-120, sh - 150]], [[84, sh], [160, sh - 30], [120, sh - 150]]],
  think: sh => [[[-84, sh], [-30, sh + 110], [60, sh + 90]], [[84, sh], [120, sh + 80], [50, sh - 30]]],
  phone: sh => [[[-84, sh], [-104, sh + 95], [-96, sh + 185]], [[84, sh], [130, sh + 90], [70, sh + 10]]],
  shrug: sh => [[[-84, sh], [-150, sh + 60], [-200, sh - 10]], [[84, sh], [150, sh + 60], [200, sh - 10]]],
};
function eyes(x, ex, cx, cy, far, C, T) {
  const ink = '#2b1e1c';
  const one = (ex0, sc) => {
    const X = cx + ex0, k = sc;
    if (ex === 'happy') { x.beginPath(); x.arc(X, cy + 6, 16 * k, Math.PI * 1.1, Math.PI * 1.9); x.strokeStyle = ink; x.lineWidth = 8; x.lineCap = 'round'; x.stroke(); return; }
    if (ex === 'dizzy') { x.beginPath(); for (let a = 0; a < 12; a += .3) { const r = a * 1.6 * k; x.lineTo(X + Math.cos(a + T * 4) * r, cy + Math.sin(a + T * 4) * r); } x.strokeStyle = ink; x.lineWidth = 4; x.stroke(); return; }
    if (ex === 'shock') { ell(x, X, cy, 24 * k, 30 * k); x.fillStyle = '#fff'; x.fill(); x.strokeStyle = ink; x.lineWidth = 4; x.stroke(); ell(x, X, cy + 2, 9 * k, 11 * k); x.fillStyle = ink; x.fill(); return; }
    ell(x, X, cy, 21 * k, 28 * k); x.fillStyle = ink; x.fill();
    ell(x, X - 6 * k, cy - 10 * k, 7 * k, 8 * k); x.fillStyle = '#fff'; x.fill(); ell(x, X + 6 * k, cy + 9 * k, 3 * k, 3 * k); x.fill();
    if (ex === 'smug' || ex === 'tired') { x.fillStyle = C.skin; x.fillRect(X - 24 * k, cy - 32 * k, 48 * k, 26 * k); x.beginPath(); x.moveTo(X - 22 * k, cy - 6 * k); x.lineTo(X + 22 * k, cy - 6 * k); x.strokeStyle = ink; x.lineWidth = 5; x.stroke(); }
  };
  return one;
}
function face(x, C, ex, view, T, mouthOpen) {
  if (view === 'back') return;
  const off = view === 'three' ? 30 : 0, cy = -492, ink = '#2b1e1c';
  const one = eyes(x, ex, off, cy, 0, C, T);
  one(-42, view === 'three' ? .82 : 1); one(42, 1);
  // คิ้ว
  const br = {angry: [.4, 10], sad: [-.35, -4], shock: [0, -14], smug: [.15, 0], determined: [.3, 6]}[ex] || [0, 0];
  [-1, 1].forEach(s => { x.save(); x.translate(off + s * 42, -540 + br[1]); x.rotate(-s * br[0]); x.beginPath(); x.moveTo(-17, 0); x.quadraticCurveTo(0, -7, 17, 0); x.strokeStyle = C.hair; x.lineWidth = 9; x.lineCap = 'round'; x.stroke(); x.restore(); });
  // แก้ม จมูก
  x.fillStyle = 'rgba(255,120,130,.38)'; ell(x, off - 72, -455, 20, 11); x.fill(); ell(x, off + 72, -455, 20, 11); x.fill();
  ell(x, off + (view === 'three' ? 10 : 0), -468, 8, 6); x.fillStyle = vshade(C.skin, .82); x.fill();
  // ปาก
  const my = -440, o = mouthOpen || 0; x.strokeStyle = ink; x.lineWidth = 6; x.lineCap = 'round';
  if (ex === 'shock') { ell(x, off, my + 4, 15, 19 + o * 4); x.fillStyle = '#6b1f2a'; x.fill(); }
  else if (ex === 'happy' || o > .3) { x.beginPath(); x.moveTo(off - 26, my - 6); x.quadraticCurveTo(off, my + 30 + o * 10, off + 26, my - 6); x.closePath(); x.fillStyle = '#6b1f2a'; x.fill(); x.save(); x.clip(); ell(x, off, my + 22 + o * 8, 16, 10); x.fillStyle = '#ff8a8a'; x.fill(); x.restore(); }
  else if (ex === 'sad') { x.beginPath(); x.arc(off, my + 16, 16, Math.PI * 1.15, Math.PI * 1.85); x.stroke(); ell(x, off + 52, -462 + (T * 40) % 30, 6, 9); x.fillStyle = '#8fd0ff'; x.fill(); }
  else if (ex === 'angry') { x.beginPath(); x.moveTo(off - 18, my + 2); x.lineTo(off + 18, my + 2); x.stroke(); }
  else if (ex === 'smug') { x.beginPath(); x.moveTo(off - 14, my); x.quadraticCurveTo(off + 8, my + 10, off + 24, my - 8); x.stroke(); }
  else if (ex === 'dizzy') { x.beginPath(); for (let i = 0; i <= 6; i++) x.lineTo(off - 18 + i * 6, my + (i % 2 ? 5 : -2)); x.stroke(); }
  else { x.beginPath(); x.arc(off, my - 8, 18, Math.PI * .2, Math.PI * .8); x.stroke(); }
}
function hairBack(x, who, C, view) {   // ผมด้านหลังหัว
  const H = C.hair;
  if (who === 'PLOY') part(x, () => { x.beginPath(); x.moveTo(-128, -430); x.quadraticCurveTo(-140, -630, 0, -628); x.quadraticCurveTo(140, -630, 128, -430); x.quadraticCurveTo(110, -415, 90, -430); x.lineTo(-90, -430); x.quadraticCurveTo(-110, -415, -128, -430); x.closePath(); }, H, {sd: 10});
  if (who === 'MINT') part(x, () => { ell(x, view === 'back' ? 0 : 24, -628, 46, 42); }, H, {sd: 8});
}
function hairFront(x, who, C, view) {
  const H = C.hair, b = view === 'back', t = view === 'three' ? 18 : 0;
  if (b) { part(x, () => { ell(x, 0, -515, 116, 106); }, H, {sd: 12}); }
  if (who === 'WORK') part(x, () => { x.beginPath(); x.moveTo(-114, -500); const sp = [[-120, -580], [-90, -560], [-84, -640], [-46, -592], [-20, -664], [10, -600], [44, -660], [62, -590], [104, -628], [100, -560], [124, -566], [114, -496]];
    sp.forEach(([a, c]) => x.lineTo(a + t, c)); x.quadraticCurveTo(40 + t, (b ? -470 : -560), -30 + t, (b ? -470 : -548)); x.quadraticCurveTo(-90 + t, -540, -114, -500); x.closePath(); }, H, {sd: 10});
  if (who === 'PLOY' && !b) part(x, () => { x.beginPath(); x.moveTo(-118 + t, -470); x.quadraticCurveTo(-126 + t, -616, 0 + t, -616); x.quadraticCurveTo(126 + t, -616, 118 + t, -470); x.lineTo(104 + t, -470); x.quadraticCurveTo(100 + t, -548, 60 + t, -550); x.lineTo(-70 + t, -548); x.quadraticCurveTo(-102 + t, -540, -104 + t, -470); x.closePath(); }, H, {sd: 10});
  if (who === 'PLOY' && b) part(x, () => { x.beginPath(); x.roundRect(-128, -620, 256, 196, [90, 90, 30, 30]); }, H, {sd: 10});
  if (who === 'BOSS') { part(x, () => { x.beginPath(); x.moveTo(-114, -486); x.quadraticCurveTo(-130, -620, 0 + t, -624); x.quadraticCurveTo(120 + t, -626, 116, -500); x.quadraticCurveTo(80 + t, (b ? -470 : -580), -10 + t, (b ? -470 : -568)); x.quadraticCurveTo(-70, -560, -96, -486); x.closePath(); }, H, {sd: 10});
    if (!b) { x.fillStyle = '#9a9aa6'; x.fillRect(-114, -520, 10, 34); x.fillRect(106, -520, 10, 34); } }
  if (who === 'MINT') { part(x, () => { x.beginPath(); x.moveTo(-114, -490); x.quadraticCurveTo(-124, -616, 0 + t, -614); x.quadraticCurveTo(122 + t, -614, 114, -490); x.quadraticCurveTo(70 + t, (b ? -470 : -566), -20 + t, (b ? -470 : -556)); x.quadraticCurveTo(-80, -548, -114, -490); x.closePath(); }, H, {sd: 10});
    part(x, () => { x.beginPath(); x.roundRect(-14 + (b ? -10 : 34), -606, 30, 18, 6); }, '#ff8c3a', {shade: false}); }
}
function drawChar(x, who, o = {}) {
  const C = VC[who], view = o.view || 'front', pose = o.pose || 'stand', ex = o.expr || 'normal', T = o.T || 0;
  x.save(); x.scale(C.s, C.s);
  // เงาพื้น
  const g = x.createRadialGradient(0, 4, 10, 0, 4, 170); g.addColorStop(0, 'rgba(60,40,30,.28)'); g.addColorStop(1, 'rgba(60,40,30,0)'); x.fillStyle = g; ell(x, 0, 4, 170, 26); x.fill();
  const lift = pose === 'jump' ? 60 : 0; x.translate(0, -lift);
  const bw = who === 'BOSS' ? 100 : 86, sh = -372;
  // ขา
  const legs = pose === 'jump' ? [[[-36, -210], [-70, -130], [-44, -60]], [[36, -210], [74, -140], [52, -70]]] : pose === 'walk' ? [[[-34, -210], [-50, -120], [-80, -42]], [[34, -210], [44, -120], [70, -42]]] : [[[-34, -210], [-38, -120], [-40, -42]], [[34, -210], [38, -120], [40, -42]]];
  legs.forEach(L => limb(x, L, 50, C.pants));
  legs.forEach(L => { const [a, b2] = L[2]; part(x, () => { x.beginPath(); x.roundRect(a - 40 + (view === 'three' ? 10 : 0), b2 - 8, 80, 40, [20, 26, 10, 10]); }, C.shoe, {sd: 8}); x.fillStyle = vshade(C.shoe, .7); x.fillRect(a - 38, b2 + 24, 76, 7); });
  // แขนหลัง (ซ้าย)
  const A = (ARMS[pose] || ARMS.stand)(sh);
  const hand = (p) => part(x, () => ell(x, p[0], p[1], 25, 25), C.skin, {sd: 7});
  if (view !== 'back') { limb(x, A[0], 42, C.shirt); hand(A[0][2]); }
  // ลำตัว
  const torso = () => { x.beginPath(); x.moveTo(-bw + 6, sh - 20); x.quadraticCurveTo(0, sh - 36, bw - 6, sh - 20); x.quadraticCurveTo(bw + 8, sh, bw - 2, -260); x.quadraticCurveTo(bw - 2, -196, bw - 40, -192); x.lineTo(-bw + 40, -192); x.quadraticCurveTo(-bw + 2, -196, -bw + 2, -260); x.quadraticCurveTo(-bw - 8, sh, -bw + 6, sh - 20); x.closePath(); };
  part(x, torso, C.shirt, {sd: 22});
  if (view !== 'back') {
    if (who === 'WORK') { part(x, () => { x.beginPath(); x.moveTo(-40, sh - 30); x.lineTo(0, sh + 10); x.lineTo(40, sh - 30); x.lineTo(24, sh - 34); x.lineTo(0, sh - 10); x.lineTo(-24, sh - 34); x.closePath(); }, '#f4f0ea', {shade: false}); for (let i = 0; i < 3; i++) { ell(x, 0, sh + 30 + i * 42, 5, 5); x.fillStyle = vshade(C.shirt, .6); x.fill(); } }
    if (who === 'PLOY') { part(x, () => { x.beginPath(); x.moveTo(-46, sh - 30); x.quadraticCurveTo(-30, sh + 14, 0, sh + 4); x.quadraticCurveTo(30, sh + 14, 46, sh - 30); x.closePath(); }, '#ffffff', {shade: false}); part(x, () => { x.beginPath(); x.roundRect(28, sh + 50, 42, 26, 6); }, '#ffd5e3', {shade: false, lw: 3}); }
    if (who === 'BOSS') { part(x, () => { x.beginPath(); x.moveTo(-34, sh - 30); x.lineTo(0, sh + 90); x.lineTo(34, sh - 30); x.closePath(); }, '#ffffff', {shade: false}); part(x, () => { x.beginPath(); x.moveTo(0, sh - 22); x.lineTo(-12, sh - 6); x.lineTo(-7, sh + 70); x.lineTo(0, sh + 84); x.lineTo(7, sh + 70); x.lineTo(12, sh - 6); x.closePath(); }, '#d63a45', {shade: false, lw: 3});
      L2(x, [[-34, sh - 30], [-6, sh + 120]], 4, vshade(C.shirt, .55)); L2(x, [[34, sh - 30], [6, sh + 120]], 4, vshade(C.shirt, .55)); ell(x, 0, sh + 150, 6, 6); x.fillStyle = '#e6c25a'; x.fill(); }
    if (who === 'MINT') { part(x, () => { x.beginPath(); x.moveTo(-30, sh - 30); x.lineTo(-26, -196); x.lineTo(26, -196); x.lineTo(30, sh - 30); x.closePath(); }, '#ffffff', {shade: false, lw: 3}); L2(x, [[-24, sh - 26], [0, sh + 60], [24, sh - 26]], 4, '#5b7bd6'); part(x, () => { x.beginPath(); x.roundRect(-22, sh + 58, 44, 56, 6); }, '#ffffff', {shade: false, lw: 3}); x.fillStyle = '#5b7bd6'; x.fillRect(-16, sh + 64, 32, 10); }
  }
  // คอ หัว หู
  part(x, () => { x.beginPath(); x.roundRect(-20, sh - 52, 40, 36, 10); }, C.skin, {sd: 6});
  hairBack(x, who, C, view);
  if (view !== 'back') { [-1, 1].forEach(s => { if (view === 'three' && s > 0) return; part(x, () => ell(x, s * (view === 'three' ? 96 : 110), -490, 22, 28), C.skin, {sd: 6}); }); }
  part(x, () => ell(x, view === 'three' ? 6 : 0, -500, 120, 108), C.skin, {sd: 18});
  face(x, C, ex, view, T, o.mouth);
  hairFront(x, who, C, view);
  if (who === 'BOSS' && view !== 'back') { const off = view === 'three' ? 30 : 0; x.strokeStyle = '#2a2a33'; x.lineWidth = 6; x.beginPath(); x.roundRect(off - 72, -520, 58, 46, 14); x.roundRect(off + 14, -520, 58, 46, 14); x.moveTo(off - 14, -500); x.lineTo(off + 14, -500); x.stroke(); }
  // แขนหน้า (ขวา)
  limb(x, A[1], 42, C.shirt); hand(A[1][2]);
  if (pose === 'phone') { const [a, b2] = A[1][2]; part(x, () => { x.beginPath(); x.roundRect(a - 22, b2 - 64, 44, 80, 10); }, '#2b2a33', {shade: false}); x.fillStyle = '#9fd1ff'; x.fillRect(a - 16, b2 - 58, 32, 62); hand(A[1][2]); }
  if (view === 'back') { limb(x, A[0], 42, C.shirt); hand(A[0][2]); }
  x.restore();
}
function L2(x, pts, w, col) { x.beginPath(); pts.forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.strokeStyle = col; x.lineWidth = w; x.lineCap = 'round'; x.stroke(); }
if (typeof module !== 'undefined') module.exports = {VC, drawChar};
