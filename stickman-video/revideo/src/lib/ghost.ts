// ตัวละครผี "พี่ศรี": ลอยได้ ผมยาวดำ ชุดขาวซีดชายพลิ้ว — หน้าใช้ชุดสีหน้าเดียวกับสติกแมน
import {Node, NodeProps} from '@revideo/2d';
import {SimpleSignal, ThreadGenerator, all, createSignal} from '@revideo/core';
import {INK, PB, T, clamp, fs, limb, vec} from './ink';
import {face} from './stick';

export class Ghost extends Node {
  public expr = createSignal('calm');
  public hair = createSignal(0);          // 0 = เห็นหน้า, 1 = ผมปิดหน้าหมด (โหมดหลอน)
  public glow = createSignal(0.5);        // แสงเรืองรอบตัว
  public float = createSignal(1);         // ลอยขึ้นลง
  public armL: SimpleSignal<number> = createSignal(20);
  public armR: SimpleSignal<number> = createSignal(-20);
  public talkFn: () => number;
  public extra: ((ctx: CanvasRenderingContext2D, hl: [number, number], hr: [number, number]) => void) | null = null;
  public dress = '#eef3fb';               // สีชุด (แยกผีแต่ละแผนก)
  public acc = '';                        // เครื่องประดับ: 'glasses' | 'tie' | 'bun'

  public constructor(props: NodeProps & {talkFn?: () => number; expr0?: string; hair0?: number; dress?: string; acc?: string}) {
    super(props);
    if (props.dress) this.dress = props.dress; this.acc = props.acc ?? '';
    this.talkFn = props.talkFn ?? (() => 0);
    this.expr(props.expr0 ?? 'calm'); this.hair(props.hair0 ?? 0);
  }

  public *arms(l: number, r: number, d = 0.3): ThreadGenerator { yield* all(this.armL(l, d), this.armR(r, d)); }

  protected async draw(ctx: CanvasRenderingContext2D) {
    ctx.save(); this.paint(ctx); ctx.restore();
    await super.draw(ctx);
  }

  private paint(c: CanvasRenderingContext2D) {
    const t = T(), talk = clamp(this.talkFn()), hv = clamp(this.hair());
    const fl = Math.sin(t * 2.2) * 14 * this.float();
    c.translate(0, fl);
    // แสงเรือง
    const g = this.glow();
    if (g > 0.01) {
      const gr = c.createRadialGradient(0, -330, 30, 0, -330, 360);
      gr.addColorStop(0, `rgba(170,230,255,${0.45 * g})`); gr.addColorStop(1, 'rgba(170,230,255,0)');
      c.fillStyle = gr; c.fillRect(-380, -700, 760, 760);
    }
    // ผมด้านหลัง (ยาวถึงเอว)
    const sw = Math.sin(t * 3) * 8;
    fs(c, new PB().m(-92, -440).c(-120, -330, -110, -230, -96 + sw, -150).l(96 + sw, -150).c(110, -230, 120, -330, 92, -440).z(), '#14141c', 4);
    // ชุดขาว ชายพลิ้วไม่มีขา
    const dress = new PB().m(-58, -340).c(-80, -240, -96, -120, -110, -20);
    for (let k = 0; k <= 6; k++) {
      const x = -110 + k * 36.7, y = -20 + (k % 2 ? -34 : 6) + Math.sin(t * 5 + k) * 10;
      dress.l(x, y);
    }
    dress.c(96, -120, 80, -240, 58, -340).c(30, -356, -30, -356, -58, -340).z();
    c.globalAlpha *= 0.96;
    fs(c, dress, this.dress, 7);
    if (this.acc === 'tie') { fs(c, new PB().m(-10, -336).l(10, -336).l(16, -230).l(0, -206).l(-16, -230).z(), '#5a1a2a', 4); }
    c.fillStyle = 'rgba(120,150,200,0.22)'; c.fillRect(20, -340, 60, 300);
    // แขนผอมขาวซีด
    const sh: Record<string, [number, number]> = {L: [-56, -318], R: [56, -318]};
    const hands: Record<string, [number, number]> = {};
    for (const [k, a, side] of [['L', this.armL(), -1], ['R', this.armR(), 1]] as const) {
      const v = vec(a + side * 0, 140), p: [number, number] = [sh[k][0] + v[0] * -side * -1, sh[k][1] + v[1]];
      // a = องศาจากแนวดิ่งลง (บวก = กางออก)
      const vv = vec(side * a, 140); const hnd: [number, number] = [sh[k][0] + vv[0], sh[k][1] + vv[1]];
      void p; hands[k] = hnd;
      limb(c, [sh[k], [(sh[k][0] + hnd[0]) / 2, (sh[k][1] + hnd[1]) / 2], hnd], '#e4ebf6', 22);
      fs(c, new PB().arc(hnd[0], hnd[1], 15).z(), '#f4f7fc', 4);
    }
    if (this.extra) this.extra(c, hands.L, hands.R);
    // หัว
    c.save(); c.translate(0, -430); c.rotate(talk * Math.sin(t * 9) * 0.04);
    const head = new PB().arc(0, 0, 80, 84, 0, Math.PI * 2, 36).z();
    fs(c, head, '#e8eef9', 0);
    c.save(); head.trace(c, 0); c.clip();
    c.beginPath(); c.arc(-14, -10, 84, 0, Math.PI * 2); c.fillStyle = '#f6f9ff'; c.fill();
    c.restore();
    fs(c, head, null, 9);
    // ขอบตาคล้ำ (ผี) + หน้า
    c.fillStyle = 'rgba(90,100,150,0.25)';
    c.beginPath(); c.ellipse(-12, 4, 20, 14, 0, 0, Math.PI * 2); c.fill();
    c.beginPath(); c.ellipse(42, 4, 20, 14, 0, 0, Math.PI * 2); c.fill();
    face(c, this.expr(), talk, t);
    if (this.acc === 'glasses') {
      c.lineWidth = 6; c.strokeStyle = '#141418';
      c.beginPath(); c.arc(-12, 0, 26, 0, Math.PI * 2); c.moveTo(68, 0); c.arc(42, 0, 26, 0, Math.PI * 2); c.moveTo(14, -2); c.lineTo(16, -2); c.stroke();
    }
    if (this.acc === 'bun') fs(c, new PB().arc(0, -104, 34).z(), '#14141c', 4);
    // ผมหน้าม้า + ม่านผมปิดหน้า (hv)
    fs(c, new PB().m(-86, -10).c(-90, -80, -40, -100, 0, -96).c(40, -100, 90, -80, 86, -10).c(60, -50, -60, -50, -86, -10).z(), '#14141c', 4);
    if (hv > 0.01) {
      const yb = -40 + 180 * hv;
      const cur = new PB().m(-88, -40);
      for (let k = 0; k <= 8; k++) cur.l(-88 + k * 22, yb + (k % 2 ? 10 : -6) + Math.sin(t * 4 + k) * 4);
      cur.l(88, -40).c(60, -70, -60, -70, -88, -40).z();
      fs(c, cur, '#14141c', 4);
      // ตาแดงแวบลอดผม
      if (hv > 0.6 && Math.sin(t * 7) > 0.2) {
        c.fillStyle = '#ff3030'; c.beginPath(); c.arc(-14, 6, 6, 0, Math.PI * 2); c.arc(40, 6, 6, 0, Math.PI * 2); c.fill();
      }
    }
    c.restore();
    void INK;
  }
}
