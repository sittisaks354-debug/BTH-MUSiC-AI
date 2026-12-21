// "ถ้า... ใครจะรอด?" — ฉากลิฟต์แบบตัดขวาง สไตล์หนังโทนมืด (ใช้ทั้งรูปตัวอย่างและวิดีโอ)
// drawFrame(ctx, S) โดย S = สถานะของเฟรม (ดู defaultState)
const W = 1080, H = 1920;
const F = '"DejaVu Sans","Noto Sans Thai"';
const INK = '#0c0a14', HEAD = '#f4efe8';
const CAST = {
  WORK: {name: 'ต้น', tag: 'สายตื่นตูม', shirt: '#3f8f6a', hair: 'spiky', x: 250},
  PLOY: {name: 'พลอย', tag: 'สายใจเย็น', shirt: '#c9587a', hair: 'bob', x: 445},
  BOSS: {name: 'พี่บอส', tag: 'มั่นใจเกินร้อย', shirt: '#2d3f66', hair: 'slick', x: 650, big: 1.08},
  MINT: {name: 'น้องมิ้น', tag: 'เด็กฝึกงาน', shirt: '#e8b33a', hair: 'pony', x: 850},
};
const ORDER = ['WORK', 'PLOY', 'BOSS', 'MINT'];

let _seed = 7;
function rnd() { _seed = (_seed * 16807) % 2147483647; return _seed / 2147483647; }
function hash(n) { const s = Math.sin(n * 127.1) * 43758.5453; return s - Math.floor(s); }
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const ease = u => { u = cl(u); return 1 - Math.pow(1 - u, 3); };
const back = u => { u = cl(u); const c = 1.9; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); };

function L(x, pts, w, col) { x.beginPath(); pts.forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.strokeStyle = col; x.lineWidth = w; x.lineCap = x.lineJoin = 'round'; x.stroke(); }
function O(x, cx, cy, r, fill, ink, w) { x.beginPath(); x.arc(cx, cy, r, 0, Math.PI * 2); if (fill) { x.fillStyle = fill; x.fill(); } if (ink) { x.strokeStyle = ink; x.lineWidth = w; x.stroke(); } }

// ---------- ฉากหลัง: ช่องลิฟต์ + ตู้ลิฟต์ตัดขวาง ----------
const CAB = {x0: 80, x1: 1000, y0: 560, y1: 1450, bx0: 200, bx1: 880, by0: 650, by1: 1330};
function shaft(x, S) {
  const g = x.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, '#0b1020'); g.addColorStop(.5, '#141a2e'); g.addColorStop(1, '#07080f');
  x.fillStyle = g; x.fillRect(0, 0, W, H);
  // ผนังคอนกรีต: แถบแนวนอน + คราบ
  x.globalAlpha = .35;
  for (let y = (S.shaftY || 0) % 240 - 240; y < H; y += 240) { x.fillStyle = '#1d2338'; x.fillRect(0, y, W, 6); }
  x.globalAlpha = 1;
  // รางลิฟต์สองข้าง
  [[34, 54], [1026, 1046]].forEach(([a, b]) => {
    const rg = x.createLinearGradient(a, 0, b, 0); rg.addColorStop(0, '#2b3146'); rg.addColorStop(.5, '#59627d'); rg.addColorStop(1, '#2b3146');
    x.fillStyle = rg; x.fillRect(a, 0, b - a, H);
    for (let y = (S.shaftY || 0) % 160 - 160; y < H; y += 160) { x.fillStyle = '#11131c'; x.fillRect(a - 6, y, b - a + 12, 14); }
  });
}
function cabin(x, S) {
  const c = CAB, dy = S.cabY || 0;
  x.save(); x.translate(0, dy);
  // สลิง
  for (let i = 0; i < 4; i++) {
    const cx = 470 + i * 46;
    const rg = x.createLinearGradient(cx - 5, 0, cx + 5, 0); rg.addColorStop(0, '#3c4257'); rg.addColorStop(.5, '#aab3c8'); rg.addColorStop(1, '#3c4257');
    x.fillStyle = rg; x.fillRect(cx - 5, -dy - 20, 10, c.y0 - 40 + dy + 20);
  }
  // หัวตู้ (เครื่องยึดสลิง)
  x.fillStyle = '#2a2f42'; x.fillRect(420, c.y0 - 60, 240, 60); x.fillStyle = '#3d4460'; x.fillRect(420, c.y0 - 60, 240, 10);
  // จอบอกชั้น
  x.fillStyle = '#05060a'; x.beginPath(); x.roundRect(450, c.y0 - 130, 180, 62, 10); x.fill();
  x.strokeStyle = '#3d4460'; x.lineWidth = 4; x.stroke();
  x.font = `800 46px ${F}`; x.textAlign = 'center'; x.textBaseline = 'middle';
  x.fillStyle = S.mode === 'red' ? '#ff3b30' : '#ff6a3d'; x.shadowColor = '#ff3b30'; x.shadowBlur = 18;
  x.fillText(S.floor || '17', 540, c.y0 - 97); x.shadowBlur = 0;
  // กรอบตู้
  x.fillStyle = '#1a1e2c'; x.fillRect(c.x0 - 22, c.y0 - 22, c.x1 - c.x0 + 44, c.y1 - c.y0 + 44);
  // เพดาน
  poly(x, [[c.x0, c.y0], [c.x1, c.y0], [c.bx1, c.by0], [c.bx0, c.by0]], '#2b2f3e');
  // ผนังหลัง: สเตนเลสขัด
  const bw = x.createLinearGradient(c.bx0, 0, c.bx1, 0);
  bw.addColorStop(0, '#6c7386'); bw.addColorStop(.3, '#a9b0c0'); bw.addColorStop(.55, '#7d8496'); bw.addColorStop(.8, '#b4bac8'); bw.addColorStop(1, '#666d80');
  x.fillStyle = bw; x.fillRect(c.bx0, c.by0, c.bx1 - c.bx0, c.by1 - c.by0);
  x.globalAlpha = .12; for (let i = 0; i < 90; i++) { x.fillStyle = i % 2 ? '#fff' : '#000'; x.fillRect(c.bx0 + hash(i) * (c.bx1 - c.bx0), c.by0, 1.5, c.by1 - c.by0); } x.globalAlpha = 1;
  [c.bx0 + 227, c.bx0 + 453].forEach(px => { x.fillStyle = 'rgba(0,0,0,.25)'; x.fillRect(px, c.by0, 3, c.by1 - c.by0); });
  // ราวจับ
  x.fillStyle = '#d9dde6'; x.fillRect(c.bx0 + 20, 1040, c.bx1 - c.bx0 - 40, 12); x.fillStyle = 'rgba(0,0,0,.3)'; x.fillRect(c.bx0 + 20, 1052, c.bx1 - c.bx0 - 40, 6);
  // ผนังซ้าย (ประตูลิฟต์) / ขวา (แผงปุ่ม)
  poly(x, [[c.x0, c.y0], [c.bx0, c.by0], [c.bx0, c.by1], [c.x0, c.y1]], '#4e5568');
  poly(x, [[c.x0 + 58, c.y0 + 46], [c.bx0 - 2, c.by0 + 4], [c.bx0 - 2, c.by1 - 4], [c.x0 + 58, c.y1 - 46]], '#8a91a3');
  L(x, [[c.x0 + 88, c.y0 + 70], [c.x0 + 88, c.y1 - 70]], 3, '#2b2f3e');   // ร่องกลางประตู
  if (S.doorOpen) {
    const k = ease(S.doorOpen);
    x.save(); x.globalAlpha = k;
    const lg = x.createLinearGradient(c.x0, 0, c.bx0, 0); lg.addColorStop(0, '#fff6d8'); lg.addColorStop(1, 'rgba(255,240,200,.2)');
    poly(x, [[c.x0 + 58, c.y0 + 46 + 40 * (1 - k)], [c.bx0 - 2, c.by0 + 4], [c.bx0 - 2, c.by1 - 4], [c.x0 + 58, c.y1 - 46]], lg);
    x.restore();
  }
  poly(x, [[c.x1, c.y0], [c.bx1, c.by0], [c.bx1, c.by1], [c.x1, c.y1]], '#4e5568');
  // แผงปุ่ม
  poly(x, [[935, 860], [960, 850], [960, 1130], [935, 1120]], '#22263a');
  for (let i = 0; i < 8; i++) { const on = S.alarmBtn && i === 7 && (S.T * 3 % 1 < .5); O(x, 947, 880 + i * 30, 7, i === 7 ? (on ? '#ff3b30' : '#a0262a') : '#c9ccd6'); }
  // พื้น
  const fg = x.createLinearGradient(0, c.by1, 0, c.y1); fg.addColorStop(0, '#3a3140'); fg.addColorStop(1, '#241d2a');
  poly(x, [[c.bx0, c.by1], [c.bx1, c.by1], [c.x1, c.y1], [c.x0, c.y1]], fg);
  // ไฟเพดาน
  const lit = S.light;
  x.fillStyle = lit > .5 ? '#fdf7e6' : '#3a3a44'; x.fillRect(380, c.y0 + 30, 320, 22);
  x.restore();
}
function poly(x, pts, fill) { x.beginPath(); pts.forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.closePath(); x.fillStyle = fill; x.fill(); }

