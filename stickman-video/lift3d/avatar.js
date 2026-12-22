// ตัวละครบล็อก 3D สไตล์เกมบล็อก + ผมอนิเมะ (ดีไซน์ของเราเอง ไม่ใช้โลโก้/ชื่อเกมจริง)
// หน่วย: เท้าที่ y=0 สูงราว 5.4 หน่วย  — ใช้ทั้ง model sheet และวิดีโอ
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';

export const CAST = {
  WORK: {id: 'BX-01', name: 'ต้น', en: 'Ton', age: 26, sex: 'ชาย', role: 'พนักงานออฟฟิศ', tag: 'สายตื่นตูม',
    trait: 'ตกใจง่าย ใจดี ขี้เล่น', skin: '#f3c9a3', hair: '#4a2f24', eye: '#6b3f22', shirt: '#2f9e6e', inner: '#f5f3ee', pants: '#2b3954', shoe: '#2f9e6e', sole: '#ffffff', s: 1,
    hairTxt: 'ดำอมน้ำตาล ชี้ฟู 7 แฉก', outfit: 'ฮู้ดซิปเขียว เสื้อยืดขาว ยีนส์กรม', acc: 'โลโก้สายฟ้าส้มบนเสื้อ', mark: 'ผมชี้ยุ่ง ตาโต ชอบชูมือ'},
  PLOY: {id: 'BX-02', name: 'พลอย', en: 'Ploy', age: 25, sex: 'หญิง', role: 'นักวิเคราะห์ข้อมูล', tag: 'สายใจเย็น ฉลาด',
    trait: 'นิ่ง มีเหตุผล แอบกวน', skin: '#f8d6ba', hair: '#1f1719', eye: '#4a2a22', shirt: '#e5628f', inner: '#ffffff', pants: '#4a3a6a', shoe: '#f2eee8', sole: '#d9d2c8', s: .98,
    hairTxt: 'บ็อบดำ หน้าม้าตรง', outfit: 'เสื้อชมพูปกขาว กางเกงม่วง', acc: 'ป้ายชื่อชมพูที่อก', mark: 'หน้าม้าตรงเป๊ะ ท่าคิด'},
  BOSS: {id: 'BX-03', name: 'พี่บอส', en: 'Boss', age: 40, sex: 'ชาย', role: 'หัวหน้าทีม', tag: 'มั่นใจเกินร้อย',
    trait: 'มั่นใจ ชอบสั่ง ใจดีลึกๆ', skin: '#e7b88d', hair: '#1c1718', eye: '#3a2418', shirt: '#2b3f70', inner: '#ffffff', pants: '#1d2437', shoe: '#6a4326', sole: '#3a2516', s: 1.07,
    hairTxt: 'เสยข้าง ขมับสีเทา', outfit: 'สูทกรม เชิ้ตขาว เนกไทแดง', acc: 'แว่นเหลี่ยมกรอบดำ', mark: 'ตัวสูงสุด แว่น ชอบชี้'},
  MINT: {id: 'BX-04', name: 'น้องมิ้น', en: 'Mint', age: 20, sex: 'หญิง', role: 'เด็กฝึกงาน', tag: 'ติดโซเชียล ร่าเริง',
    trait: 'ร่าเริง ไว ชอบไลฟ์', skin: '#fad9bd', hair: '#2b1f1d', eye: '#5a3220', shirt: '#eeb233', inner: '#ffffff', pants: '#78a0d4', shoe: '#ffffff', sole: '#e9e4dc', s: .94,
    hairTxt: 'มัดจุกสูง กิ๊บส้ม', outfit: 'คาร์ดิแกนมัสตาร์ด เสื้อยืดขาว ยีนส์ฟ้า', acc: 'บัตรฝึกงาน + มือถือ', mark: 'ตัวเล็กสุด มือถือไม่ห่าง'},
  SHADE: {id: 'BX-99', name: 'ผู้ไร้หน้า', en: 'The Faceless', age: '?', sex: '?', role: 'ตัวร้ายลึกลับ', tag: 'ไม่มีใครเห็นหน้า',
    trait: 'เงียบ ไม่รีบ ปรากฏตอนไฟกะพริบ', skin: '#e9e6e2', hair: '#0b0b10', eye: '#000000', shirt: '#14141c', inner: '#2a2a33', pants: '#101016', shoe: '#0b0b10', sole: '#1a1a22', s: 1.22,
    hairTxt: 'ฮู้ดดำคลุมหัว', outfit: 'สูทดำยาว', acc: 'ไม่มี', mark: 'หน้าขาวว่างเปล่า สูงที่สุด'},
};
const V3 = THREE.Vector3;
const RB = (w, h, d, r = .1) => new RoundedBoxGeometry(w, h, d, 4, r);
const mat = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({color: c, roughness: .55, metalness: 0}, o));
function M(geo, m, p, parent, s) { const o = new THREE.Mesh(geo, m); if (p) o.position.set(...p); if (s) o.scale.set(...s); o.castShadow = o.receiveShadow = true; parent.add(o); return o; }
function rnd(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
function canvasTex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
function decal(parent, w, h, tex, p, ry = 0) {
  const m = new THREE.MeshStandardMaterial({map: tex, transparent: true, roughness: .6, polygonOffset: true, polygonOffsetFactor: -2});
  const o = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); o.position.set(...p); o.rotation.y = ry; o.receiveShadow = true; parent.add(o); return o;
}
// ---------- หน้า (วาดเป็นเท็กซ์เจอร์ แบบตาอนิเมะ) ----------
function drawFace(g, C, who, ex, fo = {}) {
  const W = 512, ink = '#1d1416', girl = who === 'PLOY' || who === 'MINT';
  g.clearRect(0, 0, W, W);
  const EY = 286, EX = [160, 352];
  let eyeOpen = (cx, side, o = {}) => {
    const rx = (o.rx || 44) * 1.25, ry = (o.ry || 54) * 1.22;
    g.save(); g.beginPath(); g.ellipse(cx, EY, rx, ry, 0, 0, Math.PI * 2); g.fillStyle = '#ffffff'; g.fill(); g.clip();
    const ir = o.iris || 1, iy = EY + 8 + (o.look || 0);
    const gr = g.createLinearGradient(0, iy - 46, 0, iy + 46); gr.addColorStop(0, '#120c0c'); gr.addColorStop(.55, C.eye); gr.addColorStop(1, '#c98c55');
    g.beginPath(); g.ellipse(cx + (o.dx || 0), iy, 42 * ir, 56 * ir, 0, 0, Math.PI * 2); g.fillStyle = gr; g.fill();
    g.beginPath(); g.ellipse(cx + (o.dx || 0), iy + 2, 19 * ir, 26 * ir, 0, 0, Math.PI * 2); g.fillStyle = '#0d0809'; g.fill();
    g.beginPath(); g.arc(cx - 15 * ir + (o.dx || 0), iy - 20 * ir, 14 * ir, 0, Math.PI * 2); g.fillStyle = '#fff'; g.fill();
    g.beginPath(); g.arc(cx + 13 * ir + (o.dx || 0), iy + 18 * ir, 5 * ir, 0, Math.PI * 2); g.fill();
    if (o.lid) { g.fillStyle = C.skin; g.beginPath(); g.moveTo(cx - 60, EY - 70); g.lineTo(cx + 60, EY - 70); g.lineTo(cx + 60, EY - ry + o.lid + side * (o.tilt || 0)); g.lineTo(cx - 60, EY - ry + o.lid - side * (o.tilt || 0)); g.fill(); }
    g.restore();
    // ขนตาบน หนา + หางตา
    const top = EY - ry + (o.lid || 0);
    g.beginPath(); g.moveTo(cx - side * (rx + 6), top + 30 - (o.lid ? side * (o.tilt || 0) : 0)); g.quadraticCurveTo(cx, top - 14, cx + side * (rx + 8), top + 22 + (o.lid ? side * (o.tilt || 0) : 0));
    g.strokeStyle = ink; g.lineWidth = girl ? 14 : 11; g.lineCap = 'round'; g.stroke();
    if (girl) { g.beginPath(); g.moveTo(cx + side * (rx + 4), top + 22); g.lineTo(cx + side * (rx + 20), top + 4); g.lineWidth = 8; g.stroke(); }
    g.beginPath(); g.arc(cx, EY + 6, rx - 6, Math.PI * .28, Math.PI * .72); g.lineWidth = 4; g.strokeStyle = 'rgba(40,20,20,.55)'; g.stroke();
  };
  let eyeArc = (cx, up = 1) => { g.beginPath(); g.arc(cx, EY + 16 * up, 48, up > 0 ? Math.PI * 1.12 : Math.PI * .12, up > 0 ? Math.PI * 1.88 : Math.PI * .88); g.strokeStyle = ink; g.lineWidth = 12; g.lineCap = 'round'; g.stroke(); };
  const brow = (cx, side, dy, tilt, arch = 0) => { g.save(); g.translate(cx, 186 + dy); g.rotate(side * tilt); g.beginPath(); g.moveTo(-40, 6); g.quadraticCurveTo(0, -10 - arch, 40, 4); g.strokeStyle = C.hair; g.lineWidth = who === 'BOSS' ? 15 : 12; g.lineCap = 'round'; g.stroke(); g.restore(); };
  let mouth = (type) => {
    const mx = 256, my = 418; g.lineCap = 'round'; g.strokeStyle = '#4a1a1e'; g.lineWidth = 7;
    const open = (w, h, flat = 0) => { g.beginPath(); g.moveTo(mx - w, my - flat); g.quadraticCurveTo(mx, my - 8 - flat, mx + w, my - flat); g.quadraticCurveTo(mx + w * .7, my + h, mx, my + h); g.quadraticCurveTo(mx - w * .7, my + h, mx - w, my - flat); g.closePath(); g.fillStyle = '#5a1620'; g.fill(); g.save(); g.clip(); g.fillStyle = '#ff8b8b'; g.beginPath(); g.ellipse(mx, my + h, w * .55, h * .45, 0, 0, Math.PI * 2); g.fill(); g.fillStyle = '#fff'; g.fillRect(mx - w, my - 14 - flat, w * 2, 12); g.restore(); };
    if (type === 'smile') { g.beginPath(); g.moveTo(mx - 28, my - 6); g.quadraticCurveTo(mx, my + 18, mx + 28, my - 6); g.stroke(); }
    else if (type === 'laugh') open(40, 44);
    else if (type === 'grin') open(34, 26, 4);
    else if (type === 'o') { g.beginPath(); g.ellipse(mx, my + 8, 18, 24, 0, 0, Math.PI * 2); g.fillStyle = '#5a1620'; g.fill(); }
    else if (type === 'oo') { g.beginPath(); g.ellipse(mx, my + 12, 30, 38, 0, 0, Math.PI * 2); g.fillStyle = '#5a1620'; g.fill(); g.save(); g.clip(); g.fillStyle = '#ff8b8b'; g.beginPath(); g.ellipse(mx, my + 40, 20, 14, 0, 0, Math.PI * 2); g.fill(); g.restore(); }
    else if (type === 'teeth') { g.beginPath(); g.roundRect(mx - 38, my - 6, 76, 34, 12); g.fillStyle = '#fff'; g.fill(); g.stroke(); g.beginPath(); g.moveTo(mx - 38, my + 11); g.lineTo(mx + 38, my + 11); g.lineWidth = 4; g.stroke(); }
    else if (type === 'frown') { g.beginPath(); g.moveTo(mx - 24, my + 12); g.quadraticCurveTo(mx, my - 8, mx + 24, my + 12); g.stroke(); }
    else if (type === 'wail') { g.beginPath(); g.moveTo(mx - 40, my + 30); g.quadraticCurveTo(mx, my - 18, mx + 40, my + 30); g.quadraticCurveTo(mx, my + 44, mx - 40, my + 30); g.fillStyle = '#5a1620'; g.fill(); }
    else if (type === 'wavy') { g.beginPath(); for (let i = 0; i <= 8; i++) g.lineTo(mx - 32 + i * 8, my + (i % 2 ? 8 : -2)); g.stroke(); }
    else if (type === 'side') { g.beginPath(); g.moveTo(mx - 24, my + 6); g.lineTo(mx + 26, my - 4); g.stroke(); }
    else if (type === 'smirk') { g.beginPath(); g.moveTo(mx - 26, my + 2); g.quadraticCurveTo(mx + 6, my + 12, mx + 30, my - 10); g.stroke(); }
    else if (type === 'firm') { g.beginPath(); g.moveTo(mx - 26, my + 4); g.quadraticCurveTo(mx, my - 2, mx + 26, my + 4); g.stroke(); }
    else { g.beginPath(); g.moveTo(mx - 20, my); g.quadraticCurveTo(mx, my + 10, mx + 20, my); g.stroke(); }
  };
  const blush = (a = .28) => { [EX[0] - 18, EX[1] + 18].forEach(x => { const r = g.createRadialGradient(x, 372, 4, x, 372, 46); r.addColorStop(0, `rgba(255,110,120,${a})`); r.addColorStop(1, 'rgba(255,110,120,0)'); g.fillStyle = r; g.fillRect(x - 50, 330, 100, 90); }); };
  const tear = (x, y, big) => { g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 16, y + 30, x, y + 40); g.quadraticCurveTo(x - 16, y + 30, x, y); g.fillStyle = '#7cc8ff'; g.fill(); if (big) { g.fillStyle = 'rgba(124,200,255,.8)'; g.fillRect(x - 8, y + 20, 16, 130); } };
  const sweat = () => { g.beginPath(); g.moveTo(430, 150); g.quadraticCurveTo(452, 190, 430, 204); g.quadraticCurveTo(408, 190, 430, 150); g.fillStyle = '#9ad8ff'; g.fill(); g.strokeStyle = '#4aa0d8'; g.lineWidth = 3; g.stroke(); };
  const E = ex || 'normal';
  if (who === 'SHADE') {   // หน้าว่างเปล่า (ยิ้มกว้างเฉพาะตอนเฉลย)
    if (E === 'smile') { g.beginPath(); g.moveTo(120, 380); g.quadraticCurveTo(256, 470, 392, 380); g.strokeStyle = '#1a1416'; g.lineWidth = 6; g.stroke(); }
    return;
  }
  if (fo.blink && !['happy', 'laugh', 'cry', 'dizzy'].includes(E)) { eyeOpen = (cx) => { g.beginPath(); g.moveTo(cx - 46, EY + 8); g.quadraticCurveTo(cx, EY + 26, cx + 46, EY + 8); g.strokeStyle = ink; g.lineWidth = 11; g.lineCap = 'round'; g.stroke(); }; }
  if (fo.talk) { const m0 = mouth, lv = fo.talk; mouth = (type) => {
    const mx = 256, my = 418, w = 22 + lv * 7, h = 10 + lv * 14; g.beginPath(); g.ellipse(mx, my + 6, w, h, 0, 0, Math.PI * 2); g.fillStyle = '#5a1620'; g.fill();
    g.save(); g.clip(); g.fillStyle = '#ff8b8b'; g.beginPath(); g.ellipse(mx, my + 6 + h, w * .6, h * .5, 0, 0, Math.PI * 2); g.fill(); if (lv > 1) { g.fillStyle = '#fff'; g.fillRect(mx - w, my + 6 - h, w * 2, 7); } g.restore(); }; }
  blush(girl ? .34 : .18);
  // จมูก
  g.beginPath(); g.moveTo(256, 352); g.lineTo(250, 366); g.strokeStyle = 'rgba(140,80,60,.45)'; g.lineWidth = 5; g.lineCap = 'round'; g.stroke();
  const both = f => EX.forEach((x, i) => f(x, i ? 1 : -1));
  switch (E) {
    case 'smile': both((x, s) => eyeOpen(x, s, {lid: 10})); both((x, s) => brow(x, s, 0, 0, 6)); mouth('smile'); break;
    case 'happy': both(x => eyeArc(x, 1)); both((x, s) => brow(x, s, -6, 0, 8)); mouth('grin'); break;
    case 'laugh': both(x => eyeArc(x, 1)); both((x, s) => brow(x, s, -12, -.08, 10)); mouth('laugh'); blush(.3); break;
    case 'angry': both((x, s) => eyeOpen(x, s, {lid: 30, tilt: -18, iris: .85})); both((x, s) => brow(x, s, 18, -.42)); mouth('teeth'); break;
    case 'sad': both((x, s) => eyeOpen(x, s, {lid: 22, tilt: 14, look: 8})); both((x, s) => brow(x, s, -4, .38)); mouth('frown'); tear(EX[1] + 30, 330); break;
    case 'shock': both((x, s) => eyeOpen(x, s, {rx: 48, ry: 60, iris: .55})); both((x, s) => brow(x, s, -34, .05, 12)); mouth('oo'); break;
    case 'scared': both((x, s) => eyeOpen(x, s, {rx: 46, ry: 58, iris: .5, look: 6})); both((x, s) => brow(x, s, -22, .4)); mouth('wavy'); sweat(); break;
    case 'doubt': eyeOpen(EX[0], -1, {lid: 26, dx: 10}); eyeOpen(EX[1], 1, {lid: 6, dx: 10}); brow(EX[0], -1, 14, -.2); brow(EX[1], 1, -26, .15, 12); mouth('side'); break;
    case 'determined': both((x, s) => eyeOpen(x, s, {lid: 22, tilt: -10})); both((x, s) => brow(x, s, 10, -.32)); mouth('firm'); break;
    case 'cry': both(x => eyeArc(x, -1)); both((x, s) => brow(x, s, -6, .42)); mouth('wail'); tear(EX[0] - 10, 300, 1); tear(EX[1] + 10, 300, 1); break;
    case 'surprised': both((x, s) => eyeOpen(x, s, {rx: 46, ry: 58, iris: .8})); both((x, s) => brow(x, s, -30, 0, 14)); mouth('o'); break;
    case 'smug': both((x, s) => eyeOpen(x, s, {lid: 34, dx: 8})); brow(EX[0], -1, 0, -.1); brow(EX[1], 1, -16, .1, 10); mouth('smirk'); break;
    case 'dizzy': both(x => { g.beginPath(); for (let a = 0; a < 15; a += .25) { const r = a * 2.6; g.lineTo(x + Math.cos(a) * r, EY + Math.sin(a) * r); } g.strokeStyle = ink; g.lineWidth = 6; g.stroke(); }); both((x, s) => brow(x, s, -10, .3)); mouth('wavy'); break;
    default: both((x, s) => eyeOpen(x, s)); both((x, s) => brow(x, s, 0, 0, 4)); mouth(); }
  if (who === 'BOSS') {   // แว่น
    g.strokeStyle = '#191820'; g.lineWidth = 11; g.lineJoin = 'round';
    EX.forEach(x => { g.beginPath(); g.roundRect(x - 68, EY - 58, 136, 112, 26); g.stroke(); g.fillStyle = 'rgba(190,220,255,.13)'; g.fill(); });
    g.beginPath(); g.moveTo(EX[0] + 68, EY - 18); g.quadraticCurveTo(256, EY - 34, EX[1] - 68, EY - 18); g.stroke();
    g.beginPath(); g.moveTo(8, EY - 30); g.lineTo(EX[0] - 68, EY - 30); g.moveTo(EX[1] + 68, EY - 30); g.lineTo(504, EY - 30); g.stroke();
  }
}
// ---------- ลายเสื้อหน้า/หลัง ----------
function drawTorso(g, C, who, back) {
  const W = 512; g.clearRect(0, 0, W, W);
  const dk = c => { const n = parseInt(c.slice(1), 16), f = v => Math.round(v * .7); return `rgb(${f(n >> 16)},${f((n >> 8) & 255)},${f(n & 255)})`; };
  const belt = (col = '#2a2528') => { g.fillStyle = C.pants; g.fillRect(0, 444, W, 68); g.fillStyle = col; g.fillRect(0, 446, W, 30); g.fillStyle = '#c9c2b4'; g.beginPath(); g.roundRect(226, 442, 60, 38, 6); g.fill(); g.fillStyle = col; g.fillRect(240, 452, 32, 18); };
  if (back) {
    if (who === 'WORK') { g.fillStyle = dk(C.shirt); g.beginPath(); g.moveTo(120, 0); g.quadraticCurveTo(256, 170, 392, 0); g.fill();
      g.save(); g.translate(256, 290); g.fillStyle = '#ffffff'; g.beginPath(); g.moveTo(20, -90); g.lineTo(-40, 10); g.lineTo(0, 10); g.lineTo(-20, 90); g.lineTo(46, -16); g.lineTo(6, -16); g.closePath(); g.fill(); g.restore(); }
    if (who === 'BOSS') { g.strokeStyle = dk(C.shirt); g.lineWidth = 6; g.beginPath(); g.moveTo(256, 300); g.lineTo(256, 512); g.stroke(); }
    if (who === 'MINT') { g.fillStyle = dk(C.shirt); for (let y = 30; y < 440; y += 34) g.fillRect(0, y, W, 4); }
    if (who === 'PLOY') { g.fillStyle = '#ffffff'; g.beginPath(); g.moveTo(130, 0); g.quadraticCurveTo(256, 70, 382, 0); g.fill(); }
    belt(); return;
  }
  if (who === 'WORK') {
    g.fillStyle = C.inner; g.fillRect(186, 0, 140, 450);
    g.save(); g.translate(256, 210); g.fillStyle = '#ff8a2a'; g.beginPath(); g.moveTo(16, -60); g.lineTo(-28, 8); g.lineTo(0, 8); g.lineTo(-14, 62); g.lineTo(32, -10); g.lineTo(4, -10); g.closePath(); g.fill(); g.restore();
    g.fillStyle = dk(C.shirt); g.fillRect(176, 0, 12, 450); g.fillRect(324, 0, 12, 450);
    g.strokeStyle = '#d8d4cc'; g.lineWidth = 7; g.lineCap = 'round'; [196, 316].forEach(x => { g.beginPath(); g.moveTo(x, 10); g.lineTo(x + (x < 256 ? -6 : 6), 140); g.stroke(); g.beginPath(); g.arc(x + (x < 256 ? -6 : 6), 148, 7, 0, 7); g.fillStyle = '#d8d4cc'; g.fill(); });
    g.strokeStyle = dk(C.shirt); g.lineWidth = 5; g.beginPath(); g.moveTo(40, 330); g.lineTo(150, 330); g.moveTo(362, 330); g.lineTo(472, 330); g.stroke();
    belt();
  }
  if (who === 'PLOY') {
    g.fillStyle = '#ffffff'; g.beginPath(); g.moveTo(130, 0); g.lineTo(250, 0); g.lineTo(256, 30); g.lineTo(200, 110); g.closePath(); g.fill(); g.beginPath(); g.moveTo(382, 0); g.lineTo(262, 0); g.lineTo(256, 30); g.lineTo(312, 110); g.closePath(); g.fill();
    g.strokeStyle = '#d9cfd6'; g.lineWidth = 3; g.stroke();
    g.fillStyle = '#fff'; for (let i = 0; i < 4; i++) { g.beginPath(); g.arc(256, 140 + i * 72, 9, 0, 7); g.fill(); }
    g.strokeStyle = dk(C.shirt); g.lineWidth = 4; g.beginPath(); g.moveTo(256, 40); g.lineTo(256, 440); g.stroke();
    g.fillStyle = '#ffd3e2'; g.beginPath(); g.roundRect(320, 150, 104, 60, 10); g.fill(); g.fillStyle = '#c54474'; g.fillRect(334, 166, 76, 10); g.fillRect(334, 184, 50, 8);
    g.fillStyle = C.pants; g.fillRect(0, 430, W, 82); g.fillStyle = dk(C.pants); g.fillRect(0, 430, W, 8); for (let i = 0; i < 2; i++) { g.beginPath(); g.arc(230 + i * 52, 470, 9, 0, 7); g.fillStyle = '#d8c8f0'; g.fill(); }
  }
  if (who === 'BOSS') {
    g.fillStyle = C.inner; g.beginPath(); g.moveTo(170, 0); g.lineTo(342, 0); g.lineTo(256, 300); g.closePath(); g.fill();
    g.fillStyle = '#c8303c'; g.beginPath(); g.moveTo(236, 10); g.lineTo(276, 10); g.lineTo(266, 44); g.closePath(); g.fill(); g.beginPath(); g.moveTo(246, 44); g.lineTo(266, 44); g.lineTo(282, 250); g.lineTo(256, 286); g.lineTo(230, 250); g.closePath(); g.fill();
    g.fillStyle = '#9e1f2a'; for (let i = 0; i < 5; i++) { g.save(); g.beginPath(); g.moveTo(246, 44); g.lineTo(266, 44); g.lineTo(282, 250); g.lineTo(256, 286); g.lineTo(230, 250); g.closePath(); g.clip(); g.fillRect(200, 80 + i * 44, 120, 9); g.restore(); }
    g.fillStyle = dk(C.shirt); g.beginPath(); g.moveTo(150, 0); g.lineTo(206, 0); g.lineTo(256, 300); g.lineTo(200, 120); g.lineTo(150, 60); g.closePath(); g.fill(); g.beginPath(); g.moveTo(362, 0); g.lineTo(306, 0); g.lineTo(256, 300); g.lineTo(312, 120); g.lineTo(362, 60); g.closePath(); g.fill();
    g.fillStyle = '#f4f0e6'; g.beginPath(); g.moveTo(362, 150); g.lineTo(420, 150); g.lineTo(410, 170); g.lineTo(396, 156); g.lineTo(380, 172); g.closePath(); g.fill(); g.fillStyle = dk(C.shirt); g.fillRect(356, 166, 70, 6);
    [340, 400].forEach(y => { g.beginPath(); g.arc(270, y, 10, 0, 7); g.fillStyle = '#e2bf5a'; g.fill(); });
    g.strokeStyle = dk(C.shirt); g.lineWidth = 5; g.beginPath(); g.moveTo(256, 300); g.lineTo(256, 444); g.stroke(); g.beginPath(); g.moveTo(60, 350); g.lineTo(160, 350); g.moveTo(352, 350); g.lineTo(452, 350); g.stroke();
    belt('#3a2418');
  }
  if (who === 'MINT') {
    g.fillStyle = C.inner; g.fillRect(160, 0, 192, 450);
    g.fillStyle = dk(C.shirt); g.fillRect(150, 0, 12, 450); g.fillRect(350, 0, 12, 450); for (let i = 0; i < 5; i++) { g.beginPath(); g.arc(136, 60 + i * 80, 9, 0, 7); g.fillStyle = '#f7e2a6'; g.fill(); }
    g.strokeStyle = '#3f6fd6'; g.lineWidth = 12; g.beginPath(); g.moveTo(196, 0); g.lineTo(256, 190); g.lineTo(316, 0); g.stroke();
    g.fillStyle = '#ffffff'; g.beginPath(); g.roundRect(204, 186, 104, 128, 10); g.fill(); g.strokeStyle = '#b6c3dc'; g.lineWidth = 4; g.stroke();
    g.fillStyle = '#3f6fd6'; g.fillRect(204, 186, 104, 26); g.fillStyle = '#f0c6a6'; g.fillRect(220, 224, 34, 40); g.fillStyle = '#9aa6c0'; g.fillRect(262, 228, 32, 8); g.fillRect(262, 246, 24, 8); g.fillRect(220, 278, 74, 8);
    g.fillStyle = C.shirt; g.fillRect(30, 300, 100, 70); g.strokeStyle = dk(C.shirt); g.lineWidth = 5; g.strokeRect(30, 300, 100, 70); g.fillRect(382, 300, 100, 70); g.strokeRect(382, 300, 100, 70);
    belt('#8a6a4a');
  }
}
// ---------- ผม ----------
function spike(parent, m, base, dir, len, r, flat = .7) {
  const geo = new THREE.ConeGeometry(r, len, 7, 1); geo.translate(0, len / 2, 0);
  const o = new THREE.Mesh(geo, m); o.position.copy(base); o.scale.set(1, 1, flat);
  o.quaternion.setFromUnitVectors(new V3(0, 1, 0), dir.clone().normalize()); o.castShadow = true; parent.add(o); return o;
}
function hair(hd, who, C) {
  const m = mat(C.hair, {roughness: .42}), R = rnd({WORK: 11, PLOY: 21, BOSS: 31, MINT: 41}[who]);
  if (who === 'WORK') {
    M(RB(1.66, .56, 1.54, .22), m, [0, .5, -.02], hd); M(RB(1.62, 1.05, .3, .12), m, [0, .12, -.66], hd);
    [-1, 1].forEach(s => M(RB(.14, .7, 1.3, .06), m, [s * .79, .26, -.06], hd));
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, rr = .32 + R() * .3, x = Math.cos(a) * rr * 1.2, z = Math.sin(a) * rr - .1;
      spike(hd, m, new V3(x, .7, z), new V3(x * 1.6 + (R() - .5) * .4, 1, z * 1.1 - .2), .42 + R() * .25, .32 + R() * .06, .6); }
    spike(hd, m, new V3(0, .78, -.05), new V3(.25, 1, -.15), .6, .34, .6);
    for (let i = 0; i < 7; i++) { const x = -.62 + i * .207; spike(hd, m, new V3(x, .66, .64), new V3(x * .5 + (R() - .5) * .5, -1, .55), .3 + R() * .12 + (i === 3 ? .08 : 0), .17 + R() * .03, .55); }
    [-1, 1].forEach(s => { spike(hd, m, new V3(s * .78, .42, .3), new V3(s * .5, -1, .1), .5, .16); spike(hd, m, new V3(s * .8, .5, -.25), new V3(s * .7, -.8, -.2), .55, .18); });
    for (let i = 0; i < 5; i++) { const x = -.6 + i * .3; spike(hd, m, new V3(x, .35, -.78), new V3(x * .6, -.5, -1), .5 + R() * .2, .2); }
  }
  if (who === 'PLOY') {
    M(RB(1.68, .54, 1.56, .24), m, [0, .5, -.02], hd); M(RB(1.68, 1.42, .2, .1), m, [0, -.08, -.76], hd);
    [-1, 1].forEach(s => { M(RB(.18, 1.4, 1.42, .08), m, [s * .83, -.08, -.06], hd); M(RB(.24, .2, 1.5, .09), m, [s * .82, -.76, -.04], hd); M(RB(.26, 1.2, .22, .1), m, [s * .7, -.16, .62], hd); });
    M(RB(1.62, .34, .16, .08), m, [0, .45, .69], hd);
    for (let i = 0; i < 9; i++) { const x = -.64 + i * .16; spike(hd, m, new V3(x, .34, .72), new V3(0, -1, .08), .12 + R() * .05, .1, .5); }
    M(RB(.5, .1, .12, .04), mat('#ff9fc0'), [.45, .64, .66], hd);   // กิ๊บชมพู
  }
  if (who === 'BOSS') {
    M(RB(1.62, .44, 1.52, .2), m, [0, .52, -.02], hd); M(RB(1.6, .7, .22, .1), m, [0, .3, -.7], hd);
    [-1, 1].forEach(s => M(RB(.1, .48, 1.2, .05), m, [s * .79, .36, -.1], hd));
    const sw = M(new THREE.SphereGeometry(1, 32, 20), m, [.1, .78, .12], hd, [.86, .3, .76]); sw.rotation.z = -.12; sw.castShadow = true;
    for (let i = 0; i < 6; i++) { const x = -.5 + i * .2; spike(hd, m, new V3(x, .82, .55), new V3(.05, .25, -1), .9, .2, .5); }
    spike(hd, m, new V3(.25, .9, .6), new V3(.6, .5, .4), .45, .2, .5);
    const grey = mat('#a4a2ac'); [-1, 1].forEach(s => M(RB(.08, .3, .42, .03), grey, [s * .82, .2, .1], hd));
    [-1, 1].forEach(s => M(RB(.04, .05, .7, .02), mat('#191820'), [s * .77, .0, .3], hd));
  }
  if (who === 'SHADE') {
    const hm = mat('#0d0d14', {roughness: .8});
    M(RB(1.74, .36, 1.6, .16), hm, [0, .72, -.02], hd); M(RB(1.72, 1.7, .22, .1), hm, [0, -.05, -.78], hd);
    [-1, 1].forEach(s => M(RB(.16, 1.6, 1.56, .08), hm, [s * .86, -.05, -.02], hd));
    M(RB(1.74, .22, .2, .08), hm, [0, .62, .72], hd);
  }
  if (who === 'MINT') {
    M(RB(1.66, .54, 1.54, .24), m, [0, .5, -.02], hd); M(RB(1.64, 1.0, .2, .1), m, [0, .12, -.74], hd);
    [-1, 1].forEach(s => M(RB(.14, .8, 1.3, .06), m, [s * .8, .2, -.08], hd));
    M(new THREE.SphereGeometry(.44, 32, 20), m, [0, 1.12, -.3], hd);
    const sc = M(new THREE.TorusGeometry(.32, .08, 12, 28), mat('#ff8c3a'), [0, .86, -.26], hd); sc.rotation.x = Math.PI / 2 - .3;
    for (let i = 0; i < 6; i++) { const x = .55 - i * .2; spike(hd, m, new V3(x, .66, .64), new V3(-.55, -1, .35), .42 + R() * .1, .17, .55); }
    [-1, 1].forEach(s => { spike(hd, m, new V3(s * .74, .32, .52), new V3(s * .12, -1, .06), .75, .12, .7); spike(hd, m, new V3(s * .76, .28, .3), new V3(s * .2, -1, 0), .6, .11, .7); });
    M(RB(.26, .12, .1, .04), mat('#ff8c3a'), [-.55, .58, .7], hd);
  }
}
// ---------- ท่าทาง ----------
// la/ra = [x(ยกไปหน้า -), z(กางออก +)]   ll/rl = [x, z]   hd = [x,y,z]
export const POSES = {
  stand: {la: [0, .06], ra: [0, .06]},
  wave: {la: [0, .06], ra: [-.25, 2.6], hd: [0, -.1, .08]},
  point: {la: [0, .06], ra: [-1.5, .12], hd: [0, -.15, 0]},
  cheer: {la: [-.2, 2.7], ra: [-.2, 2.7], hd: [-.12, 0, 0]},
  panic: {la: [-.8, 2.3], ra: [-.8, 2.3], hd: [.08, 0, 0]},
  think: {la: [-1.25, -.75], ra: [-2.35, -.38], hd: [0, -.12, -.12]},
  phone: {la: [0, .06], ra: [-1.35, -.25], hd: [.22, 0, 0]},
  cross: {la: [-1.45, -.82], ra: [-1.4, -.82], ll: [0, -.08], rl: [0, .08], hd: [-.05, 0, 0]},
  hero: {la: [.25, .35], ra: [-1.55, .05], ll: [0, -.16], rl: [0, .16], hd: [-.05, .1, 0]},
  run: {la: [-1.0, .1], ra: [.9, .1], ll: [.8, 0], rl: [-.7, 0], hd: [-.08, 0, 0]},
  jump: {la: [-.3, 2.6], ra: [-.3, 2.6], ll: [-.6, 0], rl: [.35, 0], hd: [-.15, 0, 0]},
  shrug: {la: [-.4, .7], ra: [-.4, .7], hd: [0, 0, .14]},
};
const FACE_CACHE = {};
export function faceTex(who, expr, talk = 0, blink = 0, C = CAST[who]) {
  const k = [who, expr, talk, blink, C.shirt].join('|');
  return FACE_CACHE[k] || (FACE_CACHE[k] = canvasTex(512, 512, g => drawFace(g, C, who, expr, {talk, blink})));
}
export function setFace(a, expr, talk = 0, blink = 0) {
  const u = a.userData, k = expr + talk + blink; if (u.face === k) return; u.face = k;
  u.faceMesh.material.map = faceTex(u.who, expr, talk, blink, u.C); u.faceMesh.material.needsUpdate = true;
}
const lerp = (a, b, k) => a + (b - a) * k;
export function poseOf(name) { return Object.assign({la: [0, .06], ra: [0, .06], ll: [0, 0], rl: [0, 0], hd: [0, 0, 0]}, POSES[name] || POSES.stand); }
export function mixPose(A, B, k) { const o = {}; for (const key of ['la', 'ra', 'll', 'rl', 'hd']) o[key] = A[key].map((v, i) => lerp(v, B[key][i], k)); return o; }
export function setPose(a, P) {
  const u = a.userData;
  u.legs.forEach((L, i) => { const pr = i ? P.rl : P.ll; L.rotation.set(pr[0], 0, pr[1]); });
  u.arms.forEach((A, i) => { const s = i ? 1 : -1, pr = i ? P.ra : P.la; A.rotation.set(pr[0], 0, s * pr[1]); });
  u.head.rotation.set(...P.hd);
}
export function avatar(who, o = {}) {
  const C = Object.assign({}, CAST[who], o.colors || {}), root = new THREE.Group();
  const P = Object.assign({la: [0, .06], ra: [0, .06], ll: [0, 0], rl: [0, 0], hd: [0, 0, 0]}, POSES[o.pose || 'stand']);
  const sk = mat(C.skin, {roughness: .5}), sh = mat(C.shirt), pa = mat(C.pants);
  const body = new THREE.Group(); root.add(body);
  // ขา
  const legs = [-1, 1].map((s, i) => { const L = new THREE.Group(); L.position.set(s * .5, 2, 0); body.add(L);
    const pr = i ? P.rl : P.ll; L.rotation.set(pr[0], 0, pr[1]);
    M(RB(.96, 1.62, .98, .1), pa, [0, -.8, 0], L);
    M(RB(1.0, .4, 1.12, .14), mat(C.shoe, {roughness: .5}), [0, -1.76, .06], L); M(RB(1.04, .14, 1.16, .06), mat(C.sole), [0, -1.94, .06], L);
    if (who === 'WORK' || who === 'MINT') M(RB(.6, .06, .5, .02), mat('#ffffff'), [0, -1.56, .3], L);
    return L; });
  // ลำตัว
  const torso = M(RB(2, 2, 1, .1), sh, [0, 3, 0], body);
  decal(body, 2, 2, canvasTex(512, 512, g => drawTorso(g, C, who, false)), [0, 3, .503]);
  decal(body, 2, 2, canvasTex(512, 512, g => drawTorso(g, C, who, true)), [0, 3, -.503], Math.PI);
  if (who === 'WORK') M(RB(1.5, .42, .6, .2), mat(C.shirt), [0, 4.05, -.5], body);   // ฮู้ด
  if (who === 'BOSS' || who === 'PLOY') M(RB(.9, .18, .7, .06), mat('#ffffff'), [0, 4.02, .05], body);
  // แขน
  const arms = [-1, 1].map((s, i) => { const A = new THREE.Group(); A.position.set(s * 1.5, 3.86, 0); body.add(A);
    const pr = i ? P.ra : P.la; A.rotation.set(pr[0], 0, s * pr[1]);
    M(RB(.94, 1.6, .96, .1), sh, [0, -.72, 0], A); M(RB(.86, .44, .88, .14), sk, [0, -1.74, 0], A);
    if (who === 'WORK') { M(RB(.06, 1.5, .3, .02), mat('#ffffff'), [s * .48, -.72, 0], A); M(RB(.96, .14, .98, .05), mat('#257a55'), [0, -1.46, 0], A); }
    if (who === 'BOSS') M(RB(.9, .1, .92, .04), mat('#ffffff'), [0, -1.5, 0], A);
    if (who === 'MINT') M(RB(.96, .16, .98, .06), mat('#d29a24'), [0, -1.46, 0], A);
    return A; });
  const phone = M(RB(.5, .8, .12, .06), mat('#26232c'), [0, -2.0, .52], arms[1]); phone.rotation.x = 1.25; phone.visible = o.pose === 'phone';
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(.4, .66), new THREE.MeshBasicMaterial({color: '#8fd0ff'})); scr.position.set(0, 0, .065); phone.add(scr);
  // หัว
  const hd = new THREE.Group(); hd.position.set(0, 4.72, 0); body.add(hd); hd.rotation.set(...P.hd);
  M(RB(1.5, 1.42, 1.36, .3), sk, [0, 0, 0], hd);
  const faceMesh = decal(hd, 1.42, 1.42, faceTex(who, o.expr || 'normal', 0, 0, C), [0, -.02, .684]);
  hair(hd, who, C);
  if (o.pose === 'jump') root.position.y = .6;
  root.scale.setScalar(C.s);
  root.userData = {head: hd, arms, legs, body, faceMesh, who, C, face: '', phone};
  return root;
}
export function lights(scene) {
  scene.add(new THREE.HemisphereLight('#e4ecff', '#5d6380', 1.0));
  const key = new THREE.DirectionalLight('#fff0dc', 2.7); key.position.set(-5, 10, 9); key.castShadow = true; key.shadow.mapSize.set(2048, 2048);
  Object.assign(key.shadow.camera, {left: -6, right: 6, top: 8, bottom: -2, near: 1, far: 40}); key.shadow.radius = 4; key.shadow.bias = -.0004; scene.add(key);
  const rim = new THREE.DirectionalLight('#7cc6ff', 2.4); rim.position.set(7, 6, -8); scene.add(rim);
  const rim2 = new THREE.DirectionalLight('#ffb07a', .9); rim2.position.set(-8, 4, -6); scene.add(rim2);
  const fill = new THREE.DirectionalLight('#b0c6ff', .55); fill.position.set(6, 2, 7); scene.add(fill);
  const fl = new THREE.Mesh(new THREE.CircleGeometry(4, 48), new THREE.ShadowMaterial({opacity: .3})); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; scene.add(fl);
}
