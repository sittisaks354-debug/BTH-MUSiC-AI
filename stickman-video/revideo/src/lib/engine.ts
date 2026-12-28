// เครื่องยนต์ตอน (episode engine): กล้องหลายมุม, ลูกโป่งคำพูด, คำเสียงคอมิก, ฉากหลัง AI + parallax, ตัวรันช็อต
// ตอนใหม่ = ไฟล์เดียวใน scenes/ ที่เรียก makeEpisode(...)  (ดูตัวอย่าง scenes/office.tsx, scenes/meeting.tsx)
import {Img, Layout, Node, Rect, Txt, blur, makeScene2D} from '@revideo/2d';
import {ThreadGenerator, all, chain, createSignal, delay, easeInOutCubic, easeOutBack, easeOutCubic, useTime} from '@revideo/core';
import {C, INK, PB, Paint, T, TOD, fs} from './ink';
import {dust, leaves, papers} from './props';

export type Line = {spk: string; a: number; b: number; txt: string | null; pos: [number, number] | null; tail: [number, number] | null; env: number[]};
export type Shot = {name: string; start: number; D: number; lines: Line[]};
export type Key = [number | string, number, number, number, number, number];   // (เวลา, ซูม, cx, cy, เอียง°, ตัดชน)
export type Ctx = {world: Node; screen: Node; S: Shot; tod: typeof TOD};
export const FONT = 'Waree';

export let cur: Shot = {name: '', start: 0, D: 1, lines: []};
export let bgShow: (name: string, d?: number) => ThreadGenerator = function* () {};

export function ct(v: number | string, S: Shot) {          // "a0" / "b1+0.2" / "a1-0.25" = อิงจังหวะบทพูด
  if (typeof v === 'string') {
    const m = v.match(/^([ab])(\d+)([+-][\d.]+)?$/) as RegExpMatchArray; const L = S.lines[+m[2]];
    return (m[1] === 'a' ? L.a : L.b) + (m[3] ? +m[3] : 0);
  }
  return v <= 1 ? v * S.D : v;
}

// ---------------------------------------------------------------- ตัวช่วย
export const lt = () => T() - cur.start;                       // เวลาในช็อต
export const talk = (spk: string) => () => {                    // ลิปซิงก์จากความดังเสียงจริง
  const t = lt();
  for (const L of cur.lines) if (L.spk === spk && L.a <= t && t <= L.b) {
    const i = Math.floor((t - L.a) * 30), e = L.env;
    const w = e.slice(Math.max(0, i - 1), i + 2); return w.length ? w.reduce((a, b) => a + b, 0) / w.length : 0;
  }
  return 0;
};
export function* until(t: number): ThreadGenerator { while (useTime() < t - 1e-4) yield; }
export function* shake(node: Node, dur: number, amp: number): ThreadGenerator {
  const t0 = useTime(), y0 = node.y();                      // สั่นรอบตำแหน่งเดิม (ไม่ดีดกลับไป y=0)
  while (useTime() - t0 < dur) { const u = (useTime() - t0) / dur; node.y(y0 + Math.sin((useTime() - t0) * 90) * amp * (1 - u)); yield; }
  node.y(y0);
}
export const P = (painter: (c: CanvasRenderingContext2D) => void, props: any = {}) => new Paint({painter, ...props});

export function bigText(text: string, size: number, fill = '#ffffff', stroke = '#141418', sw = 10, props: any = {}) {
  return new Layout({layout: true, direction: 'column', alignItems: 'center', ...props,
    children: text.split('\n').map(r => new Txt({text: r, fontFamily: FONT, fontWeight: 700, fontSize: size, fill, stroke,
      lineWidth: sw * 2, strokeFirst: true, lineHeight: size * 1.3}))});
}