// แสงในตู้: ปกติ = ขาวนวล, dark = ไฟสำรองสีส้มแดง, red = ไฟเตือนกะพริบ
function lighting(x, S, pass) {
  const c = CAB, dy = S.cabY || 0;
  x.save(); x.translate(0, dy);
  x.beginPath(); x.rect(c.x0, c.y0, c.x1 - c.x0, c.y1 - c.y0); x.clip();
  if (S.light > .5) {
    if (pass === 'pre') { x.restore(); return; }
    const g = x.createRadialGradient(540, c.y0 + 40, 40, 540, c.y0 + 300, 900);
    g.addColorStop(0, 'rgba(255,246,220,.35)'); g.addColorStop(1, 'rgba(255,246,220,0)'); x.fillStyle = g; x.fillRect(0, 0, W, H);
  } else {
    const fl = S.mode === 'red' ? (.55 + .45 * Math.sign(Math.sin(S.T * 7))) : 1;
    x.fillStyle = `rgba(10,6,24,${(pass === 'pre' ? .62 : .22) - .1 * (1 - fl)})`; x.fillRect(0, 0, W, H);
    if (pass === 'pre') { x.restore(); return; }
    const g = x.createRadialGradient(950, c.y0 + 40, 10, 900, c.y0 + 200, 900);
    g.addColorStop(0, `rgba(255,70,50,${.5 * fl})`); g.addColorStop(1, 'rgba(255,70,50,0)');
    x.globalCompositeOperation = 'screen'; x.fillStyle = g; x.fillRect(0, 0, W, H); x.globalCompositeOperation = 'source-over';
    if (S.torch) {   // ไฟฉายมือถือ
      const tx = S.torch[0], ty = S.torch[1];
      const tg = x.createRadialGradient(tx, ty, 10, tx, ty - 120, 520);
      tg.addColorStop(0, 'rgba(220,235,255,.55)'); tg.addColorStop(1, 'rgba(220,235,255,0)');
      x.globalCompositeOperation = 'screen'; x.fillStyle = tg; x.fillRect(0, 0, W, H); x.globalCompositeOperation = 'source-over';
    }
  }
  x.restore();
}

