// ออฟฟิศผีสิง EP.4 "ทำงานสองกะ" — ตอนยาวตลกปนผี (Revideo) — เปิดด้วยฮุกฉากพีค แล้วย้อนเล่า
// บท/เสียง: episodes/ghost04_shifts.py  ->  python3 make_revideo_episode.py ghost04 episodes/ghost04_shifts.py
import {Node, Rect, Txt} from '@revideo/2d';
import {ThreadGenerator, all, chain, createSignal, delay, easeInCubic, easeInQuad, easeOutBack, easeOutCubic, linear, loop} from '@revideo/core';
import tl from '../timelines/ghost04.json';
import {INK, PB, T, fs, line} from '../lib/ink';
import {clock, cup, desk, monitor, papers, sweat} from '../lib/props';
import {Stick} from '../lib/stick';
import {Ghost} from '../lib/ghost';
import {Ctx, FONT, Key, P, bigText, lt, makeEpisode, puff, sfxText, shake, squash, talk} from '../lib/engine';

// ---------------------------------------------------------------- ตัวละคร
const W = (x: number, y = 1640, pose = 'stand', expr = 'normal', s = 1.5) =>
  new Stick({who: 'work', position: [x, y], scale: [s, s], pose0: pose, expr0: expr, talkFn: talk('WORK')});
const B = (x: number, y = 1640, pose = 'stand', expr = 'happy', s = 1.55) =>
  new Stick({who: 'boss', position: [x, y], scale: [-s, s], pose0: pose, expr0: expr, talkFn: talk('BOSS')});
const G = (x: number, y = 1650, expr = 'calm', hair = 0, s = 1.4, face = -1, spk = 'GHOST') =>
  new Ghost({position: [x, y], scale: [face * s, s], expr0: expr, hair0: hair, talkFn: talk(spk)});
const ACC = (x: number, y = 1650, expr = 'angry', s = 1.3, face = -1) =>
  new Ghost({position: [x, y], scale: [face * s, s], expr0: expr, hair0: 0, dress: '#dde9d6', acc: 'tie', talkFn: talk('ACC')});
const HR = (x: number, y = 1650, expr = 'deadpan', s = 1.3, face = -1) =>
  new Ghost({position: [x, y], scale: [face * s, s], expr0: expr, hair0: 0, dress: '#ece2f2', acc: 'glasses', talkFn: talk('HR')});
const say = (st: {expr: (v: string) => void}, e: string) => (function* () { st.expr(e); })();
const S0 = (S: any, i: number) => S.lines[i];
const run = (f: () => void) => (function* () { f(); })();

