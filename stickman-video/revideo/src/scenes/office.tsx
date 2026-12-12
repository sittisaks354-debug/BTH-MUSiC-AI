// "งานด่วน" — มนุษย์เงินเดือน EP1 (Revideo)
// จังหวะเวลา/เสียงพากย์มาจาก Python (export_timeline.py) -> src/timeline.json
import {Img, Layout, Node, Rect, Txt, blur, makeScene2D} from '@revideo/2d';
import {
  ThreadGenerator, all, chain, createSignal, delay, easeInCubic, easeInOutCubic, easeInQuad, easeOutBack, easeOutCubic,
  useTime,
} from '@revideo/core';
import tl from '../timeline.json';
import {C, INK, PB, Paint, T, TOD, clamp, fs, lerp, seg} from '../lib/ink';
import {bang, clock, cup, desk, dust, flyingPaper, leaves, monitor, papers, popLines, speedLines, sweat, swirl} from '../lib/props';
import {Stick} from '../lib/stick';

type Line = {spk: string; a: number; b: number; txt: string | null; pos: [number, number] | null; tail: [number, number] | null; env: number[]};
type Shot = {name: string; start: number; D: number; lines: Line[]};
const SHOTS = (tl as any).shots as Shot[];
const TOTAL = (tl as any).total as number;
const FONT = 'Waree';

// ---------------------------------------------------------------- กล้องหลายมุม (เหมือน v3: เวลา, ซูม, cx, cy, เอียง°, ตัดชน)
type Key = [number | string, number, number, number, number, number];
const SHOTCAM: Record<string, Key[]> = {
  order: [[0, 1.12, 540, 1150, 0, 0], [0.75, 1.15, 540, 1120, 0, 0], ['a0', 1.7, 380, 1010, 0, 1], ['b0', 1.82, 400, 1000, 0, 0],
    ['b0+0.1', 1.9, 720, 1010, -7, 1], [1, 2.0, 720, 1010, -7, 0]],
  rush: [[0, 1.3, 520, 1150, 0, 0], ['a0', 1.6, 430, 1000, 0, 1], ['b0', 1.7, 440, 1000, 0, 0], ['b0+0.1', 2.4, 620, 1235, 4, 1], [1, 2.6, 620, 1235, 4, 0]],
  timelapse: [[0, 1.15, 540, 1120, 0, 0], [1, 1.3, 500, 1100, 0, 0]],
  done: [[0, 1.15, 560, 1150, 0, 0], ['a0', 1.7, 350, 1010, 0, 1], ['b0', 1.75, 350, 1010, 0, 0], ['b0+0.15', 1.8, 790, 1010, 0, 1], [1, 1.9, 790, 1010, 0, 0]],
  more: [[0, 1.15, 560, 1150, 0, 0], ['a0', 1.75, 790, 990, 0, 1], [1.3, 1.8, 790, 990, 0, 0], [1.31, 1.1, 540, 1050, 0, 1],
    [2.3, 1.15, 540, 1050, 0, 0], [2.31, 1.8, 330, 960, -6, 1], [1, 1.95, 330, 960, -6, 0]],
  collapse: [[0, 1.15, 600, 1250, 0, 0], [0.8, 1.2, 600, 1250, 0, 0], [0.81, 1.7, 280, 1580, 8, 1], [1, 1.85, 280, 1580, 8, 0]],
  resign: [[0, 1.12, 540, 1250, 0, 0], ['a0', 1.6, 300, 1560, 0, 1], ['b0', 1.65, 300, 1560, 0, 0], ['a1', 1.75, 860, 1020, 0, 1],
    ['b1+0.1', 1.8, 860, 1020, 0, 0], ['b1+0.15', 2.2, 860, 1010, 5, 1], [1, 2.3, 860, 1010, 5, 0]],
  outro: [[0, 1.0, 540, 1056, 0, 0], [1, 1.0, 540, 1056, 0, 0]],
};
const IMPACT: Record<string, number[]> = {order: [0.75], more: [1.75], collapse: [0.75]};

function ct(v: number | string, S: Shot) {
  if (typeof v === 'string') {
    const [k, off] = v.split('+'); const L = S.lines[+k[1]];
    return (k[0] === 'a' ? L.a : L.b) + (off ? +off : 0);
  }
  return v <= 1 ? v * S.D : v;
}

