// ของประกอบฉากออฟฟิศ + เอฟเฟกต์การ์ตูน (วาดด้วย canvas, อ่าน T() ทุกเฟรม)
import {C, INK, PB, T, fs, lerp, line} from './ink';

type Ctx = CanvasRenderingContext2D;

export function papers(ctx: Ctx, x: number, y: number, n: number, w = 150, tilt = 0) {
  for (let k = 0; k < n; k++) {
    ctx.save(); ctx.translate(x + Math.sin(k * 1.7) * 6, y - k * 9); ctx.rotate(tilt + Math.sin(k * 2.3) * 0.03);
    fs(ctx, new PB().rect(-w / 2, -9, w, 9), k % 2 ? '#ffffff' : '#f2f5fa', 3, INK, 0.5); ctx.restore();
  }
}

export function cup(ctx: Ctx, x: number, y: number) {
  fs(ctx, new PB().m(x - 26, y - 60).l(x + 26, y - 60).l(x + 20, y).l(x - 20, y).z(), '#ffffff', 5);
  ctx.fillStyle = '#c8833f'; ctx.fillRect(x - 24, y - 44, 48, 16);
  fs(ctx, new PB().arc(x + 30, y - 34, 14, 14, -1.4, 1.4, 10), null, 5);
  // ไอร้อน
  const t = T();
  for (let k = 0; k < 2; k++) {
    const u = (t * 0.8 + k * 0.5) % 1;
    ctx.globalAlpha = 0.5 * (1 - u);
    line(ctx, [[x - 8 + k * 16, y - 70 - u * 40], [x - 2 + k * 16 + Math.sin(t * 4 + k) * 6, y - 95 - u * 40]], 4, '#ffffff');
    ctx.globalAlpha = 1;
  }
}

export function desk(ctx: Ctx, x: number, y: number, w: number) {
  fs(ctx, new PB().rect(x - w / 2, y, w, 30), '#d9dde6', 7);
  fs(ctx, new PB().rect(x - w / 2 + 20, y + 30, w - 40, 1480 - y - 30 + 400), '#aeb5c6', 7);
  fs(ctx, new PB().rect(x + w / 2 - 230, y + 70, 170, 90), '#c4cad8', 5);
}

export function monitor(ctx: Ctx, x: number, y: number, face = -1, glow = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(face, 1);
  fs(ctx, new PB().rect(-20, -70, 40, 70), '#3a3f50', 5);
  line(ctx, [[-90, 0], [90, 0]], 10);
  fs(ctx, new PB().rect(-40, -290, 180, 230), '#2d3142', 7);
  // หน้าจอกะพริบโค้ด
  const t = T();
  for (let r = 0; r < 7; r++) {
    const w = 30 + ((Math.sin(r * 3.1 + Math.floor(t * 6)) + 1) * 0.5) * 90;
    ctx.fillStyle = r % 3 ? 'rgba(140,220,255,0.55)' : 'rgba(255,220,120,0.55)'; ctx.fillRect(-20, -270 + r * 28, w, 10);
  }
  ctx.restore();
  if (glow > 0) {
    ctx.beginPath(); ctx.arc(x - 60 * face, y - 180, 160, 0, Math.PI * 2); ctx.fillStyle = `rgba(150,215,255,${0.12 * glow})`; ctx.fill();
  }
}

export function sweat(ctx: Ctx, x: number, y: number, s = 1, n = 2) {
  const t = T();
  for (let k = 0; k < n; k++) {
    const u = (t * 1.3 + k * 0.5) % 1;
    ctx.save(); ctx.translate(x + k * 34 * s, y + u * 60 * s); ctx.scale(s, s); ctx.globalAlpha = 1 - u * 0.6;
    fs(ctx, new PB().m(0, -26).c(16, -2, 14, 16, 0, 16).c(-14, 16, -16, -2, 0, -26).z(), C.sweat, 4); ctx.restore();
  }
}

export function bang(ctx: Ctx, col = C.red) {
  for (const dx of [0, 36]) {
    fs(ctx, new PB().m(dx - 10, -70).l(dx + 10, -70).l(dx + 5, -10).l(dx - 5, -10).z(), col, 4);
    fs(ctx, new PB().arc(dx, 8, 9).z(), col, 4);
  }
}

export function popLines(ctx: Ctx, col = C.yel) {
  for (const a of [-0.5, 0, 0.5]) {
    ctx.save(); ctx.rotate(a); fs(ctx, new PB().m(0, -30).l(14, -90).l(-6, -90).z(), col, 4); ctx.restore();
  }
}

