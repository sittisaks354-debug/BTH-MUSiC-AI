// ออฟฟิศผีสิง EP.2 "ประชุมผีตอนเที่ยงคืน" — ตอนยาวตลกปนผี (Revideo)
// บท/เสียง: episodes/ghost02_meeting.py  ->  python3 make_revideo_episode.py ghost02 episodes/ghost02_meeting.py
import {Node, Rect, Txt} from '@revideo/2d';
import {ThreadGenerator, all, chain, delay, easeInCubic, easeInOutCubic, easeInQuad, easeOutBack, easeOutCubic, linear, loop} from '@revideo/core';
import tl from '../timelines/ghost02.json';
import {INK, PB, T, fs, lerp, seg} from '../lib/ink';
import {clock, cup, desk, flyingPaper, monitor, papers, popLines, speedLines, sweat, swirl} from '../lib/props';
import {Pose, Stick} from '../lib/stick';
import {Ghost} from '../lib/ghost';
import {Ctx, FONT, Key, P, bigText, lt, makeEpisode, puff, sfxText, shake, squash, talk} from '../lib/engine';

// ---------------------------------------------------------------- ตัวละคร
const W = (x: number, y = 1640, pose = 'stand', expr = 'normal', s = 1.5) =>
  new Stick({who: 'work', position: [x, y], scale: [s, s], pose0: pose, expr0: expr, talkFn: talk('WORK')});
const B = (x: number, y = 1640, pose = 'stand', expr = 'happy', s = 1.55) =>
  new Stick({who: 'boss', position: [x, y], scale: [-s, s], pose0: pose, expr0: expr, talkFn: talk('BOSS')});
/** พี่ศรี */
const G = (x: number, y = 1650, expr = 'calm', hair = 0, s = 1.4, face = -1) =>
  new Ghost({position: [x, y], scale: [face * s, s], expr0: expr, hair0: hair, talkFn: talk('GHOST')});
/** ผีฝ่ายบัญชี (เนคไท ชุดเขียวซีด ขี้โมโห) */
const ACC = (x: number, y = 1650, expr = 'angry', s = 1.3, face = 1) =>
  new Ghost({position: [x, y], scale: [face * s, s], expr0: expr, hair0: 0, dress: '#dde9d6', acc: 'tie', talkFn: talk('ACC')});