// ---------------------------------------------------------------- ตัวช่วย
let cur: Shot = SHOTS[0];
const lt = () => T() - cur.start;                       // เวลาในช็อต
const talk = (spk: string) => () => {                    // ลิปซิงก์จากความดังเสียงจริง
  const t = lt();
  for (const L of cur.lines) if (L.spk === spk && L.a <= t && t <= L.b) {
    const i = Math.floor((t - L.a) * 30), e = L.env;
    const w = e.slice(Math.max(0, i - 1), i + 2); return w.length ? w.reduce((a, b) => a + b, 0) / w.length : 0;
  }
  return 0;
};
function* until(t: number): ThreadGenerator { while (useTime() < t - 1e-4) yield; }
function* shake(node: Node, dur: number, amp: number): ThreadGenerator {
  const t0 = useTime();
  while (useTime() - t0 < dur) { const u = (useTime() - t0) / dur; node.y(Math.sin((useTime() - t0) * 90) * amp * (1 - u)); yield; }
  node.y(0);
}
const P = (painter: (c: CanvasRenderingContext2D) => void, props: any = {}) => new Paint({painter, ...props});

function bigText(text: string, size: number, fill = '#ffffff', stroke = '#141418', sw = 10, props: any = {}) {
  return new Layout({layout: true, direction: 'column', alignItems: 'center', ...props,
    children: text.split('\n').map(r => new Txt({text: r, fontFamily: FONT, fontWeight: 700, fontSize: size, fill, stroke,
      lineWidth: sw * 2, strokeFirst: true, lineHeight: size * 1.3}))});
}

/** ยืด-ยุบตัว (squash & stretch) แล้วเด้งกลับ */
function* squash(st: Node, amt = 0.12, d = 0.3): ThreadGenerator {
  const sx = st.scale.x(), sy = st.scale.y();
  yield* st.scale([sx * (1 + amt), sy * (1 - amt)], d * 0.35, easeOutCubic);
  yield* st.scale([sx, sy], d * 0.65, easeOutBack);
}
/** คำเสียงแบบคอมิก: เด้งเข้า สั่น แล้วจางหาย */
function* sfxText(parent: Node, text: string, pos: [number, number], rot: number, size = 110, fill = '#ffd41a', hold = 0.5): ThreadGenerator {
  const n = bigText(text, size, fill, '#141418', 11, {position: pos, rotation: rot, scale: 0});
  parent.add(n);
  yield* n.scale(1, 0.18, easeOutBack);
  yield* all(n.rotation(rot + 4, hold * 0.5).to(rot, hold * 0.5), n.position.y(pos[1] - 20, hold));
  yield* all(n.opacity(0, 0.2), n.scale(1.2, 0.2));
  n.remove();
}
const puff = (x: number, y: number, t0: number, spread = 1) => P(c => dust(c, lt() - t0, 7, spread), {position: [x, y]});
const SHOUT: Record<string, number[]> = {order: [0], more: [0], resign: [1]};