// ---------- ฉาก 2: ห้องคอนโด ไฟดับทั้งเมือง (S.set === 'room') ----------
// ค่าที่ใช้: city(ไฟเมืองติด 0/1) candle[x,y] fire(0-1 ผ้าม่านไหม้) smoke(0-1 ควันถ่าน) stove fridge(0-1 ประตูเปิด) buckets
const ROOM = {floor: 1330, winX0: 300, winX1: 800, winY0: 640, winY1: 1010};
function room(x, S) {
  const R = ROOM;
  // ผนัง
  const g = x.createLinearGradient(0, 0, 0, R.floor);
  g.addColorStop(0, '#2a2236'); g.addColorStop(1, '#4a3d52');
  x.fillStyle = g; x.fillRect(0, 0, W, R.floor);
  x.globalAlpha = .07; for (let i = 0; i < 14; i++) { x.fillStyle = i % 2 ? '#fff' : '#000'; x.fillRect(i * 80, 0, 40, R.floor); } x.globalAlpha = 1;
  // บัวพื้น + พื้นไม้
  const fg = x.createLinearGradient(0, R.floor, 0, H); fg.addColorStop(0, '#6b4a33'); fg.addColorStop(1, '#2e1f16');
  x.fillStyle = fg; x.fillRect(0, R.floor, W, H - R.floor);
  x.strokeStyle = 'rgba(0,0,0,.25)'; x.lineWidth = 3;
  for (let i = -6; i < 14; i++) { x.beginPath(); x.moveTo(540 + i * 40, R.floor); x.lineTo(540 + i * 160, H); x.stroke(); }
  x.fillStyle = '#2a1d16'; x.fillRect(0, R.floor - 16, W, 18);
  // หน้าต่าง + วิวเมือง
  const sky = x.createLinearGradient(0, R.winY0, 0, R.winY1);
  if (S.city) { sky.addColorStop(0, '#1b2350'); sky.addColorStop(1, '#5a3a6e'); } else { sky.addColorStop(0, '#05070f'); sky.addColorStop(1, '#141a2c'); }
  x.fillStyle = sky; x.fillRect(R.winX0, R.winY0, R.winX1 - R.winX0, R.winY1 - R.winY0);
  O(x, 700, 720, 34, S.city ? 'rgba(240,235,210,.5)' : '#f3efd9');   // พระจันทร์
  x.save(); x.beginPath(); x.rect(R.winX0, R.winY0, R.winX1 - R.winX0, R.winY1 - R.winY0); x.clip();
  for (let i = 0; i < 11; i++) {
    const bx = R.winX0 - 10 + i * 48, bw = 40 + hash(i + 3) * 18, bh = 120 + hash(i) * 230, by = R.winY1 - bh;
    x.fillStyle = S.city ? '#1a1530' : '#0a0c14'; x.fillRect(bx, by, bw, bh);
    for (let r = 0; r < bh / 26 - 1; r++) for (let c = 0; c < 3; c++) {
      const on = S.city && hash(i * 31 + r * 7 + c) > .35;
      if (on) { x.fillStyle = hash(i + r + c * 5) > .5 ? '#ffd98a' : '#fff1c4'; x.fillRect(bx + 6 + c * 12, by + 12 + r * 26, 7, 12); }
    }
  }
  x.restore();
  x.strokeStyle = '#d8cfc0'; x.lineWidth = 14; x.strokeRect(R.winX0, R.winY0, R.winX1 - R.winX0, R.winY1 - R.winY0);
  L(x, [[550, R.winY0], [550, R.winY1]], 8, '#d8cfc0');
  x.fillStyle = '#e8dfd0'; x.fillRect(R.winX0 - 30, R.winY1 + 6, R.winX1 - R.winX0 + 60, 18);   // ขอบหน้าต่าง
  // ผ้าม่าน (ซ้าย/ขวา)
  [[R.winX0 - 70, R.winX0 + 10], [R.winX1 - 10, R.winX1 + 70]].forEach(([a, b], k) => {
    const burn = k === 0 ? (S.fire || 0) : 0;
    x.fillStyle = burn > .05 ? '#3a1d1a' : '#8a3c4c';
    x.beginPath(); x.moveTo(a, R.winY0 - 50);
    for (let y = R.winY0 - 50; y <= R.winY1 + 120; y += 30) x.lineTo(a + Math.sin(y * .05) * 6, y);
    x.lineTo(b, R.winY1 + 120 - burn * 260); x.lineTo(b, R.winY0 - 50); x.closePath(); x.fill();
    x.fillStyle = 'rgba(0,0,0,.25)'; for (let i = 0; i < 3; i++) x.fillRect(a + 14 + i * 22, R.winY0 - 50, 6, R.winY1 - R.winY0 + 170 - burn * 260);
  });
  L(x, [[R.winX0 - 100, R.winY0 - 56], [R.winX1 + 100, R.winY0 - 56]], 10, '#3a2e2a');
  // ตู้เย็น (ขวา)
  const fx0 = 930, fx1 = 1070, fy0 = 860;
  x.fillStyle = '#c9ccd4'; x.beginPath(); x.roundRect(fx0, fy0, fx1 - fx0, R.floor - fy0, 14); x.fill();
  x.strokeStyle = INK; x.lineWidth = 6; x.stroke();
  L(x, [[fx0, fy0 + 150], [fx1, fy0 + 150]], 5, INK);
  const fo = ease(S.fridge || 0);
  if (fo > .01) {
    x.fillStyle = '#e9eef5'; x.fillRect(fx0 + 8, fy0 + 158, fx1 - fx0 - 16, R.floor - fy0 - 170);
    for (let i = 0; i < 3; i++) { x.fillStyle = '#9aa3b4'; x.fillRect(fx0 + 8, fy0 + 240 + i * 75, fx1 - fx0 - 16, 6); }
    O(x, fx0 + 40, fy0 + 220, 18, '#e85a4f'); O(x, fx0 + 90, fy0 + 300, 16, '#f2c14e'); x.fillStyle = '#7ec8ff'; x.fillRect(fx0 + 30, fy0 + 330, 26, 40);
    // ประตูแง้ม
    x.fillStyle = '#b5b9c3'; x.beginPath(); x.moveTo(fx0, fy0 + 154); x.lineTo(fx0 - 110 * fo, fy0 + 130); x.lineTo(fx0 - 110 * fo, R.floor - 6); x.lineTo(fx0, R.floor - 12); x.closePath(); x.fill(); x.strokeStyle = INK; x.lineWidth = 5; x.stroke();
  } else { L(x, [[fx0 + 20, fy0 + 190], [fx0 + 20, fy0 + 280]], 8, '#7d828e'); }
  L(x, [[fx0 + 20, fy0 + 40], [fx0 + 20, fy0 + 110]], 8, '#7d828e');
  // ถังน้ำ (ซ้าย)
  if (S.buckets) [[70, 0], [150, 1]].forEach(([bx, i]) => {
    x.fillStyle = i ? '#3c7fd0' : '#2f6bb5'; x.beginPath(); x.moveTo(bx - 40, 1300 + i * 40); x.lineTo(bx + 40, 1300 + i * 40); x.lineTo(bx + 30, 1400 + i * 40); x.lineTo(bx - 30, 1400 + i * 40); x.closePath(); x.fill(); x.strokeStyle = INK; x.lineWidth = 5; x.stroke();
    x.fillStyle = '#9fd1ff'; x.fillRect(bx - 34, 1304 + i * 40, 68, 10);
  });
  // เทียนบนขอบหน้าต่าง
  if (S.candle) {
    const [cx, cy] = S.candle;
    x.fillStyle = '#f4ead2'; x.fillRect(cx - 10, cy - 50, 20, 50); x.strokeStyle = INK; x.lineWidth = 3; x.strokeRect(cx - 10, cy - 50, 20, 50);
    const fl = 1 + Math.sin(S.T * 23) * .12;
    x.fillStyle = '#ffb02e'; x.beginPath(); x.ellipse(cx, cy - 66, 9 * fl, 18 * fl, 0, 0, 7); x.fill();
    x.fillStyle = '#fff3b0'; x.beginPath(); x.ellipse(cx, cy - 62, 4, 9, 0, 0, 7); x.fill();
  }
  // เตาถ่าน
  if (S.stove) {
    const [sx, sy] = S.stove;
    x.fillStyle = '#6b6f78'; x.beginPath(); x.moveTo(sx - 60, sy - 70); x.lineTo(sx + 60, sy - 70); x.lineTo(sx + 44, sy); x.lineTo(sx - 44, sy); x.closePath(); x.fill(); x.strokeStyle = INK; x.lineWidth = 5; x.stroke();
    x.fillStyle = '#ff5a1f'; x.fillRect(sx - 50, sy - 80, 100, 12);
    x.fillStyle = '#c0c4cc'; x.beginPath(); x.ellipse(sx, sy - 96, 70, 18, 0, 0, 7); x.fill(); x.stroke();
    for (let i = 0; i < 5; i++) { const u = (S.T * .35 + i / 5) % 1; x.globalAlpha = .35 * (1 - u); O(x, sx + Math.sin(u * 7 + i) * 30, sy - 120 - u * 420, 26 + u * 60, '#9a9aa6'); }
    x.globalAlpha = 1;
  }
}
function roomLight(x, S, pass) {
  if (S.light > .5) {
    if (pass === 'pre') return;
    const g = x.createRadialGradient(540, 500, 60, 540, 900, 1000);
    g.addColorStop(0, 'rgba(255,236,200,.28)'); g.addColorStop(1, 'rgba(255,236,200,0)'); x.fillStyle = g; x.fillRect(0, 0, W, H);
    return;
  }
  const fl = S.mode === 'red' ? (.55 + .45 * Math.sign(Math.sin(S.T * 7))) : 1;
  x.fillStyle = `rgba(6,6,22,${(pass === 'pre' ? .55 : .22) - .1 * (1 - fl)})`; x.fillRect(0, 0, W, H);
  if (pass === 'pre') return;
  x.globalCompositeOperation = 'screen';
  // แสงจันทร์จากหน้าต่าง
  let g = x.createRadialGradient(550, 820, 40, 550, 1100, 700);
  g.addColorStop(0, 'rgba(120,150,230,.28)'); g.addColorStop(1, 'rgba(120,150,230,0)'); x.fillStyle = g; x.fillRect(0, 0, W, H);
  const glow = (px, py, r, col) => { const q = x.createRadialGradient(px, py, 8, px, py, r); q.addColorStop(0, col); q.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = q; x.fillRect(0, 0, W, H); };
  if (S.candle) glow(S.candle[0], S.candle[1] - 66, 480 * (1 + Math.sin(S.T * 23) * .04), 'rgba(255,170,70,.5)');
  if (S.stove) glow(S.stove[0], S.stove[1] - 80, 380, 'rgba(255,90,30,.45)');
  if (S.fire) glow(270, 900, 300 + 600 * S.fire, `rgba(255,${100 + 40 * Math.sin(S.T * 17)},30,${.75 * S.fire})`);
  if (S.mode === 'red') glow(540, 300, 900, `rgba(255,60,40,${.35 * fl})`);
  if (S.torch) glow(S.torch[0], S.torch[1] - 120, 520, 'rgba(220,235,255,.55)');
  x.globalCompositeOperation = 'source-over';
  if (S.smoke) { x.fillStyle = `rgba(110,110,120,${.45 * S.smoke})`; x.fillRect(0, 0, W, H); }
  if (S.fire) {   // เปลวไฟบนผ้าม่าน
    for (let i = 0; i < 9; i++) {
      const fx = 232 + (i % 3) * 34 + Math.sin(S.T * 9 + i) * 8, fy = 1130 - S.fire * 300 - Math.floor(i / 3) * 70, h = (60 + 40 * hash(i)) * (1 + Math.sin(S.T * 14 + i) * .2) * S.fire;
      x.fillStyle = i % 2 ? '#ff7a1a' : '#ffcf3a'; x.beginPath(); x.moveTo(fx - 22, fy); x.quadraticCurveTo(fx, fy - h * 1.6, fx + 22, fy); x.closePath(); x.fill();
    }
  }
}

