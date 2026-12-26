// ตัวละครสติกแมนแบบมีโครง (rig) — ท่าทางเป็น signal จึง tween ได้ลื่นด้วย easing ของ Revideo
import {createSignal, SimpleSignal, all, easeInOutCubic, TimingFunction, ThreadGenerator} from '@revideo/core';
import {Node, NodeProps} from '@revideo/2d';
import {C, INK, PB, T, TOD, clamp, dot, fs, limb, line, vec} from './ink';

export type Pose = {la: [number, number]; ra: [number, number]; ll: [number, number]; rl: [number, number]; lean?: number};
export const POSES: Record<string, Pose> = {
  stand: {la: [8, 4], ra: [-8, -4], ll: [4, 0], rl: [-4, 0]},
  point: {la: [8, 4], ra: [96, -6], ll: [10, 0], rl: [-12, 0]},
  shock: {la: [115, 30], ra: [-115, -30], ll: [10, 0], rl: [-10, 0], lean: -8},
  proud: {la: [60, 150], ra: [-60, -150], ll: [6, 0], rl: [-6, 0]},
  hold_up: {la: [150, 25], ra: [-150, -25], ll: [14, 0], rl: [-14, 0]},
  drop: {la: [70, 80], ra: [-20, -10], ll: [4, 0], rl: [-4, 0]},
  arms_crossed: {la: [50, 140], ra: [-50, -140], ll: [4, 0], rl: [-4, 0]},
  type: {la: [50, 40], ra: [62, 32], ll: [90, -10], rl: [80, -20]},
  reach: {la: [6, 2], ra: [92, -4], ll: [4, 0], rl: [-4, 0]},
  run: {la: [-50, -10], ra: [60, 110], ll: [40, -30], rl: [-40, -80], lean: 10},
  run2: {la: [50, 110], ra: [-50, -10], ll: [-40, -80], rl: [40, -30], lean: 10},
  cheer: {la: [160, 10], ra: [-160, -10], ll: [8, 0], rl: [-8, 0]},
  facepalm: {la: [8, 4], ra: [150, 60], ll: [4, 0], rl: [-4, 0], lean: 6},
};
const KEYS = ['la', 'ra', 'll', 'rl'] as const;

export interface StickProps extends NodeProps {
  who?: 'work' | 'boss' | 'guard';
  shirt?: string;                         // สีเสื้อ (เพื่อนร่วมงานคนอื่น)
  hair?: 'spiky' | 'long' | 'bob' | 'bald' | 'curly';
  glasses?: boolean;
  pose0?: string;
  expr0?: string;
  talkFn?: () => number;
}

export class Stick extends Node {
  public who: 'work' | 'boss' | 'guard';
  public shirtCol: string | null = null;
  public hairStyle = 'spiky';
  public glasses = false;
  public j: Record<string, SimpleSignal<number>> = {};
  public lean = createSignal(0);
  public expr = createSignal('normal');
  public bob = createSignal(1);           // 1 = หายใจขึ้นลง, 0 = นิ่ง
  public typing = createSignal(0);        // 1 = มือรัวคีย์บอร์ด
  public nod = createSignal(0);           // หัวพยัก
  public gesture = createSignal(1);       // ขยับแขนตามเสียงพูด
  public talkFn: () => number;
  public extra: ((ctx: CanvasRenderingContext2D, hl: [number, number], hr: [number, number]) => void) | null = null;

  public constructor(props: StickProps) {
    super(props);
    this.who = props.who ?? 'work';
    this.shirtCol = props.shirt ?? null; this.hairStyle = props.hair ?? 'spiky'; this.glasses = props.glasses ?? false;
    this.talkFn = props.talkFn ?? (() => 0);
    for (const k of KEYS) { this.j[k + '1'] = createSignal(0); this.j[k + '2'] = createSignal(0); }
    this.setPose(props.pose0 ?? 'stand');
    this.expr(props.expr0 ?? 'normal');
  }

