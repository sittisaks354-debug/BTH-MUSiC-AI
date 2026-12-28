// ออฟฟิศผีสิง EP.3 "ปฐมนิเทศฝ่ายผี" — ตอนยาวตลกปนผี (Revideo)
// บท/เสียง: episodes/ghost03_training.py  ->  python3 make_revideo_episode.py ghost03 episodes/ghost03_training.py
import {Node, Rect, Txt} from '@revideo/2d';
import {ThreadGenerator, all, chain, createSignal, delay, easeInCubic, easeInQuad, easeOutBack, easeOutCubic, linear, loop} from '@revideo/core';
import tl from '../timelines/ghost03.json';
import {INK, PB, T, fs} from '../lib/ink';
import {cup, desk, monitor, papers, sweat, swirl} from '../lib/props';
import {Stick} from '../lib/stick';
import {Ghost} from '../lib/ghost';
import {Ctx, FONT, Key, P, bigText, lt, makeEpisode, puff, sfxText, shake, squash, talk} from '../lib/engine';

// ---------------------------------------------------------------- ตัวละคร
const W = (x: number, y = 1640, pose = 'stand', expr = 'normal', s = 1.5) =>
  new Stick({who: 'work', position: [x, y], scale: [s, s], pose0: pose, expr0: expr, talkFn: talk('WORK')});
const B = (x: number, y = 1640, pose = 'stand', expr = 'happy', s = 1.55) =>
  new Stick({who: 'boss', position: [x, y], scale: [-s, s], pose0: pose, expr0: expr, talkFn: talk('BOSS')});
const GU = (x: number, y = 1640, expr = 'happy', s = 1.5, face = -1) =>
  new Stick({who: 'guard', position: [x, y], scale: [face * s, s], pose0: 'stand', expr0: expr, talkFn: talk('GUARD')});
const G = (x: number, y = 1650, expr = 'calm', hair = 0, s = 1.4, face = -1) =>
  new Ghost({position: [x, y], scale: [face * s, s], expr0: expr, hair0: hair, talkFn: talk('GHOST')});
const ACC = (x: number, y = 1650, expr = 'angry', s = 1.3, face = -1) =>
  new Ghost({position: [x, y], scale: [face * s, s], expr0: expr, hair0: 0, dress: '#dde9d6', acc: 'tie', talkFn: talk('ACC')});
const HR = (x: number, y = 1650, expr = 'deadpan', s = 1.3, face = -1) =>
  new Ghost({position: [x, y], scale: [face * s, s], expr0: expr, hair0: 0, dress: '#ece2f2', acc: 'glasses', talkFn: talk('HR')});
const say = (st: {expr: (v: string) => void}, e: string) => (function* () { st.expr(e); })();
const S0 = (S: any, i: number) => S.lines[i];
const run = (f: () => void) => (function* () { f(); })();