// ---------------------------------------------------------------- ฉากประกอบ
const deskSet = (cups = 1) => P(c => {
  desk(c, 600, 1240, 1000); monitor(c, 800, 1240, -1, 1);
  fs(c, new PB().rect(520, 1222, 190, 18), '#3a3f50', 4);
  papers(c, 220, 1236, 8, 150);
  for (let i = 0; i < cups; i++) cup(c, 380 + (i % 4) * 46, 1236 - Math.floor(i / 4) * 64);
});
const dark = (screen: Node, o = 0) => { const r = new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#02030a', opacity: o}); screen.add(r); return r; };
/** การ์ด/กระดาษมีข้อความ */
const card = (text: string, pos: [number, number], w = 420, h = 240, col = '#141418', fill = '#ffffff', size = 38, rot = 3) =>
  new Node({position: pos, scale: 0, rotation: rot, children: [
    new Rect({width: w, height: h, fill, stroke: INK, lineWidth: 7, radius: 6}),
    new Txt({text, fontFamily: FONT, fontWeight: 700, fontSize: size, fill: col, textAlign: 'center', lineHeight: size * 1.32})]});
/** ป้ายชื่อห้อยคอ 2 ใบ (ฝ่ายคน/ฝ่ายผี) */
const badges = (x: number, y: number) => new Node({position: [x, y], children: [
  new Node({position: [-58, 0], rotation: -8, children: [new Rect({width: 104, height: 70, fill: '#ffffff', stroke: INK, lineWidth: 5, radius: 6}),
    new Txt({text: 'ฝ่ายคน', fontFamily: FONT, fontWeight: 700, fontSize: 24, fill: '#2a5bd7'})]}),
  new Node({position: [58, 6], rotation: 8, children: [new Rect({width: 104, height: 70, fill: '#dff5ee', stroke: INK, lineWidth: 5, radius: 6}),
    new Txt({text: 'ฝ่ายผี', fontFamily: FONT, fontWeight: 700, fontSize: 24, fill: '#b3121b'})]})]});
/** ธูปในมือ (ยาวปรับได้) */
const incenseIn = (len: () => number) => (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) => {
  const L = len();
  fs(c, new PB().rect(hr[0] - 5, hr[1] - L, 10, L), '#b3121b', 2);
  c.fillStyle = '#ffb030'; c.beginPath(); c.arc(hr[0], hr[1] - L - 2, 7, 0, Math.PI * 2); c.fill();
  const t = T() * 1.3;
  fs(c, new PB().m(hr[0], hr[1] - L - 8).c(hr[0] - 24, hr[1] - L - 40 - (t % 1) * 10, hr[0] + 24, hr[1] - L - 70, hr[0], hr[1] - L - 120), null, 4, 'rgba(220,220,230,0.75)');
};
/** แก้วกาแฟซ้อนในมือ */
const cupStack = (n: number) => (c: CanvasRenderingContext2D, hl: [number, number], hr: [number, number]) => {
  const x = (hl[0] + hr[0]) / 2, y = Math.max(hl[1], hr[1]) + 40;
  for (let i = 0; i < n; i++) cup(c, x + Math.sin(T() * 3 + i) * (i * 1.5), y - i * 58);
};
/** Zzz ลอย */
const zzz = (x: number, y: number) => P(c => {
  for (let k = 0; k < 3; k++) {
    const u = ((lt() * 0.6 + k / 3) % 1);
    c.save(); c.globalAlpha = Math.sin(Math.PI * u); c.font = `700 ${50 + k * 14}px ${FONT}`; c.fillStyle = '#ffffff'; c.strokeStyle = INK; c.lineWidth = 8;
    c.strokeText('Z', x + u * 90 + k * 20, y - u * 160); c.fillText('Z', x + u * 90 + k * 20, y - u * 160); c.restore();
  }
}, {opacity: 0});
/** นาฬิกาแขวน (เข็มหมุนตามมุมที่กำหนด) */
const wallClock = (x: number, y: number, ang: () => number, s = 1.3) => P(c => clock(c, 0, 0, ang()), {position: [x, y], scale: s});
/** ตาแดงหัวหน้า (x = ตำแหน่งหัวหน้า, สเกล 1.55 หันซ้าย, y เท้า 1640) */
const redEyes = (bx: () => number, k0 = 1, y0 = 976, dxs = [19, -65]) => P(c => {
  const k = 0.7 + 0.3 * Math.sin(lt() * 9);
  for (const dx of dxs) {
    const x = bx() + dx * k0;
    const gr = c.createRadialGradient(x, y0, 2, x, y0, 46 * k0); gr.addColorStop(0, `rgba(255,40,40,${0.9 * k})`); gr.addColorStop(1, 'rgba(255,40,40,0)');
    c.fillStyle = gr; c.fillRect(x - 50 * k0, y0 - 50 * k0, 100 * k0, 100 * k0); c.fillStyle = '#ff2a2a'; c.beginPath(); c.arc(x, y0, 11 * k0, 0, Math.PI * 2); c.fill();
  }
});
/** จอประชุมออนไลน์ 2 ช่อง: ซ้าย = "คุณพนักงาน" (พี่ศรีเข้าแทน), ขวา = หัวหน้า */
function zoomRig(world: Node, hairOn = 0) {
  const back = new Node({children: [
    new Rect({position: [540, 1010], width: 1000, height: 760, fill: '#1d2130', stroke: INK, lineWidth: 10, radius: 26}),
    new Rect({position: [292, 980], width: 456, height: 580, fill: '#07080d', radius: 14}),
    new Rect({position: [788, 980], width: 456, height: 580, fill: '#dfe7f2', radius: 14}),
    P(c => {   // ชั้นหนังสือหลังหัวหน้า
      fs(c, new PB().rect(600, 760, 370, 22), '#8a5a2e', 3);
      for (let i = 0; i < 7; i++) fs(c, new PB().rect(616 + i * 48, 700, 36, 60), ['#d04a4a', '#4a7ad0', '#e8c15a', '#4ab07a'][i % 4], 3);
    })]});
  const g = G(292, 1360, 'calm', hairOn, 1.0, 1);
  g.glow(1.6);
  const b = B(800, 1360, 'stand', 'normal', 1.0);
  const front = new Node({children: [
    new Rect({position: [540, 1330], width: 1000, height: 120, fill: '#1d2130'}),
    new Rect({position: [540, 1385], width: 1000, height: 10, fill: INK}),
    new Rect({position: [540, 1470], width: 70, height: 160, fill: '#2a2f40', stroke: INK, lineWidth: 6}),
    new Rect({position: [540, 1560], width: 360, height: 30, fill: '#2a2f40', stroke: INK, lineWidth: 6, radius: 8}),
    new Rect({position: [180, 1240], layout: true, padding: [4, 12], fill: 'rgba(0,0,0,0.6)', radius: 8,
      children: [new Txt({text: 'คุณพนักงาน', fontFamily: FONT, fontWeight: 700, fontSize: 26, fill: '#ffffff'})]}),
    new Rect({position: [660, 1240], layout: true, padding: [4, 12], fill: 'rgba(0,0,0,0.6)', radius: 8,
      children: [new Txt({text: 'หัวหน้า', fontFamily: FONT, fontWeight: 700, fontSize: 26, fill: '#ffffff'})]}),
    new Rect({position: [540, 660], layout: true, padding: [6, 18], fill: '#e8262f', radius: 10,
      children: [new Txt({text: '● ประชุมเช้าวันจันทร์', fontFamily: FONT, fontWeight: 700, fontSize: 28, fill: '#ffffff'})]})]});
  world.add([back, g, b, front]);
  return {g, b};
}

// ---------------------------------------------------------------- ฮุก
function* kHook({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L1 = S0(S, 1);
  screen.add(new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#000010', opacity: 0.25}));
  const w = W(360, 1640, 'type', 'tired');
  const g = G(860, 1660, 'grin', 1, 1.2);
  const bd = badges(360, 1030); bd.scale(0);
  const sw = P(c => sweat(c, 460, 1050, 1, 3));
  world.add([g, w, deskSet(8), bd, sw]);
  yield* all(
    delay(0.4, bd.scale(1, 0.35, easeOutBack)),
    loop(6, () => chain(w.lean(4, 0.18), w.lean(-2, 0.18))),
    delay(L1.a, all(w.toPose('stand', 0.25), say(w, 'deadpan'))),
    delay(L1.a + 1.4, all(g.hair(0, 0.4), say(g, 'happy'), g.arms(150, 20, 0.3), g.glow(2, 0.4))),
  );
}
function* kBack({world, tod}: Ctx): ThreadGenerator {
  tod(0);
  const ang = createSignal(0);
  const cl = wallClock(540, 980, () => ang(), 3.2);
  const t = bigText('⏪ ย้อนกลับ', 90, '#ffd41a', '#141418', 10, {position: [540, 1420], scale: 0});
  world.add([cl, t]);
  yield* all(ang(-Math.PI * 24, 2.6, easeInCubic), delay(0.2, t.scale(1, 0.3, easeOutBack)));
}

// ---------------------------------------------------------------- องก์ 1
function* kMon({world, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const w = W(310, 1640, 'stand', 'happy');
  const b = B(800, 1640, 'stand', 'grin');
  const c1 = card('กะเช้า\n09:00 - 18:00\nฝ่ายคน', [420, 1000], 300, 200, '#2a5bd7', '#ffffff', 36, -6);
  const c2 = card('กะดึก\n18:00 - 03:00\nฝ่ายผี', [700, 1020], 300, 200, '#b3121b', '#eafaf4', 36, 6);
  world.add([w, b, c1, c2]);
  yield* all(
    delay(L0.a + 0.3, all(b.toPose('point', 0.25), c1.scale(1, 0.3, easeOutBack))),
    delay(L0.a + 1.4, c2.scale(1, 0.3, easeOutBack)),
    delay(L1.a - 0.1, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), squash(w, -0.1, 0.3), c1.scale(0, 0.2), c2.scale(0, 0.2))),
    delay(L2.a, all(b.toPose('arms_crossed', 0.3), say(b, 'happy'))),
    delay(L2.b - 0.4, all(w.toPose('facepalm', 0.3), say(w, 'deadpan'))),
  );
}
function* kDay({world, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const L1 = S0(S, 1);
  const ang = createSignal(0);
  const w = W(320, 1640, 'type', 'determined');
  world.add([wallClock(860, 640, () => ang(), 1.4), w, deskSet(1)]);
  yield* all(
    ang(Math.PI * 2 * 9, L1.a - 0.2, linear),
    loop(Math.max(1, Math.floor((L1.a - 0.3) / 0.36)), () => chain(w.lean(5, 0.18), w.lean(-3, 0.18))),
    delay(L1.a - 0.1, all(w.toPose('cheer', 0.25, easeOutBack), say(w, 'happy'), w.lean(0, 0.2))),
  );
}
function* kNight({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L1 = S0(S, 1);
  const w = W(330, 1640, 'cheer', 'happy');
  const g = G(800, 2500, 'grin', 0, 1.35);
  world.add([w, g]);
  yield* all(
    g.position.y(1650, 0.35, easeOutBack),
    delay(0.15, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), squash(w, -0.12, 0.3))),
    delay(0.5, g.arms(150, 150, 0.3)),
    delay(L1.a, all(w.toPose('point', 0.25), say(w, 'angry'), g.arms(30, 30, 0.3), say(g, 'happy'))),
  );
}
function* kTask({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const w = W(200, 1640, 'stand', 'tired', 1.35);
  const a = ACC(620, 1660, 'angry', 1.15); a.extra = incenseIn(() => 90); a.armR(80);
  const h = HR(900, 1660, 'deadpan', 1.15);
  const board = card('นับธูปทั้งตึก\n0 / 9,999 ดอก', [620, 820], 420, 170, '#b3121b', '#fbfbf4', 40, 0);
  const form = card('ใบลงเวลา (ผี)\nชื่อ: ............\nวันที่เสียชีวิต: ......', [420, 1080], 430, 230, '#141418', '#ffffff', 34, 4);
  world.add([a, h, w, board, form]);
  yield* all(
    delay(L0.a + 0.3, all(board.scale(1, 0.3, easeOutBack), a.arms(150, 80, 0.3))),
    delay(L1.a - 0.2, board.scale(0, 0.2)),
    delay(L1.a + 0.3, all(form.scale(1, 0.3, easeOutBack), h.arms(100, 20, 0.3))),
    delay(L2.a, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), squash(w, -0.1, 0.3))),
    delay(L2.a + 0.4, form.scale(1.15, 0.3, easeOutBack)),
  );
}
function* k3am({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  screen.add(new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#000010', opacity: 0.35}));
  const w = W(330, 1700, 'type', 'tired');
  w.rotation(18);
  const z = zzz(470, 960);
  const g = G(820, 2500, 'shock', 0, 1.3);
  world.add([wallClock(860, 620, () => Math.PI * 2 * 3 + 0.0001, 1.2), w, deskSet(4), z, g]);
  const tick = card('03:00', [860, 800], 160, 64, '#ffffff', '#b3121b', 34, 0); tick.scale(1);
  world.add(tick);
  yield* all(
    z.opacity(1, 0.4),
    loop(4, () => chain(w.lean(3, 0.6), w.lean(0, 0.6))),
    delay(L1.a - 0.3, g.position.y(1650, 0.3, easeOutBack)),
    delay(L1.a, all(g.arms(160, 160, 0.2), g.glow(2.2, 0.3))),
    delay(L2.a - 0.1, all(z.opacity(0, 0.1), w.rotation(0, 0.12), w.position.y(1640, 0.12), w.toPose('type', 0.1), say(w, 'determined'), squash(w, 0.1, 0.3))),
    delay(L2.a + 0.4, loop(5, () => chain(w.lean(6, 0.1), w.lean(-4, 0.1)))),
    delay(L2.a + 0.6, all(say(g, 'deadpan'), g.arms(30, 30, 0.3))),
  );
}
function* kWeek({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.5);
  const L0 = S0(S, 0);
  const w = W(-200, 1640, 'stand', 'tired'); w.extra = cupStack(5); w.setPose({la: [60, 100], ra: [-60, -100], ll: [4, 0], rl: [-4, 0]});
  const cnt = bigText('☕ x12   😴 4 ชม.', 70, '#ffffff', '#141418', 9, {position: [540, 820], scale: 0});
  world.add([w, cnt]);
  yield* all(
    w.position.x(1300, S.D, linear), loop(Math.floor(S.D / 0.8), () => w.runSteps(2, 0.4)),
    loop(Math.floor(S.D / 0.8), () => chain(w.lean(6, 0.4), w.lean(-6, 0.4))),
    delay(L0.a + 1.6, cnt.scale(1, 0.35, easeOutBack)),
  );
}

// ---------------------------------------------------------------- องก์ 2: ผีเข้าประชุมแทน
function* kIdea({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const w = W(320, 1640, 'hold_up', 'tired');
  const g = G(790, 1650, 'calm', 0, 1.35);
  const lap = P(c => { fs(c, new PB().rect(640, 1130, 280, 180), '#2a2f40', 6); fs(c, new PB().rect(600, 1310, 360, 24), '#3a3f50', 5); });
  world.add([w, g, lap]);
  yield* all(
    delay(L0.a + 0.6, loop(3, () => chain(w.nod(1, 0.2), w.nod(0, 0.2)))),
    delay(L1.a, all(say(g, 'happy'), g.arms(120, 20, 0.3), w.toPose('stand', 0.3), say(w, 'happy'))),
    delay(L1.a + 2.2, all(say(g, 'grin'), g.arms(160, 160, 0.25))),
  );
}
function* kZoom({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.2);
  const [L0, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const {g, b} = zoomRig(world, 0);
  const w = W(130, 1880, 'stand', 'tired', 1.0); w.rotation(-80);
  const z = zzz(150, 1650);
  world.add([w, z]);
  yield* all(
    z.opacity(1, 0.4),
    delay(L0.a + 0.2, b.toPose('point', 0.25)),
    delay(L1.a, all(say(g, 'tired'), g.glow(0.8, 0.3))),
    delay(L2.a, all(b.toPose('arms_crossed', 0.3), say(b, 'deadpan'))),
    delay(L3.a, all(say(g, 'calm'), g.arms(60, 20, 0.3), g.glow(2, 0.3))),
  );
}
function* kFilter({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.2);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const {g, b} = zoomRig(world, 0);
  yield* all(
    delay(0.3, g.hair(1, 0.6)),
    delay(L0.a, all(b.toPose('point', 0.25), say(b, 'angry'))),
    delay(L1.a, all(g.glow(2.4, 0.3), g.arms(30, 30, 0.3))),
    delay(L2.a, all(b.toPose('stand', 0.3), say(b, 'tired'))),
    delay(L2.a + 1.6, chain(b.nod(1, 0.2), b.nod(0, 0.2))),
    delay(L2.b - 0.6, all(b.toPose('point', 0.2), say(b, 'determined'))),
  );
}
function* kCoffee({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.3);
  const [L0, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const machine = P(c => {
    fs(c, new PB().rect(560, 900, 300, 420), '#3a3f50', 7);
    fs(c, new PB().rect(600, 940, 220, 120), '#1d2130', 5);
    c.fillStyle = '#5ad1ff'; c.font = `700 40px ${FONT}`; c.fillText('READY', 640, 1015);
    fs(c, new PB().rect(650, 1110, 120, 30), '#22263a', 4);
    fs(c, new PB().rect(540, 1320, 340, 30), '#22263a', 5);
  });
  const w = W(330, 1640, 'reach', 'tired'); w.extra = (c, _hl, hr) => cup(c, hr[0], hr[1] + 30);
  const g = G(820, 2500, 'happy', 0, 1.25);
  const sniff = P(c => {                       // ไอกาแฟลอยเข้าจมูกผี
    for (let k = 0; k < 3; k++) {
      const u = ((lt() * 0.8 + k / 3) % 1);
      fs(c, new PB().m(560 + u * 140, 1150 - u * 160).c(580 + u * 140, 1130 - u * 160, 600 + u * 140, 1110 - u * 160, 620 + u * 140, 1100 - u * 160), null, 5, `rgba(210,190,170,${Math.sin(Math.PI * u)})`);
    }
  }, {opacity: 0});
  world.add([machine, w, g, sniff]);
  yield* all(
    delay(0.3, loop(3, () => chain(w.lean(5, 0.4), w.lean(-3, 0.4)))),
    delay(L1.a - 0.3, g.position.y(1650, 0.35, easeOutBack)),
    delay(L1.a, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'))),
    delay(L2.a, all(w.toPose('point', 0.25), say(w, 'normal'))),
    delay(L3.a, all(say(g, 'calm'), g.arms(60, 60, 0.3), sniff.opacity(1, 0.3))),
    delay(L3.a + 1.4, all(say(g, 'happy'), g.glow(2.4, 0.3), g.arms(160, 160, 0.25))),
    delay(L3.b - 0.3, all(say(w, 'deadpan'), w.toPose('facepalm', 0.3))),
  );
}
function* kAfter({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.2);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const {g, b} = zoomRig(world, 1);
  const p3 = card('+3 โปรเจกต์', [800, 860], 260, 90, '#b3121b', '#ffffff', 40, 6);
  world.add(p3);
  yield* all(
    delay(L0.a, all(b.toPose('point', 0.25), say(b, 'grin'))),
    delay(L0.a + 1.4, p3.scale(1, 0.3, easeOutBack)),
    delay(L1.a, all(g.hair(0, 0.3), say(g, 'happy'), g.arms(160, 20, 0.2))),
    delay(L1.a + 1.0, all(say(g, 'shock'), g.hair(1, 0.25), g.arms(20, 20, 0.2))),
  );
}
function* kWake({world, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [L0, L1, L2, L3, L4] = [0, 1, 2, 3, 4].map(i => S0(S, i));
  const w = W(330, 1640, 'stand', 'calm');
  const g = G(800, 1650, 'happy', 0, 1.35);
  world.add([w, g, deskSet(5)]);
  yield* all(
    delay(L0.a - 0.2, all(w.toPose('cheer', 0.35, easeOutBack), say(w, 'happy'))),
    delay(L1.a, all(g.arms(150, 20, 0.3), w.toPose('stand', 0.3))),
    delay(L2.a, all(say(w, 'deadpan'), w.toPose('facepalm', 0.3), say(g, 'grin'))),
    delay(L3.a, all(say(g, 'happy'), g.arms(150, 150, 0.3))),
    delay(L4.a - 0.1, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'angry'), squash(w, -0.12, 0.3), say(g, 'shock'), g.hair(1, 0.25))),
  );
}

// ---------------------------------------------------------------- องก์ 3: ประเมินผล + ลาออก
function* kReview({world, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const mk = (txt: string, col: string) => new Rect({rotation: -12, scale: 0, width: 150, height: 150, stroke: col, lineWidth: 10, radius: 75,
    children: [new Txt({text: txt, fontFamily: FONT, fontWeight: 700, fontSize: 96, fill: col})]});
  const sA = mk('A', '#1f9d3a'), sF = mk('F', '#d01e2a');
  sA.position([200, 0]); sF.position([200, 0]);
  const rowA = new Node({position: [0, -90], children: [new Txt({x: -90, text: 'ฝ่ายคน\nขยันมาก อยู่ถึงตีสาม', fontFamily: FONT, fontWeight: 700, fontSize: 36, fill: '#2a5bd7', textAlign: 'center', lineHeight: 48}), sA]});
  const rowF = new Node({position: [0, 140], children: [new Txt({x: -90, text: 'ฝ่ายผี\nยังหายใจอยู่', fontFamily: FONT, fontWeight: 700, fontSize: 36, fill: '#b3121b', textAlign: 'center', lineHeight: 48}), sF]});
  const sheet = new Node({position: [580, 1030], scale: 0, children: [
    new Rect({width: 620, height: 580, fill: '#fffae1', stroke: INK, lineWidth: 8, radius: 10}),
    new Txt({y: -235, text: 'ใบประเมินผลงาน', fontFamily: FONT, fontWeight: 700, fontSize: 46, fill: '#141418'}),
    new Rect({y: 25, width: 540, height: 6, fill: '#c8c1a0'}),
    rowA, rowF]});
  const w = W(170, 1720, 'stand', 'normal', 1.25);
  world.add([sheet, w]);
  yield* all(
    delay(0.3, sheet.scale(1, 0.35, easeOutBack)),
    delay(L0.a + 2.2, all(sA.scale(1, 0.25, easeOutBack), say(w, 'happy'), w.toPose('cheer', 0.3))),
    delay(L1.a + 1.4, all(sF.scale(1, 0.25, easeOutBack), say(w, 'shock'), w.toPose('stand', 0.2))),
    delay(L2.a, all(w.toPose('shock', 0.15, easeOutBack), squash(w, -0.12, 0.3), shake(sheet, 0.3, 10))),
  );
}
function* kResign({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.6);
  const [L0, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const rig = new Node({}); world.add(rig);
  const dim = new Rect({position: [540, 1056], width: 2200, height: 3200, fill: '#040716', opacity: 0});
  const w = W(310, 1640, 'stand', 'determined');
  const b = B(790, 1640, 'stand', 'normal');
  const env = card('ใบลาออก', [470, 1120], 230, 150, '#141418', '#ffffff', 40, -6);
  const eyes = redEyes(() => b.position.x()); eyes.opacity(0);
  rig.add([dim, w, b, env, eyes]);
  yield* all(
    delay(L0.a - 0.1, all(w.toPose('reach', 0.2), env.scale(1, 0.3, easeOutBack), squash(w, -0.06, 0.3))),
    delay(L1.a, all(say(b, 'calm'), b.toPose('point', 0.25))),
    delay(L2.a, all(w.toPose('point', 0.25), say(w, 'normal'), env.scale(0, 0.2))),
    delay(L3.a - 0.2, all(dim.opacity(0.6, 0.5), say(b, 'grin'), b.toPose('arms_crossed', 0.3))),
    delay(L3.a, all(eyes.opacity(1, 0.2), shake(rig, 0.4, 14))),
    delay(L3.b - 0.2, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'))),
  );
}
function* kRaise({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.6);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const len = createSignal(100);
  const w = W(280, 1640, 'stand', 'tired', 1.4);
  const b = B(760, 1640, 'stand', 'happy');
  const a = ACC(1000, 2500, 'angry', 1.0);
  const half = P(c => { if (len() < 80) fs(c, new PB().rect(-5, -50, 10, 50), '#b3121b', 2); }, {position: [640, 1700], rotation: 70, opacity: 0});
  world.add([w, b, a, half]);
  yield* all(
    delay(L0.a, all(w.toPose('hold_up', 0.25), say(w, 'happy'))),
    delay(L1.a + 0.6, all(run(() => { b.extra = incenseIn(() => len()); }), b.toPose('reach', 0.25), say(b, 'grin'))),
    delay(L1.a + 1.8, all(w.toPose('stand', 0.3), say(w, 'deadpan'))),
    delay(L2.a - 0.3, a.position.y(1660, 0.3, easeOutBack)),
    delay(L2.a, all(a.arms(150, 120, 0.15), squash(a, -0.1, 0.3), len(48, 0.1), half.opacity(1, 0.05), say(b, 'shock'))),
    delay(L2.a + 0.05, sfxText(world, 'หัก!', [700, 1000], 8, 110, '#ffd41a', 0.4)),
    delay(L2.b + 0.2, all(w.rotation(-84, 0.35, easeInQuad), w.position.x(200, 0.35), say(w, 'dizzy'))),
  );
}
function* kEnd({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const w = W(260, 1640, 'stand', 'deadpan', 1.4); w.extra = incenseIn(() => 48); w.setPose('reach');
  const g = G(560, 1660, 'happy', 0, 1.15); const a = ACC(780, 1660, 'grin', 1.0); const h = HR(980, 1660, 'happy', 1.0);
  const contract = card('สัญญาจ้าง ฝ่ายผี\nระยะเวลา: 100 ปี\nค่าจ้าง: ธูปครึ่งดอก/วัน', [470, 880], 480, 210, '#141418', '#fffae1', 34, -3);
  world.add([g, a, h, w, contract]);
  yield* all(
    delay(L0.a, all(g.arms(160, 20, 0.3), a.arms(150, 150, 0.3), h.arms(150, 150, 0.3))),
    delay(L0.a + 0.4, loop(4, () => chain(all(a.arms(120, 120, 0.2), h.arms(120, 120, 0.2)), all(a.arms(160, 160, 0.2), h.arms(160, 160, 0.2))))),
    delay(L0.a + 1.2, contract.scale(1, 0.35, easeOutBack)),
    delay(L1.a + 1.0, all(say(w, 'tired'), w.lean(10, 0.6))),
  );
}
function* kOutro({world, tod}: Ctx): ThreadGenerator {
  tod(1);
  const dim = new Rect({position: [540, 960], width: 1400, height: 2400, fill: 'rgba(8,8,20,0.6)'});
  const w = W(240, 1700, 'stand', 'tired', 1.1);
  const g = G(540, 1720, 'grin', 0, 1.0); const b = B(840, 1700, 'stand', 'grin', 1.1);
  const t1 = bigText('ถ้าต้องทำงานสองกะ\nจะให้ผีช่วยทำอะไร?', 80, '#ffdc3c', '#141418', 10, {position: [540, 560], scale: 0});
  const t2 = bigText('คอมเมนต์เลย!', 80, '#ffffff', '#141418', 9, {position: [540, 850], scale: 0});
  const t3 = bigText('ออฟฟิศผีสิง EP.5 เร็วๆ นี้...', 58, '#9be7ff', '#141418', 8, {position: [540, 960], scale: 0});
  world.add([dim, w, g, b, t1, t2, t3]);
  yield* all(
    delay(0.1, t1.scale(1, 0.4, easeOutBack)), delay(0.8, t2.scale(1, 0.4, easeOutBack)), delay(1.2, t3.scale(1, 0.4, easeOutBack)),
    delay(1.4, chain(t2.scale(1.08, 0.15), t2.scale(1, 0.15), t2.scale(1.08, 0.15), t2.scale(1, 0.15))),
    delay(0.3, g.arms(150, 20, 0.3)),
  );
}

// ---------------------------------------------------------------- กล้อง
const TALK = (n: number, flip = false): Key[] => {
  const k: Key[] = [[0, 1.12, 560, 1150, 0, 0]];
  for (let i = 0; i < n; i++) k.push([`a${i}`, 1.38, (i % 2 === 0) !== flip ? 760 : 360, 1080, 0, 1]);
  k.push([1, 1.15, 560, 1150, 0, 1]);
  return k;
};
const SHOTCAM: Record<string, Key[]> = {
  k_hook: [[0, 1.0, 560, 1100, 0, 0], [0.6, 1.35, 420, 1080, -2, 0], ['a1+1.3', 1.1, 620, 1100, 0, 1], [1, 1.15, 620, 1100, 0, 0]],
  k_back: [[0, 1.0, 540, 1056, 0, 0], [1, 1.25, 540, 1000, 8, 0]],
  k_mon: TALK(3, true),
  k_day: [[0, 1.05, 560, 1120, 0, 0], ['a1', 1.3, 380, 1080, 0, 1], [1, 1.3, 380, 1080, 0, 0]],
  k_night: [[0, 1.0, 560, 1100, 0, 0], ['a1', 1.35, 380, 1080, 0, 1], [1, 1.35, 380, 1080, 0, 0]],
  k_task: [[0, 1.0, 560, 1100, 0, 0], ['a0', 1.25, 640, 1000, 0, 1], ['a1', 1.2, 600, 1080, 0, 1], ['a2', 1.4, 320, 1080, 0, 1], [1, 1.4, 320, 1080, 0, 0]],
  k_3am: [[0, 1.3, 420, 1080, 0, 0], ['a1', 1.0, 560, 1100, 0, 1], ['a2', 1.35, 380, 1080, 0, 1], [1, 1.35, 380, 1080, 0, 0]],
  k_week: [[0, 1.0, 540, 1100, 0, 0], [1, 1.05, 560, 1100, 0, 0]],
  k_idea: TALK(2, true),
  k_zoom: [[0, 1.0, 540, 1060, 0, 0], ['a0', 1.2, 760, 1000, 0, 1], ['a1', 1.3, 300, 1000, 0, 1], ['a2', 1.2, 760, 1000, 0, 1], ['a3', 1.3, 300, 1000, 0, 1], [1, 1.3, 300, 1000, 0, 0]],
  k_filter: [[0, 1.0, 540, 1060, 0, 0], ['a0', 1.2, 760, 1000, 0, 1], ['a1', 1.45, 300, 980, 0, 1], ['a2', 1.2, 760, 1000, 0, 1], [1, 1.25, 760, 1000, 0, 0]],
  k_wake: TALK(5, true),
  k_coffee: TALK(4, true),
  k_after: [[0, 1.0, 540, 1060, 0, 0], ['a0', 1.2, 760, 1000, 0, 1], ['a1', 1.4, 300, 980, 0, 1], [1, 1.4, 300, 980, 0, 0]],
  k_review: [[0, 1.0, 540, 1080, 0, 0], ['a0+2.0', 1.2, 600, 980, 0, 1], ['a1+1.2', 1.2, 600, 1120, 0, 1], ['a2', 1.0, 480, 1100, 0, 1], [1, 1.05, 480, 1100, 0, 0]],
  k_resign: [[0, 1.12, 560, 1150, 0, 0], ['a0', 1.38, 360, 1080, 0, 1], ['a1', 1.38, 760, 1080, 0, 1], ['a2', 1.38, 360, 1080, 0, 1], ['a3', 1.5, 780, 1000, 0, 1], [1, 1.6, 780, 1000, 0, 0]],
  k_raise: [[0, 1.12, 560, 1150, 0, 0], ['a0', 1.38, 360, 1080, 0, 1], ['a1', 1.38, 760, 1080, 0, 1], ['a2', 1.05, 600, 1100, 0, 1], [1, 1.05, 560, 1120, 0, 0]],
  k_end: [[0, 1.0, 560, 1100, 0, 0], ['a1', 1.3, 380, 1080, 0, 1], [1, 1.35, 380, 1080, 0, 0]],
  outro: [[0, 1.0, 540, 1056, 0, 0], [1, 1.0, 540, 1056, 0, 0]],
};

export default makeEpisode({
  name: 'ghost04', timeline: tl, title: 'ทำงานสองกะ... คนกลางวัน ผีกลางคืน', ep: 'ออฟฟิศผีสิง EP.4',
  SCENES: {k_hook: kHook, k_back: kBack, k_mon: kMon, k_day: kDay, k_night: kNight, k_task: kTask, k_3am: k3am, k_week: kWeek,
    k_idea: kIdea, k_zoom: kZoom, k_filter: kFilter, k_wake: kWake, k_coffee: kCoffee, k_after: kAfter, k_review: kReview, k_resign: kResign, k_raise: kRaise, k_end: kEnd, outro: kOutro},
  SHOTCAM, ONE_BUBBLE: true,
  IMPACT: {},
  SHOUT: {k_night: [0, 1], k_task: [2], k_3am: [1, 2], k_review: [2], k_resign: [0], k_raise: [2], k_mon: [1], k_wake: [4], k_after: [1]},
  SHOT_BG: {k_hook: 'desk_night', k_back: 'office_day', k_mon: 'office_day', k_day: 'desk_day', k_night: 'office_night', k_task: 'office_night',
    k_3am: 'desk_night', k_week: 'office_day', k_idea: 'office_night', k_zoom: 'office_day', k_filter: 'office_day', k_wake: 'desk_day', k_coffee: 'office_day', k_after: 'office_day',
    k_review: 'meeting_day', k_resign: 'meeting_sunset', k_raise: 'meeting_sunset', k_end: 'office_night', outro: 'office_night'},
});