/** ยืด-ยุบตัว (squash & stretch) แล้วเด้งกลับ */
export function* squash(st: Node, amt = 0.12, d = 0.3): ThreadGenerator {
  const sx = st.scale.x(), sy = st.scale.y();
  yield* st.scale([sx * (1 + amt), sy * (1 - amt)], d * 0.35, easeOutCubic);
  yield* st.scale([sx, sy], d * 0.65, easeOutBack);
}
/** คำเสียงแบบคอมิก: เด้งเข้า สั่น แล้วจางหาย */
export function* sfxText(parent: Node, text: string, pos: [number, number], rot: number, size = 110, fill = '#ffd41a', hold = 0.5): ThreadGenerator {
  const n = bigText(text, size, fill, '#141418', 11, {position: pos, rotation: rot, scale: 0});
  parent.add(n);
  yield* n.scale(1, 0.18, easeOutBack);
  yield* all(n.rotation(rot + 4, hold * 0.5).to(rot, hold * 0.5), n.position.y(pos[1] - 20, hold));
  yield* all(n.opacity(0, 0.2), n.scale(1.2, 0.2));
  n.remove();
}
export const puff = (x: number, y: number, t0: number, spread = 1) => P(c => dust(c, lt() - t0, 7, spread), {position: [x, y]});

export function bubble(L: Line, box: boolean, shout = false) {
  const rows = (L.txt as string).split('\n');
  const r = new Rect({layout: true, direction: 'column', alignItems: 'center', padding: [24, 46, 30, 46],
    fill: box ? '#fffae1' : '#ffffff', stroke: INK, lineWidth: 7, radius: box ? 4 : 64,
    children: rows.map(t => new Txt({text: t, fontFamily: FONT, fontWeight: 700, fontSize: box ? 64 : 56, fill: '#141418', lineHeight: (box ? 64 : 56) * 1.3}))});
  const tail = L.tail ?? [0, 1];
  const tailP = (outer: boolean) => P(ctx => {
    const w = r.size().x, h = r.size().y, dir = tail[1] > 0 ? 1 : -1;
    const tx = tail[0] * w * 0.3, ex = tail[0] * w * 0.42, ey = dir * (h / 2 + 78), by = dir * (h / 2 - (outer ? 20 : 9));
    const p = outer ? new PB().m(tx - 36, by).l(tx + 36, by).l(ex, ey).z()
      : new PB().m(tx - 26, by).l(tx + 26, by).l(ex + (tail[0] > 0 ? -6 : 6), ey - dir * 13).z();
    fs(ctx, p, outer ? INK : '#ffffff', outer ? 8 : 0, INK, 0.6);
  });
  if (shout) {                                             // ลูกโป่งตะโกน (หนามแหลม) + สั่นตอนพูด
    r.fill(null); r.stroke(null);
    const burst = (outer: boolean) => P(ctx => {
      const w = r.size().x / 2 + 50, h = r.size().y / 2 + 44, n = 26, p = new PB();
      for (let i = 0; i < n; i++) {
        const a = (i / n) * Math.PI * 2, k = i % 2 ? 1 : 1.16 + 0.05 * Math.sin(i * 3.7);
        p.l(Math.cos(a) * w * k, Math.sin(a) * h * k);
      }
      const tx = tail[0] * w * 0.5, dir = tail[1] > 0 ? 1 : -1;
      if (outer) { fs(ctx, new PB().m(tx - 40, dir * h * 0.8).l(tx + 40, dir * h * 0.8).l(tail[0] * w * 0.8, dir * (h + 95)).z(), INK, 0); }
      fs(ctx, p.z(), outer ? INK : '#ffffff', 0);
      if (!outer) fs(ctx, new PB().m(tx - 28, dir * h * 0.8).l(tx + 28, dir * h * 0.8).l(tail[0] * w * 0.8 - tail[0] * 8, dir * (h + 80)).z(), '#ffffff', 0);
    }, outer ? {scale: 1.05} : {});
    const node = new Node({position: [L.pos[0], L.pos[1] + 45], scale: 0, children: [burst(true), burst(false), r]});
    node.rotation(() => { const t = lt(); return t > L.a && t < L.b ? Math.sin(t * 47) * 2.2 : 0; });
    return node;
  }
  return new Node({position: L.pos as [number, number], scale: 0, children: box ? [r] : [tailP(true), r, tailP(false)]});
}

export const holdStack = (n: number, wd = 170) => (ctx: CanvasRenderingContext2D, hl: [number, number], hr: [number, number]) =>
  papers(ctx, (hl[0] + hr[0]) / 2, Math.max(hl[1], hr[1]) + 75, n, wd);