function bubble(L: Line, box: boolean, shout = false) {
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

// ---------------------------------------------------------------- ฉาก
type Ctx = {world: Node; screen: Node; S: Shot; tod: ReturnType<typeof createSignal<number>>};

function* scOrder({world, screen}: Ctx): ThreadGenerator {
  const boss = new Stick({who: 'boss', position: [-260, 1640], scale: [1.55, 1.55], pose0: 'run', expr0: 'angry', talkFn: talk('BOSS')});
  const work = new Stick({who: 'work', position: [735, 1640], scale: [-1.5, 1.5], talkFn: talk('WORK')});
  const b = P(c => bang(c), {position: [180, 760], rotation: -11, scale: 0});
  const pl = P(c => popLines(c), {position: [560, 900], rotation: 52, scale: 0});
  const sw = P(c => sweat(c, 820, 870), {opacity: 0});
  world.add([work, boss, b, pl, sw, puff(300, 1640, 0.62, 0.9)]);
  const sl = P(c => speedLines(c, 0.35)); screen.add(sl);
  boss.bob(0);
  yield* all(
    delay(0.1, boss.position.x(330, 0.55, easeOutCubic)),
    delay(0.1, boss.runSteps(4, 0.13)),
    delay(0.62, boss.toPose('point', 0.28, easeOutBack)),
    delay(0.7, () => { boss.bob(1); sl.remove(); }),
    delay(0.75, work.toPose('shock', 0.22, easeOutBack)),
    delay(0.78, () => work.expr('shock')),
    delay(0.8, b.scale(1, 0.22, easeOutBack)),
    delay(0.85, pl.scale(0.8, 0.22, easeOutBack)),
    delay(0.8, sw.opacity(1, 0.1)),
    sfxText(world, 'ฟิ้ว!', [215, 1200], -10, 100, '#ffffff', 0.25),
    delay(0.62, squash(boss, 0.1, 0.3)),
    delay(0.75, squash(work, -0.08, 0.35)),
  );
}

function* scRush({world, screen, S, tod}: Ctx, timelapse = false): ThreadGenerator {
  const w = new Stick({who: 'work', position: [380, 1600], scale: [1.5, 1.5], pose0: 'type', expr0: 'determined', talkFn: talk('WORK')});
  w.typing(1); w.bob(0);
  const D = S.D;
  const deskP = P(c => {
    const t = lt();
    desk(c, 600, 1240, 1000); monitor(c, 800, 1240, -1, 1);
    fs(c, new PB().rect(520, 1222, 190, 18), '#3a3f50', 4);
    const n = timelapse ? 4 + Math.floor(30 * seg(t, 0.3, D)) : 6;
    papers(c, 220, 1236, n, 150); papers(c, 960, 1236, Math.floor(n / 2) + 3, 130);
    const cups = timelapse ? 1 + Math.floor(4 * seg(t, 0.2, D - 0.4)) : 1;
    for (let k = 0; k < cups; k++) cup(c, 420 + k * 62, 1236);
    sweat(c, 520, 860, 1, 3);
    if (timelapse) clock(c, 170, 1060, lerp(0, 16 * Math.PI, seg(t, 0.3, D - 0.3)));
  });
  world.add([w, deskP]);
  if (timelapse) {
    screen.add(P(c => speedLines(c, 0.25)));
    tod(0);
    yield* all(delay(0.4, tod(1, D - 0.9, easeInOutCubic)),
      delay(0.3, chain(bgShow('desk_sunset', (D - 0.8) * 0.45), bgShow('desk_night', (D - 0.8) * 0.45))));
  } else {
    tod(0.15);
    // หัวพยักตอนรับคำสั่ง + เสียงพิมพ์รัว
    yield* all(delay(0.3, chain(w.nod(1, 0.12), w.nod(-0.3, 0.12), w.nod(0, 0.15))),
      delay(S.lines[0].b - 0.3, sfxText(world, 'แป๊ะๆๆ', [640, 1150], 8, 64, '#ffffff', 0.6)));
  }
}

const holdStack = (n: number, wd = 170) => (ctx: CanvasRenderingContext2D, hl: [number, number], hr: [number, number]) =>
  papers(ctx, (hl[0] + hr[0]) / 2, Math.max(hl[1], hr[1]) + 75, n, wd);

function* scDone({world, tod}: Ctx): ThreadGenerator {
  tod(1);
  const w = new Stick({who: 'work', position: [340, 1640], scale: [1.5, 1.5], pose0: 'proud', expr0: 'happy', talkFn: talk('WORK')});
  w.extra = holdStack(12, 150);
  const boss = new Stick({who: 'boss', position: [790, 1640], scale: [-1.55, 1.55], pose0: 'arms_crossed', expr0: 'calm'});
  const p1 = P(c => popLines(c), {position: [150, 860], rotation: -34, scale: 0});
  const p2 = P(c => popLines(c), {position: [560, 850], rotation: 34, scale: 0});
  world.add([w, boss, p1, p2, puff(340, 1640, 0.5, 0.8)]);
  yield* all(
    chain(squash(w, 0.1, 0.12), w.position.y(1570, 0.16, easeOutCubic), w.position.y(1640, 0.16, easeInCubic), squash(w, 0.14, 0.3)),   // กระโดดดีใจ
    delay(0.1, sfxText(world, 'เย้!', [180, 1080], -12, 96, '#7cff6b', 0.6)),
    delay(0.3, p1.scale(0.8, 0.3, easeOutBack)), delay(0.4, p2.scale(0.8, 0.3, easeOutBack)),
    delay(1.6, chain(boss.nod(1, 0.15), boss.nod(0, 0.2))),
  );
}

function* scMore({world, tod}: Ctx): ThreadGenerator {
  tod(1);
  const rig = new Node({}); world.add(rig);
  const w = new Stick({who: 'work', position: [330, 1640], scale: [1.5, 1.5], pose0: 'proud', expr0: 'happy'});
  const stack = new Node({y: -1100, opacity: 0, children: [
    P(c => papers(c, 330, 868, 46, 230)),
    bigText('10', 150, '#dc1e28', '#ffffff', 10, {position: [480, 588], rotation: 9}),
  ]});
  const boss = new Stick({who: 'boss', position: [800, 1640], scale: [-1.55, 1.55], pose0: 'stand', expr0: 'grin', talkFn: talk('BOSS')});
  const b = P(c => bang(c), {position: [80, 640], rotation: -11, scale: 0});
  const sw = P(c => sweat(c, 450, 820, 1, 3), {opacity: 0});
  rig.add([w, stack, boss, b, sw, puff(330, 1645, 1.75, 1.3)]);
  yield* all(
    delay(1.3, boss.toPose('drop', 0.2, easeOutBack)),
    delay(1.35, () => stack.opacity(1)),
    delay(1.4, stack.y(0, 0.35, easeInQuad)),
    delay(1.55, w.toPose('hold_up', 0.15, easeOutBack)),
    delay(1.7, () => w.expr('shock')),
    delay(1.75, chain(w.position.y(1665, 0.06), w.position.y(1640, 0.18, easeOutBack))),          // ยุบรับน้ำหนัก
    delay(1.75, shake(rig, 0.45, 16)),
    delay(1.75, b.scale(1.1, 0.2, easeOutBack)), delay(1.75, sw.opacity(1, 0.1)),
    delay(1.75, sfxText(world, 'ตูม!!', [620, 1250], 10, 140, '#ff4b3a', 0.6)),
  );
}

function* scCollapse({world, tod}: Ctx): ThreadGenerator {
  tod(1);
  const w = new Stick({who: 'work', position: [860, 1660], scale: [1.5, 1.5], pose0: 'shock', expr0: 'shock'});
  const t6 = talk('WORK'); w.talkFn = () => t6() * 0.6;
  const fly = P(c => flyingPaper(c, lt() - 0.3, 16, 540, 1450));
  const sw = P(c => swirl(c), {position: [212, 1487], scale: 1.4, opacity: 0});
  world.add([w, fly, sw, puff(500, 1665, 0.67, 1.4)]);
  yield* all(
    delay(0.25, chain(w.rotation(-91, 0.42, easeInQuad), w.rotation(-83, 0.08, easeOutCubic), w.rotation(-88, 0.12, easeInCubic))),
    delay(0.25, w.toPose('stand', 0.5)),
    delay(0.7, () => w.expr('dizzy')),
    delay(0.8, sw.opacity(1, 0.15)),
    delay(0.67, sfxText(world, 'ตุ้บ!', [520, 1420], -8, 120, '#ffd41a', 0.5)),
  );
}

function* scResign({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L1 = S.lines[1];
  const floor = P(c => { papers(c, 760, 1800, 8, 170, 0.05); papers(c, 420, 1830, 5, 150, -0.08); });
  const w = new Stick({who: 'work', position: [690, 1700], scale: [1.3, 1.3], rotation: -88, pose0: 'stand', expr0: 'tired', talkFn: talk('WORK')});
  const boss = new Stick({who: 'boss', position: [860, 1640], scale: [-1.45, 1.45], pose0: 'stand', expr0: 'deadpan', talkFn: talk('BOSS')});
  boss.extra = (c, _hl, hr) => fs(c, new PB().rect(hr[0] - 40, hr[1] - 60, 80, 100), '#ffffff', 4);
  const ouch = bigText('โอ๊ย...', 110, '#ffffff', '#141418', 10, {position: [330, 1380], rotation: -6, scale: 0});
  world.add([floor, w, boss, ouch]);
  yield* all(
    delay(0.3, w.toPose('reach', 0.5)),
    delay(L1.a, all(boss.toPose('point', 0.22, easeOutBack), (function* () { boss.expr('angry'); })())),
    delay(L1.b + 0.1, ouch.scale(1, 0.3, easeOutBack)),
    delay(L1.b + 0.1, w.toPose('stand', 0.25)),
  );
}

function* scOutro({world, tod}: Ctx): ThreadGenerator {
  tod(0);
  const dim = new Rect({position: [540, 960], width: 1400, height: 2400, fill: 'rgba(13,13,26,0.55)'});
  const w = new Stick({who: 'work', position: [330, 1700], scale: [1.2, 1.2], pose0: 'proud', expr0: 'tired'});
  w.extra = holdStack(8, 140);
  const boss = new Stick({who: 'boss', position: [790, 1700], scale: [-1.25, 1.25], pose0: 'arms_crossed', expr0: 'grin'});
  const t1 = bigText('ใครเคยโดน\nแบบนี้บ้าง?', 120, '#ffdc3c', '#141418', 10, {position: [540, 600], scale: 0});
  const t2 = bigText('คอมเมนต์บอกหน่อย!', 76, '#ffffff', '#141418', 9, {position: [540, 900], scale: 0});
  const t3 = bigText('กดติดตามไว้ ตอนหน้าหนักกว่านี้!', 58, '#7ee3ff', '#141418', 8, {position: [540, 1010], scale: 0});
  world.add([dim, w, boss, t1, t2, t3]);
  yield* all(
    delay(0.1, t1.scale(1, 0.4, easeOutBack)),
    delay(0.8, t2.scale(1, 0.4, easeOutBack)),
    delay(1.2, t3.scale(1, 0.4, easeOutBack)),
    delay(0.5, chain(w.toPose('cheer', 0.3, easeOutBack), w.toPose('proud', 0.4))),
    delay(1.4, chain(t2.scale(1.08, 0.15), t2.scale(1, 0.15), t2.scale(1.08, 0.15), t2.scale(1, 0.15))),
  );
}

let bgShow: (name: string, d?: number) => ThreadGenerator = function* () {};
const SHOT_BG: Record<string, string> = {order: 'office_day', rush: 'desk_day', timelapse: 'desk_day', done: 'office_night', more: 'office_night',
  collapse: 'office_night', resign: 'office_night', outro: 'office_day'};

const SCENES: Record<string, (c: Ctx) => ThreadGenerator> = {
  order: scOrder, rush: c => scRush(c), timelapse: c => scRush(c, true), done: scDone, more: scMore,
  collapse: scCollapse, resign: scResign, outro: scOutro,
};

// ---------------------------------------------------------------- ประกอบทั้งเรื่อง
export default makeScene2D('office', function* (view) {
  const camZ = createSignal(1), camX = createSignal(540), camY = createSignal(1056), camR = createSignal(0);
  const tod = TOD;                             // 0 = กลางวัน -> 1 = กลางคืน
  const flash = createSignal(0), impact = createSignal(0);
  const world = new Node({});
  // ฉากหลัง AI หลายมุม: เลือกต่อช็อต + ครอสเฟด
  const BG_NAMES = ['office_day', 'office_night', 'desk_day', 'desk_sunset', 'desk_night'];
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
  const title = new Node({position: [540, 132], children: [
    new Rect({width: 760, height: 96, radius: 48, fill: '#141418', stroke: '#ffd41a', lineWidth: 5}),
    new Txt({text: 'เมื่อหัวหน้าสั่ง "งานด่วน"...', fontFamily: FONT, fontWeight: 700, fontSize: 50, fill: '#ffd41a'}),
    new Rect({position: [-300, -62], width: 250, height: 44, radius: 12, fill: '#e8262f', rotation: -4,
      children: [new Txt({text: 'มนุษย์เงินเดือน EP.1', fontFamily: FONT, fontWeight: 700, fontSize: 24, fill: '#ffffff'})]}),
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
      fgOn(['order', 'done', 'more'].includes(S.name) ? 1 : 0);
      if (i === 0) tasks0.push(title.scale(1, 0.35, easeOutBack));
      if (S.name === 'outro') tasks0.push(title.scale(0, 0.25));
      const content = new Node({}), screen = new Node({});
      world.add(content); shotScreen.add(screen);
      const tasks: ThreadGenerator[] = [...tasks0.splice(0), SCENES[S.name]({world: content, screen, S, tod}), camera(S), until(S.start + S.D)];
      for (const L of S.lines) {
        if (!L.txt) continue;
        const bb = bubble(L, S.name === 'timelapse' || L.tail === null, (SHOUT[S.name] ?? []).includes(S.lines.indexOf(L))); screen.add(bb);
        tasks.push(delay(Math.max(0, L.a - 0.12), bb.scale(1, 0.24, easeOutBack)));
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