// ---------- ฉาก 3: ป่า (S.set === 'forest') ----------
// ค่าที่ใช้: light(1 กลางวัน/0 กลางคืน) campfire[x,y] sos(ก้อนหิน SOS) mush(เห็ดข้างพลอย) heli(0-1 ฮ.บินมา) stream
function tree(x, cx, base, h, col, k) {
  x.fillStyle = col;
  x.fillRect(cx - 10 * k, base - h * .35, 20 * k, h * .35);
  for (let i = 0; i < 3; i++) {
    const w = (120 - i * 28) * k, y0 = base - h * .25 - i * h * .22;
    x.beginPath(); x.moveTo(cx - w, y0); x.lineTo(cx, y0 - h * .4); x.lineTo(cx + w, y0); x.closePath(); x.fill();
  }
}
function forest(x, S) {
  const day = S.light > .5, G = 1330;
  const g = x.createLinearGradient(0, 0, 0, G);
  if (day) { g.addColorStop(0, '#6fb6d9'); g.addColorStop(1, '#cfe7c9'); } else { g.addColorStop(0, '#0b1530'); g.addColorStop(1, '#2a4256'); }
  x.fillStyle = g; x.fillRect(0, 0, W, G);
  if (!day) { O(x, 820, 640, 46, '#f3efd9'); for (let i = 0; i < 40; i++) O(x, hash(i) * W, 520 + hash(i + 9) * 300, 2 + hash(i + 3) * 2, 'rgba(255,255,255,.7)'); }
  else O(x, 830, 620, 60, '#fff4c2');
  // ภูเขาไกล
  x.fillStyle = day ? '#8fb7a6' : '#14222e';
  x.beginPath(); x.moveTo(0, 1000); [[180, 860], [360, 960], [560, 820], [760, 950], [940, 870], [1080, 940], [1080, G], [0, G]].forEach(([a, b]) => x.lineTo(a, b)); x.closePath(); x.fill();
  // แถวต้นไม้ไกล / ใกล้
  for (let i = 0; i < 14; i++) tree(x, i * 82 + hash(i) * 30, 1150, 260 + hash(i + 1) * 120, day ? '#4f8a5e' : '#0f1d1f', .8);
  // ลำธาร
  if (S.stream) {
    x.fillStyle = day ? '#5fb3d6' : '#1d3b52';
    x.beginPath(); x.moveTo(0, 1180); x.bezierCurveTo(300, 1150, 700, 1230, 1080, 1170); x.lineTo(1080, 1215); x.bezierCurveTo(700, 1280, 300, 1200, 0, 1230); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(255,255,255,.4)'; x.lineWidth = 3;
    for (let i = 0; i < 6; i++) { const u = (S.T * .15 + i / 6) % 1; x.beginPath(); x.moveTo(u * 1080, 1195 + Math.sin(u * 9) * 8); x.lineTo(u * 1080 + 40, 1195 + Math.sin(u * 9) * 8); x.stroke(); }
  }
  for (let i = 0; i < 9; i++) tree(x, -40 + i * 140 + hash(i + 7) * 40, G + 10, 420 + hash(i + 2) * 160, day ? '#2f6b45' : '#0a1415', 1.1);
  // พื้นดิน
  const fg = x.createLinearGradient(0, G, 0, H); fg.addColorStop(0, day ? '#5d8a3c' : '#1c2a18'); fg.addColorStop(1, day ? '#3a5a26' : '#0b120a');
  x.fillStyle = fg; x.fillRect(0, G - 20, W, H - G + 20);
  x.strokeStyle = day ? '#7fae4e' : '#2a3d22'; x.lineWidth = 4;
  for (let i = 0; i < 60; i++) { const gx = hash(i + 50) * W, gy = G + hash(i + 80) * 420; x.beginPath(); x.moveTo(gx, gy); x.lineTo(gx - 6, gy - 22); x.moveTo(gx, gy); x.lineTo(gx + 6, gy - 20); x.stroke(); }
  // SOS ด้วยหิน
  if (S.sos) { x.save(); x.globalAlpha = cl(S.sos); txt(x, 'S O S', 540, 1292, 92, '#d9d4c8', {stroke: 'rgba(0,0,0,.5)', sw: 10}); x.restore(); }
  // เห็ด
  if (S.mush) [[380, 1440], [520, 1450], [455, 1470]].forEach(([mx, my]) => {
    x.fillStyle = '#efe6d2'; x.fillRect(mx - 7, my - 30, 14, 30);
    x.fillStyle = '#d23a32'; x.beginPath(); x.ellipse(mx, my - 30, 30, 18, 0, Math.PI, 0); x.fill();
    O(x, mx - 10, my - 38, 4, '#fff'); O(x, mx + 9, my - 36, 4, '#fff');
  });
  // กองไฟ
  if (S.campfire) {
    const [fx, fy] = S.campfire;
    L(x, [[fx - 50, fy], [fx + 50, fy - 16]], 14, '#5a3a22'); L(x, [[fx - 50, fy - 16], [fx + 50, fy]], 14, '#6b4529');
    for (let i = 0; i < 5; i++) { const h = (70 + 30 * hash(i)) * (1 + Math.sin(S.T * 13 + i) * .18), ox = (i - 2) * 16;
      x.fillStyle = i % 2 ? '#ff7a1a' : '#ffcf3a'; x.beginPath(); x.moveTo(fx + ox - 18, fy - 10); x.quadraticCurveTo(fx + ox, fy - 10 - h * 1.5, fx + ox + 18, fy - 10); x.closePath(); x.fill(); }
  }
  // เฮลิคอปเตอร์
  if (S.heli) {
    const hx = 1200 - 700 * ease(S.heli), hy = 600;
    x.fillStyle = '#c8452f'; x.beginPath(); x.ellipse(hx, hy, 90, 40, 0, 0, 7); x.fill(); x.fillRect(hx + 60, hy - 12, 150, 16); x.strokeStyle = INK; x.lineWidth = 5; x.beginPath(); x.ellipse(hx, hy, 90, 40, 0, 0, 7); x.stroke();
    L(x, [[hx - 140 + Math.sin(S.T * 40) * 20, hy - 50], [hx + 140 - Math.sin(S.T * 40) * 20, hy - 50]], 8, '#3a3f4a');
    x.fillStyle = '#9fd1ff'; x.beginPath(); x.ellipse(hx - 40, hy - 6, 30, 20, 0, 0, 7); x.fill();
    O(x, hx - 60, hy + 30, 8, S.T * 4 % 1 < .5 ? '#ff3b30' : '#661111');
  }
}
function forestLight(x, S, pass) {
  if (S.light > .5) return;
  x.fillStyle = `rgba(4,8,20,${pass === 'pre' ? .28 : .08})`; x.fillRect(0, 0, W, H);
  if (pass === 'pre') return;
  x.globalCompositeOperation = 'screen';
  const glow = (px, py, r, col) => { const q = x.createRadialGradient(px, py, 8, px, py, r); q.addColorStop(0, col); q.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = q; x.fillRect(0, 0, W, H); };
  glow(820, 640, 600, 'rgba(120,150,230,.18)');
  if (S.campfire) glow(S.campfire[0], S.campfire[1] - 60, 560 * (1 + Math.sin(S.T * 13) * .04), 'rgba(255,140,50,.55)');
  if (S.torch) glow(S.torch[0], S.torch[1] - 120, 520, 'rgba(220,235,255,.55)');
  if (S.heli) {
    const hx = 1200 - 700 * ease(S.heli);
    x.fillStyle = 'rgba(230,240,255,.28)'; x.beginPath(); x.moveTo(hx - 50, 640); x.lineTo(hx - 330, 1600); x.lineTo(hx + 230, 1600); x.closePath(); x.fill();
  }
  x.globalCompositeOperation = 'source-over';
}

