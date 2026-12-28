// เครื่องมือวาดเส้นแบบลายมือ (line boil) + ตัวช่วยพื้นฐาน — ใช้ร่วมกันทุกฉาก
import {createSignal, Vector2} from '@revideo/core';
import {Node, NodeProps} from '@revideo/2d';

export const T = createSignal(0);            // นาฬิกากลาง (วินาที) — อัปเดตทุกเฟรมจากฉาก
export const TOD = createSignal(0);          // 0 กลางวัน -> 1 กลางคืน (ใช้กับแสงขอบตัวละคร/โทนสี)
export const BOIL_FPS = 8;                    // เส้นสั่นเปลี่ยน 8 ครั้ง/วินาที

export const INK = '#1c1c24';
export const C = {
  green: '#73cc45', greenD: '#4d9929', blue: '#2b54a8', blueD: '#1a3675',
  pantsW: '#21212b', pantsB: '#1f2647', red: '#db1f24', sweat: '#8cccfa', yel: '#ffd41a',
  mouth: '#5a1a22', tongue: '#ff6b7a', white: '#ffffff',
};

export const clamp = (x: number, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const seg = (t: number, a: number, b: number) => (b !== a ? clamp((t - a) / (b - a)) : +(t >= a));
export const lerp = (a: number, b: number, u: number) => a + (b - a) * u;
export const vec = (a: number, L: number): [number, number] => {
  const r = (a * Math.PI) / 180;
  return [Math.sin(r) * L, Math.cos(r) * L];
};

function hash(x: number, y: number, f: number) {
  const s = Math.sin(x * 12.9898 + y * 78.233 + f * 37.719) * 43758.5453;
  return s - Math.floor(s);
}
export function wob(x: number, y: number, k = 1): [number, number] {
  const f = Math.floor(T() * BOIL_FPS);
  return [x + (hash(x, y, f) - 0.5) * 2.4 * k, y + (hash(y, x, f + 3) - 0.5) * 2.4 * k];
}

// ตัวสร้างเส้นทางเป็นจุด (แปลงโค้งเป็นจุด) เพื่อให้เส้นสั่นได้ทุกจุด
export class PB {
  pts: [number, number][] = [];
  closed = false;
  m(x: number, y: number) { this.pts.push([x, y]); return this; }
  l(x: number, y: number) { this.pts.push([x, y]); return this; }
  c(x1: number, y1: number, x2: number, y2: number, x: number, y: number, n = 10) {
    const [x0, y0] = this.pts[this.pts.length - 1];
    for (let i = 1; i <= n; i++) {
      const u = i / n, v = 1 - u;
      this.pts.push([v * v * v * x0 + 3 * v * v * u * x1 + 3 * v * u * u * x2 + u * u * u * x,
        v * v * v * y0 + 3 * v * v * u * y1 + 3 * v * u * u * y2 + u * u * u * y]);
    }
    return this;
  }
  arc(cx: number, cy: number, rx: number, ry = rx, a0 = 0, a1 = Math.PI * 2, n = 28) {
    for (let i = 0; i <= n; i++) {
      const a = a0 + ((a1 - a0) * i) / n;
      this.pts.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]);
    }
    return this;
  }
  rect(x: number, y: number, w: number, h: number) { return this.m(x, y).l(x + w, y).l(x + w, y + h).l(x, y + h).z(); }
  z() { this.closed = true; return this; }
  trace(ctx: CanvasRenderingContext2D, k = 1) {
    ctx.beginPath();
    this.pts.forEach(([x, y], i) => {
      const [a, b] = k ? wob(x, y, k) : [x, y];
      i ? ctx.lineTo(a, b) : ctx.moveTo(a, b);
    });
    if (this.closed) ctx.closePath();
  }
}

/** เติมสี + ขอบหมึกแบบลายมือ */
export function fs(ctx: CanvasRenderingContext2D, p: PB, fill: string | null, w = 6, ink = INK, k = 1) {
  p.trace(ctx, k);
  ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  if (fill) { ctx.fillStyle = fill; ctx.fill(); }
  if (w > 0) { ctx.strokeStyle = ink; ctx.lineWidth = w; ctx.stroke(); }
}

/** แขน/ขาแบบท่อหนา มีขอบหมึก */
export function limb(ctx: CanvasRenderingContext2D, pts: [number, number][], col: string, w: number) {
  const p = new PB(); pts.forEach(([x, y]) => p.l(x, y));
  ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  p.trace(ctx); ctx.strokeStyle = INK; ctx.lineWidth = w + 9; ctx.stroke();
  if (col !== INK) { p.trace(ctx, 0.5); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.stroke(); }
}

export function dot(ctx: CanvasRenderingContext2D, x: number, y: number, w = 9, h = 13, col = INK) {
  ctx.beginPath(); ctx.ellipse(x, y, w, h, 0, 0, Math.PI * 2); ctx.fillStyle = col; ctx.fill();
}
export function line(ctx: CanvasRenderingContext2D, pts: [number, number][], w = 6, col = INK) {
  const p = new PB(); pts.forEach(([x, y]) => p.l(x, y)); fs(ctx, p, null, w, col, 0.6);
}

/** โหนดวาดอิสระ: ส่งฟังก์ชันวาด canvas เข้ามา (อ่าน signal ได้ทุกเฟรม) */
export interface PaintProps extends NodeProps { painter?: (ctx: CanvasRenderingContext2D) => void }
export class Paint extends Node {
  public painter: (ctx: CanvasRenderingContext2D) => void;
  public constructor(props: PaintProps) {
    super(props);
    this.painter = props.painter ?? (() => {});
  }
  protected async draw(ctx: CanvasRenderingContext2D) {
    ctx.save(); this.painter(ctx); ctx.restore();
    await super.draw(ctx);
  }
}

export type V2 = [number, number] | Vector2;
