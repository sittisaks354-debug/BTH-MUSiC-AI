// คนแบบนี้มีทุกออฟฟิศ — คลิปเดียวจบ (Revideo) ตลก 8 แบบ + แบบสุดท้ายหักมุมผี
// บท/เสียง: episodes/office_types.py  ->  python3 make_revideo_episode.py office_types episodes/office_types.py
import {Node, Rect, Txt} from '@revideo/2d';
import {ThreadGenerator, all, chain, createSignal, delay, easeInCubic, easeOutBack, easeOutCubic, linear, loop} from '@revideo/core';
import tl from '../timelines/office_types.json';
import {INK, PB, T, fs, line} from '../lib/ink';
import {clock, desk, monitor, papers, speedLines, sweat} from '../lib/props';
import {Stick} from '../lib/stick';
import {Ghost} from '../lib/ghost';
import {Ctx, FONT, Key, P, bigText, lt, makeEpisode, puff, sfxText, shake, squash, talk} from '../lib/engine';

// ---------------------------------------------------------------- ตัวละคร (หันขวา = scale +, หันซ้าย = scale -)
const W = (x: number, y = 1640, pose = 'stand', expr = 'normal', s = 1.5, face = 1) =>
  new Stick({who: 'work', position: [x, y], scale: [face * s, s], pose0: pose, expr0: expr, talkFn: talk('WORK')});
const B = (x: number, y = 1640, pose = 'stand', expr = 'happy', s = 1.55, face = -1) =>
  new Stick({who: 'boss', position: [x, y], scale: [face * s, s], pose0: pose, expr0: expr, talkFn: talk('BOSS')});
const PL = (x: number, y = 1640, pose = 'stand', expr = 'happy', s = 1.45, face = -1) =>
  new Stick({who: 'work', shirt: '#f28bb3', hair: 'long', position: [x, y], scale: [face * s, s], pose0: pose, expr0: expr, talkFn: talk('PLOY')});
const NU = (x: number, y = 1640, pose = 'stand', expr = 'deadpan', s = 1.5, face = 1) =>
  new Stick({who: 'work', shirt: '#f2a33a', hair: 'curly', glasses: true, position: [x, y], scale: [face * s, s], pose0: pose, expr0: expr, talkFn: talk('NUI')});
const G = (x: number, y = 1650, expr = 'calm', hair = 0, s = 1.3, face = -1) =>
  new Ghost({position: [x, y], scale: [face * s, s], expr0: expr, hair0: hair, talkFn: talk('GHOST')});
const say = (st: {expr: (v: string) => void}, e: string) => (function* () { st.expr(e); })();
const S0 = (S: any, i: number) => S.lines[i];
const run = (f: () => void) => (function* () { f(); })();

// ---------------------------------------------------------------- ของประกอบ
const deskAt = (x: number, w = 520, mon = true) => P(c => {
  desk(c, x, 1240, w); if (mon) monitor(c, x + w * 0.22, 1240, -1, 1);
  papers(c, x - w * 0.3, 1236, 5, 120);
});
/** ป้ายลำดับมุมขวา "3/9" */
const numTag = (screen: Node, n: number) => {
  const t = new Node({position: [945, 560], rotation: 8, scale: 0, children: [
    new Rect({width: 150, height: 96, radius: 18, fill: '#e8262f', stroke: INK, lineWidth: 6}),
    new Txt({text: `${n}/9`, fontFamily: FONT, fontWeight: 700, fontSize: 52, fill: '#ffffff'})]});
  screen.add(t); return t;
};
const card = (text: string, pos: [number, number], w = 420, h = 240, col = '#141418', fill = '#ffffff', size = 38, rot = 3) =>
  new Node({position: pos, scale: 0, rotation: rot, children: [
    new Rect({width: w, height: h, fill, stroke: INK, lineWidth: 7, radius: 6}),
    new Txt({text, fontFamily: FONT, fontWeight: 700, fontSize: size, fill: col, textAlign: 'center', lineHeight: size * 1.32})]});