// ---------- ฉาก 4: ออฟฟิศน้ำท่วม (S.set === 'office') ----------
// ค่าที่ใช้: water(0-1 ระดับน้ำ) rain spark(ปลั๊กพ่วงไฟช็อต) breaker(0 เปิด/1 สับลงแล้ว) liftSign
function office(x, S) {
  const G = 1330;
  const g = x.createLinearGradient(0, 0, 0, G); g.addColorStop(0, '#3b4655'); g.addColorStop(1, '#5d6a78');
  x.fillStyle = g; x.fillRect(0, 0, W, G);
  // หน้าต่างใหญ่ ฝนตก
  const wx0 = 140, wx1 = 760, wy0 = 600, wy1 = 980;
  const sky = x.createLinearGradient(0, wy0, 0, wy1); sky.addColorStop(0, '#29323f'); sky.addColorStop(1, '#4a5868');
  x.fillStyle = sky; x.fillRect(wx0, wy0, wx1 - wx0, wy1 - wy0);
  for (let i = 0; i < 8; i++) { x.fillStyle = '#1e2530'; const bh = 80 + hash(i + 4) * 160; x.fillRect(wx0 + i * 80, wy1 - bh, 64, bh); }
  if (S.rain) { x.strokeStyle = 'rgba(200,220,255,.5)'; x.lineWidth = 2; for (let i = 0; i < 70; i++) { const rx = wx0 + ((hash(i) * 620 + S.T * 40) % 620), ry = wy0 + ((hash(i + 30) * 380 + S.T * 900) % 380); x.beginPath(); x.moveTo(rx, ry); x.lineTo(rx - 6, ry + 26); x.stroke(); } }
  x.strokeStyle = '#c9ced6'; x.lineWidth = 14; x.strokeRect(wx0, wy0, wx1 - wx0, wy1 - wy0);
  L(x, [[450, wy0], [450, wy1]], 8, '#c9ced6');
  // ป้ายบันไดหนีไฟ (บนหน้าต่าง)
  x.fillStyle = '#1f8a4c'; x.beginPath(); x.roundRect(170, 520, 260, 54, 8); x.fill();
  txt(x, '🏃 บันไดหนีไฟ', 300, 548, 30, '#fff');
  // ประตูลิฟต์ (ขวา)
  x.fillStyle = '#8d97a6'; x.fillRect(800, 700, 240, 630); x.fillStyle = '#a9b2bf'; x.fillRect(812, 712, 106, 618); x.fillRect(922, 712, 106, 618);
  x.fillStyle = '#05060a'; x.beginPath(); x.roundRect(860, 640, 120, 46, 8); x.fill(); txt(x, '▲▼', 920, 664, 28, '#ff6a3d');
  // แผงเบรกเกอร์ (ผนังซ้าย)
  x.fillStyle = '#c7c9cc'; x.fillRect(14, 640, 110, 150); x.strokeStyle = INK; x.lineWidth = 4; x.strokeRect(14, 640, 110, 150);
  txt(x, '⚡', 69, 668, 30, '#e8b33a');
  x.fillStyle = '#333'; x.fillRect(54, 700, 30, 70); x.fillStyle = S.breaker ? '#d23a32' : '#2f9e55'; x.fillRect(54, S.breaker ? 735 : 700, 30, 35);
  // โต๊ะ + คอมพิวเตอร์ ด้านหลัง
  [[60, 300], [380, 640]].forEach(([a, b]) => { x.fillStyle = '#a07650'; x.fillRect(a, 1180, b - a, 22); x.fillStyle = '#6b4d33'; x.fillRect(a + 10, 1202, 14, 128); x.fillRect(b - 24, 1202, 14, 128);
    x.fillStyle = '#20242c'; x.fillRect((a + b) / 2 - 60, 1090, 120, 80); x.fillStyle = S.light > .5 ? '#7ec8ff' : '#1a2230'; x.fillRect((a + b) / 2 - 52, 1098, 104, 64); x.fillStyle = '#20242c'; x.fillRect((a + b) / 2 - 8, 1170, 16, 12); });
  // พื้น
  const fg = x.createLinearGradient(0, G, 0, H); fg.addColorStop(0, '#7b8590'); fg.addColorStop(1, '#3d444c');
  x.fillStyle = fg; x.fillRect(0, G - 10, W, H - G + 10);
  x.strokeStyle = 'rgba(0,0,0,.15)'; x.lineWidth = 3; for (let i = -6; i < 14; i++) { x.beginPath(); x.moveTo(540 + i * 50, G); x.lineTo(540 + i * 170, H); x.stroke(); }
  // ปลั๊กพ่วงบนพื้น
  x.fillStyle = '#f2f2f2'; x.beginPath(); x.roundRect(120, 1440, 120, 34, 8); x.fill(); x.strokeStyle = INK; x.lineWidth = 4; x.stroke();
  L(x, [[240, 1457], [330, 1450], [380, 1330]], 5, '#222');
}
function officeFront(x, S) {
  // น้ำ (วาดทับขาตัวละคร)
  const w = S.water || 0;
  if (w > 0.01) {
    const top = 1500 - w * 330;
    x.fillStyle = 'rgba(120,96,58,.72)';
    x.beginPath(); x.moveTo(0, H); x.lineTo(0, top);
    for (let px = 0; px <= W; px += 30) x.lineTo(px, top + Math.sin(px * .03 + S.T * 3) * 8);
    x.lineTo(W, H); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(255,255,255,.35)'; x.lineWidth = 4; x.beginPath();
    for (let px = 0; px <= W; px += 30) x.lineTo(px, top + Math.sin(px * .03 + S.T * 3) * 8); x.stroke();
    for (let i = 0; i < 4; i++) { const fx = (hash(i + 70) * W + S.T * 30) % W; txt(x, ['📄', '🥤', '🩴', '📎'][i], fx, top + 4, 40, '#fff'); }
  }
  if (S.spark) {   // ประกายไฟช็อต
    for (let i = 0; i < 8; i++) { const a = hash(i + Math.floor(S.T * 20)) * 6.28, r = 30 + hash(i * 3 + Math.floor(S.T * 20)) * 70;
      L(x, [[180, 1440], [180 + Math.cos(a) * r * .5, 1440 + Math.sin(a) * r * .5], [180 + Math.cos(a) * r, 1440 + Math.sin(a) * r]], 5, i % 2 ? '#fff6a0' : '#7ec8ff'); }
  }
}
function officeLight(x, S, pass) {
  if (S.light > .5) { if (pass === 'post') { x.fillStyle = 'rgba(160,190,230,.08)'; x.fillRect(0, 0, W, H); } return; }
  const fl = S.mode === 'red' ? (.55 + .45 * Math.sign(Math.sin(S.T * 7))) : 1;
  x.fillStyle = `rgba(6,8,22,${pass === 'pre' ? .42 : .14})`; x.fillRect(0, 0, W, H);
  if (pass === 'pre') return;
  x.globalCompositeOperation = 'screen';
  const glow = (px, py, r, col) => { const q = x.createRadialGradient(px, py, 8, px, py, r); q.addColorStop(0, col); q.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = q; x.fillRect(0, 0, W, H); };
  glow(450, 790, 650, 'rgba(120,150,210,.22)');
  if (S.spark) glow(180, 1440, 420, 'rgba(140,200,255,.6)');
  if (S.mode === 'red') glow(540, 300, 900, `rgba(255,60,40,${.3 * fl})`);
  if (S.torch) glow(S.torch[0], S.torch[1] - 120, 520, 'rgba(220,235,255,.55)');
  x.globalCompositeOperation = 'source-over';
}