  public setPose(name: string | Pose) {
    const P = typeof name === 'string' ? POSES[name] : name;
    for (const k of KEYS) { this.j[k + '1'](P[k][0]); this.j[k + '2'](P[k][1]); }
    this.lean(P.lean ?? 0);
  }

  /** เปลี่ยนท่าแบบลื่น (ใช้ easeOutBack ให้เด้งเกินนิดๆ แบบการ์ตูน) */
  public *toPose(name: string | Pose, d = 0.3, ease: TimingFunction = easeInOutCubic): ThreadGenerator {
    const P = typeof name === 'string' ? POSES[name] : name;
    const tw: ThreadGenerator[] = [];
    for (const k of KEYS) { tw.push(this.j[k + '1'](P[k][0], d, ease)); tw.push(this.j[k + '2'](P[k][1], d, ease)); }
    tw.push(this.lean(P.lean ?? 0, d, ease));
    yield* all(...tw);
  }

  /** วิ่งสลับขา n ก้าว */
  public *runSteps(n: number, step = 0.14): ThreadGenerator {
    for (let i = 0; i < n; i++) yield* this.toPose(i % 2 ? 'run' : 'run2', step);
  }

  protected async draw(ctx: CanvasRenderingContext2D) {
    ctx.save(); this.paint(ctx); ctx.restore();
    await super.draw(ctx);
  }