/** ไมโครเวฟ + กลิ่นเขียว (stink 0..1) */
const microwave = (x: number, y: number, stink: () => number) => P(c => {
  fs(c, new PB().rect(x - 150, y - 190, 300, 190), '#e6e9ef', 7);
  fs(c, new PB().rect(x - 130, y - 170, 190, 150), '#3a3f50', 5);
  c.fillStyle = `rgba(255,190,80,${0.35 + 0.2 * Math.sin(T() * 8)})`; c.fillRect(x - 126, y - 166, 182, 142);
  fs(c, new PB().rect(x + 80, y - 170, 50, 60), '#1c2a1c', 4);
  c.fillStyle = '#6dff8a'; c.font = `700 28px ${FONT}`; c.fillText('0:30', x + 82, y - 130);
  const k = stink();
  for (let i = 0; i < 7; i++) {
    const u = (T() * 0.5 + i / 7) % 1, xx = x - 120 + i * 40, yy = y - 200 - u * 520 * k;
    c.save(); c.globalAlpha = k * Math.sin(Math.PI * u);
    fs(c, new PB().m(xx, y - 200).c(xx - 40, y - 280, xx + 40, y - 360, xx + Math.sin(T() * 3 + i) * 30, yy), null, 10 + 8 * k, `rgba(110,190,60,0.9)`);
    c.restore();
  }
});
/** ถุงขนมในมือ */
const snackBag = (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) => {
  const x = hr[0] + 50, y = hr[1] + 10;
  fs(c, new PB().m(x - 70, y - 110).l(x + 70, y - 110).l(x + 80, y + 70).l(x - 80, y + 70).z(), '#ffcc22', 6);
  fs(c, new PB().arc(x, y - 20, 34), '#e8262f', 4);
  c.fillStyle = '#fff'; c.font = `700 26px ${FONT}`; c.fillText('ขนม', x - 26, y - 12);
};
/** มือถือในมือขวา (สั่น) */
const phone = (buzz: () => number) => (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) => {
  const j = buzz() * Math.sin(T() * 70) * 8;
  fs(c, new PB().rect(hr[0] - 32 + j, hr[1] - 110, 64, 116), '#20242e', 5);
  c.fillStyle = '#8fd0ff'; c.fillRect(hr[0] - 24 + j, hr[1] - 100, 48, 92);
};
/** รีโมตแอร์ */
const remote = (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) => {
  fs(c, new PB().rect(hr[0] - 16, hr[1] - 70, 32, 80), '#f2f2f2', 4);
  c.fillStyle = '#e8262f'; c.beginPath(); c.arc(hr[0], hr[1] - 50, 7, 0, Math.PI * 2); c.fill();
};
/** รูปเก่าในมือ */
const oldPhotoInHand = (c: CanvasRenderingContext2D, hl: [number, number], hr: [number, number]) => {
  const x = (hl[0] + hr[0]) / 2, y = Math.min(hl[1], hr[1]) - 40;
  fs(c, new PB().rect(x - 80, y - 60, 160, 120), '#e9d6a8', 5);
  fs(c, new PB().rect(x - 66, y - 48, 132, 90), '#b39a6a', 3);
};
/** หิมะ/ลมเย็น */
const snow = (k: () => number) => P(c => {
  const a = k(); if (a < 0.01) return;
  c.fillStyle = 'rgba(255,255,255,0.9)';
  for (let i = 0; i < 46; i++) {
    const x = (i * 211) % 1080, y = ((T() * (90 + (i % 5) * 30) + i * 137) % 1300) + 500;
    c.globalAlpha = a; c.beginPath(); c.arc(x + Math.sin(T() * 2 + i) * 20, y, 6 + (i % 3) * 3, 0, Math.PI * 2); c.fill();
  }
  c.globalAlpha = 1;
});
/** ไฟลุกด้านหลัง */
const flames = (k: () => number) => P(c => {
  const a = k(); if (a < 0.01) return;
  for (let i = 0; i < 9; i++) {
    const x = 60 + i * 120, h = (220 + 90 * Math.sin(T() * 7 + i * 1.7)) * a;
    fs(c, new PB().m(x - 70, 1240).c(x - 60, 1240 - h * 0.6, x - 10, 1240 - h * 0.7, x, 1240 - h).c(x + 10, 1240 - h * 0.7, x + 60, 1240 - h * 0.6, x + 70, 1240).z(), '#ff7a1a', 5);
    fs(c, new PB().m(x - 34, 1240).c(x - 30, 1240 - h * 0.4, x, 1240 - h * 0.5, x, 1240 - h * 0.6).c(x, 1240 - h * 0.5, x + 30, 1240 - h * 0.4, x + 34, 1240).z(), '#ffd41a', 0);
  }
});
/** ซองอีเมลพุ่งออก */
const mails = (u: () => number) => P(c => {
  const v = u(); if (v <= 0) return;
  for (let i = 0; i < 26; i++) {
    const a = (i / 26) * Math.PI * 2 + i * 0.37, r = v * (300 + (i % 5) * 140);
    const x = 300 + Math.cos(a) * r, y = 1100 + Math.sin(a) * r * 0.8;
    c.save(); c.translate(x, y); c.rotate(a);
    fs(c, new PB().rect(-34, -22, 68, 44), '#ffffff', 4); line(c, [[-34, -22], [0, 4], [34, -22]], 4);
    c.restore();
  }
});
/** แอร์ติดผนัง + ตัวเลขอุณหภูมิ */
const aircon = (temp: () => number) => new Node({position: [760, 640], children: [
  new Rect({width: 420, height: 130, radius: 22, fill: '#f3f5f8', stroke: INK, lineWidth: 7}),
  new Rect({y: 40, width: 360, height: 14, radius: 6, fill: '#c9d1dc'}),
  new Rect({x: 120, y: -16, width: 120, height: 60, radius: 8, fill: '#1c2a3a'}),
  new Txt({x: 120, y: -16, text: '25°', fontFamily: FONT, fontWeight: 700, fontSize: 44, fill: '#7fe0ff'})]});