// ---------- ตัวละคร ----------
// pose: stand | panic | pry | jump | phone | sit | sitout | faint | point | breath | cheer | think
function character(x, who, st, T) {
  const C = Object.assign({}, CAST[who], {who}, st.out ? {shirt: '#5d5d66'} : {}), s = C.big || 1;
  let cx = st.x != null ? st.x : C.x, fy = 1410 + (st.dy || 0);
  const pose = st.pose || 'stand', ex = st.expr || 'normal', talk = st.talk || 0;
  x.save();
  x.globalAlpha = st.alpha == null ? 1 : st.alpha;
  if (st.out) x.globalAlpha *= .85;
  const bob = Math.sin(T * 2.2 + cx) * 3 + talk * 6;
  if (pose === 'faint') { drawFaint(x, C, cx, fy, ex, T); x.restore(); return; }
  if (pose === 'sit' || pose === 'sitout') { drawSit(x, C, cx, fy, ex, talk, T, pose); x.restore(); return; }
  let lift = 0; if (pose === 'jump') lift = Math.abs(Math.sin(T * 6)) * 70;
  const shakeX = (pose === 'panic' || pose === 'breath') ? Math.sin(T * 40) * 3 : 0;
  x.translate(cx + shakeX, fy - lift); x.scale(s, s);
  const w = 8, legH = 150, bodyH = 210, top = -legH - bodyH + bob * .3, hy = top - 62;
  // ขา
  const sp = pose === 'jump' ? 30 : 0;
  L(x, [[-26, -legH], [-34 - sp, -legH / 2], [-40 - sp, 0]], w * 1.7, INK);
  L(x, [[26, -legH], [34 + sp, -legH / 2], [40 + sp, 0]], w * 1.7, INK);
  x.fillStyle = INK; x.beginPath(); x.ellipse(-46 - sp, 0, 22, 9, 0, 0, 7); x.ellipse(46 + sp, 0, 22, 9, 0, 0, 7); x.fill();
  // แขน (ไหล่ y = top+40)
  const sh = top + 40, wave = Math.sin(T * 9);
  const arms = {
    stand: [[[-56, sh], [-74, sh + 90], [-66, sh + 175]], [[56, sh], [74, sh + 90], [66, sh + 175]]],
    panic: [[[-56, sh], [-120, sh - 40], [-130 + wave * 10, sh - 140]], [[56, sh], [120, sh - 40], [130 - wave * 10, sh - 140]]],
    pry: [[[-56, sh], [-100, sh + 30], [-140, sh + 10]], [[56, sh], [-20, sh + 60], [-120, sh + 50]]],
    jump: [[[-56, sh], [-110, sh - 60], [-100, sh - 150]], [[56, sh], [110, sh - 60], [100, sh - 150]]],
    phone: [[[-56, sh], [-74, sh + 90], [-66, sh + 175]], [[56, sh], [96, sh + 70], [40, sh - 10]]],
    point: [[[-56, sh], [-74, sh + 90], [-66, sh + 175]], [[56, sh], [130, sh - 10], [200, sh - 40]]],
    breath: [[[-56, sh], [-60, sh + 60], [-14, sh - 30]], [[56, sh], [60, sh + 60], [14, sh - 30]]],
    cheer: [[[-56, sh], [-100, sh - 70], [-90 + wave * 6, sh - 170]], [[56, sh], [100, sh - 70], [90 - wave * 6, sh - 170]]],
    think: [[[-56, sh], [-74, sh + 90], [-66, sh + 175]], [[56, sh], [80, sh + 70], [26, sh - 20]]],
  }[pose] || null;
  const A = arms || [[[-56, sh], [-74, sh + 90], [-66, sh + 175]], [[56, sh], [74, sh + 90], [66, sh + 175]]];
  L(x, A[0], w * 1.6, INK); L(x, A[1], w * 1.6, INK);
  O(x, A[0][2][0], A[0][2][1], 15, HEAD, INK, w * .7);
  // ตัว
  x.beginPath(); x.roundRect(-62, top, 124, bodyH, 42); x.fillStyle = C.shirt; x.fill(); x.strokeStyle = INK; x.lineWidth = w; x.stroke();
  x.fillStyle = 'rgba(0,0,0,.22)'; x.beginPath(); x.roundRect(14, top + 8, 44, bodyH - 16, 24); x.fill();
  if (who === 'BOSS') { poly(x, [[0, top + 6], [-12, top + 30], [0, top + 120], [12, top + 30]], '#b8323a'); x.fillStyle = '#f4efe8'; poly(x, [[-30, top + 2], [0, top + 22], [30, top + 2]], '#f4efe8'); }
  if (who === 'MINT') { x.strokeStyle = 'rgba(0,0,0,.35)'; x.lineWidth = 5; x.beginPath(); x.roundRect(-34, top + 110, 68, 40, 12); x.stroke(); }
  // มือข้างขวา (ทับตัว) + โทรศัพท์
  O(x, A[1][2][0], A[1][2][1], 15, HEAD, INK, w * .7);
  if (pose === 'phone') {
    x.save(); x.translate(A[1][2][0] - 4, A[1][2][1] - 30); x.rotate(-.15);
    x.fillStyle = '#111'; x.beginPath(); x.roundRect(-20, -34, 40, 70, 8); x.fill();
    x.fillStyle = st.phoneGlow ? '#9fd1ff' : '#2a3550'; x.fillRect(-15, -28, 30, 56); x.restore();
  }
  // หัว
  drawHead(x, who, 0, hy, ex, talk, T, w);
  x.restore();
}
function drawHead(x, who, hx, hy, ex, talk, T, w) {
  const r = 60;
  // ผมด้านหลัง
  if (who === 'PLOY') { x.fillStyle = INK; x.beginPath(); x.moveTo(hx - 70, hy + 60); x.quadraticCurveTo(hx - 84, hy - 76, hx, hy - 80); x.quadraticCurveTo(hx + 84, hy - 76, hx + 70, hy + 60); x.lineTo(hx + 46, hy + 62); x.lineTo(hx - 46, hy + 62); x.fill(); }
  if (who === 'MINT') { x.fillStyle = INK; x.beginPath(); x.ellipse(hx + 52, hy - 58, 24, 40, .7, 0, 7); x.fill(); O(x, hx + 30, hy - 52, 10, '#e8b33a'); }
  O(x, hx, hy, r, HEAD, INK, w);
  x.fillStyle = INK;
  if (who === 'WORK') { x.beginPath(); x.moveTo(hx - 58, hy - 14); [[-46, -80], [-26, -46], [-12, -92], [6, -50], [24, -94], [36, -50], [56, -78], [60, -10]].forEach(([a, b]) => x.lineTo(hx + a, hy + b)); x.quadraticCurveTo(hx, hy - 44, hx - 58, hy - 14); x.fill(); }
  if (who === 'PLOY') { x.beginPath(); x.moveTo(hx - 60, hy - 4); x.quadraticCurveTo(hx - 54, hy - 66, hx, hy - 66); x.quadraticCurveTo(hx + 54, hy - 66, hx + 60, hy - 4); x.quadraticCurveTo(hx + 10, hy - 40, hx - 60, hy - 4); x.fill(); }
  if (who === 'BOSS') {
    x.beginPath(); x.moveTo(hx - 60, hy - 6); x.quadraticCurveTo(hx - 58, hy - 66, hx + 4, hy - 64); x.quadraticCurveTo(hx + 62, hy - 60, hx + 60, hy - 8); x.quadraticCurveTo(hx + 30, hy - 46, hx - 10, hy - 40); x.quadraticCurveTo(hx - 40, hy - 36, hx - 60, hy - 6); x.fill();
    x.fillStyle = 'rgba(200,200,210,.8)'; x.fillRect(hx - 58, hy - 22, 8, 16); x.fillRect(hx + 50, hy - 22, 8, 16);
  }
  if (who === 'MINT') { x.beginPath(); x.moveTo(hx - 60, hy - 8); x.quadraticCurveTo(hx - 50, hy - 68, hx + 6, hy - 64); x.quadraticCurveTo(hx + 58, hy - 58, hx + 60, hy - 6); x.quadraticCurveTo(hx - 8, hy - 50, hx - 60, hy - 8); x.fill(); }
  face(x, who, hx, hy, ex, talk, T);
  if (who === 'BOSS') { x.strokeStyle = INK; x.lineWidth = 5; x.beginPath(); x.arc(hx - 22, hy - 2, 17, 0, 7); x.moveTo(hx + 39, hy - 2); x.arc(hx + 22, hy - 2, 17, 0, 7); x.moveTo(hx - 5, hy - 2); x.lineTo(hx + 5, hy - 2); x.stroke(); }
}
function face(x, who, hx, hy, ex, talk, T) {
  const blink = (T * 0.6 + hash(hx) * 3) % 3.2 < 0.12;
  const eyeY = hy - 2, ey = (dx, f) => f(hx + dx, eyeY);
  x.fillStyle = INK; x.strokeStyle = INK; x.lineWidth = 6; x.lineCap = 'round';
  const dot = (cx, cy, r = 7) => { x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill(); };
  const big = (cx, cy) => { O(x, cx, cy, 16, '#fff', INK, 4); dot(cx, cy + 2, 6); };
  const arc = (cx, cy, up) => { x.beginPath(); x.arc(cx, cy + (up ? 6 : -4), 10, up ? Math.PI * 1.1 : .1 * Math.PI, up ? Math.PI * 1.9 : .9 * Math.PI); x.stroke(); };
  if (blink && !['shock', 'scared', 'dizzy', 'out'].includes(ex)) { L(x, [[hx - 32, eyeY], [hx - 14, eyeY]], 6, INK); L(x, [[hx + 14, eyeY], [hx + 32, eyeY]], 6, INK); }
  else if (ex === 'shock' || ex === 'scared') { big(hx - 22, eyeY); big(hx + 22, eyeY); }
  else if (ex === 'happy' || ex === 'grin' || ex === 'calm') { if (ex === 'calm') { L(x, [[hx - 32, eyeY + 2], [hx - 14, eyeY + 2]], 6, INK); L(x, [[hx + 14, eyeY + 2], [hx + 32, eyeY + 2]], 6, INK); } else { arc(hx - 22, eyeY, true); arc(hx + 22, eyeY, true); } }
  else if (ex === 'dizzy' || ex === 'out') { [[-22, 0], [22, 0]].forEach(([d]) => { L(x, [[hx + d - 9, eyeY - 9], [hx + d + 9, eyeY + 9]], 5, INK); L(x, [[hx + d + 9, eyeY - 9], [hx + d - 9, eyeY + 9]], 5, INK); }); }
  else if (ex === 'smug') { L(x, [[hx - 32, eyeY], [hx - 12, eyeY - 2]], 6, INK); L(x, [[hx + 12, eyeY - 2], [hx + 32, eyeY]], 6, INK); dot(hx - 20, eyeY + 6, 5); dot(hx + 22, eyeY + 6, 5); }
  else { dot(hx - 22, eyeY); dot(hx + 22, eyeY); }
  // คิ้ว
  if (ex === 'angry' || ex === 'determined') { L(x, [[hx - 36, eyeY - 26], [hx - 12, eyeY - 16]], 6, INK); L(x, [[hx + 36, eyeY - 26], [hx + 12, eyeY - 16]], 6, INK); }
  if (ex === 'scared' || ex === 'sad') { L(x, [[hx - 34, eyeY - 18], [hx - 12, eyeY - 26]], 5, INK); L(x, [[hx + 34, eyeY - 18], [hx + 12, eyeY - 26]], 5, INK); }
  // ปาก
  const my = hy + 30, o = cl(talk) * 16;
  if (ex === 'shock' || ex === 'scared') { x.beginPath(); x.ellipse(hx, my + 2, 12, 10 + o * .6, 0, 0, 7); x.fillStyle = '#5a1018'; x.fill(); x.lineWidth = 4; x.stroke(); }
  else if (ex === 'happy' || ex === 'grin') { x.beginPath(); x.moveTo(hx - 24, my - 6); x.quadraticCurveTo(hx, my + 22 + o, hx + 24, my - 6); x.closePath(); x.fillStyle = '#fff'; x.fill(); x.lineWidth = 4; x.stroke(); }
  else if (ex === 'sad' || ex === 'out') { x.beginPath(); x.arc(hx, my + 14, 14, 1.15 * Math.PI, 1.85 * Math.PI); x.lineWidth = 5; x.stroke(); }
  else if (o > 2) { x.beginPath(); x.ellipse(hx, my, 13, 4 + o * .6, 0, 0, 7); x.fillStyle = '#5a1018'; x.fill(); x.lineWidth = 4; x.stroke(); }
  else if (ex === 'smug') { L(x, [[hx - 14, my], [hx + 16, my - 6]], 5, INK); }
  else if (ex === 'breath') { x.beginPath(); x.ellipse(hx, my, 18, 12, 0, 0, 7); x.fillStyle = '#e88'; x.fill(); }
  else { L(x, [[hx - 12, my], [hx + 12, my]], 5, INK); }
  if (ex === 'breath') { O(x, hx - 40, hy + 20, 14, 'rgba(120,170,255,.6)'); O(x, hx + 40, hy + 20, 14, 'rgba(120,170,255,.6)'); }
}
function drawSit(x, C, cx, fy, ex, talk, T, pose) {
  const who = C.who, w = 8;
  x.translate(cx, fy);
  // นั่งกอดเข่า
  L(x, [[-20, -80], [40, -150], [60, -10]], w * 1.7, INK); L(x, [[20, -80], [70, -140], [90, -8]], w * 1.7, INK);
  x.beginPath(); x.roundRect(-56, -260, 112, 190, 40); x.fillStyle = C.shirt; x.fill(); x.strokeStyle = INK; x.lineWidth = w; x.stroke();
  L(x, [[30, -230], [70, -170], [70, -150]], w * 1.6, INK); O(x, 70, -150, 14, HEAD, INK, w * .7);
  if (pose === 'sitout') { x.font = `800 40px ${F}`; x.fillStyle = '#fff'; x.textAlign = 'center'; x.fillText('🍿', 110, -190); }
  drawHead(x, who, 0, -318, ex, talk, T, w);
  if (ex === 'dizzy') for (let i = 0; i < 3; i++) { const a = T * 3 + i * 2.1; x.font = `700 34px ${F}`; x.fillStyle = '#ffd34a'; x.textAlign = 'center'; x.fillText('★', Math.cos(a) * 70, -420 + Math.sin(a) * 16); }
}
function drawFaint(x, C, cx, fy, ex, T) {
  const who = C.who, w = 8;
  x.translate(cx, fy - 20);
  x.beginPath(); x.roundRect(-110, -55, 200, 100, 40); x.fillStyle = C.shirt; x.fill(); x.strokeStyle = INK; x.lineWidth = w; x.stroke();
  L(x, [[90, -10], [170, -20], [230, 0]], w * 1.7, INK);
  drawHead(x, who, -160, -20, 'dizzy', 0, T, w);
  for (let i = 0; i < 3; i++) { const a = T * 3 + i * 2.1; x.font = `700 34px ${F}`; x.fillStyle = '#ffd34a'; x.fillText('★', -170 + Math.cos(a) * 70, -110 + Math.sin(a) * 18); }
}