  private paint(ctx: CanvasRenderingContext2D) {
    const t = T(), talk = clamp(this.talkFn());
    const g = (k: string) => this.j[k]();
    const guard = this.who === 'guard', work = this.who !== 'boss';           // ยาม = เสื้อแขนสั้นแบบพนักงาน สีเทาฟ้า + หมวก
    let shirt = guard ? '#7f93ad' : work ? C.green : C.blue, shirtD = guard ? '#5b6b82' : work ? C.greenD : C.blueD;
    if (this.shirtCol) { shirt = this.shirtCol; shirtD = 'rgba(0,0,30,0.35)'; }
    const pants = guard ? '#2a3140' : work ? C.pantsW : C.pantsB;
    const br = Math.sin(t * 2 * Math.PI * 0.6) * 3 * this.bob();
    const rotDeg = this.rotation();
    // เงาตกพื้น (เฉพาะตอนยืน)
    if (Math.abs(rotDeg) < 1) {
      ctx.save(); ctx.translate(0, 6); ctx.scale(1, 0.18); ctx.beginPath(); ctx.arc(0, 0, 120, 0, Math.PI * 2); ctx.restore();
      ctx.fillStyle = 'rgba(0,0,26,0.28)'; ctx.fill();
    }
    ctx.translate(0, br); ctx.rotate(((this.lean() * Math.PI) / 180) * 0.6);
    const hip: [number, number] = [0, -175];
    // ขา
    for (const [side, key] of [[-1, 'll'], [1, 'rl']] as const) {
      const a1 = g(key + '1'), a2 = g(key + '2');
      const h0: [number, number] = [hip[0] + side * 20, hip[1]];
      const kv = vec(a1, 88), k: [number, number] = [h0[0] + kv[0], h0[1] + kv[1]];
      const fv = vec(a1 + a2, 86), f: [number, number] = [k[0] + fv[0], k[1] + fv[1]];
      limb(ctx, [h0, k, f], pants, 30);
      ctx.save(); ctx.translate(f[0], f[1]); ctx.rotate((-(a1 + a2) * Math.PI) / 180 * 0.5);
      fs(ctx, new PB().arc(14, 0, 26, 14), INK, 3); ctx.restore();
    }
    // แขน
    const bobT = this.typing() ? Math.sin(t * 40) * 6 : 0;
    const arm = (side: number, key: string): [number, number] => {
      let a1 = g(key + '1'), a2 = g(key + '2');
      if (talk > 0.05 && !this.typing() && this.gesture()) {         // ขยับแขนประกอบคำพูด
        const w = talk * this.gesture() * Math.sin(t * 7 + (side < 0 ? 0 : 1.7));
        a1 += side > 0 ? -w * 14 : w * 6; a2 += side > 0 ? -w * 10 : w * 4;
      }
      if (this.typing()) { a1 += side < 0 ? bobT : -bobT; a2 += side < 0 ? -bobT : bobT; }
      const s0: [number, number] = side < 0 ? [-44, -318] : [44, -318];
      const ev = vec(a1, 78), e: [number, number] = [s0[0] + ev[0], s0[1] + ev[1]];
      const hv = vec(a1 + a2, 74), h: [number, number] = [e[0] + hv[0], e[1] + hv[1]];
      if (work) {
        const sv = vec(a1, 30);
        limb(ctx, [s0, e, h], INK, 14); limb(ctx, [s0, [s0[0] + sv[0], s0[1] + sv[1]]], shirt, 30);
      } else limb(ctx, [s0, e, h], shirt, 30);
      // มือถุงมือ + นิ้วโป้ง
      ctx.save(); ctx.translate(h[0], h[1]); ctx.rotate((-(a1 + a2) * Math.PI) / 180);
      fs(ctx, new PB().arc(0, 0, 19, 21).z(), C.white, 6);
      ctx.save(); ctx.translate(-15, -6); ctx.rotate(-0.5); fs(ctx, new PB().arc(0, 0, 7, 10).z(), C.white, 5); ctx.restore();
      ctx.restore();
      return h;
    };
    const hl = arm(-1, 'la');
    // ลำตัว + เงาแบบ cel
    const torso = new PB().m(-62, -330).c(-70, -260, -58, -200, -52, -165).l(52, -165).c(58, -200, 70, -260, 62, -330)
      .c(30, -348, -30, -348, -62, -330).z();
    fs(ctx, torso, shirt, 7);
    ctx.save(); torso.trace(ctx, 0); ctx.clip();
    ctx.fillStyle = 'rgba(0,0,30,0.22)'; ctx.fillRect(18, -360, 80, 220);
    const night = TOD();                                          // แสงขอบตามฉาก: กลางวันอุ่น / กลางคืนฟ้า
    ctx.fillStyle = night > 0.5 ? 'rgba(150,195,255,0.45)' : 'rgba(255,236,190,0.40)'; ctx.fillRect(-70, -360, 16, 220);
    ctx.restore();
    if (!work) {
      fs(ctx, new PB().m(-24, -340).l(0, -280).l(24, -340).z(), C.white, 4);
      ctx.save(); ctx.translate(0, -322); ctx.rotate(Math.sin(t * 5.5) * 0.07 - this.lean() * 0.01); ctx.translate(0, 322);
      fs(ctx, new PB().m(0, -328).l(-11, -310).l(-8, -235).l(0, -222).l(8, -235).l(11, -310).z(), C.red, 4);
      ctx.restore();
      line(ctx, [[-30, -336], [-12, -250]], 5, C.blueD); line(ctx, [[30, -336], [12, -250]], 5, C.blueD);
    } else {
      fs(ctx, new PB().m(-28, -338).c(-10, -318, 10, -318, 28, -338), null, 6, shirtD);
    }
    fs(ctx, new PB().rect(-54, -182, 108, 16), INK, 3);
    const hr = arm(1, 'ra');
    if (this.extra) this.extra(ctx, hl, hr);
    // หัว
    ctx.save(); ctx.translate(0, -432);
    ctx.rotate(((this.lean() * Math.PI) / 180) * 0.3 + talk * Math.sin(t * 9) * 0.05 + this.nod() * 0.12);
    const head = new PB().arc(0, 0, 84, 84, 0, Math.PI * 2, 36).z();
    fs(ctx, head, C.white, 0);
    ctx.save(); head.trace(ctx, 0); ctx.clip();
    ctx.beginPath(); ctx.arc(0, 0, 90, 0, Math.PI * 2); ctx.fillStyle = '#ccd6eb'; ctx.fill();
    ctx.beginPath(); ctx.arc(-16, -14, 86, 0, Math.PI * 2); ctx.fillStyle = C.white; ctx.fill();
    ctx.beginPath(); ctx.arc(-40, -42, 18, 0, Math.PI * 2); ctx.fillStyle = 'rgba(255,255,255,0.9)'; ctx.fill();
    ctx.lineWidth = 10; ctx.strokeStyle = TOD() > 0.5 ? 'rgba(150,195,255,0.6)' : 'rgba(255,225,170,0.55)';
    ctx.beginPath(); ctx.arc(0, 0, 80, Math.PI * 0.75, Math.PI * 1.25); ctx.stroke();
    ctx.restore();
    fs(ctx, head, null, 10);
    if (guard) {
      fs(ctx, new PB().m(-88, -30).c(-80, -120, 80, -120, 88, -30).z(), '#2f3a55', 6);            // หมวกยาม
      fs(ctx, new PB().m(-20, -30).l(120, -30).l(110, -10).l(-20, -14).z(), '#1d2436', 5);         // ปีกหมวก
      fs(ctx, new PB().arc(0, -70, 12).z(), '#ffd41a', 3);
    } else if (work && this.hairStyle === 'long') {                 // ผมยาวตรง (หญิง)
      fs(ctx, new PB().m(-86, 10).c(-104, -120, 104, -120, 86, 10).l(100, 120).c(84, 132, 70, 128, 62, 116).l(70, -20)
        .c(40, -64, -40, -64, -70, -20).l(-62, 116).c(-70, 128, -84, 132, -100, 120).z(), INK, 4);
      fs(ctx, new PB().m(-74, -24).c(-40, -46, 40, -46, 74, -24).c(60, -100, -60, -100, -74, -24).z(), INK, 0);
    } else if (work && this.hairStyle === 'bob') {                  // ผมบ๊อบ
      fs(ctx, new PB().m(-90, 30).c(-110, -124, 110, -124, 90, 30).l(66, 34).l(72, -24).c(40, -58, -40, -58, -72, -24).l(-66, 34).z(), INK, 4);
    } else if (work && this.hairStyle === 'bald') {                 // หัวล้าน + ผมข้าง
      fs(ctx, new PB().m(-86, -4).c(-90, -36, -80, -50, -68, -56).l(-60, -20).z(), INK, 3);
      fs(ctx, new PB().m(86, -4).c(90, -36, 80, -50, 68, -56).l(60, -20).z(), INK, 3);
    } else if (work && this.hairStyle === 'curly') {                // ผมหยิก
      for (const [x, y, r] of [[-70, -40, 26], [-50, -72, 28], [-16, -90, 30], [20, -90, 30], [52, -72, 28], [72, -40, 26]] as const)
        fs(ctx, new PB().arc(x, y, r).z(), INK, 3);
    } else if (work) {
      const hair = new PB().m(-84, -6);
      for (const [x, y] of [[-86, -34], [-96, -58], [-64, -60], [-62, -92], [-30, -78], [-14, -112], [10, -82], [38, -108], [46, -74],
        [82, -80], [74, -44], [90, -24], [84, -6]]) hair.l(x, y);
      hair.c(60, -40, -60, -40, -84, -6).z();
      fs(ctx, hair, INK, 4);
    }
    face(ctx, this.expr(), talk, t);
    if (this.glasses) {
      for (const x of [-30, 30]) fs(ctx, new PB().arc(x, -4, 24).z(), 'rgba(200,230,255,0.25)', 6);
      line(ctx, [[-6, -4], [6, -4]], 6);
    }
    if (guard) fs(ctx, new PB().m(-6, 22).c(4, 12, 30, 12, 40, 22).c(30, 30, 4, 30, -6, 22).z(), INK, 0);   // หนวด
    ctx.restore();
  }
}