/** ผีฝ่ายบุคคล (แว่น มวยผม ชุดม่วงซีด เย็นชา) */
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
const typer = (expr = 'tired') => { const w = W(380, 1600, 'type', expr); w.typing(1); w.bob(0); return w; };
const dark = (screen: Node, o = 0) => { const r = new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#02030a', opacity: o}); screen.add(r); return r; };
const flicker = (r: Rect) => chain(r.opacity(0.8, 0.03), r.opacity(0.1, 0.05), r.opacity(0.7, 0.03), r.opacity(0, 0.1));
/** ทำให้ห้องประชุม (ภาพกลางวัน) เป็นกลางคืน: ม่านมืดหลังตัวละคร */
const nightRoom = (o = 0.55) => new Rect({position: [540, 1056], width: 2200, height: 3200, fill: '#040716', opacity: o});
/** โต๊ะประชุมยาว (ฉากหน้า บังตัวผีที่นั่ง) */
const table = (y = 1480) => P(c => {
  fs(c, new PB().m(-300, y).l(1380, y).l(1380, y + 60).l(-300, y + 60).z(), '#6b5a4a', 6);
  fs(c, new PB().m(-300, y + 60).l(1380, y + 60).l(1380, y + 900).l(-300, y + 900).z(), '#4a3e34', 6);
});
const phoneLight = (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) => {
  const g = c.createRadialGradient(hr[0] + 40, hr[1], 10, hr[0] + 260, hr[1] + 60, 330);
  g.addColorStop(0, 'rgba(255,250,200,0.55)'); g.addColorStop(1, 'rgba(255,250,200,0)');
  c.fillStyle = g; c.beginPath(); c.moveTo(hr[0] + 20, hr[1]); c.lineTo(hr[0] + 520, hr[1] - 180); c.lineTo(hr[0] + 520, hr[1] + 300); c.closePath(); c.fill();
  fs(c, new PB().rect(hr[0] - 6, hr[1] - 30, 30, 54), '#22263a', 4);
};
/** กระเป๋าถือ */
const bag = (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) => {
  fs(c, new PB().rect(hr[0] - 46, hr[1], 92, 70), '#6b4a2e', 5);
  fs(c, new PB().m(hr[0] - 20, hr[1]).c(hr[0] - 20, hr[1] - 26, hr[0] + 20, hr[1] - 26, hr[0] + 20, hr[1]), null, 5);
};
/** คลิปบอร์ด HR */
const clipboard = (c: CanvasRenderingContext2D, hl: [number, number], hr: [number, number]) => {
  const x = (hl[0] + hr[0]) / 2, y = Math.min(hl[1], hr[1]) - 40;
  fs(c, new PB().rect(x - 60, y - 70, 120, 150), '#c49a5c', 5);
  fs(c, new PB().rect(x - 48, y - 56, 96, 124), '#ffffff', 3);
  c.fillStyle = '#8a93a8'; for (let k = 0; k < 5; k++) c.fillRect(x - 38, y - 40 + k * 22, 76, 6);
  fs(c, new PB().rect(x - 22, y - 80, 44, 20), '#9aa3b5', 4);
};
/** ธูปครึ่งดอก */
const incense = (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) => {
  fs(c, new PB().rect(hr[0] - 4, hr[1] - 70, 8, 70), '#b3121b', 2);
  c.fillStyle = '#ffb030'; c.beginPath(); c.arc(hr[0], hr[1] - 72, 6, 0, Math.PI * 2); c.fill();
  const t = T() * 1.3;
  fs(c, new PB().m(hr[0], hr[1] - 78).c(hr[0] - 20, hr[1] - 110 - (t % 1) * 10, hr[0] + 20, hr[1] - 140, hr[0], hr[1] - 180), null, 3, 'rgba(220,220,230,0.7)');
};
/** สมุดจด + ปากกา */
const notepad = (c: CanvasRenderingContext2D, hl: [number, number], hr: [number, number]) => {
  const x = (hl[0] + hr[0]) / 2, y = Math.max(hl[1], hr[1]);
  fs(c, new PB().rect(x - 70, y - 60, 140, 110), '#fff6c9', 5);
  c.fillStyle = '#141418'; c.font = `700 22px ${FONT}`; c.textAlign = 'center';
  c.fillText('งบธูป', x, y - 22); c.fillText('-50%', x, y + 10);
};
/** โปรเจกเตอร์บนโต๊ะ + ลำแสง */
const projector = (x: number, y: number, beam: () => number, to: [number, number] = [540, 760]) => P(c => {
  const b = beam();
  if (b > 0.01) {
    const g = c.createLinearGradient(x, y, to[0], to[1]);
    g.addColorStop(0, `rgba(255,252,220,${0.55 * b})`); g.addColorStop(1, `rgba(255,252,220,${0.12 * b})`);
    c.fillStyle = g; c.beginPath(); c.moveTo(x - 10, y - 50); c.lineTo(to[0] - 300, to[1] + 180); c.lineTo(to[0] + 300, to[1] + 180); c.lineTo(x + 10, y - 50); c.closePath(); c.fill();
  }
  fs(c, new PB().rect(x - 90, y - 70, 180, 70), '#d9dde6', 6);
  c.fillStyle = b > 0.01 ? '#fffbd0' : '#3a3f50'; c.beginPath(); c.arc(x, y - 36, 22, 0, Math.PI * 2); c.fill();
  c.lineWidth = 5; c.strokeStyle = INK; c.stroke();
});
/** จอสไลด์ (หน้าต่างกลางจอ) — เปลี่ยนข้อความผ่าน txt.text() */
function slideScreen(pos: [number, number], w = 640, h = 360) {
  const txt = new Txt({text: '', fontFamily: FONT, fontWeight: 700, fontSize: 52, fill: '#e8262f', textAlign: 'center', lineHeight: 64});
  const sub = new Txt({y: 110, text: '', fontFamily: FONT, fontWeight: 700, fontSize: 30, fill: '#3a4a6b'});
  const bgR = new Rect({width: w, height: h, fill: '#fbfbf4', stroke: INK, lineWidth: 8});
  const node = new Node({position: pos, scale: 0, children: [bgR,
    P(c => {                                            // แถบรุ้งยุค Y2K
      const cols = ['#ff4d4d', '#ffb030', '#ffe03c', '#5ad45a', '#3fa9ff', '#a26bff'];
      cols.forEach((col, i) => { c.fillStyle = col; c.fillRect(-w / 2 + 4, -h / 2 + 4 + i * 8, w - 8, 8); });
    }), txt, sub]});
  return {node, txt, sub};
}
/** ใบประกาศ / เอกสาร */
function paperCard(lines: string[], pos: [number, number], w = 520, h = 340, color = '#fff6c9', stamp = '') {
  return new Node({position: pos, scale: 0, children: [
    new Rect({width: w, height: h, fill: color, stroke: INK, lineWidth: 8, radius: 8}),
    new Rect({width: w - 36, height: h - 36, stroke: '#c49a5c', lineWidth: 4}),
    ...lines.map((t, i) => new Txt({y: -h / 2 + 70 + i * 66, text: t, fontFamily: FONT, fontWeight: 700, fontSize: i === 0 ? 44 : 36, fill: '#141418'})),
    ...(stamp ? [new Rect({position: [w / 2 - 90, h / 2 - 70], rotation: -14, layout: true, padding: [6, 14], stroke: '#d01e2a', lineWidth: 5, radius: 8,
      children: [new Txt({text: stamp, fontFamily: FONT, fontWeight: 700, fontSize: 30, fill: '#d01e2a'})]})] : []),
  ]});
}

// ---------------------------------------------------------------- องก์ 1
function* eOpen({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.6);
  const L1 = S0(S, 1);
  const w = W(340, 1640, 'stand', 'happy'); w.extra = bag;
  const t = bigText('17:59', 90, '#ffdc3c', '#141418', 9, {position: [800, 880]});
  world.add([P(c => clock(c, 800, 700, Math.PI * 2 * (5.98 / 12) + lt() * 0.02)), t, w]);
  yield* all(
    delay(L1.a, all(w.toPose({la: [8, 4], ra: [-160, -10], ll: [8, 0], rl: [-8, 0]}, 0.25, easeOutBack), squash(w, -0.06, 0.3))),
    delay(L1.b - 0.2, chain(t.scale(1.25, 0.12), run(() => (t.children()[0] as Txt).text('18:00')), t.scale(1, 0.15))),
  );
}
function* eBoss({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.6);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const w = W(320, 1640, 'stand', 'happy'); w.extra = bag;
  const b = B(1400, 1640, 'run', 'angry');
  const pres = paperCard(['พรีเซนต์ลูกค้า', 'ด่วนที่สุด!!', '(ส่งวันจันทร์)'], [560, 1220], 420, 260, '#ffffff', 'ด่วน');
  world.add([w, b, pres]);
  yield* all(
    chain(all(b.position.x(800, 0.4, easeOutCubic), b.runSteps(3, 0.12)), b.toPose('point', 0.2, easeOutBack)),
    delay(L0.a + 0.2, pres.scale(1, 0.25, easeOutBack)),
    delay(L0.a + 0.1, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), run(() => { w.extra = null; }))),
    delay(L0.a + 0.15, sfxText(world, 'ตุ้บ', [250, 1560], -6, 60, '#ffffff', 0.4)),
    delay(L1.a, all(w.toPose('stand', 0.25), say(w, 'tired'), pres.scale(0, 0.2))),
    delay(L2.a, all(b.toPose('stand', 0.2), say(b, 'happy'))),
    delay(L2.b - 0.1, all(b.scale.x(1.55, 0.1), b.position.x(1500, 0.6, easeInCubic), b.runSteps(4, 0.12))),
    delay(L2.b + 0.1, say(w, 'deadpan')),
  );
}
function* eSigh({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L = S0(S, 0);
  const w = typer('tired'); const dk = dark(screen);
  world.add([w, deskSet()]);
  yield* all(delay(L.b + 0.3, flicker(dk)), delay(L.b + 0.35, say(w, 'shock')), delay(L.b + 1.0, say(w, 'tired')));
}
function* eHi({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const w = typer('tired');
  const g = G(860, 2300, 'happy', 0, 1.2);
  world.add([g, w, deskSet()]);
  yield* all(
    delay(0.4, g.position.y(1560, 0.6, easeOutBack)),
    delay(L0.a, loop(4, () => chain(g.arms(160, 20, 0.18), g.arms(130, 20, 0.18)))),
    delay(L1.a - 0.3, all(run(() => w.typing(0)), w.lean(10, 0.2), say(w, 'deadpan'))),
    delay(L1.a + 0.6, w.toPose({la: [8, 4], ra: [150, 30], ll: [90, -10], rl: [80, -20]}, 0.3)),
    delay(L1.a + 0.9, loop(3, () => chain(w.j['ra2'](60, 0.15), w.j['ra2'](30, 0.15)))),
    delay(L1.b, say(g, 'tired')),
  );
}
function* eBoo({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const rig = new Node({}); world.add(rig);
  const w = W(320, 1640, 'stand', 'deadpan');
  const g = G(790, 1650, 'tired', 0);
  const dk = dark(screen);
  rig.add([w, g]);
  yield* all(
    delay(L0.a + 0.2, g.arms(30, 30, 0.3)),
    delay(L0.b, all(g.hair(1, 0.5), dk.opacity(0.45, 0.5), g.glow(0, 0.4))),
    delay(L1.a - 0.1, all(g.scale([-2.0, 2.0], 0.18, easeOutBack), g.position([700, 1760], 0.18), g.arms(160, 160, 0.15), g.glow(2.5, 0.1), dk.opacity(0, 0.1))),
    delay(L1.a, shake(rig, 0.45, 18)),
    delay(L1.a, all(w.toPose('shock', 0.12, easeOutBack), say(w, 'shock'))),
    delay(L1.b + 0.15, all(w.rotation(-82, 0.3, easeInQuad), w.position.x(560, 0.3, easeInQuad), g.hair(0, 0.3), g.scale([-1.4, 1.4], 0.3), g.position([820, 1650], 0.3))),
    delay(L1.b + 0.4, all(say(w, 'dizzy'), say(g, 'happy'), sfxText(world, 'ตุ้บ!', [380, 1450], -8, 100, '#ffd41a', 0.4))),
  );
}

// ---------------------------------------------------------------- องก์ 2
function* eInvite({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const w = W(320, 1640, 'stand', 'tired');
  const g = G(790, 1650, 'happy', 0);
  world.add([w, g]);
  yield* all(
    delay(L0.a + 0.3, g.arms(150, 20, 0.3)),
    delay(L1.a, all(say(w, 'normal'), w.toPose('point', 0.25))),
    delay(L2.a, all(say(g, 'grin'), chain(g.arms(160, 160, 0.2), g.arms(60, 60, 0.3)))),
    delay(L3.a - 0.2, all(w.toPose('facepalm', 0.3), say(w, 'deadpan'))),
  );
}
function* eDoor({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L = S0(S, 0);
  const w = W(120, 1640, 'run2', 'tired'); w.extra = phoneLight;
  const dk = new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#000010', opacity: 0.35}); screen.add(dk);
  const shad = () => 0.4 + 0.3 * Math.sin(lt() * 3);
  const door = new Node({position: [860, 1640], children: [
    new Rect({y: -330, width: 300, height: 660, fill: '#2a2f3e', stroke: INK, lineWidth: 8}),
    new Rect({y: -430, width: 200, height: 260, fill: '#ffeaa0', stroke: INK, lineWidth: 6}),          // กระจกฝ้า มีไฟ
    P(c => {                                                                                         // เงาผีในกระจก
      c.globalAlpha = shad(); c.fillStyle = '#1a1c28';
      for (const [x, y] of [[-50, -420], [40, -450], [10, -380]] as const) { c.beginPath(); c.arc(x + Math.sin(lt() * 2 + x) * 10, y, 24, 0, Math.PI * 2); c.fill(); }
      c.globalAlpha = 1;
    }),
    new Rect({y: -8, width: 300, height: 16, fill: '#ffeaa0'}),                                     // แสงลอดใต้ประตู
    new Rect({x: 0, y: -40, width: 340, height: 30, fill: '#ffeaa0', opacity: 0.25}),
    new Rect({position: [-10, -330], layout: true, padding: [6, 14], fill: '#ffffff', stroke: INK, lineWidth: 4,
      children: [new Txt({text: 'ห้องประชุม 4', fontFamily: FONT, fontWeight: 700, fontSize: 26, fill: '#141418'})]}),
  ]});
  const glow = new Rect({position: [860, 1300], width: 340, height: 700, fill: '#ffeaa0', opacity: 0});
  world.add([door, glow, w]);
  yield* all(
    w.position.x(520, 2.2, linear), loop(4, () => w.runSteps(2, 0.27)),
    delay(2.25, all(w.toPose('stand', 0.2), say(w, 'normal'))),
    delay(L.a, say(w, 'shock')),
    delay(L.b + 0.3, all(glow.opacity(0.85, 0.4), door.opacity(0.4, 0.4))),
    delay(L.b + 0.3, sfxText(world, 'เอี๊ยดดด...', [820, 1000], 6, 70, '#ffffff', 0.8)),
  );
}
function* eRoom({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const a = ACC(420, 1640, 'calm', 1.15); const h = HR(660, 1640, 'calm', 1.15);
  const x2 = new Ghost({position: [130, 1660], scale: [1.0, 1.0], expr0: 'grin', hair0: 1, dress: '#e6eef0'});
  a.hair(1); h.hair(1);
  const g = G(930, 1660, 'happy', 0, 1.3);
  const w = W(170, 1700, 'shock', 'shock', 1.35);
  world.add([nightRoom(), x2, a, h, table(1460), g, w]);
  void screen;
  yield* all(
    delay(L0.a, g.arms(120, -10, 0.3)),
    delay(L1.a - 0.2, all(a.hair(0, 0.25), h.hair(0, 0.25), x2.hair(0, 0.25), say(a, 'happy'), say(h, 'happy'), say(x2, 'happy'))),
    delay(L1.a, all(loop(4, () => chain(all(a.arms(150, 30, 0.15), h.arms(150, 30, 0.15), x2.arms(150, 30, 0.15)), all(a.arms(120, 30, 0.15), h.arms(120, 30, 0.15), x2.arms(120, 30, 0.15)))))),
    delay(L2.a, all(w.toPose({la: [8, 4], ra: [100, 60], ll: [4, 0], rl: [-4, 0]}, 0.3), say(w, 'tired'))),
    delay(L2.a + 0.3, chain(w.nod(1, 0.15), w.nod(0, 0.2))),
  );
}

// ---------------------------------------------------------------- องก์ 3: วาระการประชุม
/** วางผีรอบโต๊ะ: บัญชีซ้าย / ศรีกลาง / บุคคลขวา */
function room(world: Node, opt: {h?: Partial<{x: number; y: number; e: string}>; a?: Partial<{x: number; y: number; e: string}>; g?: Partial<{x: number; y: number; e: string}>} = {}) {
  const a = ACC(opt.a?.x ?? 250, opt.a?.y ?? 1640, opt.a?.e ?? 'angry', 1.25);
  const g = G(opt.g?.x ?? 540, opt.g?.y ?? 1680, opt.g?.e ?? 'calm', 0, 1.15);
  const h = HR(opt.h?.x ?? 830, opt.h?.y ?? 1560, opt.h?.e ?? 'deadpan', 1.25);
  world.add([nightRoom(), g, a, h, table(1480)]);
  return {a, g, h};
}
function* eAgenda({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const {a, g, h} = room(world);
  h.extra = clipboard; a.extra = incense;
  h.armL(60); h.armR(60); a.armR(90);
  world.add(puff(250, 1480, S0(S, 1).a + 0.1, 0.9));
  yield* all(
    delay(L0.a + 0.4, h.arms(70, 50, 0.3)),
    delay(L1.a - 0.1, all(a.arms(160, 120, 0.15, ), say(a, 'angry'), squash(a, -0.1, 0.3))),
    delay(L1.a + 1.3, loop(4, () => chain(a.arms(160, 150, 0.15), a.arms(160, 100, 0.15)))),
    delay(L1.a + 0.4, say(g, 'tired')),
  );
}
function* eNote({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L = S0(S, 0);
  const w = W(420, 1640, 'stand', 'deadpan', 1.6);
  w.setPose({la: [60, 100], ra: [-60, -100], ll: [4, 0], rl: [-4, 0]} as Pose); w.extra = notepad;
  const a = ACC(900, 1700, 'angry', 1.0, -1);
  a.extra = incense; a.armR(90);
  const sw = P(c => sweat(c, 560, 800, 1.1, 3), {opacity: 0});
  world.add([nightRoom(), a, w, sw]);
  yield* all(
    loop(10, () => chain(w.j['ra2'](-90, 0.12), w.j['ra2'](-110, 0.12))),
    delay(L.a + 0.6, all(w.lean(-6, 0.3), sw.opacity(1, 0.2))),
    delay(L.b, say(w, 'tired')),
  );
}
function* eScan({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const {a, g, h} = room(world, {g: {x: 250, y: 1660, e: 'normal'}, a: {x: 540, y: 1680, e: 'calm'}});
  h.extra = clipboard; h.armL(60); h.armR(60);
  const scanTxt = new Txt({text: 'วางนิ้ว', fontFamily: FONT, fontWeight: 700, fontSize: 26, fill: '#141418'});
  const scanScr = new Rect({y: -40, width: 150, height: 60, fill: '#bfe3ff', stroke: INK, lineWidth: 4, children: [scanTxt]});
  const scanner = new Node({position: [400, 1470], children: [
    new Rect({width: 190, height: 130, y: -30, fill: '#3a3f50', stroke: INK, lineWidth: 6, radius: 12}), scanScr,
    new Rect({y: 10, width: 80, height: 34, fill: '#7cff6b', stroke: INK, lineWidth: 4, radius: 8})]});
  world.add(scanner);
  yield* all(
    delay(L0.a + 0.5, h.arms(70, 50, 0.3)),
    delay(L1.a - 0.3, g.position.x(330, 0.3)),
    delay(L1.a - 0.2, g.arms(10, 150, 0.25)),
    delay(L1.a + 0.3, all(run(() => { scanTxt.text('ไม่พบนิ้ว!'); scanTxt.fill('#ffffff'); }), scanScr.fill('#e8262f', 0.1), shake(scanner, 0.3, 6))),
    delay(L1.a + 0.3, say(g, 'shock')),
    delay(L2.a, say(h, 'grin')),
    delay(L2.b, all(say(g, 'shock'), say(a, 'shock'), g.arms(140, 140, 0.15), a.arms(140, 140, 0.15), squash(a, -0.1, 0.3))),
  );
}
function* eBox({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const a = ACC(840, 1660, 'normal', 1.25, -1);
  const w = W(250, 1640, 'stand', 'normal');
  const g = G(560, 1700, 'calm', 0, 1.0);
  const pr = projector(560, 1480, () => 0);
  const halo = P(c => {
    const gr = c.createRadialGradient(560, 1440, 10, 560, 1440, 240);
    gr.addColorStop(0, 'rgba(160,230,255,0.5)'); gr.addColorStop(1, 'rgba(160,230,255,0)');
    c.fillStyle = gr; c.fillRect(300, 1200, 520, 500);
  }, {opacity: 0});
  world.add([nightRoom(), g, a, table(1480), halo, pr, w]);
  yield* all(
    delay(0.3, halo.opacity(1, 0.5)),
    delay(L0.a + 0.4, a.arms(110, -10, 0.3)),
    delay(L0.a + 0.8, all(say(g, 'shock'), g.arms(120, 120, 0.25))),
    delay(L1.a - 0.2, all(w.toPose('point', 0.25), say(w, 'deadpan'))),
    delay(L1.b + 0.1, all(say(a, 'shock'), say(g, 'happy'))),
  );
}
function* eLight({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const beam = (() => seg(lt(), 0.2, 0.6));
  const sl = slideScreen([540, 820], 620, 340);
  sl.txt.text('สไลด์ที่ 1'); sl.sub.text('(ยังว่างอยู่)');
  const w = W(220, 1640, 'point', 'deadpan');
  const g = G(860, 1660, 'shock', 0, 1.25);
  const a = ACC(560, 1720, 'shock', 1.0, 1);
  world.add([nightRoom(0.62), sl.node, a, table(1500), projector(560, 1500, beam, [540, 820]), w, g]);
  yield* all(
    delay(0.4, sl.node.scale(1, 0.35, easeOutBack)),
    delay(L0.a, all(say(g, 'happy'), g.arms(165, 165, 0.25), g.glow(1.6, 0.4))),
    delay(L0.a + 0.4, loop(3, () => chain(g.arms(150, 165, 0.18), g.arms(165, 150, 0.18)))),
    delay(L1.a, all(w.toPose('facepalm', 0.3))),
    delay(L2.a, all(say(a, 'happy'), a.arms(150, 150, 0.2), w.toPose('stand', 0.3), say(w, 'tired'))),
  );
}
function* eWork({world, screen, S, tod}: Ctx): ThreadGenerator {
  const D = S.D;
  tod(1);
  const sl = slideScreen([540, 780], 640, 360);
  sl.txt.text('ยินดีต้อนรับ\nสู่ยุค Y2K!'); sl.sub.text('สไลด์ 1/40');
  const w = W(220, 1640, 'point', 'determined', 1.3);
  const a = ACC(420, 1700, 'happy', 1.0, 1); const g = G(660, 1700, 'happy', 0, 1.0); const h = HR(900, 1700, 'grin', 1.0);
  world.add([nightRoom(0.62), P(c => clock(c, 960, 520, lerp(0, 14 * Math.PI, seg(lt(), 0.2, D - 0.2)))), sl.node, a, g, h, table(1500),
    projector(560, 1500, () => 1, [540, 780]), w, P(c => flyingPaper(c, lt() % 2.4, 8, 600, 1300, 0.8))]);
  screen.add(P(c => speedLines(c, 0.2)));
  const SL = [['ตัวอักษรรุ้ง\nกะพริบได้!!', 'สไลด์ 7/40'], ['ภาพประกอบ:\nพี่ศรี (ตัวจริง)', 'สไลด์ 19/40'], ['ขอบคุณค่ะ\n(เสียงหวีด)', 'สไลด์ 40/40']];
  yield* all(
    sl.node.scale(1, 0.3, easeOutBack),
    loop(9, () => chain(all(a.arms(150, 40, 0.2), g.arms(40, 150, 0.2), h.arms(150, 40, 0.2)), all(a.arms(40, 150, 0.2), g.arms(150, 40, 0.2), h.arms(40, 150, 0.2)))),
    ...SL.map(([t, s], i) => delay(2.4 + i * 1.2, chain(sl.node.scale(0.9, 0.06), run(() => { sl.txt.text(t); sl.sub.text(s); }), sl.node.scale(1, 0.12, easeOutBack)))),
  );
}
function* eAward({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const w = W(260, 1640, 'stand', 'normal');
  const h = HR(800, 1640, 'happy', 1.3);
  const g = G(560, 1720, 'happy', 0, 1.0); const a = ACC(1010, 1760, 'happy', 0.95, -1);
  const card = paperCard(['พนักงานดีเด่น', 'ประจำปี 2569', 'มอบโดย: ฝ่ายผี'], [560, 1060], 560, 300, '#fff6c9', 'ผีรับรอง');
  const pl = P(c => popLines(c), {position: [260, 900], scale: 0});
  world.add([nightRoom(), g, a, h, table(1540), w, card, pl]);
  const clap = (gh: Ghost) => loop(6, () => chain(gh.arms(70, 70, 0.12), gh.arms(40, 40, 0.12)));
  yield* all(
    delay(L0.a + 0.3, h.arms(120, 20, 0.3)),
    delay(L0.b - 0.3, card.scale(1, 0.35, easeOutBack)),
    delay(L0.b, all(clap(g), clap(a))),
    delay(L0.b - 0.1, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'))),
    delay(L1.a, all(w.toPose('cheer', 0.25, easeOutBack), say(w, 'happy'), pl.scale(1, 0.25, easeOutBack))),
    delay(L1.a + 0.2, loop(5, () => chain(w.position.y(1600, 0.15), w.position.y(1640, 0.15)))),
  );
}

// ---------------------------------------------------------------- องก์ 4: ใบย้ายแผนก
function* eForm({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const w = W(300, 1640, 'stand', 'happy');
  const h = HR(800, 1640, 'grin', 1.3);
  const form = paperCard(['ใบย้ายเข้าฝ่ายผี', '(ถาวร ไม่มีกำหนด)', 'ลงชื่อ ..................'], [560, 1100], 540, 300, '#ffffff');
  world.add([nightRoom(), h, w, form]);
  yield* all(
    delay(L0.a, h.arms(100, 20, 0.3)),
    delay(L0.a + 0.2, form.scale(1, 0.35, easeOutBack)),
    delay(L0.a + 0.8, all(say(w, 'normal'), w.toPose('reach', 0.3))),
    delay(L1.a - 0.1, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), squash(w, -0.1, 0.3), form.position.x(620, 0.2))),
  );
}
function* eOt({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const w = W(300, 1640, 'shock', 'shock');
  const h = HR(800, 1640, 'deadpan', 1.3); h.extra = clipboard; h.armL(60); h.armR(60);
  const a = ACC(560, 2500, 'grin', 1.2);
  a.extra = (c, _hl, hr) => fs(c, new PB().rect(hr[0] - 6, hr[1] - 80, 12, 90), '#1f6fd0', 3);           // ปากกา
  world.add([nightRoom(), h, a, w, puff(300, 1680, L3.a + 1.1, 1)]);
  yield* all(
    delay(L1.a - 0.2, all(w.toPose('stand', 0.3), say(w, 'deadpan'))),
    delay(L2.a - 0.3, all(a.position.y(1650, 0.3, easeOutBack), a.arms(130, 20, 0.25))),
    delay(L3.a - 0.1, all(say(w, 'shock'), w.toPose('shock', 0.12, easeOutBack))),
    delay(L3.a + 1.0, all(w.scale.x(-1.5, 0.08), w.toPose('run', 0.15))),
    delay(L3.a + 1.1, all(w.position.x(-400, 0.8, easeInCubic), w.runSteps(6, 0.1))),
    delay(L3.b + 0.2, all(say(h, 'tired'), say(a, 'shock'))),
  );
}

// ---------------------------------------------------------------- องก์ 5
function* eMonday({world, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const sl = slideScreen([540, 820], 620, 340);
  sl.txt.text('ยินดีต้อนรับ\nสู่ยุค Y2K!'); sl.sub.text('บริษัทเรา x ลูกค้า');
  const w = W(280, 1640, 'stand', 'tired');
  const b = B(800, 1640, 'stand', 'happy');
  world.add([sl.node, w, b]);
  yield* all(
    delay(0.3, sl.node.scale(1, 0.35, easeOutBack)),
    delay(L1.a + 0.2, b.toPose('cheer', 0.3, easeOutBack)),
    delay(L2.a, all(say(w, 'happy'), w.toPose({la: [8, 4], ra: [120, 100], ll: [4, 0], rl: [-4, 0]}, 0.3))),
  );
}
function* eTwist({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [L0, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const rig = new Node({}); world.add(rig);
  const dim = new Rect({position: [540, 1056], width: 2200, height: 3200, fill: '#040716', opacity: 0});
  const w = W(280, 1640, 'stand', 'happy');
  const b = B(780, 1640, 'stand', 'calm');
  const aura = P(c => {
    const gr = c.createRadialGradient(780, 1200, 40, 780, 1200, 520);
    gr.addColorStop(0, 'rgba(150,220,255,0.6)'); gr.addColorStop(1, 'rgba(150,220,255,0)'); c.fillStyle = gr; c.fillRect(200, 600, 1160, 1200);
  }, {opacity: 0});
  const g = G(960, 2600, 'grin', 0, 1.25);
  const a = ACC(-120, 1640, 'grin', 1.1); const h = HR(1220, 1640, 'grin', 1.1);
  const sw = P(c => swirl(c), {position: [120, 1530], scale: 1.1, opacity: 0});
  // หัวหน้ากลายเป็นผี: ตาแดงเรือง + ขาจางหาย (ห้ามใช้ opacity กับตัวละครวาดเอง เพราะจะหายทั้งตัว)
  const eyes = P(c => {
    const k = 0.7 + 0.3 * Math.sin(lt() * 9);
    for (const x of [799, 715]) {
      const gr = c.createRadialGradient(x, 976, 2, x, 976, 46); gr.addColorStop(0, `rgba(255,40,40,${0.9 * k})`); gr.addColorStop(1, 'rgba(255,40,40,0)');
      c.fillStyle = gr; c.fillRect(x - 50, 926, 100, 100); c.fillStyle = '#ff2a2a'; c.beginPath(); c.arc(x, 976, 11, 0, Math.PI * 2); c.fill();
    }
  }, {opacity: 0});
  const legs = P(c => {
    const gr = c.createLinearGradient(0, 1380, 0, 1680); gr.addColorStop(0, 'rgba(18,24,48,0)'); gr.addColorStop(1, 'rgba(18,24,48,1)');
    c.fillStyle = gr; c.fillRect(640, 1380, 280, 320);
  }, {opacity: 0});
  rig.add([dim, aura, a, h, w, b, legs, eyes, g, sw]);
  void screen;
  yield* all(
    delay(L0.a + 0.4, b.toPose('arms_crossed', 0.3)),
    delay(L1.a - 0.1, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), squash(w, -0.08, 0.3))),
    delay(L2.a, all(tod(1, 0.8), dim.opacity(0.55, 0.8), aura.opacity(1, 0.8), say(b, 'grin'))),
    delay(L2.a + 0.3, eyes.opacity(1, 0.3)), delay(L2.a + 0.3, legs.opacity(1, 0.6)),
    delay(L2.b, all(a.position.x(150, 0.5, easeOutCubic), h.position.x(960, 0.5, easeOutCubic))),
    delay(L3.a - 0.4, all(g.position.y(1640, 0.45, easeOutBack), g.arms(150, 150, 0.3))),
    delay(L3.b + 0.3, all(w.rotation(-86, 0.35, easeInQuad), w.position.x(540, 0.35, easeInQuad), w.toPose('stand', 0.3))),
    delay(L3.b + 0.55, all(sw.opacity(1, 0.15), say(w, 'dizzy'), shake(rig, 0.3, 10))),
  );
}
function* eOutro({world, tod}: Ctx): ThreadGenerator {
  tod(1);
  const dim = new Rect({position: [540, 960], width: 1400, height: 2400, fill: 'rgba(8,8,20,0.6)'});
  const w = W(240, 1700, 'stand', 'tired', 1.1);
  const g = G(560, 1720, 'grin', 0, 1.0); const h = HR(860, 1720, 'grin', 1.0);
  h.extra = clipboard; h.armL(60); h.armR(60);
  const t1 = bigText('ถ้าได้ใบย้ายเข้าฝ่ายผี\nจะเซ็นไหม?', 82, '#ffdc3c', '#141418', 10, {position: [540, 560], scale: 0});
  const t2 = bigText('คอมเมนต์เลย!', 80, '#ffffff', '#141418', 9, {position: [540, 850], scale: 0});
  const t3 = bigText('ออฟฟิศผีสิง EP.3 ศุกร์หน้า...', 58, '#9be7ff', '#141418', 8, {position: [540, 960], scale: 0});
  world.add([dim, w, g, h, t1, t2, t3]);
  yield* all(
    delay(0.1, t1.scale(1, 0.4, easeOutBack)), delay(0.8, t2.scale(1, 0.4, easeOutBack)), delay(1.2, t3.scale(1, 0.4, easeOutBack)),
    delay(1.4, chain(t2.scale(1.08, 0.15), t2.scale(1, 0.15), t2.scale(1.08, 0.15), t2.scale(1, 0.15))),
    delay(0.3, g.arms(150, 20, 0.3)),
  );
}

// ---------------------------------------------------------------- กล้อง (เวลา, ซูม, cx, cy, เอียง°, ตัดชน)
const TALK = (n: number, flip = false): Key[] => {
  const k: Key[] = [[0, 1.12, 560, 1150, 0, 0]];
  for (let i = 0; i < n; i++) k.push([`a${i}`, 1.38, (i % 2 === 0) !== flip ? 760 : 360, 1080, 0, 1]);
  k.push([1, 1.15, 560, 1150, 0, 1]);
  return k;
};
const SHOTCAM: Record<string, Key[]> = {
  e_open: [[0, 1.0, 560, 1100, 0, 0], ['a1', 1.3, 440, 1080, 0, 1], [1, 1.35, 440, 1060, 0, 0]],
  e_boss: [[0, 1.05, 560, 1150, 0, 0], ['a0', 1.4, 740, 1080, 0, 1], ['a1', 1.45, 360, 1060, 0, 1], ['a2', 1.35, 740, 1080, 0, 1], ['b2', 1.1, 560, 1150, 0, 1], [1, 1.12, 560, 1150, 0, 0]],
  e_sigh: [[0, 1.15, 480, 1100, 0, 0], [1, 1.4, 440, 1000, 0, 0]],
  e_hi: [[0, 1.1, 600, 1120, 0, 0], ['a0', 1.35, 760, 1060, 0, 1], ['a1', 1.3, 460, 1060, 0, 1], [1, 1.3, 520, 1080, 0, 0]],
  e_boo: [[0, 1.3, 740, 1060, 0, 0], ['b0', 1.45, 760, 1000, 0, 0], ['a1', 1.15, 600, 1100, 4, 1], ['b1+0.1', 1.1, 540, 1150, 0, 1], [1, 1.1, 540, 1150, 0, 0]],
  e_invite: TALK(4),
  e_door: [[0, 1.3, 300, 1100, 0, 0], [2.2, 1.35, 600, 1100, 0, 0], ['b0+0.3', 1.1, 700, 1120, 0, 1], [1, 1.15, 700, 1120, 0, 0]],
  e_room: [[0, 1.0, 540, 1100, 0, 0], ['a0', 1.3, 780, 1060, 0, 1], ['a1', 1.05, 540, 1120, 0, 1], ['a2', 1.35, 330, 1080, 0, 1], [1, 1.35, 330, 1080, 0, 0]],
  e_agenda: [[0, 1.05, 540, 1120, 0, 0], ['a0', 1.35, 760, 1040, 0, 1], ['a1', 1.4, 340, 1060, -2, 1], [1, 1.4, 340, 1060, -2, 0]],
  e_note: [[0, 1.25, 500, 1060, 0, 0], [1, 1.45, 480, 1000, 0, 0]],
  e_scan: [[0, 1.05, 540, 1120, 0, 0], ['a0', 1.35, 760, 1040, 0, 1], ['a1', 1.4, 360, 1080, 0, 1], ['a2', 1.4, 760, 1040, 0, 1], ['b2', 1.05, 540, 1120, 0, 1], [1, 1.08, 540, 1120, 0, 0]],
  e_box: [[0, 1.0, 540, 1150, 0, 0], ['a0', 1.35, 740, 1080, 0, 1], ['a1', 1.35, 360, 1080, 0, 1], [1, 1.2, 480, 1120, 0, 1]],
  e_light: [[0, 1.0, 540, 1056, 0, 0], ['a0', 1.25, 760, 1080, 0, 1], ['a1', 1.3, 340, 1080, 0, 1], ['a2', 1.0, 540, 1056, 0, 1], [1, 1.0, 540, 1056, 0, 0]],
  e_work: [[0, 1.0, 540, 1056, 0, 0], [1, 1.12, 540, 1080, 0, 0]],
  e_award: [[0, 1.05, 560, 1120, 0, 0], ['a0', 1.25, 700, 1060, 0, 1], ['b0-0.3', 1.1, 540, 1100, 0, 1], ['a1', 1.35, 360, 1060, 0, 1], [1, 1.4, 360, 1040, 0, 0]],
  e_form: [[0, 1.1, 560, 1120, 0, 0], ['a0', 1.3, 700, 1080, 0, 1], ['a1', 1.5, 400, 1040, -3, 1], [1, 1.55, 400, 1030, -3, 0]],
  e_ot: [[0, 1.05, 560, 1150, 0, 0], ['a0', 1.35, 760, 1060, 0, 1], ['a1', 1.4, 360, 1080, 0, 1], ['a2-0.3', 1.2, 560, 1100, 0, 1], ['a3', 1.1, 450, 1120, 0, 1], [1, 1.1, 450, 1120, 0, 0]],
  e_monday: [[0, 1.0, 540, 1080, 0, 0], ['a1', 1.3, 740, 1060, 0, 1], ['a2', 1.4, 340, 1080, 0, 1], [1, 1.45, 340, 1080, 0, 0]],
  e_twist: [[0, 1.1, 560, 1150, 0, 0], ['a0', 1.4, 740, 1060, 0, 1], ['a1', 1.45, 330, 1080, 0, 1], ['a2', 1.2, 720, 1080, 0, 1], ['b2', 1.4, 760, 1000, 0, 0],
    ['a3-0.4', 1.05, 560, 1120, 0, 1], [1, 1.05, 560, 1150, 0, 0]],
  outro: [[0, 1.0, 540, 1056, 0, 0], [1, 1.0, 540, 1056, 0, 0]],
};

const sh = (n: string) => tl.shots.find((s: any) => s.name === n) as any;
export default makeEpisode({
  name: 'ghost02', timeline: tl, title: 'ประชุมผีตอนเที่ยงคืน... ห้ามขาดประชุม', ep: 'ออฟฟิศผีสิง EP.2',
  SCENES: {e_open: eOpen, e_boss: eBoss, e_sigh: eSigh, e_hi: eHi, e_boo: eBoo, e_invite: eInvite, e_door: eDoor, e_room: eRoom,
    e_agenda: eAgenda, e_note: eNote, e_scan: eScan, e_box: eBox, e_light: eLight, e_work: eWork, e_award: eAward, e_form: eForm, e_ot: eOt,
    e_monday: eMonday, e_twist: eTwist, outro: eOutro},
  SHOTCAM, ONE_BUBBLE: true,
  IMPACT: {e_boo: [sh('e_boo').lines[1].a], e_boss: [sh('e_boss').lines[0].a]},
  SHOUT: {e_boss: [0], e_boo: [1], e_agenda: [1], e_scan: [1], e_award: [1], e_form: [1], e_ot: [2, 3], e_twist: [1]},
  SHOT_BG: {e_open: 'desk_sunset', e_boss: 'desk_sunset', e_sigh: 'desk_night', e_hi: 'desk_night', e_boo: 'office_night', e_invite: 'office_night',
    e_door: 'office_night', e_room: 'meeting_day', e_agenda: 'meeting_day', e_note: 'meeting_day', e_scan: 'meeting_day', e_box: 'meeting_day',
    e_light: 'meeting_day', e_work: 'meeting_day', e_award: 'meeting_day', e_form: 'meeting_day', e_ot: 'meeting_day', e_monday: 'meeting_day',
    e_twist: 'meeting_day', outro: 'office_night'},
  BOX: ['e_work'],
});