export function swirl(ctx: Ctx) {
  ctx.scale(1, 0.45); ctx.rotate(T() * 5);
  for (let k = 0; k < 3; k++) fs(ctx, new PB().arc(0, 0, 30 + k * 22, 30 + k * 22, k, k + 4.2, 20), null, 6, INK, 0);
}

/** เส้นความเร็วรอบจอ (พิกัดจอ 1080x1920) */
export function speedLines(ctx: Ctx, a = 0.5) {
  let seed = Math.floor(T() * 12) * 9301 + 49297;
  const rnd = () => ((seed = (seed * 9301 + 49297) % 233280) / 233280);
  ctx.fillStyle = `rgba(255,255,255,${a})`;
  for (let i = 0; i < 26; i++) {
    const ang = rnd() * 6.28, r0 = 560 + rnd() * 140;
    ctx.beginPath(); ctx.moveTo(540 + r0 * Math.cos(ang), 960 + r0 * Math.sin(ang));
    ctx.lineTo(540 + 1500 * Math.cos(ang + 0.02), 960 + 1500 * Math.sin(ang + 0.02));
    ctx.lineTo(540 + 1500 * Math.cos(ang - 0.02), 960 + 1500 * Math.sin(ang - 0.02)); ctx.closePath(); ctx.fill();
  }
}

/** กระดาษปลิวตามฟิสิกส์ (u = วินาทีหลังเริ่มปลิว) */
export function flyingPaper(ctx: Ctx, u: number, n = 14, cx = 540, cy = 1350, spread = 1) {
  if (u < 0) return;
  let seed = 9;
  const rnd = () => ((seed = (seed * 9301 + 49297) % 233280) / 233280);
  for (let k = 0; k < n; k++) {
    const vx = (rnd() * 1400 - 700) * spread, vy = -500 - rnd() * 700, spin = rnd() * 12 - 6;
    const x = cx + vx * u, y = Math.min(cy + vy * u + 650 * u * u, 1700 + k * 8);
    ctx.save(); ctx.translate(x, y); ctx.rotate(spin * Math.min(u, 1.2));
    fs(ctx, new PB().rect(-44, -58, 88, 116), '#ffffff', 4);
    for (let j = 0; j < 4; j++) line(ctx, [[-30, -36 + j * 22], [30, -36 + j * 22]], 3, 'rgba(28,28,36,0.4)');
    ctx.restore();
  }
}

/** นาฬิกาหมุนเร็ว (time-lapse) */
export function clock(ctx: Ctx, x: number, y: number, ang: number) {
  fs(ctx, new PB().arc(x, y, 70).z(), '#ffffff', 7);
  line(ctx, [[x, y], [x + 50 * Math.sin(ang), y - 50 * Math.cos(ang)]], 7);
  line(ctx, [[x, y], [x + 32 * Math.sin(ang / 12), y - 32 * Math.cos(ang / 12)]], 9);
}

/** ฝุ่นฟุ้งตอนกระทบพื้น (u = วินาทีหลังกระทบ) */
export function dust(ctx: Ctx, u: number, n = 7, spread = 1) {
  if (u < 0 || u > 0.7) return;
  const k = u / 0.7;
  ctx.globalAlpha = 0.85 * (1 - k);
  for (let i = 0; i < n; i++) {
    const a = Math.PI + (i / (n - 1)) * Math.PI, r = (40 + 150 * Math.sqrt(k)) * spread;
    const x = Math.cos(a) * r * 1.4, y = Math.sin(a) * r * 0.35 - 10, rr = (22 + 30 * k) * (0.7 + 0.3 * Math.sin(i * 2.1));
    fs(ctx, new PB().arc(x, y, rr).z(), '#eef0f5', 4, INK, 0.5);
  }
  ctx.globalAlpha = 1;
}

/** ใบไม้ฉากหน้า (จะถูกเบลอให้ดูมีระยะชัดลึก) */
export function leaves(ctx: Ctx, n = 5) {
  for (let k = 0; k < n; k++) {
    ctx.save(); ctx.rotate(-1.1 + k * 0.42 + Math.sin(T() * 1.3 + k) * 0.03);
    const p = new PB().m(0, 0).c(-60, -150, 40, -300, 0, -420).c(90, -280, 70, -140, 0, 0).z();
    fs(ctx, p, k % 2 ? '#2f7d3a' : '#3f9a48', 0); ctx.restore();
  }
}