// ---------------------------------------------------------------- ฉากประกอบ
const deskSet = () => P(c => {
  desk(c, 600, 1240, 1000); monitor(c, 800, 1240, -1, 1);
  fs(c, new PB().rect(520, 1222, 190, 18), '#3a3f50', 4);
  papers(c, 220, 1236, 8, 150); cup(c, 430, 1236);
});
const dark = (screen: Node, o = 0) => { const r = new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#02030a', opacity: o}); screen.add(r); return r; };
const flashlight = (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) => {
  const g = c.createRadialGradient(hr[0] + 40, hr[1], 10, hr[0] + 260, hr[1] + 60, 330);
  g.addColorStop(0, 'rgba(255,250,200,0.55)'); g.addColorStop(1, 'rgba(255,250,200,0)');
  c.fillStyle = g; c.beginPath(); c.moveTo(hr[0] + 20, hr[1]); c.lineTo(hr[0] + 520, hr[1] - 180); c.lineTo(hr[0] + 520, hr[1] + 300); c.closePath(); c.fill();
  fs(c, new PB().rect(hr[0] - 10, hr[1] - 16, 50, 30), '#22263a', 4);
};
const holdCup = (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) => cup(c, hr[0], hr[1] + 30);
const pointer = (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) =>
  fs(c, new PB().m(hr[0], hr[1]).l(hr[0] + 150, hr[1] - 150).l(hr[0] + 156, hr[1] - 144).l(hr[0] + 6, hr[1] + 6).z(), '#8a5a2e', 3);
/** การ์ดคะแนน */
const grade = (g: string, col: string, pos: [number, number]) => new Node({position: pos, scale: 0, rotation: -8, children: [
  new Rect({width: 220, height: 220, fill: '#ffffff', stroke: INK, lineWidth: 8, radius: 12}),
  new Txt({text: g, fontFamily: FONT, fontWeight: 700, fontSize: 130, fill: col})]});
/** ผนัง (ฉากหน้า) */
const wall = (x: number) => P(c => {
  fs(c, new PB().rect(x - 70, 480, 140, 1260), '#8f99ab', 6);
  c.strokeStyle = 'rgba(40,46,60,0.5)'; c.lineWidth = 4;
  for (let y = 540; y < 1740; y += 70) { c.beginPath(); c.moveTo(x - 70, y); c.lineTo(x + 70, y); c.stroke(); }
});
/** สวิตช์ไฟ */
const lightSwitch = (x: number, y: number, on: () => boolean) => P(c => {
  fs(c, new PB().rect(x - 34, y - 50, 68, 100), '#e8ecf3', 5);
  fs(c, new PB().rect(x - 12, on() ? y - 30 : y, 24, 30), '#9aa3b5', 4);
});
/** เทียน (ไฟสั่น) */
const candle = (x: number, y: number) => P(c => {
  fs(c, new PB().rect(x - 14, y - 70, 28, 70), '#f4f0e6', 4);
  const k = Math.sin(T() * 13) * 3;
  fs(c, new PB().m(x, y - 112 + k).c(x + 14, y - 88, x + 10, y - 74, x, y - 74).c(x - 10, y - 74, x - 14, y - 88, x, y - 112 + k).z(), '#ffb030', 3);
});
/** เก้าอี้ล้อเลื่อน */
const chair = (xs: () => number, y: number) => P(c => {
  const x = xs();
  fs(c, new PB().rect(x - 90, y - 30, 180, 34), '#3a3f50', 5);
  fs(c, new PB().rect(x - 10, y + 4, 20, 80), '#22263a', 4);
  fs(c, new PB().m(x - 80, y + 90).l(x + 80, y + 90).l(x + 80, y + 100).l(x - 80, y + 100).z(), '#22263a', 4);
  for (const dx of [-80, 0, 80]) { c.fillStyle = INK; c.beginPath(); c.arc(x + dx, y + 112, 14, 0, Math.PI * 2); c.fill(); }
});
function stars(x: number, y: number) {
  return P(c => {
    for (let k = 0; k < 4; k++) {
      const a = T() * 4 + (k * Math.PI) / 2, px = x + Math.cos(a) * 90, py = y + Math.sin(a) * 26;
      const p = new PB(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 9 : 22, b = (i * Math.PI) / 5; p.l(px + Math.cos(b) * r, py + Math.sin(b) * r); }
      fs(c, p.z(), '#ffd41a', 3);
    }
  }, {opacity: 0});
}
/** ตาแดงหัวหน้า (ตำแหน่งหัวคำนวณจาก x, สเกล 1.55 หันซ้าย) */
const redEyes = (bx: () => number) => P(c => {
  const k = 0.7 + 0.3 * Math.sin(lt() * 9);
  for (const dx of [19, -65]) {
    const x = bx() + dx;
    const gr = c.createRadialGradient(x, 976, 2, x, 976, 46); gr.addColorStop(0, `rgba(255,40,40,${0.9 * k})`); gr.addColorStop(1, 'rgba(255,40,40,0)');
    c.fillStyle = gr; c.fillRect(x - 50, 926, 100, 100); c.fillStyle = '#ff2a2a'; c.beginPath(); c.arc(x, 976, 11, 0, Math.PI * 2); c.fill();
  }
});

// ---------------------------------------------------------------- องก์ 1
function* hOpen({world, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const L1 = S0(S, 1);
  const b = B(1350, 1640, 'stand', 'normal');
  const w = W(380, 1880, 'stand', 'shock');
  const sw = P(c => sweat(c, 470, 1090, 1, 3));
  world.add([b, w, deskSet(), sw]);
  yield* all(
    b.position.x(-300, S.D - 0.3, linear), loop(Math.floor((S.D - 0.3) / 0.6), () => b.runSteps(2, 0.3)),
    delay(L1.a - 0.3, w.position.y(1960, 0.2)),
    delay(S.D - 1.4, all(w.position.y(1840, 0.3, easeOutBack), say(w, 'tired'))),
  );
}
function* hNote({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.6);
  const L = S0(S, 0);
  const note = new Node({position: [800, 1060], rotation: 4, scale: 0, children: [
    new Rect({width: 300, height: 260, fill: '#fff39a', stroke: INK, lineWidth: 6}),
    new Txt({text: 'คืนนี้\nปฐมนิเทศฝ่ายผี\nห้ามขาด!\n- หัวหน้า', fontFamily: FONT, fontWeight: 700, fontSize: 34, fill: '#b3121b', textAlign: 'center', lineHeight: 46})]});
  const w = W(330, 1640, 'stand', 'happy');
  world.add([w, deskSet(), candle(990, 1236), note]);
  yield* all(
    delay(0.2, note.scale(1, 0.35, easeOutBack)),
    delay(0.9, all(say(w, 'normal'), w.toPose('point', 0.25))),
    delay(L.a + 1.4, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), squash(w, -0.1, 0.3))),
  );
}
function* hSri({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const w = W(320, 1640, 'shock', 'shock');
  const g = G(790, 2400, 'happy', 0);
  world.add([w, g]);
  yield* all(
    g.position.y(1650, 0.4, easeOutBack),
    delay(L0.a + 0.3, all(g.arms(130, 20, 0.3), w.toPose('stand', 0.3), say(w, 'normal'))),
    delay(L1.a, w.toPose('point', 0.25)),
    delay(L2.a, all(say(g, 'grin'), g.arms(160, 160, 0.2))),
    delay(L2.b, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'))),
    delay(L3.a, all(w.toPose('facepalm', 0.3), say(w, 'deadpan'), g.arms(30, 30, 0.3))),
  );
}

// ---------------------------------------------------------------- องก์ 2: เรียน
function* hClass({world, tod}: Ctx): ThreadGenerator {
  tod(1);
  const board = new Node({position: [560, 930], scale: 0, children: [
    new Rect({width: 760, height: 470, fill: '#fbfbf4', stroke: INK, lineWidth: 9, radius: 8}),
    new Txt({y: -170, text: 'ปฐมนิเทศฝ่ายผี รุ่นที่ 1', fontFamily: FONT, fontWeight: 700, fontSize: 48, fill: '#b3121b'}),
    new Txt({y: -110, text: '(ผู้เข้าอบรม: 1 คน)', fontFamily: FONT, fontWeight: 700, fontSize: 30, fill: '#3a4a6b'}),
    new Txt({y: 50, text: '1. เดินทะลุกำแพง\n2. ลอยตัว\n3. เสียงหลอน\n4. ทำไฟกะพริบ', fontFamily: FONT, fontWeight: 700, fontSize: 40, fill: '#141418', lineHeight: 54})]});
  const h = HR(900, 1660, 'deadpan', 1.2); h.extra = pointer; h.armR(120);
  const w = W(170, 1700, 'stand', 'tired', 1.3);
  world.add([board, h, w]);
  yield* all(delay(0.2, board.scale(1, 0.35, easeOutBack)), delay(1.0, loop(4, () => chain(h.armR(130, 0.3), h.armR(110, 0.3)))));
}
function* hWall({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const h = HR(380, 1640, 'deadpan', 1.2, 1);
  const w = W(150, 1640, 'stand', 'normal');
  const st = stars(380, 1060);
  world.add([h, w, wall(620), st]);
  yield* all(
    delay(0.3, h.position.x(880, 1.1, linear)),
    delay(1.45, h.scale.x(-1.2, 0.15)),
    delay(L0.a, all(w.toPose('cheer', 0.2, easeOutBack), say(w, 'happy'))),
    delay(L0.b + 0.1, all(w.toPose('run', 0.15), w.position.x(470, 0.65, easeInQuad), w.runSteps(4, 0.15))),
    delay(L0.b + 0.75, all(shake(world, 0.3, 14), squash(w, 0.12, 0.2), say(w, 'dizzy'))),
    delay(L0.b + 0.8, all(w.rotation(-84, 0.35, easeInQuad), w.position.x(300, 0.35), w.toPose('stand', 0.3), st.opacity(1, 0.1))),
    delay(L0.b + 0.8, sfxText(world, 'โป๊ก!!', [560, 1000], 8, 110, '#ffd41a', 0.5)),
    delay(L1.b - 0.3, say(h, 'tired')),
  );
}
function* hFloat({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const cx = createSignal(330);
  const a = ACC(820, 1650, 'happy', 1.3);
  const w = W(330, 1500, 'stand', 'determined');
  world.add([a, chair(() => cx(), 1530), w]);
  yield* all(
    delay(L0.a + 0.4, all(a.position.y(1380, 1.2, easeOutCubic), a.arms(120, 120, 0.4), a.glow(1.4, 0.5))),
    delay(L1.a - 0.2, all(w.toPose('cheer', 0.25, easeOutBack), say(w, 'happy'))),
    delay(L1.a + 0.8, all(cx(760, 0.6, easeInCubic), say(w, 'shock'), w.toPose('shock', 0.15))),
    delay(L1.a + 1.0, all(w.rotation(-80, 0.4, easeInQuad), w.position([200, 1660], 0.4, easeInQuad))),
    delay(L1.b + 0.2, all(sfxText(world, 'ตุ้บ!', [260, 1450], -8, 100, '#ffd41a', 0.4), say(w, 'dizzy'), say(a, 'shock'))),
  );
}
function* hVoice({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const w = W(300, 1640, 'stand', 'determined');
  const g = G(800, 1650, 'calm', 0, 1.3);
  const h = HR(560, 1700, 'deadpan', 0.9);
  const card = grade('F', '#d01e2a', [560, 1020]);
  world.add([h, w, g, card]);
  yield* all(
    delay(L0.a + 1.3, all(g.hair(1, 0.4), g.glow(2, 0.4), g.arms(140, 140, 0.4))),
    delay(L0.b + 0.1, all(g.hair(0, 0.3), g.glow(0.5, 0.3), g.arms(20, -20, 0.3), say(g, 'happy'))),
    delay(L1.a, all(w.toPose('cheer', 0.3), say(w, 'tired'))),
    delay(L1.a + 0.9, all(say(w, 'calm'), w.toPose({la: [150, 40], ra: [-150, -40], ll: [4, 0], rl: [-4, 0], lean: -6}, 0.4))),
    delay(L2.a, all(card.scale(1, 0.3, easeOutBack), w.toPose('stand', 0.3), say(w, 'shock'), say(g, 'tired'))),
  );
}
function* hLight({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const on = createSignal(true);
  const dk = dark(screen);
  const w = W(330, 1640, 'stand', 'normal'); w.scale.x(-1.5);
  const a = ACC(600, 1700, 'determined', 1.0); const h = HR(860, 1650, 'deadpan', 1.25);
  const card = grade('A+', '#1f9d3a', [820, 1000]);
  world.add([lightSwitch(150, 1150, () => on()), a, h, w, card]);
  const press = (v: boolean) => run(() => { on(v); dk.opacity(v ? 0 : 0.75); });
  yield* all(
    delay(L0.b - 0.2, all(a.arms(90, 90, 0.3), h.arms(90, 90, 0.3), a.glow(2, 0.4), h.glow(2, 0.4), say(a, 'angry'), say(h, 'angry'))),
    delay(L0.b + 0.3, sfxText(world, '...อึ๊บ!', [720, 1100], 6, 70, '#ffffff', 0.6)),
    delay(L1.a - 0.2, all(w.toPose('reach', 0.25), a.glow(0.5, 0.3), h.glow(0.5, 0.3))),
    delay(L1.b, chain(press(false), delay(0.2, press(true)), delay(0.2, press(false)), delay(0.2, press(true)), delay(0.15, press(false)), delay(0.15, press(true)))),
    delay(L2.a, all(say(a, 'happy'), a.arms(160, 160, 0.2), say(h, 'shock'), w.toPose('stand', 0.3), w.scale.x(1.5, 0.15), say(w, 'happy'))),
    delay(L3.a, all(card.scale(1, 0.3, easeOutBack), say(h, 'happy'))),
  );
}

// ---------------------------------------------------------------- องก์ 3: สอบ
function* hExam({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L1 = S0(S, 1);
  const w = W(320, 1640, 'stand', 'happy');
  const h = HR(790, 1640, 'deadpan', 1.3);
  const paper = new Node({position: [600, 1080], scale: 0, rotation: 3, children: [
    new Rect({width: 420, height: 240, fill: '#ffffff', stroke: INK, lineWidth: 7}),
    new Txt({text: 'ข้อสอบปลายภาค\nหลอกยาม 1 คน\n(ห้ามลอก)', fontFamily: FONT, fontWeight: 700, fontSize: 38, fill: '#141418', textAlign: 'center', lineHeight: 50})]});
  world.add([w, h, paper]);
  yield* all(
    delay(0.4, all(h.arms(100, 20, 0.3), paper.scale(1, 0.3, easeOutBack))),
    delay(L1.a - 0.1, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), squash(w, -0.1, 0.3))),
  );
}
function* hGuard({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L = S0(S, 0);
  screen.add(new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#000010', opacity: 0.35}));
  const gu = GU(1250, 1640, 'tired'); gu.extra = flashlight;
  const w = W(110, 1640, 'stand', 'shock', 1.4);
  const sw = P(c => sweat(c, 190, 870, 1, 3));
  world.add([gu, w, wall(40), sw]);
  yield* all(
    gu.position.x(760, 3.3, linear), loop(5, () => gu.runSteps(2, 0.33)),
    delay(3.35, all(gu.toPose('stand', 0.2), say(gu, 'normal'))),
    delay(L.a, w.lean(-8, 0.3)),
  );
}
function* hBoo({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const gu = GU(760, 1640, 'normal'); gu.extra = flashlight;
  const w = W(-150, 1640, 'run', 'angry');
  world.add([gu, w]);
  yield* all(
    delay(L0.a - 0.4, all(w.position.x(380, 0.35, easeOutCubic), w.runSteps(2, 0.15))),
    delay(L0.a - 0.05, all(w.toPose('hold_up', 0.15, easeOutBack), squash(w, -0.1, 0.25))),
    delay(L0.b + 0.2, all(say(gu, 'happy'), run(() => { gu.extra = holdCup; }), gu.toPose('reach', 0.3))),
    delay(L1.b - 0.3, all(w.toPose('stand', 0.3), say(w, 'deadpan'))),
    delay(L2.a, all(run(() => { gu.extra = null; w.extra = holdCup; }), gu.toPose('stand', 0.25), w.toPose('reach', 0.2))),
    delay(L2.a + 0.4, chain(w.nod(1, 0.15), w.nod(0, 0.2))),
  );
}
function* hSquad({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const w = W(170, 1640, 'stand', 'determined', 1.35);
  const gu = GU(480, 1640, 'normal', 1.45, -1); gu.extra = flashlight;
  const g = G(720, 1660, 'grin', 1, 1.05); const a = ACC(880, 1660, 'grin', 1.0); const h = HR(1030, 1660, 'grin', 1.0);
  a.hair(1); h.hair(1);
  world.add([g, a, h, gu, w]);
  yield* all(
    delay(0.2, all(g.position.y(1640, 0.4), a.position.y(1640, 0.4), h.position.y(1640, 0.4))),
    delay(L0.a - 0.3, all(gu.scale.x(1.45, 0.12), say(gu, 'happy'))),
    delay(L0.a + 0.3, all(g.hair(0, 0.3), a.hair(0, 0.3), h.hair(0, 0.3), say(g, 'happy'), say(a, 'happy'), say(h, 'happy'))),
    delay(L0.a + 0.6, all(loop(4, () => chain(all(g.arms(150, 20, 0.15), a.arms(150, 20, 0.15), h.arms(150, 20, 0.15)), all(g.arms(120, 20, 0.15), a.arms(120, 20, 0.15), h.arms(120, 20, 0.15)))))),
    delay(L1.a - 0.1, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'))),
    delay(L2.a - 0.2, gu.scale.x(-1.45, 0.12)),
    delay(L2.a + 0.4, gu.toPose('point', 0.25)),
  );
}
function* hFear({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const rig = new Node({}); world.add(rig);
  const dim = new Rect({position: [540, 1056], width: 2200, height: 3200, fill: '#040716', opacity: 0});
  const w = W(160, 1640, 'stand', 'normal', 1.35);
  const g = G(360, 1660, 'normal', 0, 1.0, 1);
  const gu = GU(600, 1640, 'tired', 1.45, 1);
  const b = B(1400, 1640, 'stand', 'grin');
  const eyes = redEyes(() => b.position.x()); eyes.opacity(0);
  const others = [g, gu, w];
  rig.add([dim, w, g, gu, b, eyes, puff(400, 1680, L2.b + 0.1, 1.2)]);
  yield* all(
    delay(L0.a + 0.5, gu.toPose({la: [30, 60], ra: [-30, -60], ll: [4, 0], rl: [-4, 0]}, 0.3)),
    delay(L0.b, all(dim.opacity(0.55, 0.6), b.position.x(880, 0.6, easeOutCubic))),
    delay(L1.a - 0.2, eyes.opacity(1, 0.2)),
    delay(L1.a, all(...others.map(o => say(o as any, 'shock')), shake(rig, 0.35, 14), gu.toPose('shock', 0.15), w.toPose('shock', 0.15), g.arms(150, 150, 0.15), g.hair(1, 0.2))),
    delay(L2.b, all(...others.map(o => o.position.x(-700, 0.6, easeInCubic)), w.scale.x(-1.35, 0.1), gu.scale.x(-1.45, 0.1), g.scale.x(-1.0, 0.1))),
    delay(L2.b + 0.05, all(w.runSteps(5, 0.1), gu.runSteps(5, 0.1))),
  );
}
function* hResult({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const rows: [string, string, string][] = [['ทะลุกำแพง', 'F', '#d01e2a'], ['ลอยตัว', 'F', '#d01e2a'], ['เสียงหลอน', 'F', '#d01e2a'], ['ไฟกะพริบ', 'A+', '#1f9d3a'], ['หลอกยาม', 'ไม่ผ่าน', '#d01e2a']];
  const stamp = new Rect({position: [150, 250], rotation: -14, layout: true, padding: [8, 18], stroke: '#1f9d3a', lineWidth: 7, radius: 10, scale: 0,
    children: [new Txt({text: 'ผ่าน (ขาดคน)', fontFamily: FONT, fontWeight: 700, fontSize: 44, fill: '#1f9d3a'})]});
  const card = new Node({position: [600, 1060], scale: 0, children: [
    new Rect({width: 620, height: 640, fill: '#fffae1', stroke: INK, lineWidth: 8, radius: 10}),
    new Txt({y: -260, text: 'ใบรายงานผล ฝ่ายผี', fontFamily: FONT, fontWeight: 700, fontSize: 44, fill: '#141418'}),
    ...rows.flatMap(([n, gr, col], i) => [
      new Txt({x: -120, y: -170 + i * 76, text: n, fontFamily: FONT, fontWeight: 700, fontSize: 40, fill: '#141418'}),
      new Txt({x: 170, y: -170 + i * 76, text: gr, fontFamily: FONT, fontWeight: 700, fontSize: 44, fill: col})]),
    stamp]});
  const w = W(170, 1720, 'stand', 'tired', 1.25);
  world.add([card, w]);
  yield* all(
    delay(0.3, card.scale(1, 0.35, easeOutBack)),
    delay(L0.b - 0.6, stamp.scale(1, 0.25, easeOutBack)),
    delay(L1.a, all(say(w, 'deadpan'), w.toPose('facepalm', 0.3))),
  );
}
function* hOutro({world, tod}: Ctx): ThreadGenerator {
  tod(1);
  const dim = new Rect({position: [540, 960], width: 1400, height: 2400, fill: 'rgba(8,8,20,0.6)'});
  const w = W(240, 1700, 'stand', 'tired', 1.1);
  const g = G(540, 1720, 'grin', 0, 1.0); const gu = GU(840, 1700, 'happy', 1.1);
  const t1 = bigText('ถ้าต้องสอบเข้าฝ่ายผี\nวิชาไหนจะผ่าน?', 82, '#ffdc3c', '#141418', 10, {position: [540, 560], scale: 0});
  const t2 = bigText('คอมเมนต์เลย!', 80, '#ffffff', '#141418', 9, {position: [540, 850], scale: 0});
  const t3 = bigText('ออฟฟิศผีสิง EP.4 ศุกร์หน้า...', 58, '#9be7ff', '#141418', 8, {position: [540, 960], scale: 0});
  world.add([dim, w, g, gu, t1, t2, t3]);
  yield* all(
    delay(0.1, t1.scale(1, 0.4, easeOutBack)), delay(0.8, t2.scale(1, 0.4, easeOutBack)), delay(1.2, t3.scale(1, 0.4, easeOutBack)),
    delay(1.4, chain(t2.scale(1.08, 0.15), t2.scale(1, 0.15), t2.scale(1.08, 0.15), t2.scale(1, 0.15))),
    delay(0.3, g.arms(150, 20, 0.3)),
  );
}


function* hWhy({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const w = W(320, 1640, 'stand', 'normal');
  const g = G(790, 1650, 'calm', 0);
  world.add([w, g]);
  yield* all(
    delay(L0.a, w.toPose('point', 0.25)),
    delay(L1.a, all(say(g, 'tired'), g.arms(60, 60, 0.3), w.toPose('stand', 0.3))),
    delay(L1.a + 1.6, all(say(g, 'normal'), g.arms(120, 20, 0.3))),
    delay(L2.a, all(say(w, 'deadpan'), w.toPose('facepalm', 0.3), say(g, 'shock'))),
  );
}
function* hBreak({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const incense = (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) => {
    fs(c, new PB().rect(hr[0] - 4, hr[1] - 90, 8, 90), '#b3121b', 2);
    c.fillStyle = '#ffb030'; c.beginPath(); c.arc(hr[0], hr[1] - 92, 6, 0, Math.PI * 2); c.fill();
    const t = T() * 1.3;
    fs(c, new PB().m(hr[0], hr[1] - 98).c(hr[0] - 24, hr[1] - 130 - (t % 1) * 10, hr[0] + 24, hr[1] - 160, hr[0], hr[1] - 210), null, 4, 'rgba(220,220,230,0.75)');
  };
  const bowl = (c: CanvasRenderingContext2D, hl: [number, number], hr: [number, number]) => {
    const x = (hl[0] + hr[0]) / 2, y = Math.max(hl[1], hr[1]) + 10;
    fs(c, new PB().m(x - 70, y - 30).c(x - 64, y + 40, x + 64, y + 40, x + 70, y - 30).z(), '#f4f0e6', 5);
    c.fillStyle = '#e8c15a'; c.fillRect(x - 58, y - 34, 116, 10);
  };
  const w = W(200, 1640, 'stand', 'tired', 1.35);
  const g = G(500, 1660, 'happy', 0, 1.15); g.extra = incense; g.armR(80);
  const a = ACC(730, 1680, 'calm', 1.05); a.extra = incense; a.armR(80);
  const h = HR(930, 1660, 'happy', 1.15); h.extra = incense; h.armR(80);
  world.add([a, h, g, w]);
  yield* all(
    delay(L0.a + 0.4, all(loop(5, () => chain(all(a.armR(95, 0.3), h.armR(95, 0.3)), all(a.armR(80, 0.3), h.armR(80, 0.3)))))),
    delay(L1.a, all(g.armR(130, 0.3), say(g, 'grin'))),
    delay(L2.a - 0.2, all(run(() => { w.extra = bowl; }), w.toPose({la: [60, 100], ra: [-60, -100], ll: [4, 0], rl: [-4, 0]}, 0.3), say(w, 'happy'))),
    delay(L3.a, all(say(a, 'angry'), a.arms(150, 120, 0.15), squash(a, -0.1, 0.3), say(g, 'shock'), say(h, 'shock'))),
  );
}
function* hPlan({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const w = W(320, 1640, 'stand', 'tired'); w.extra = holdCup; w.setPose('reach');
  const h = HR(790, 1640, 'determined', 1.3);
  const g = G(560, 2500, 'grin', 1, 1.0); const a = ACC(1030, 2500, 'grin', 1.0);
  world.add([g, a, w, h]);
  yield* all(
    delay(L0.a + 0.8, chain(w.nod(1, 0.2), w.nod(0, 0.3))),
    delay(L1.a, all(h.arms(160, 160, 0.25), h.hair(1, 0.4), h.glow(2, 0.4), say(h, 'grin'))),
    delay(L1.a + 0.3, all(g.position.y(1640, 0.4, easeOutBack), a.position.y(1640, 0.4, easeOutBack))),
    delay(L1.a + 0.5, all(a.hair(1, 0.3), g.arms(150, 150, 0.3), a.arms(150, 150, 0.3))),
    delay(L1.b, all(say(w, 'shock'), w.toPose('shock', 0.15))),
  );
}
function* hMonday({world, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [L0, L1, L2, L3, L4] = [0, 1, 2, 3, 4].map(i => S0(S, i));
  const w = W(320, 1640, 'stand', 'normal');
  const b = B(790, 1640, 'stand', 'happy');
  const eyes = redEyes(() => 790); eyes.opacity(0);
  const pile = P(c => papers(c, 0, 0, 16, 230), {position: [320, -400]});
  world.add([w, b, eyes, pile]);
  yield* all(
    delay(L0.a + 0.4, b.toPose('point', 0.25)),
    delay(L1.a - 0.1, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'))),
    delay(L2.a, all(b.toPose('arms_crossed', 0.3), say(b, 'grin'), eyes.opacity(1, 0.2))),
    delay(L2.b, eyes.opacity(0, 0.2)),
    delay(L3.a, all(w.toPose('point', 0.25), say(w, 'happy'))),
    delay(L4.a, all(b.toPose('point', 0.2, easeOutBack), say(b, 'angry'))),
    delay(L4.a + 0.3, all(w.toPose('hold_up', 0.2), say(w, 'shock'))),
    delay(L4.a + 0.3, pile.position.y(1010, 0.4, easeInQuad)),
    delay(L4.b + 0.1, all(squash(w, 0.12, 0.4), say(w, 'dizzy'))),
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
  h_open: [[0, 1.0, 560, 1100, 0, 0], ['a1', 1.3, 420, 1150, 0, 1], [1, 1.3, 420, 1150, 0, 0]],
  h_note: [[0, 1.5, 800, 1060, 0, 0], [0.9, 1.5, 800, 1060, 0, 0], ['a0+1.2', 1.35, 440, 1050, 0, 1], [1, 1.45, 440, 1030, -3, 0]],
  h_sri: TALK(4, true),
  h_class: [[0, 1.0, 540, 1080, 0, 0], [1, 1.1, 560, 1060, 0, 0]],
  h_wall: [[0, 1.0, 540, 1100, 0, 0], ['a0', 1.25, 360, 1100, 0, 1], ['b0+0.75', 1.3, 420, 1100, 3, 1], ['a1', 1.4, 360, 1150, 0, 1], [1, 1.4, 360, 1150, 0, 0]],
  h_float: [[0, 1.05, 560, 1100, 0, 0], ['a0', 1.3, 760, 1000, 0, 1], ['a1', 1.25, 420, 1050, 0, 1], [1, 1.1, 480, 1120, 0, 1]],
  h_voice: [[0, 1.1, 560, 1120, 0, 0], ['a0', 1.35, 760, 1060, 0, 1], ['a1', 1.4, 340, 1060, 0, 1], ['a2', 1.1, 560, 1100, 0, 1], [1, 1.12, 560, 1100, 0, 0]],
  h_light: [[0, 1.0, 560, 1100, 0, 0], ['a1', 1.3, 300, 1100, 0, 1], ['a2', 1.0, 560, 1100, 0, 1], ['a3', 1.3, 780, 1060, 0, 1], [1, 1.3, 780, 1060, 0, 0]],
  h_exam: TALK(2),
  h_why: TALK(3, true),
  h_break: [[0, 1.0, 560, 1100, 0, 0], ['a0', 1.3, 800, 1080, 0, 1], ['a1', 1.3, 520, 1060, 0, 1], ['a2', 1.4, 280, 1080, 0, 1], ['a3', 1.25, 700, 1080, 0, 1], [1, 1.25, 700, 1080, 0, 0]],
  h_plan: [[0, 1.12, 560, 1150, 0, 0], ['a0', 1.38, 360, 1080, 0, 1], ['a1', 1.0, 560, 1100, 0, 1], [1, 1.05, 560, 1100, 0, 0]],
  h_monday: [[0, 1.12, 560, 1150, 0, 0], ['a0', 1.38, 760, 1080, 0, 1], ['a1', 1.38, 360, 1080, 0, 1], ['a2', 1.38, 760, 1080, 0, 1], ['a3', 1.38, 360, 1080, 0, 1], ['a4', 1.05, 560, 1120, 0, 1], [1, 1.08, 560, 1120, 0, 0]],
  h_guard: [[0, 1.2, 900, 1100, 0, 0], [3.3, 1.2, 700, 1100, 0, 0], [1, 1.3, 680, 1060, 0, 0]],
  h_boo: [[0, 1.1, 600, 1120, 0, 0], ['a0', 1.3, 420, 1080, -3, 1], ['a1', 1.35, 740, 1060, 0, 1], ['a2', 1.3, 420, 1080, 0, 1], [1, 1.3, 420, 1080, 0, 0]],
  h_squad: [[0, 1.0, 560, 1100, 0, 0], ['a0', 1.2, 700, 1080, 0, 1], ['a1', 1.4, 300, 1080, 0, 1], ['a2', 1.3, 500, 1080, 0, 1], [1, 1.3, 500, 1080, 0, 0]],
  h_fear: [[0, 1.25, 560, 1080, 0, 0], ['b0', 1.0, 560, 1100, 0, 1], ['a1', 1.4, 820, 1000, 0, 1], ['a2', 1.0, 540, 1100, 4, 1], [1, 1.1, 700, 1100, 0, 0]],
  h_result: [[0, 1.0, 540, 1080, 0, 0], ['a1', 1.15, 460, 1120, 0, 1], [1, 1.2, 460, 1120, 0, 0]],
  outro: [[0, 1.0, 540, 1056, 0, 0], [1, 1.0, 540, 1056, 0, 0]],
};

export default makeEpisode({
  name: 'ghost03', timeline: tl, title: 'ปฐมนิเทศฝ่ายผี... สอบให้ผ่าน', ep: 'ออฟฟิศผีสิง EP.3',
  SCENES: {h_open: hOpen, h_note: hNote, h_sri: hSri, h_class: hClass, h_wall: hWall, h_float: hFloat, h_voice: hVoice, h_light: hLight,
    h_exam: hExam, h_why: hWhy, h_break: hBreak, h_plan: hPlan, h_monday: hMonday, h_guard: hGuard, h_boo: hBoo, h_squad: hSquad, h_fear: hFear, h_result: hResult, outro: hOutro},
  SHOTCAM, ONE_BUBBLE: true,
  IMPACT: {},
  SHOUT: {h_monday: [1, 4], h_break: [3], h_note: [0], h_wall: [0], h_float: [1], h_boo: [0], h_squad: [1], h_fear: [1, 2], h_exam: [1]},
  SHOT_BG: {h_open: 'office_day', h_note: 'desk_sunset', h_sri: 'office_night', h_class: 'office_night', h_wall: 'office_night', h_float: 'office_night',
    h_voice: 'office_night', h_light: 'office_night', h_exam: 'office_night', h_guard: 'office_night', h_boo: 'office_night', h_squad: 'office_night',
    h_fear: 'office_night', h_result: 'desk_night', h_why: 'office_night', h_break: 'office_night', h_plan: 'office_night', h_monday: 'office_day', outro: 'office_night'},
});