export type EpisodeCfg = {
  name: string; timeline: any; title: string; ep: string;
  SCENES: Record<string, (c: Ctx) => ThreadGenerator>; SHOTCAM: Record<string, Key[]>;
  IMPACT?: Record<string, number[]>; SHOUT?: Record<string, number[]>; SHOT_BG: Record<string, string>;
  NO_BUBBLE?: string[];                                   // ช็อตที่ไม่ต้องมีลูกโป่งคำพูด (ฉากวาดข้อความเอง)
  FG?: string[]; BOX?: string[]; BG_EXTRA?: string[];
  ONE_BUBBLE?: boolean;      // ลูกโป่งเก่าหายเมื่อประโยคถัดไปเริ่ม (ตอนยาว/บทสนทนาหลายประโยค)
};

export function makeEpisode(cfg: EpisodeCfg) {
  const SHOTS = cfg.timeline.shots as Shot[], TOTAL = cfg.timeline.total as number;
  const {SCENES, SHOTCAM} = cfg, IMPACT = cfg.IMPACT ?? {}, SHOUT = cfg.SHOUT ?? {}, SHOT_BG = cfg.SHOT_BG;
  const FG = cfg.FG ?? [], BOX = cfg.BOX ?? [];
  const BG_NAMES = [...new Set(Object.values(SHOT_BG).concat(cfg.BG_EXTRA ?? []))];
  return makeScene2D(cfg.name, function* (view) {
    const camZ = createSignal(1), camX = createSignal(540), camY = createSignal(1056), camR = createSignal(0);
    const tod = TOD;
    const flash = createSignal(0), impact = createSignal(0);
    const world = new Node({});
    // ฉากหลัง AI หลายมุม: เลือกต่อช็อต + ครอสเฟด
    const bgs: Record<string, Img> = {};
    for (const n of BG_NAMES) bgs[n] = new Img({src: `/bg/ai/${n}.jpg`, position: [540, 960], width: 1300, height: 2310, opacity: 0});
    bgShow = function* (name: string, d = 0) {
      const tw: ThreadGenerator[] = [];
      for (const n of BG_NAMES) {
        const v = n === name ? 1 : 0;
        if (d <= 0) bgs[n].opacity(v); else if (n === name) { bgs[n].moveToTop(); bgs[n].opacity(0); tw.push(bgs[n].opacity(1, d, easeInOutCubic)); }
      }
      yield* all(...tw);
      if (d > 0) for (const n of BG_NAMES) if (n !== name) bgs[n].opacity(0);
    };
    // ชั้นภาพแบบ parallax: ฉากหลังขยับ 55% ของกล้อง, ตัวละคร 100%, ใบไม้ฉากหน้า 135% (เบลอ)
    const layer = (f: number, kids: Node[], props: any = {}) => new Node({y: 96, scale: () => 1 + (camZ() - 1) * f, rotation: () => camR(), ...props, children: [
      new Node({position: () => [-(540 + (camX() - 540) * f), -(1056 + (camY() - 1056) * f)], children: kids})]});
    const fgOn = createSignal(0);
    view.add(layer(0.55, BG_NAMES.map(n => bgs[n])));
    view.add(layer(1, [world]));
    view.add(layer(1.35, [
      P(c => leaves(c, 5), {position: [-40, 2000], scale: 1.6}),
      P(c => leaves(c, 4), {position: [1150, 2050], scale: [-1.4, 1.4]}),
    ], {filters: [blur(14)], opacity: () => fgOn()}));
    const shotScreen = new Node({});
    // แถบหัวเรื่องด้านบน (ฮุก + ชื่อซีรีส์) — ซ่อนตอนจบ
    const title = new Node({position: [540, 132], children: [          // แถบหัวเรื่อง: กว้างตามข้อความ (ไม่เกินจอ)
      new Rect({layout: true, padding: [16, 40], radius: 48, fill: '#141418', stroke: '#ffd41a', lineWidth: 5, children: [
        new Txt({text: cfg.title, fontFamily: FONT, fontWeight: 700, fontSize: cfg.title.length > 28 ? 42 : 50, fill: '#ffd41a'})]}),
      new Rect({position: [-300, -58], layout: true, padding: [6, 16], radius: 12, fill: '#e8262f', rotation: -4,
        children: [new Txt({text: cfg.ep, fontFamily: FONT, fontWeight: 700, fontSize: 24, fill: '#ffffff'})]}),
    ]});
    title.scale(0);
    view.add(new Node({position: [-540, -960], children: [
      shotScreen,
      new Rect({position: [540, 960], width: 1080, height: 1920, compositeOperation: 'soft-light',     // โทนสี: กลางวันอุ่น -> คืนน้ำเงิน
        fill: () => (tod() > 0.5 ? '#3c5aa0' : '#ffb070'), opacity: () => 0.35 + 0.25 * Math.abs(tod() - 0.5) * 2}),
      P(c => {                                   // ขอบมืด (vignette)
        const g = c.createRadialGradient(540, 960, 500, 540, 960, 1250);
        g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,20,0.45)'); c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
      }),
      new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#ffffff', opacity: () => flash()}),
      new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#ffffff', compositeOperation: 'difference', opacity: () => impact()}),
      new Rect({x: () => (1080 * T()) / TOTAL / 2, y: 6, width: () => (1080 * T()) / TOTAL, height: 12, fill: C.yel}),
      title,
    ]}));

    let done = false;
    function* clockLoop(): ThreadGenerator { while (!done) { T(useTime()); yield; } }

    function* camera(S: Shot): ThreadGenerator {
      const ks = SHOTCAM[S.name].map(k => [ct(k[0], S), k[1], k[2], k[3], k[4], k[5]] as number[]).sort((a, b) => a[0] - b[0]);
      const set = (k: number[]) => { camZ(k[1]); camX(k[2]); camY(k[3]); camR(k[4]); };
      set(ks[0]);
      for (let i = 1; i < ks.length; i++) {
        const k = ks[i], dt = k[0] - ks[i - 1][0];
        if (k[5] || dt <= 0.001) { yield* until(S.start + k[0]); set(k); }
        else yield* all(camZ(k[1], dt, easeInOutCubic), camX(k[2], dt, easeInOutCubic), camY(k[3], dt, easeInOutCubic), camR(k[4], dt, easeInOutCubic));
      }
    }

    const tasks0: ThreadGenerator[] = [];
    function* shots(): ThreadGenerator {
      for (const [i, S] of SHOTS.entries()) {
        cur = S;
        tasks0.push(bgShow(SHOT_BG[S.name], 0));
        fgOn(FG.includes(S.name) ? 1 : 0);
        if (i === 0) tasks0.push(title.scale(1, 0.35, easeOutBack));
        if (S.name === 'outro') tasks0.push(title.scale(0, 0.25));
        const content = new Node({}), screen = new Node({});
        world.add(content); shotScreen.add(screen);
        const tasks: ThreadGenerator[] = [...tasks0.splice(0), SCENES[S.name]({world: content, screen, S, tod}), camera(S), until(S.start + S.D)];
        for (const L of S.lines) {
          if (!L.txt || (cfg.NO_BUBBLE ?? []).includes(S.name)) continue;
          const bb = bubble(L, BOX.includes(S.name) || L.tail === null, (SHOUT[S.name] ?? []).includes(S.lines.indexOf(L))); screen.add(bb);
          tasks.push(delay(Math.max(0, L.a - 0.12), bb.scale(1, 0.24, easeOutBack)));
          const nx = S.lines.slice(S.lines.indexOf(L) + 1).find(M => M.txt);
          if (cfg.ONE_BUBBLE && nx) tasks.push(delay(Math.max(0, nx.a - 0.2), bb.scale(0, 0.14)));
        }
        for (const it of IMPACT[S.name] ?? []) tasks.push(delay(it, chain((function* () { impact(1); })(), until(S.start + it + 0.07), (function* () { impact(0); })())));
        if (i > 0) { flash(1); tasks.push(flash(0, 0.12)); }
        yield* all(...tasks);
        content.remove(); screen.remove();
      }
      done = true;
    }

    yield* all(clockLoop(), shots());
  });
}