/** อัปเดตข้อความทุกเฟรมจนจบช็อต (Txt ที่ text เป็นฟังก์ชันใช้ไม่ได้ตอนเรนเดอร์) */
function* liveText(tx: Txt, f: () => string, D: number): ThreadGenerator { while (lt() < D - 0.04) { const v = f(); if (tx.text() !== v) tx.text(v); yield; } }
/** ผ้าห่มคลุมตัว (ตำแหน่งเท้าของตัวละคร) */
const blanket = (x: number, s = 1.45) => P(c => {
  const j = Math.sin(T() * 40) * 4;
  c.translate(x + j, 1640); c.scale(s, s);
  fs(c, new PB().m(-130, -300).c(-160, -160, -150, -80, -110, -10).l(110, -10).c(150, -80, 160, -160, 130, -300).c(60, -340, -60, -340, -130, -300).z(), '#8e7fd6', 7);
  for (let i = -2; i <= 2; i++) line(c, [[i * 40, -290], [i * 44, -30]], 4, 'rgba(255,255,255,0.35)');
});
/** รูปถ่ายเก่าปี 2539 (ภาพใหญ่) — คนในรูป + พี่คนนั้นยืนท้ายแถว */
const bigPhoto = () => {
  const n = new Node({position: [540, 1000], scale: 0, rotation: -3});
  n.add(new Rect({width: 860, height: 700, fill: '#efe0bb', stroke: INK, lineWidth: 8}));
  n.add(new Rect({y: -20, width: 790, height: 560, fill: '#c8ae7c'}));
  const kids: Node[] = [];
  for (const [x, sh] of [[-300, '#7a6a52'], [-160, '#8a7458'], [-20, '#6e624e']] as const)
    kids.push(new Stick({who: 'work', shirt: sh, position: [x, 230], scale: [0.62, 0.62], pose0: 'stand', expr0: 'calm'}));
  kids.push(new Stick({who: 'boss', position: [110, 230], scale: [-0.64, 0.64], pose0: 'stand', expr0: 'calm'}));
  const g = new Ghost({position: [270, 236], scale: [-0.6, 0.6], expr0: 'calm', hair0: 0});
  g.glow(0); g.float(0);
  n.add([...kids, g]);
  n.add(new Rect({y: -20, width: 790, height: 560, fill: 'rgba(150,110,50,0.38)'}));
  n.add(new Txt({y: 310, text: 'งานเลี้ยงบริษัท  พ.ศ. 2539', fontFamily: FONT, fontWeight: 700, fontSize: 40, fill: '#5a4626'}));
  const ring = P(c => { fs(c, new PB().arc(270, 60, 95, 120), null, 10, '#e8262f'); }, {scale: 0});
  n.add(ring);
  return {n, ring};
};
const dark = (screen: Node, o = 0) => { const r = new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#02030a', opacity: o}); screen.add(r); return r; };
function* flicker(r: Rect, n = 4, hi = 0.85): ThreadGenerator {
  for (let i = 0; i < n; i++) { yield* r.opacity(hi, 0.05); yield* r.opacity(0.1, 0.07); }
  yield* r.opacity(0, 0.1);
}

// ---------------------------------------------------------------- ฮุก
function* oHook({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const L1 = S0(S, 1);
  const p = PL(190, 1640, 'stand', 'happy', 1.25, 1), n = NU(420, 1640, 'stand', 'deadpan', 1.25), b = B(650, 1640, 'arms_crossed', 'grin', 1.3, -1);
  const w = W(880, 1640, 'stand', 'happy', 1.3, -1);
  for (const s of [p, n, b]) s.scale([s.scale.x() * 0.01, 0.01]);
  const sx = [1.25, 1.25, -1.3];
  const g = G(900, 2600, 'grin', 1, 1.2);
  world.add([p, n, b, g, w]);
  const d = dark(screen);
  yield* all(
    ...[p, n, b].map((s, i) => delay(0.2 + i * 0.4, s.scale([sx[i], Math.abs(sx[i])], 0.35, easeOutBack))),
    delay(L1.a, all(flicker(d, 3), say(w, 'shock'), w.toPose('shock', 0.15, easeOutBack))),
    delay(L1.a + 0.5, all(w.position.x(700, 0.3), g.position.y(1680, 0.5, easeOutCubic))),
  );
}

// ---------------------------------------------------------------- 1 ปลาร้า
function* oPla({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const stink = createSignal(0);
  const p = PL(820, 1640, 'stand', 'happy', 1.45, -1);
  const n = NU(300, 1640, 'stand', 'normal');
  world.add([deskAt(640, 560, false), microwave(600, 1240, () => stink()), p, n]);
  const tg = numTag(screen, 1);
  yield* all(
    delay(0.3, tg.scale(1, 0.3, easeOutBack)),
    delay(L1.a - 0.3, stink(1, 2.0, linear)),
    delay(L1.a, all(p.toPose('proud', 0.3), say(p, 'grin'))),
    delay(L1.a + 1.0, all(n.toPose('facepalm', 0.3), say(n, 'dizzy'))),
    delay(L2.a, all(n.toPose('shock', 0.15, easeOutBack), say(n, 'shock'), stink(1.5, 0.6))),
    delay(L2.b - 0.1, all(n.rotation(-88, 0.35, easeInCubic), n.position.y(1700, 0.35), n.toPose('drop', 0.3))),
  );
}

// ---------------------------------------------------------------- 2 รับทราบครับ
function* oOk({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [, L1, L2, L3, L4] = [0, 1, 2, 3, 4].map(i => S0(S, i));
  const fire = createSignal(0);
  const n = NU(300, 1640, 'stand', 'deadpan');
  const b = B(800, 1640, 'point', 'normal');
  world.add([flames(() => fire()), n, b]);
  const tg = numTag(screen, 2);
  const nod = (t: number) => delay(t, chain(n.nod(1, 0.15), n.nod(0, 0.2)));
  yield* all(
    delay(0.3, tg.scale(1, 0.3, easeOutBack)),
    delay(L1.a, b.toPose('point', 0.25)), nod(L2.a + 0.1),
    delay(L3.a, all(b.toPose('stand', 0.25), say(b, 'calm'))),
    delay(L3.a + 0.9, fire(1, 0.8, easeOutCubic)),
    delay(L3.a + 1.2, all(b.toPose('shock', 0.2), say(b, 'shock'))),
    nod(L4.a + 0.1), delay(L4.a, say(n, 'happy')),
  );
}

// ---------------------------------------------------------------- 3 หูทิพย์ขนม
function* oSnack({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const w = W(330, 1640, 'reach', 'happy');
  w.extra = snackBag;
  const p = PL(1500, 1640, 'run', 'grin', 1.45, -1);
  const n = NU(1600, 1640, 'run', 'grin', 1.4, -1);
  const sp = P(c => speedLines(c, 0.6), {opacity: 0});
  world.add([deskAt(240, 420, false), w, n, p]);
  screen.add(sp);
  const tg = numTag(screen, 3);
  yield* all(
    delay(0.3, tg.scale(1, 0.3, easeOutBack)),
    delay(1.0, sfxText(world, 'แกรก!', [480, 900], -6, 80, '#ffd41a', 0.7)),
    delay(L1.a - 0.5, all(sp.opacity(1, 0.1), p.position.x(720, 0.4, easeOutCubic))),
    delay(L1.a - 0.1, all(sp.opacity(0, 0.2), p.toPose('reach', 0.2))),
    delay(L1.a - 0.1, (function* () { world.add(puff(760, 1620, L1.a - 0.1)); })()),
    delay(L2.a - 0.4, all(sp.opacity(1, 0.1), n.position.x(900, 0.4, easeOutCubic))),
    delay(L2.a, all(sp.opacity(0, 0.2), n.toPose('reach', 0.2), w.toPose('stand', 0.2))),
    delay(L2.a, (function* () { world.add(puff(920, 1620, L2.a)); })()),
    delay(L3.a, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), squash(w, -0.1, 0.3))),
  );
}

// ---------------------------------------------------------------- 4 ยืมปากกา
function* oPen({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const w = W(280, 1640, 'stand', 'normal');
  const n = NU(800, 1640, 'stand', 'deadpan', 1.5, -1);
  const drawer = new Node({position: [600, 1060], scale: 0, children: [
    P(c => {
      fs(c, new PB().rect(-230, -120, 460, 240), '#a8743e', 7);
      fs(c, new PB().rect(-210, -100, 420, 200), '#6b4826', 4);
      const cols = ['#2a5bd7', '#e8262f', '#141418', '#1f9d55', '#7b3fbf'];
      for (let i = 0; i < 34; i++) {
        const x = -195 + (i % 17) * 23.5, y = -70 + Math.floor(i / 17) * 95;
        c.save(); c.translate(x, y); c.rotate(((i * 37) % 11 - 5) * 0.03);
        fs(c, new PB().rect(-7, 0, 14, 80), cols[i % 5], 3); fs(c, new PB().rect(-7, 0, 14, 16), '#fff', 2);
        c.restore();
      }
    }),
    new Rect({position: [0, 150], layout: true, padding: [4, 16], fill: '#ffffff', stroke: INK, lineWidth: 5, radius: 8, rotation: -4,
      children: [new Txt({text: 'ของต้น ×34', fontFamily: FONT, fontWeight: 700, fontSize: 34, fill: '#e8262f'})]})]});
  world.add([w, n, drawer]);
  const tg = numTag(screen, 4);
  yield* all(
    delay(0.3, tg.scale(1, 0.3, easeOutBack)),
    delay(L1.a, w.toPose('reach', 0.3)),
    delay(L2.a, all(drawer.scale(1, 0.35, easeOutBack), n.toPose('proud', 0.3), say(n, 'grin'))),
    delay(L3.a, all(w.toPose('point', 0.15, easeOutBack), say(w, 'angry'), squash(w, -0.1, 0.3))),
  );
}

// ---------------------------------------------------------------- 5 ไม่รีบนะ
function* oRush({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [, L1, L2, L3, L4] = [0, 1, 2, 3, 4].map(i => S0(S, i));
  const w = W(300, 1640, 'stand', 'normal');
  const b = B(800, 1640, 'stand', 'happy');
  const secs = createSignal(300);
  const timer = new Node({position: [540, 760], scale: 0, children: [
    new Rect({width: 360, height: 150, radius: 24, fill: '#141418', stroke: '#e8262f', lineWidth: 8}),
    new Txt({text: '5:00', fontFamily: FONT, fontWeight: 700, fontSize: 96, fill: '#ff4040'})]});
  const fmt = () => { const s = Math.max(0, Math.ceil(secs())); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };
  const sw = P(c => sweat(c, 380, 1000, 1, 3), {opacity: 0});
  world.add([w, b, timer, sw]);
  const tg = numTag(screen, 5);
  yield* all(
    delay(0.3, tg.scale(1, 0.3, easeOutBack)),
    delay(L1.a, all(b.toPose('arms_crossed', 0.3), say(b, 'calm'))),
    delay(L2.a, all(w.toPose('cheer', 0.25, easeOutBack), say(w, 'happy'))),
    delay(L3.a, all(b.toPose('point', 0.25), say(b, 'grin'))),
    delay(L3.a + 0.6, all(timer.scale(1, 0.3, easeOutBack), w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), sw.opacity(1, 0.2))),
    liveText(timer.children()[1] as Txt, fmt, S.D),
    delay(L3.a + 0.9, secs(270, L4.b - L3.a - 0.4, linear)),
    delay(L4.a, all(w.toPose('point', 0.2), say(w, 'angry'), squash(w, -0.1, 0.3))),
  );
}

// ---------------------------------------------------------------- 6 Reply All
function* oReply({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const u = createSignal(0), buzz = createSignal(0);
  const p = PL(300, 1640, 'type', 'happy', 1.45, 1);
  const n = NU(820, 1640, 'stand', 'normal', 1.5, -1);
  n.extra = phone(() => buzz());
  const note = new Node({position: [820, 820], scale: 0, rotation: 6, children: [
    new Rect({width: 300, height: 110, radius: 22, fill: '#e8262f', stroke: INK, lineWidth: 6}),
    new Txt({text: '📩 +499', fontFamily: FONT, fontWeight: 700, fontSize: 54, fill: '#ffffff'})]});
  world.add([deskAt(260, 440), p, n, mails(() => u()), note]);
  const tg = numTag(screen, 6);
  yield* all(
    delay(0.3, tg.scale(1, 0.3, easeOutBack)),
    loop(4, () => chain(p.lean(4, 0.16), p.lean(-2, 0.16))),
    delay(L1.a + 0.8, all(p.toPose('cheer', 0.2, easeOutBack), say(p, 'grin'))),
    delay(L2.a, u(1, 1.6, easeOutCubic)),
    delay(L2.a + 0.6, all(n.toPose('hold_up', 0.2), buzz(1, 0.1))),
    delay(L3.a, all(note.scale(1, 0.3, easeOutBack), say(n, 'shock'), shake(n, 1.6, 10))),
    delay(L3.a + 1.0, all(say(p, 'shock'), p.toPose('shock', 0.2))),
  );
}

// ---------------------------------------------------------------- 7 แอร์ 18
function* oAir({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const temp = createSignal(25), cold = createSignal(0), bl = createSignal(0);
  const n = NU(280, 1640, 'stand', 'tired');
  n.extra = remote;
  const p = PL(800, 1640, 'stand', 'normal', 1.45, -1);
  const blk = blanket(800);
  blk.opacity(0);
  const sw = P(c => sweat(c, 360, 1000, 1, 3));
  const ac = aircon(() => temp());
  world.add([ac, n, p, blk, sw, snow(() => cold())]);
  const tg = numTag(screen, 7);
  yield* all(
    delay(0.3, tg.scale(1, 0.3, easeOutBack)),
    liveText(ac.children()[3] as Txt, () => `${Math.round(temp())}°`, S.D),
    delay(L1.a + 0.4, n.toPose('point', 0.2)),
    delay(L1.a + 0.6, all(temp(18, 0.8, linear), cold(1, 1.2), sw.opacity(0, 0.4))),
    delay(L1.a + 1.4, all(say(n, 'happy'), n.toPose('proud', 0.3))),
    delay(L1.a + 1.0, all(blk.opacity(1, 0.3), say(p, 'tired'))),
    delay(L2.a, all(say(p, 'angry'), squash(p, -0.08, 0.3))),
    delay(L3.a + 0.4, all(n.toPose('point', 0.2), temp(16, 0.5, linear), cold(1.6, 0.6))),
    delay(L3.a + 0.9, all(say(p, 'dizzy'), p.position.y(1680, 0.4))),
  );
}

// ---------------------------------------------------------------- 8 ประชุม
function* oMeet({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const ang = createSignal(0);
  const b = B(840, 1640, 'point', 'happy', 1.45);
  const w = W(220, 1640, 'stand', 'tired', 1.35), n = NU(460, 1640, 'stand', 'tired', 1.35);
  const board = card('วาระการประชุม\n1. ...\n2. ...\n3. ...', [700, 820], 380, 300, '#141418', '#ffffff', 36, 0);
  board.scale(1);
  const later = bigText('⏱ 2 ชั่วโมงต่อมา...', 64, '#ffd41a', '#141418', 9, {position: [540, 1480], scale: 0});
  world.add([board, P(c => clock(c, 0, 0, ang()), {position: [300, 620], scale: 1.4}), b, w, n, later]);
  const tg = numTag(screen, 8);
  yield* all(
    delay(0.3, tg.scale(1, 0.3, easeOutBack)),
    delay(L1.a - 0.4, all(ang(Math.PI * 2 * 24, 1.4, linear), later.scale(1, 0.3, easeOutBack))),
    delay(L1.a + 1.2, later.scale(0, 0.2)),
    delay(L1.a + 0.2, all(w.lean(14, 0.6), n.lean(-12, 0.6), say(w, 'dizzy'), say(n, 'dizzy'))),
    delay(L2.a, all(b.toPose('cheer', 0.25), say(b, 'grin'))),
    delay(L2.b - 0.2, all(n.toPose('facepalm', 0.3), say(w, 'deadpan'), w.lean(0, 0.3))),
    delay(L3.b - 0.2, all(w.rotation(-85, 0.35, easeInCubic), w.position.y(1700, 0.35))),
  );
}

// ---------------------------------------------------------------- แบบสุดท้าย
function* oLast({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  screen.add(new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#000010', opacity: 0.3}));
  const w = W(280, 1640, 'stand', 'normal');
  const g = G(860, 1650, 'calm', 0, 1.25);
  g.glow(0.4);
  world.add([deskAt(640, 420), w, g]);
  const tg = numTag(screen, 9);
  const d = dark(screen);
  yield* all(
    delay(0.3, tg.scale(1, 0.3, easeOutBack)),
    delay(0.8, flicker(d, 2, 0.7)),
    delay(L1.a, all(w.toPose('point', 0.25), say(w, 'happy'))),
    delay(L2.a, all(say(g, 'happy'), g.glow(1.6, 0.6), g.arms(90, 20, 0.3))),
    delay(L2.b - 0.3, all(say(w, 'deadpan'), w.toPose('stand', 0.3))),
  );
}
function* oBuild({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [0, 1].map(i => S0(S, i));
  screen.add(new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#000010', opacity: 0.35}));
  const w = W(280, 1640, 'stand', 'deadpan');
  const g = G(800, 1650, 'happy', 0, 1.25);
  g.glow(1.6);
  const red = new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#8a0010', opacity: 0});
  screen.add(red);
  world.add([deskAt(640, 420), w, g]);
  const d = dark(screen);
  yield* all(
    delay(L0.a + 0.6, all(w.toPose('shock', 0.2), say(w, 'shock'))),
    delay(L1.a, all(say(g, 'grin'), g.position.x(640, 1.6, easeOutCubic), g.scale([-1.55, 1.55], 1.6, easeOutCubic), red.opacity(0.3, 1.2))),
    delay(L1.a + 1.4, g.hair(1, 0.6)),
    delay(L1.b + 0.2, flicker(d, 3, 0.9)),
    delay(S.D - 0.8, d.opacity(1, 0.1)),
  );
}
function* oPhoto({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L1 = S0(S, 1);
  const w = W(320, 1640, 'hold_up', 'normal');
  w.extra = oldPhotoInHand;
  world.add([P(c => { for (let i = 0; i < 4; i++) fs(c, new PB().rect(640 + i * 30, 1240 - i * 120, 300, 120), ['#a8743e', '#8a5a2e'][i % 2], 5); }), w]);
  const {n, ring} = bigPhoto();
  screen.add(n);
  yield* all(
    delay(L1.a - 0.6, n.scale(1, 0.4, easeOutBack)),
    delay(L1.a + 1.0, ring.scale(1, 0.3, easeOutBack)),
    delay(L1.a + 1.2, all(n.scale(1.45, 0.6, easeOutCubic), n.position([300, 1100], 0.6, easeOutCubic))),
  );
}
function* oBehind({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  screen.add(new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#000010', opacity: 0.35}));
  const w = W(380, 1640, 'hold_up', 'shock');
  w.extra = oldPhotoInHand;
  const g = G(700, 2600, 'grin', 0, 1.35);
  g.glow(1.4);
  world.add([g, w]);
  yield* all(
    delay(Math.max(0, L0.a - 0.4), g.position.y(1650, 0.5, easeOutCubic)),
    delay(L1.a, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), squash(w, -0.12, 0.3), (function* () { w.extra = null; })())),
    delay(L1.a + 1.0, all(w.scale([-1.5, 1.5], 0.05), w.runSteps(6, 0.12), w.position.x(-300, 0.9, easeInCubic))),
    delay(L2.a, all(g.position.x(540, 0.6, easeOutCubic), g.arms(150, 150, 0.4), say(g, 'happy'))),
    delay(L2.b - 0.5, g.hair(1, 0.5)),
  );
}
function* oOutro({world, tod}: Ctx): ThreadGenerator {
  tod(0);
  const dim = new Rect({position: [540, 960], width: 1400, height: 2400, fill: 'rgba(8,8,20,0.55)'});
  const p = PL(160, 1720, 'cheer', 'happy', 1.0, 1), n = NU(360, 1720, 'stand', 'deadpan', 1.0), w = W(560, 1720, 'point', 'grin', 1.05);
  const b = B(760, 1720, 'arms_crossed', 'happy', 1.05), g = G(950, 1740, 'grin', 0, 0.95);
  const t1 = bigText('ออฟฟิศคุณ\nมีคนแบบไหน?', 86, '#ffdc3c', '#141418', 10, {position: [540, 560], scale: 0});
  const t2 = bigText('แท็กเพื่อนที่เป็นแบบนี้เลย!', 64, '#ffffff', '#141418', 9, {position: [540, 860], scale: 0});
  world.add([dim, p, n, w, b, g, t1, t2]);
  yield* all(
    delay(0.1, t1.scale(1, 0.4, easeOutBack)), delay(0.8, t2.scale(1, 0.4, easeOutBack)),
    delay(1.4, chain(t2.scale(1.08, 0.15), t2.scale(1, 0.15), t2.scale(1.08, 0.15), t2.scale(1, 0.15))),
    delay(0.4, g.arms(150, 20, 0.3)),
  );
}

// ---------------------------------------------------------------- กล้อง  (a0 = ป้ายหัวข้อ: มุมกว้าง)
const R_ = 760, L_ = 340;
const cam = (...xs: number[]): Key[] => {
  const k: Key[] = [[0, 1.0, 540, 1080, 0, 0]];
  xs.forEach((x, i) => { if (x > 0) k.push([`a${i}`, 1.32, x, 1080, 0, 1]); else if (x < 0) k.push([`a${i}`, 1.05, 540, 1100, 0, 1]); });
  k.push([1, k[k.length - 1][1] as number + 0.04, k[k.length - 1][2] as number, 1080, 0, 0]);
  return k;
};
const SHOTCAM: Record<string, Key[]> = {
  o_hook: [[0, 1.0, 540, 1100, 0, 0], ['a1', 1.25, 760, 1060, -2, 1], [1, 1.32, 760, 1060, 0, 0]],
  o_pla: cam(0, R_, L_),
  o_ok: cam(0, R_, L_, R_, L_),
  o_snack: [[0, 1.0, 540, 1080, 0, 0], ['a1-0.1', 1.25, 600, 1080, 0, 1], ['a2', 1.15, 640, 1080, 0, 1], ['a3', 1.35, 340, 1060, 0, 1], [1, 1.38, 340, 1060, 0, 0]],
  o_pen: [[0, 1.0, 540, 1080, 0, 0], ['a1', 1.3, 340, 1080, 0, 1], ['a2', 1.15, 640, 1080, 0, 1], ['a3', 1.35, 340, 1060, 0, 1], [1, 1.38, 340, 1060, 0, 0]],
  o_rush: [[0, 1.0, 540, 1080, 0, 0], ['a1', 1.3, R_, 1080, 0, 1], ['a2', 1.3, L_, 1080, 0, 1], ['a3', 1.3, R_, 1080, 0, 1], ['a3+0.6', 1.05, 540, 1000, 0, 1], ['a4', 1.3, L_, 1040, 0, 1], [1, 1.34, L_, 1040, 0, 0]],
  o_reply: [[0, 1.0, 540, 1080, 0, 0], ['a1', 1.3, L_, 1080, 0, 1], ['a2', 1.0, 540, 1080, 0, 1], ['a3', 1.3, R_, 1000, 0, 1], [1, 1.34, R_, 1000, 0, 0]],
  o_air: [[0, 1.0, 540, 1060, 0, 0], ['a1', 1.3, L_, 1080, 0, 1], ['a2', 1.3, R_, 1080, 0, 1], ['a3', 1.05, 540, 1060, 0, 1], [1, 1.1, 540, 1060, 0, 0]],
  o_meet: [[0, 1.0, 540, 1060, 0, 0], ['a1', 1.0, 540, 1060, 0, 1], ['a2', 1.3, R_, 1060, 0, 1], ['a3', 1.3, 300, 1080, 0, 1], ['b3-0.3', 1.1, 400, 1100, 0, 1], [1, 1.12, 400, 1100, 0, 0]],
  o_last: [[0, 1.0, 540, 1080, 0, 0], ['a1', 1.3, L_, 1080, 0, 1], ['a2', 1.4, 800, 1040, 0, 1], [1, 1.5, 800, 1020, 0, 0]],
  o_build: [[0, 1.3, L_, 1080, 0, 0], ['a1', 1.2, 700, 1040, 0, 1], [1, 1.6, 640, 980, 3, 0]],
  o_photo: [[0, 1.2, 360, 1080, 0, 0], ['a1-0.6', 1.0, 540, 1056, 0, 1], [1, 1.0, 540, 1056, 0, 0]],
  o_behind: [[0, 1.2, 520, 1080, 0, 0], ['a1', 1.35, 400, 1060, 0, 1], ['a2', 1.4, 540, 1020, 0, 1], [1, 1.7, 540, 960, 0, 0]],
  outro: [[0, 1.0, 540, 1056, 0, 0], [1, 1.0, 540, 1056, 0, 0]],
};

export default makeEpisode({
  name: 'office_types', timeline: tl, title: 'คนแบบนี้... มีทุกออฟฟิศ!', ep: 'มนุษย์ออฟฟิศ',
  SCENES: {o_hook: oHook, o_pla: oPla, o_ok: oOk, o_snack: oSnack, o_pen: oPen, o_rush: oRush, o_reply: oReply, o_air: oAir, o_meet: oMeet,
    o_last: oLast, o_build: oBuild, o_photo: oPhoto, o_behind: oBehind, outro: oOutro},
  SHOTCAM, ONE_BUBBLE: true,
  IMPACT: {},
  SHOUT: {o_pla: [2], o_snack: [1, 3], o_pen: [3], o_air: [2], o_reply: [3], o_behind: [1], o_rush: [4]},
  SHOT_BG: {o_hook: 'office_day', o_pla: 'office_day', o_ok: 'office_day', o_snack: 'desk_day', o_pen: 'office_day', o_rush: 'office_day',
    o_reply: 'desk_day', o_air: 'office_day', o_meet: 'meeting_day', o_last: 'office_night', o_build: 'office_night', o_photo: 'desk_night',
    o_behind: 'office_night', outro: 'office_night'},
});