// ---------- ตัวหนังสือ ----------
function txt(x, t, cx, cy, size, fill, opt = {}) {
  x.save(); x.font = `${opt.weight || 800} ${size}px ${F}`; x.textAlign = opt.align || 'center'; x.textBaseline = 'middle'; x.lineJoin = 'round';
  if (opt.stroke) { x.lineWidth = opt.sw || size * .16; x.strokeStyle = opt.stroke; x.strokeText(t, cx, cy); }
  if (opt.glow) { x.shadowColor = opt.glow; x.shadowBlur = 30; }
  x.fillStyle = fill; x.fillText(t, cx, cy); x.restore();
}
function fit(x, t, size, maxW) { x.font = `800 ${size}px ${F}`; const w = x.measureText(t).width; return w > maxW ? Math.floor(size * maxW / w) : size; }
function nameTags(x, S) {
  if ((S.zoom || 1) > 1.05) return;
  ORDER.forEach(k => {
    const st = S.ch[k] || {}; if (st.hide) return;
    const C = CAST[k], cx = st.x != null ? st.x : C.x;
    const y = 1478 + (S.cabY || 0);
    x.save(); x.globalAlpha = st.out ? .55 : 1;
    x.font = `800 34px ${F}`; const w = x.measureText(C.name).width + 34;
    x.fillStyle = st.out ? '#555' : C.shirt; x.beginPath(); x.roundRect(cx - w / 2, y - 24, w, 48, 24); x.fill();
    txt(x, C.name, cx, y + 1, 34, '#fff');
    x.restore();
  });
}
function stamp(x, S) {
  if (!S.stamp) return;
  const st = S.ch[S.stamp.who] || {}, cx = st.x != null ? st.x : CAST[S.stamp.who].x, k = back(S.stamp.k * 1.6);
  const win = S.stamp.win;
  x.save(); x.translate(cx, 1090 + (S.cabY || 0)); x.rotate(-.18); x.scale(2.6 - 1.6 * k, 2.6 - 1.6 * k); x.globalAlpha = cl(S.stamp.k * 4);
  const col = win ? '#ffc94a' : '#ff3b30', label = win ? 'รอด!' : 'ตกรอบ';
  x.font = `900 64px ${F}`; const w = x.measureText(label).width + 50;
  x.strokeStyle = col; x.lineWidth = 9; x.beginPath(); x.roundRect(-w / 2, -50, w, 100, 14); x.stroke();
  x.fillStyle = win ? 'rgba(40,30,0,.55)' : 'rgba(60,0,0,.5)'; x.fill();
  txt(x, label, 0, 4, 64, col);
  x.restore();
}
function topBand(x, S) {
  if (S.banner && S.count == null) {
    const k = ease(S.bannerK == null ? 1 : S.bannerK * 3);
    x.save(); x.globalAlpha = k;
    x.font = `800 46px ${F}`; const w = x.measureText(S.banner).width + 70;
    x.fillStyle = 'rgba(255,255,255,.1)'; x.beginPath(); x.roundRect(540 - w / 2, 120 - 38, w, 76, 38); x.fill();
    x.strokeStyle = 'rgba(255,201,74,.7)'; x.lineWidth = 3; x.stroke();
    txt(x, S.banner, 540, 122, 46, '#f4efe8');
    x.restore();
  }
  if (S.title) {
    const k = S.titleK == null ? 1 : S.titleK;
    const [a, b] = S.title;
    const s1 = fit(x, a, 80, 960), s2 = fit(x, b, 132, 980);
    x.save(); x.globalAlpha = cl(k * 5);
    txt(x, a, 540, S.count != null ? 190 : 235, s1 * (0.8 + .2 * back(k * 3)), '#ffffff', {stroke: 'rgba(0,0,0,.55)'});
    txt(x, b, 540, 355, s2 * back(cl(k * 3 - .3)), '#ffc94a', {stroke: 'rgba(0,0,0,.6)', glow: 'rgba(255,170,60,.6)'});
    x.restore();
  }
  if (S.clock) {
    txt(x, '⏱', 380, 300, 70, '#fff');
    txt(x, S.clock, 600, 300, 120, '#ffffff', {stroke: 'rgba(0,0,0,.6)'});
  }
  if (S.day) txt(x, 'วันที่ ' + S.day, 540, 300, 120, '#ffffff', {stroke: 'rgba(0,0,0,.6)'});
  if (S.count != null) {
    const n = Math.ceil(S.count), f = S.count % 1;
    x.save(); x.globalAlpha = .95;
    O(x, 540, 370, 96, 'rgba(255,59,48,.92)');
    x.strokeStyle = '#fff'; x.lineWidth = 10; x.beginPath(); x.arc(540, 370, 110, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * f); x.stroke();
    txt(x, String(n), 540, 376, 130 * (1 + .25 * f), '#fff');
    x.restore();
    const lb = S.countLabel || 'พิมพ์ชื่อเลย! 👇';
    txt(x, lb, 540, 1680, fit(x, lb, 96, 980), '#ffc94a', {stroke: 'rgba(0,0,0,.75)', sw: 18});
  }
}
function bottom(x, S) {
  if (S.card) {
    const k = ease((S.cardK == null ? 1 : S.cardK) * 4);
    const lines = S.card.split('\n');
    x.save(); x.globalAlpha = k; x.translate(0, (1 - k) * 60);
    const h = 70 + lines.length * 92, y0 = Math.min(1555, 1860 - h);
    x.fillStyle = 'rgba(12,10,20,.82)'; x.beginPath(); x.roundRect(60, y0, 960, h, 34); x.fill();
    x.strokeStyle = S.cardCol || '#ffc94a'; x.lineWidth = 5; x.stroke();
    lines.forEach((l, i) => txt(x, l, 540, y0 + 80 + i * 92, fit(x, l, i === 0 ? 68 : 60, 880), i === 0 ? (S.cardCol || '#ffc94a') : '#ffffff'));
    x.restore();
    return;
  }
  if (S.sub) {
    const lines = S.sub.split('\n'), C = CAST[S.spk];
    if (C) {
      x.font = `800 38px ${F}`; const w = x.measureText(C.name).width + 40;
      x.fillStyle = C.shirt; x.beginPath(); x.roundRect(540 - w / 2, 1548, w, 54, 27); x.fill();
      txt(x, C.name, 540, 1576, 38, '#fff');
    }
    lines.forEach((l, i) => txt(x, l, 540, 1660 + i * 100, fit(x, l, 76, 980), i === lines.length - 1 && lines.length > 1 ? '#ffc94a' : '#ffffff', {stroke: 'rgba(0,0,0,.75)', sw: 16}));
  }
}
function prevBanner(x, S) {
  if (!S.prev) return;
  const k = ease(S.prevK * 4);
  x.save(); x.globalAlpha = k;
  x.fillStyle = 'rgba(255,201,74,.95)'; x.beginPath(); x.roundRect(110, 470, 860, 70, 35); x.fill();
  txt(x, S.prev, 540, 506, fit(x, S.prev, 40, 800), '#1a1400');
  x.restore();
}