export function face(ctx: CanvasRenderingContext2D, expr: string, talk: number, t: number) {
  const ex = 14, L: [number, number] = [-26 + ex, -2], R: [number, number] = [28 + ex, -2];
  const blink = t % 3.7 < 0.1;
  if (['normal', 'angry', 'determined', 'grin', 'deadpan'].includes(expr)) {
    if (blink) { line(ctx, [[L[0] - 9, L[1]], [L[0] + 9, L[1]]]); line(ctx, [[R[0] - 9, R[1]], [R[0] + 9, R[1]]]); }
    else if (expr === 'deadpan') {
      line(ctx, [[L[0] - 12, L[1]], [L[0] + 12, L[1]]], 7); line(ctx, [[R[0] - 12, R[1]], [R[0] + 12, R[1]]], 7);
      dot(ctx, L[0] + 3, L[1] + 6, 5, 5); dot(ctx, R[0] + 3, R[1] + 6, 5, 5);
    } else if (expr === 'grin') {
      for (const p of [L, R]) line(ctx, [[p[0] - 12, p[1] + 4], [p[0], p[1] - 2], [p[0] + 12, p[1] + 4]], 7);
    } else { dot(ctx, L[0], L[1]); dot(ctx, R[0], R[1]); }
  }
  if (['angry', 'determined', 'grin'].includes(expr)) {
    line(ctx, [[L[0] - 18, L[1] - 34], [L[0] + 12, L[1] - 20]], 9); line(ctx, [[R[0] + 18, R[1] - 34], [R[0] - 12, R[1] - 20]], 9);
  }
  if (expr === 'shock') {
    for (const p of [L, R]) { fs(ctx, new PB().arc(p[0], p[1] - 4, 17).z(), C.white, 5); dot(ctx, p[0] + 2, p[1] - 2, 5, 6); }
    line(ctx, [[L[0] - 14, L[1] - 40], [L[0] + 10, L[1] - 46]]); line(ctx, [[R[0] - 10, R[1] - 46], [R[0] + 14, R[1] - 40]]);
  }
  if (expr === 'rage') {                     // โมโหสุดขีด: ตาโปนเส้นเลือดแดง + ปากอ้าฟันแหลม + สัญลักษณ์เส้นเลือดปูด
    for (const p of [L, R]) {
      fs(ctx, new PB().arc(p[0], p[1] - 6, 27).z(), C.white, 6);
      for (let k = 0; k < 6; k++) {
        const a = k * 1.05 + 0.3, r0 = 26, r1 = 12;
        line(ctx, [[p[0] + Math.cos(a) * r0, p[1] - 6 + Math.sin(a) * r0], [p[0] + Math.cos(a + 0.25) * r1, p[1] - 6 + Math.sin(a + 0.25) * r1]], 2.5, '#e0403c');
      }
      dot(ctx, p[0] + 2, p[1] - 6, 6, 6);
    }
    line(ctx, [[L[0] - 26, L[1] - 50], [L[0] + 16, L[1] - 30]], 11); line(ctx, [[R[0] + 26, R[1] - 50], [R[0] - 16, R[1] - 30]], 11);
    const mx = 16, my = 44, sh = 1 + 0.15 * clamp(talk);
    ctx.save(); ctx.translate(mx, my); ctx.scale(1, sh);
    const mouth = new PB().m(-46, -16).c(-20, -24, 24, -24, 50, -16).c(56, 10, 30, 40, 2, 40).c(-28, 40, -54, 12, -46, -16).z();
    fs(ctx, mouth, C.mouth, 6);
    ctx.beginPath(); ctx.ellipse(2, 26, 22, 10, 0, 0, Math.PI * 2); ctx.fillStyle = C.tongue; ctx.fill();
    const teeth = (y: number, dir: number) => {
      const p = new PB().m(-40, y);
      for (let i = 0; i < 7; i++) { const x = -40 + i * 13; p.l(x + 6.5, y + dir * 13).l(x + 13, y); }
      fs(ctx, p.z(), C.white, 3);
    };
    teeth(-16, 1); teeth(34, -1);
    ctx.restore();
    ctx.save(); ctx.translate(58, -58); ctx.rotate(0.3);
    for (const [sx, sy] of [[1, 1], [-1, 1], [1, -1], [-1, -1]] as const)
      line(ctx, [[sx * 6, sy * 18], [sx * 6, sy * 6], [sx * 18, sy * 6]], 5, '#e0403c');
    ctx.restore();
    return;
  }
  if (expr === 'happy') for (const p of [L, R]) line(ctx, [[p[0] - 12, p[1] + 4], [p[0], p[1] - 9], [p[0] + 12, p[1] + 4]], 7);
  if (expr === 'calm') for (const p of [L, R]) line(ctx, [[p[0] - 12, p[1] - 2], [p[0], p[1] + 6], [p[0] + 12, p[1] - 2]], 6);
  if (expr === 'dizzy') for (const p of [L, R]) {
    const sp = new PB().m(p[0], p[1]);
    for (let k = 1; k < 40; k++) { const a = k * 0.45 + t * 6, r = k * 0.42; sp.l(p[0] + r * Math.cos(a), p[1] + r * Math.sin(a)); }
    fs(ctx, sp, null, 4, INK, 0);
  }
  if (expr === 'tired') for (const p of [L, R]) { line(ctx, [[p[0] - 12, p[1] - 4], [p[0] + 12, p[1] - 4]]); dot(ctx, p[0], p[1] + 2, 6, 6); }
  // ปาก (ลิปซิงก์จากความดังเสียงพากย์)
  const mx = 16, my = 38, o = clamp(talk);
  const oval = (w: number, h: number) => fs(ctx, new PB().arc(mx, my + 4, w, h).z(), C.mouth, 4);
  if (['angry', 'determined', 'shock', 'happy', 'grin'].includes(expr)) {
    const base = ({angry: 0.7, determined: 0.35, shock: 0.8, happy: 0.6, grin: 0.3} as Record<string, number>)[expr];
    const oo = Math.max(base * (talk === 0 ? 0.4 : 0.6), o);
    if (expr === 'grin') {
      fs(ctx, new PB().m(mx - 34, my - 8).c(mx - 10, my + 26, mx + 20, my + 26, mx + 38, my - 12).z(), C.white, 5);
      line(ctx, [[mx - 30, my - 2], [mx + 34, my - 4]], 3); return;
    }
    oval(expr !== 'shock' ? 28 : 20, 6 + 30 * oo);
    if (oo > 0.3) { ctx.beginPath(); ctx.ellipse(mx, my + 4 + 14 * oo, 16, 8 * oo, 0, 0, Math.PI); ctx.fillStyle = C.tongue; ctx.fill(); }
    if (expr === 'angry') { ctx.fillStyle = C.white; ctx.fillRect(mx - 20, my + 4 - (6 + 30 * oo) + 2, 40, 8); }
  } else if (expr === 'calm') {
    o < 0.2 ? line(ctx, [[mx - 14, my], [mx, my + 6], [mx + 14, my]], 5) : oval(14, 4 + 14 * o);
  } else if (expr === 'dizzy' || expr === 'tired') {
    o > 0.15 ? oval(16, 4 + 16 * o) : line(ctx, [[mx - 20, my + 4], [mx - 8, my - 2], [mx + 4, my + 6], [mx + 18, my - 2]], 5);
  } else {
    o > 0.15 ? oval(18, 4 + 18 * o)
      : line(ctx, expr === 'deadpan' ? [[mx - 14, my + 2], [mx + 14, my + 2]] : [[mx - 14, my], [mx, my + 5], [mx + 14, my]], 6);
  }
}