// ฉากหน้าแบบข้ามไหล่ (ไหล่+ท้ายทอยผู้ฟัง มืดๆ ใกล้กล้อง)
function otsShoulder(x, S) {
  const C = CAST[S.ots.who]; if (!C) return;
  const sd = S.ots.side < 0 ? -1 : 1, cx = sd < 0 ? 40 : 1040, hx = cx - sd * 40;
  x.save();
  x.fillStyle = C.shirt; x.beginPath(); x.ellipse(cx, 1900, 300, 380, 0, 0, 7); x.fill();
  x.fillStyle = 'rgba(0,0,0,.6)'; x.fill();
  x.fillStyle = '#100c16'; x.beginPath(); x.arc(hx, 1330, 220, 0, 7); x.fill();               // ท้ายทอย (ผม)
  x.strokeStyle = 'rgba(255,220,170,.35)'; x.lineWidth = 8; x.beginPath(); x.arc(hx, 1330, 220, sd < 0 ? -1.3 : Math.PI + .3, sd < 0 ? -.3 : Math.PI + 1.3); x.stroke();  // แสงขอบ
  x.restore();
}
// ---------- รวมเฟรม ----------
let _grain = null;
function post(x, S) {
  const v = x.createRadialGradient(540, 1000, 420, 540, 1000, 1250);
  v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.62)'); x.fillStyle = v; x.fillRect(0, 0, W, H);
  if (!_grain) {
    _grain = [];
    for (let k = 0; k < 4; k++) {
      const c = document.createElement('canvas'); c.width = 540; c.height = 960; const g = c.getContext('2d');
      const id = g.createImageData(540, 960); for (let i = 0; i < id.data.length; i += 4) { const v2 = Math.random() * 255; id.data[i] = id.data[i + 1] = id.data[i + 2] = v2; id.data[i + 3] = 14; }
      g.putImageData(id, 0, 0); _grain.push(c);
    }
  }
  x.drawImage(_grain[Math.floor(S.T * 12) % 4], 0, 0, W, H);
  if (S.flash) { x.fillStyle = `rgba(255,255,255,${S.flash})`; x.fillRect(0, 0, W, H); }
}
function drawFrame(x, S) {
  const T = S.T || 0;
  x.save();
  const sh = S.shake || 0; if (sh) x.translate(Math.sin(T * 53) * sh, Math.cos(T * 47) * sh);
  // กล้อง: ซูมเข้าหาตัวละคร
  const z = S.zoom || 1, zx = S.zx || 540, zy = S.zy || 1100;
  x.translate(540, 1100); if (S.rot) x.rotate(S.rot); x.scale(z, z * (S.low ? 1.1 : 1)); x.translate(-zx, -zy);
  x.translate(Math.sin(T * .5) * 5, Math.cos(T * .4) * 4);
  const isRoom = S.set === 'room';
  const isForest = S.set === 'forest';
  const isOffice = S.set === 'office';
  if (isOffice) { office(x, S); officeLight(x, S, 'pre'); } else if (isForest) { forest(x, S); forestLight(x, S, 'pre'); } else if (isRoom) { room(x, S); roomLight(x, S, 'pre'); } else { shaft(x, S); cabin(x, S); lighting(x, S, 'pre'); }
  x.save(); x.translate(0, S.cabY || 0);
  ORDER.filter(k => (S.ch[k] || {}).out && !(S.ch[k] || {}).hide).forEach(k => character(x, k, S.ch[k], T));
  ORDER.filter(k => !(S.ch[k] || {}).out && !(S.ch[k] || {}).hide).forEach(k => character(x, k, S.ch[k], T));
  x.restore();
  if (isOffice) { officeFront(x, S); officeLight(x, S, 'post'); } else if (isForest) forestLight(x, S, 'post'); else if (isRoom) roomLight(x, S, 'post'); else lighting(x, S, 'post');
  nameTags(x, S); stamp(x, S);
  x.restore();
  if (S.ots) otsShoulder(x, S);
  post(x, S);
  topBand(x, S); prevBanner(x, S); bottom(x, S);
  if (S.progress != null) { x.fillStyle = 'rgba(255,255,255,.15)'; x.fillRect(0, 0, W, 10); x.fillStyle = '#ffc94a'; x.fillRect(0, 0, W * S.progress, 10); }
}
if (typeof module !== 'undefined') module.exports = {drawFrame, CAST};
