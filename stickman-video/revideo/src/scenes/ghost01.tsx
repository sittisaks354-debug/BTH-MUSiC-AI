// ออฟฟิศผีสิง EP.1 "OT คืนวันศุกร์" — ตอนยาวตลกปนผี (Revideo)
// บท/เสียง: episodes/ghost01_ot.py  ->  python3 make_revideo_episode.py ghost01 episodes/ghost01_ot.py
import {Node, Rect, Txt} from '@revideo/2d';
import {ThreadGenerator, all, chain, delay, easeInCubic, easeInOutCubic, easeInQuad, easeOutBack, easeOutCubic, linear, loop} from '@revideo/core';
import tl from '../timelines/ghost01.json';
import {INK, PB, T, fs, lerp, seg} from '../lib/ink';
import {bang, clock, cup, desk, flyingPaper, monitor, papers, popLines, speedLines, sweat, swirl} from '../lib/props';
import {Pose, Stick} from '../lib/stick';
import {Ghost} from '../lib/ghost';
import {Ctx, FONT, Key, P, bgShow, bigText, lt, makeEpisode, puff, sfxText, shake, squash, talk} from '../lib/engine';

// ---------------------------------------------------------------- ตัวละคร / ฉากประกอบ
const W = (x: number, y = 1640, pose = 'stand', expr = 'normal', s = 1.5) =>
  new Stick({who: 'work', position: [x, y], scale: [s, s], pose0: pose, expr0: expr, talkFn: talk('WORK')});
const B = (x: number, y = 1640, pose = 'stand', expr = 'happy', s = 1.55) =>
  new Stick({who: 'boss', position: [x, y], scale: [-s, s], pose0: pose, expr0: expr, talkFn: talk('BOSS')});
const G = (x: number, y = 1660, expr = 'calm', hair = 0, s = 1.4, face = -1) =>
  new Ghost({position: [x, y], scale: [face * s, s], expr0: expr, hair0: hair, talkFn: talk('GHOST')});
const say = (st: {expr: (v: string) => void}, e: string) => (function* () { st.expr(e); })();
const S0 = (S: any, i: number) => S.lines[i];

/** โต๊ะทำงาน + จอ (บังขาตัวละครที่นั่งพิมพ์) */
const deskSet = (opt: {cupX?: () => number; stack?: () => number; noCup?: boolean} = {}) => P(c => {
  desk(c, 600, 1240, 1000); monitor(c, 800, 1240, -1, 1);
  fs(c, new PB().rect(520, 1222, 190, 18), '#3a3f50', 4);
  papers(c, 220, 1236, opt.stack ? Math.max(0, Math.round(opt.stack())) : 6, 150);
  if (!opt.noCup) cup(c, opt.cupX ? opt.cupX() : 430, 1236);
});
const typer = (expr = 'determined') => { const w = W(380, 1600, 'type', expr); w.typing(1); w.bob(0); return w; };
/** ไฟกะพริบ (ชั้นบนจอ) */
const dark = (screen: Node) => { const r = new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#02030a', opacity: 0}); screen.add(r); return r; };
const flicker = (r: Rect) => chain(r.opacity(0.8, 0.03), r.opacity(0.1, 0.05), r.opacity(0.7, 0.03), r.opacity(0, 0.1));
/** มือถือ + ไฟฉาย */
const phoneLight = (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) => {
  const g = c.createRadialGradient(hr[0] + 40, hr[1], 10, hr[0] + 260, hr[1] + 60, 330);
  g.addColorStop(0, 'rgba(255,250,200,0.55)'); g.addColorStop(1, 'rgba(255,250,200,0)');
  c.fillStyle = g; c.beginPath(); c.moveTo(hr[0] + 20, hr[1]); c.lineTo(hr[0] + 520, hr[1] - 180); c.lineTo(hr[0] + 520, hr[1] + 300); c.closePath(); c.fill();
  fs(c, new PB().rect(hr[0] - 6, hr[1] - 30, 30, 54), '#22263a', 4);
};
/** ชามบะหมี่ควันฉุย */
const noodle = (c: CanvasRenderingContext2D, hl: [number, number], hr: [number, number]) => {
  const x = (hl[0] + hr[0]) / 2, y = Math.max(hl[1], hr[1]) + 10;
  fs(c, new PB().m(x - 70, y - 30).c(x - 64, y + 40, x + 64, y + 40, x + 70, y - 30).z(), '#f4f0e6', 5);
  c.fillStyle = '#e8c15a'; c.fillRect(x - 58, y - 34, 116, 10);
  for (let k = 0; k < 3; k++) {
    const t = T() * 1.6 + k;
    fs(c, new PB().m(x - 30 + k * 30, y - 44).c(x - 50 + k * 30, y - 80 - (t % 1) * 20, x - 10 + k * 30, y - 110, x - 30 + k * 30, y - 150), null, 4, 'rgba(255,255,255,0.7)');
  }
};
/** กองรายงาน + ป้าย */
function reportStack(pos: [number, number], label: string, n = 34) {
  return new Node({position: pos, children: [
    P(c => papers(c, 0, 0, n, 260)),
    new Rect({y: -n * 9 - 70, layout: true, padding: [10, 22], radius: 10, fill: '#fff6c9', stroke: INK, lineWidth: 5, rotation: -4,
      children: [new Txt({text: label, fontFamily: FONT, fontWeight: 700, fontSize: 38, fill: '#141418'})]}),
  ]});
}
/** เครื่องปริ้นต์/แฟกซ์บนตู้ */
const printer = (x: number, y: number, blink: () => number, label = '') => P(c => {
  fs(c, new PB().rect(x - 130, y, 260, 300), '#9aa3b5', 6);                     // ตู้
  fs(c, new PB().rect(x - 150, y - 130, 300, 130), '#d9dde6', 6);                // ตัวเครื่อง
  fs(c, new PB().rect(x - 110, y - 160, 220, 34), '#c3c8d4', 5);
  c.fillStyle = blink() > 0.5 ? '#3cff7a' : '#245c36'; c.beginPath(); c.arc(x + 110, y - 92, 10, 0, Math.PI * 2); c.fill();
  if (label) { c.fillStyle = '#141418'; c.font = `700 30px ${FONT}`; c.textAlign = 'center'; c.fillText(label, x - 20, y - 50); }
});
const tear = (x: number, y: number) => P(c => {
  const u = (T() * 1.4) % 1;
  fs(c, new PB().m(x, y + u * 60).c(x - 10, y + 16 + u * 60, x + 10, y + 16 + u * 60, x, y + u * 60).z(), '#8fd3ff', 3);
}, {});

// ---------------------------------------------------------------- องก์ 1
function* gOpen({world, tod}: Ctx): ThreadGenerator {
  tod(1);
  world.add([P(c => clock(c, 760, 760, Math.PI * 2 * (10 / 12) + lt() * 0.05)),
    bigText('22:00', 70, '#ff6b6b', '#141418', 8, {position: [760, 940]}), deskSet({noCup: true})]);
  yield* delay(0.1, sfxText(world, 'ติ๊ก... ต๊อก...', [520, 1500], -4, 60, '#bfe3ff', 1.2));
}
function* gAlone({world, tod}: Ctx): ThreadGenerator {
  tod(1);
  world.add([typer('tired'), deskSet()]);
  yield* delay(1.6, sfxText(world, 'แป๊ะๆๆ', [640, 1130], 8, 60, '#ffffff', 0.6));
}
function* gBye({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [S0(S, 0), S0(S, 1), S0(S, 2)];
  const w = W(330, 1640, 'stand', 'tired');
  const b = B(800, 1640, 'stand', 'happy');
  b.extra = (c, _hl, hr) => fs(c, new PB().rect(hr[0] - 40, hr[1], 80, 64), '#6b4a2e', 5);         // กระเป๋า
  world.add([w, b]);
  yield* all(
    delay(L0.a + 1.2, b.toPose('point', 0.25, easeOutBack)),
    delay(L1.a - 0.15, all(w.toPose('shock', 0.18, easeOutBack), say(w, 'shock'))),
    delay(L2.a, b.toPose('stand', 0.25)),
    delay(L2.b - 0.2, all(b.position.x(1500, 0.7, easeInCubic), b.runSteps(5, 0.12))),
    delay(L2.b + 0.4, sfxText(world, 'ปัง!', [900, 1150], 8, 110, '#ffd41a', 0.4)),
  );
}
function* gSelf({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L = S0(S, 0);
  const w = typer('determined'); const dk = dark(screen);
  const sw = P(c => sweat(c, 470, 830, 1, 3), {opacity: 0});
  world.add([w, deskSet(), sw]);
  yield* all(
    delay(L.b + 0.2, flicker(dk)), delay(L.b + 0.9, flicker(dk)),
    delay(L.b + 0.25, all(say(w, 'shock'), sw.opacity(1, 0.1))),
  );
}

// ---------------------------------------------------------------- องก์ 2
function* gPrint({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L = S0(S, 0);
  const w = W(300, 1640, 'stand', 'tired');
  const blink = () => (lt() > 0.3 && lt() < 2.2 ? +(Math.sin(lt() * 20) > 0) : 0);
  const paper = new Rect({position: [800, 1230], width: 180, height: 10, fill: '#ffffff', stroke: INK, lineWidth: 4});
  world.add([printer(800, 1360, blink), paper, w]);
  yield* all(
    delay(0.3, paper.height(200, 1.1, linear)), delay(0.3, paper.position.y(1130, 1.1, linear)),
    delay(0.35, all(w.toPose('shock', 0.2, easeOutBack), say(w, 'shock'), squash(w, -0.08, 0.3))),
    delay(0.4, sfxText(world, 'ตึ๊ด... ตึ๊ด...', [820, 960], 6, 56, '#ffffff', 1.0)),
    delay(L.a - 0.2, all(w.toPose('stand', 0.3), say(w, 'deadpan'))),
  );
}
function* gPaper({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L1 = S0(S, 1);
  const w = W(540, 1860, 'hold_up', 'shock', 1.7);
  const front = new Txt({text: 'ช่วยด้วย...', fontFamily: FONT, fontWeight: 700, fontSize: 96, fill: '#b3121b'});
  const back = new Txt({text: '...ปิดงานให้ที', fontFamily: FONT, fontWeight: 700, fontSize: 80, fill: '#141418', opacity: 0});
  const sheet = new Node({position: [540, 1000], rotation: -3, children: [
    new Rect({width: 600, height: 560, fill: '#fbfbf4', stroke: INK, lineWidth: 8}),
    P(c => { c.strokeStyle = 'rgba(150,160,200,0.35)'; c.lineWidth = 3; for (let k = -200; k < 260; k += 56) { c.beginPath(); c.moveTo(-260, k); c.lineTo(260, k); c.stroke(); } }),
    front, back]});
  world.add([w, sheet]);
  yield* all(
    loop(30, () => chain(front.rotation(-2, 0.08), front.rotation(2, 0.08))),
    delay(L1.a - 0.45, chain(sheet.scale.x(0, 0.15, easeInCubic), (function* () { front.opacity(0); back.opacity(1); })(), sheet.scale.x(1, 0.15, easeOutCubic))),
    delay(L1.a - 0.3, say(w, 'deadpan')),
  );
}
function* gCup({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const w = typer('tired');
  const x0 = 1020, x1 = 600, ta = 0.3, tb = 1.3;
  world.add([w, deskSet({cupX: () => lerp(x0, x1, easeOutCubic(seg(lt(), ta, tb)))})]);
  yield* all(
    delay(0.4, sfxText(world, 'ครืดด...', [900, 1130], 6, 60, '#ffffff', 0.6)),
    delay(L0.a - 0.3, all((function* () { w.typing(0); })(), w.toPose('reach', 0.25))),
    delay(L0.a, chain(w.nod(1, 0.12), w.nod(0, 0.15))),
    delay(L1.a - 0.1, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), squash(w, -0.1, 0.3))),
  );
}
function* gChat({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L1 = S0(S, 1);
  const w = W(540, 1880, 'stand', 'normal', 1.6);
  const win = new Node({position: [540, 850], scale: 0, children: [
    new Rect({width: 900, height: 420, radius: 24, fill: '#ffffff', stroke: INK, lineWidth: 7}),
    new Rect({y: -170, width: 894, height: 70, radius: [20, 20, 0, 0], fill: '#3a4a6b',
      children: [new Txt({text: 'แชตบริษัท', fontFamily: FONT, fontWeight: 700, fontSize: 32, fill: '#ffffff'})]}),
    P(c => {                                         // รูปโปรไฟล์ผมยาว
      c.save(); c.translate(-350, -40); fs(c, new PB().arc(0, 0, 58).z(), '#14141c', 5);
      fs(c, new PB().arc(0, 6, 34, 40).z(), '#e8eef9', 4); c.fillStyle = '#14141c'; c.fillRect(-36, -40, 72, 30); c.restore();
    }),
    new Txt({x: 60, y: -70, text: 'ศรี (พนักงานดีเด่น ปี 2539)', fontFamily: FONT, fontWeight: 700, fontSize: 36, fill: '#3a4a6b'}),
    new Rect({x: 60, y: 30, layout: true, padding: [16, 26], radius: 26, fill: '#eef1f7',
      children: [new Txt({text: 'รายงานยังไม่เสร็จนะคะ...', fontFamily: FONT, fontWeight: 700, fontSize: 44, fill: '#141418'})]}),
    new Txt({x: 300, y: 150, text: 'ออนไลน์ล่าสุด: 30 ปีที่แล้ว', fontFamily: FONT, fontWeight: 700, fontSize: 26, fill: '#9aa3b5'}),
  ]});
  world.add(w); screen.add(win);
  yield* all(
    delay(0.3, win.scale(1, 0.3, easeOutBack)),
    delay(0.5, all(w.toPose('point', 0.25), say(w, 'deadpan'))),
    delay(L1.a - 0.05, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), shake(world, 0.3, 12))),
  );
}
function* gHall({world, screen, tod}: Ctx): ThreadGenerator {
  tod(1);
  const w = W(120, 1640, 'run2', 'tired'); w.extra = phoneLight;
  const dk = new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#000010', opacity: 0.35}); screen.add(dk);
  world.add(w);
  yield* all(
    w.position.x(560, 3.6, linear), loop(7, () => w.runSteps(2, 0.25)),
    delay(3.65, all(w.toPose('stand', 0.2), say(w, 'normal'))),
    delay(4.6, all(say(w, 'shock'), squash(w, -0.08, 0.25))),
    delay(4.6, sfxText(world, 'ตึก...', [880, 1350], 6, 70, '#ffffff', 0.4)),
    delay(5.15, sfxText(world, 'ตึก...', [940, 1250], -6, 70, '#ffffff', 0.4)),
  );
}
function* gHall2({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L = S0(S, 0);
  const w = W(560, 1640, 'shock', 'shock'); w.extra = phoneLight;
  const dk = new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#000010', opacity: 0.35}); screen.add(dk);
  const sw = P(c => sweat(c, 640, 860, 1.1, 3));
  world.add([w, sw]);
  yield* all(
    loop(12, () => chain(w.rotation(2, 0.06), w.rotation(-2, 0.06))),
    delay(L.b + 0.2, all(w.scale.x(-1.5, 0.1), squash(w, -0.08, 0.25))),           // หันขวับ
  );
}
function* gCold({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const w = typer('tired');
  const g = G(130, 2400, 'calm', 1, 1.3, 1);
  world.add([g, w, deskSet()]);
  yield* all(
    g.position.y(1650, L0.b - 0.2, easeInOutCubic),
    delay(0.4, sfxText(world, 'ฟู่ว...', [260, 900], -6, 60, '#bfe3ff', 0.8)),
    delay(L0.a - 0.1, all((function* () { w.typing(0); })(), say(w, 'shock'))),
    delay(L0.b + 0.1, chain(w.scale.x(-1.5, 0.08), delay(0.5, w.scale.x(1.5, 0.12)))),
    delay(L0.b + 0.12, g.position.y(2500, 0.12, easeInCubic)),
    delay(L1.a - 0.1, say(w, 'deadpan')),
    delay(L1.b + 0.2, (function* () { w.typing(1); })()),
  );
}
function* gPeek({world, tod}: Ctx): ThreadGenerator {
  tod(1);
  const w = typer('tired');
  const g = G(860, 1700, 'grin', 0, 1.0); const g2 = G(120, 1700, 'grin', 0, 1.0, 1);
  g.position.y(2300); g2.position.y(2400);
  world.add([g, g2, w, deskSet()]);
  yield* all(
    delay(0.4, g.position.y(1560, 0.6, easeOutCubic)),                              // โผล่หลังจอ
    delay(2.1, all((function* () { w.typing(0); w.expr('normal'); })(), w.lean(10, 0.2))),
    delay(2.3, g.position.y(2300, 0.1, easeInCubic)),
    delay(2.6, w.lean(0, 0.2)),
    delay(2.9, g2.position.y(1620, 0.4, easeOutCubic)),                              // โผล่ข้างหลัง
    delay(3.35, w.scale.x(-1.5, 0.08)),
    delay(3.4, g2.position.y(2400, 0.1, easeInCubic)),
    delay(3.8, all(w.scale.x(1.5, 0.12), say(w, 'deadpan'))),
  );
}
function* gFace({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const rig = new Node({}); world.add(rig);
  const w = W(330, 1640, 'stand', 'tired');
  const g = G(650, -400, 'calm', 0, 1.3, 1); g.rotation(180); g.float(0.3);
  rig.add([w, g]);
  yield* all(
    delay(1.0, g.position.y(560, 0.3, easeOutBack)),
    delay(L0.a - 0.1, all(w.toPose('shock', 0.12, easeOutBack), say(w, 'shock'))),
    delay(L0.a - 0.1, chain(w.position.y(1560, 0.12, easeOutCubic), w.position.y(1640, 0.15, easeInCubic))),
    delay(L0.a, shake(rig, 0.35, 14)),
    delay(L1.a - 0.1, all(say(g, 'shock'), g.arms(140, 140, 0.15))),
    delay(L1.b + 0.1, g.position.y(-500, 0.3, easeInCubic)),
    delay(L1.b + 0.15, all(w.rotation(-80, 0.3, easeInQuad), w.position.x(520, 0.3))),
    delay(L1.b + 0.4, sfxText(world, 'ตุ้บ!', [380, 1450], -8, 100, '#ffd41a', 0.4)),
  );
}

// ---------------------------------------------------------------- องก์ 3: คุยกัน (ยืนคุยในออฟฟิศมืด)
function talkScene(opt: {wExpr?: string; gExpr?: string; extraW?: Stick['extra']; extraG?: Ghost['extra']} = {}) {
  const w = W(320, 1640, 'stand', opt.wExpr ?? 'normal');
  const g = G(790, 1650, opt.gExpr ?? 'calm', 0);
  if (opt.extraW) w.extra = opt.extraW; if (opt.extraG) g.extra = opt.extraG;
  return {w, g};
}
function* gWhy({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  const {w, g} = talkScene({wExpr: 'dizzy', gExpr: 'shock'});
  w.rotation(-80); w.position([520, 1640]);
  world.add([w, g]);
  yield* all(
    delay(0.2, g.arms(60, 60, 0.3)),
    delay(L0.a + 1.4, all(say(g, 'normal'), g.arms(100, 20, 0.3))),
    delay(L1.a - 0.5, all(w.rotation(0, 0.4, easeOutBack), w.position.x(320, 0.4), say(w, 'tired'))),
    delay(L1.b + 0.1, all(say(g, 'calm'), chain(g.arms(140, 20, 0.15), g.arms(20, -20, 0.2)))),
  );
}
function* gIntro({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [S0(S, 0), S0(S, 1), S0(S, 2)];
  const {w, g} = talkScene({wExpr: 'normal', gExpr: 'happy'});
  const zz = P(c => { c.fillStyle = '#bfe3ff'; c.font = `700 60px ${FONT}`; c.fillText('Zzz', 0, 0); }, {position: [900, 900], opacity: 0});
  world.add([w, g, zz]);
  yield* all(
    delay(L0.a + 1.6, all(g.arms(170, 170, 0.4), zz.opacity(1, 0.3))),                   // ทำท่านอนหลับ
    delay(L1.a - 0.2, all(zz.opacity(0, 0.2), g.arms(20, -20, 0.3), say(g, 'calm'))),
    delay(L2.a + 0.2, say(g, 'grin')),
    delay(L2.b + 0.1, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), squash(w, -0.1, 0.3))),
  );
}
function* gDept({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [S0(S, 0), S0(S, 1), S0(S, 2)];
  const {w, g} = talkScene({wExpr: 'normal', gExpr: 'calm'});
  const acc = G(1180, 1300, 'angry', 0.6, 0.8);                                          // ผีฝ่ายบัญชีชะโงก
  acc.extra = (c, _hl, hr) => { fs(c, new PB().rect(hr[0] - 40, hr[1] - 30, 80, 60), '#3a3f50', 4); c.fillStyle = '#7cff6b'; c.fillRect(hr[0] - 30, hr[1] - 22, 60, 18); };
  world.add([acc, w, g]);
  yield* all(
    delay(L0.a + 1.6, all(acc.position.x(960, 0.4, easeOutCubic), g.arms(100, -10, 0.3))),
    delay(L0.b, acc.position.x(1250, 0.3, easeInCubic)),
    delay(L1.a - 0.1, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'))),
    delay(L2.a, all(say(g, 'tired'), g.arms(40, 40, 0.3), w.toPose('stand', 0.3), say(w, 'deadpan'))),
  );
}
function* gWish({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L1 = S0(S, 1);
  const {w, g} = talkScene({wExpr: 'calm', gExpr: 'tired'});
  const st = reportStack([560, 3000], 'รายงานประจำปี 2539', 36);
  world.add([w, g, st, puff(560, 1700, L1.b + 0.6, 1.4)]);
  yield* all(
    delay(0.4, g.arms(60, 60, 0.4)),
    delay(L1.b + 0.2, all(g.arms(160, 160, 0.3), g.glow(1.5, 0.3), say(g, 'grin'))),
    delay(L1.b + 0.25, chain(st.position.y(-200, 0), st.position.y(1700, 0.35, easeInQuad), shake(world, 0.35, 16))),
    delay(L1.b + 0.6, all(w.toPose('shock', 0.12, easeOutBack), say(w, 'shock'))),
  );
}
function* gStack({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [S0(S, 0), S0(S, 1), S0(S, 2)];
  const {w, g} = talkScene({wExpr: 'shock', gExpr: 'happy'});
  w.setPose('shock'); w.position.x(250);
  const st = reportStack([560, 1700], 'รายงานประจำปี 2539', 36);
  g.position.x(860);
  world.add([w, st, g]);
  yield* all(
    delay(L1.a, all(g.arms(130, -10, 0.25), say(g, 'grin'))),
    delay(L2.a - 0.2, all(w.toPose('facepalm', 0.3), say(w, 'deadpan'))),
  );
}

// ---------------------------------------------------------------- องก์ 4: ทำงานด้วยกัน
function* gWork({world, screen, S, tod}: Ctx): ThreadGenerator {
  const D = S.D;
  const w = typer('determined');
  const g = G(1000, 1500, 'happy', 0, 1.1);
  g.extra = (c, hl, hr) => papers(c, (hl[0] + hr[0]) / 2, Math.max(hl[1], hr[1]) + 40, 6, 120);
  world.add([P(c => clock(c, 170, 1000, lerp(0, 14 * Math.PI, seg(lt(), 0.2, D - 0.2)))), g, w,
    deskSet({stack: () => lerp(30, 3, seg(lt(), 0.3, D - 0.3))}),
    P(c => flyingPaper(c, lt() % 2.4, 6, 860, 1250, 0.6))]);
  screen.add(P(c => speedLines(c, 0.2)));
  tod(1);
  yield* all(
    loop(8, () => chain(g.arms(120, 40, 0.25), g.arms(40, 120, 0.25))),
    delay(0.6, sfxText(world, 'แป๊ะๆๆ', [640, 1130], 8, 60, '#ffffff', 0.5)),
    delay(3.6, sfxText(world, 'แป๊ะๆๆ', [660, 1100], -6, 60, '#ffffff', 0.5)),
  );
}
function* gFax({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2, L3, L4] = [0, 1, 2, 3, 4].map(i => S0(S, i));
  const w = W(280, 1640, 'stand', 'normal');
  const g = G(700, 1650, 'happy', 0, 1.3);
  const blink = () => +(Math.sin(lt() * 12) > 0);
  world.add([printer(960, 1360, blink, 'FAX'), w, g]);
  yield* all(
    delay(L0.a + 0.3, g.arms(120, -20, 0.3)),
    delay(L1.a - 0.1, all(w.toPose('point', 0.25), say(w, 'deadpan'))),
    delay(L2.a, all(say(g, 'shock'), g.arms(100, 100, 0.2))),
    delay(L3.a, all(w.toPose('stand', 0.25), say(w, 'calm'))),
    delay(L4.a, all(say(g, 'normal'), g.arms(30, 160, 0.3))),
    delay(L4.b + 0.15, all(say(w, 'deadpan'), w.toPose('facepalm', 0.3))),
  );
}
function* gNoodle({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, , L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const w = W(320, 1640, 'stand', 'happy');
  w.setPose({la: [60, 100], ra: [-60, -100], ll: [4, 0], rl: [-4, 0]} as Pose); w.extra = noodle;
  const g = G(790, 1650, 'happy', 0); g.armL(60); g.armR(60); g.extra = noodle;
  world.add([w, g]);
  yield* all(
    delay(L0.a, loop(4, () => chain(g.arms(75, 60, 0.18), g.arms(60, 60, 0.18)))),
    delay(L2.b + 0.1, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'))),
    delay(L3.a + 0.2, all(say(w, 'tired'), w.toPose({la: [60, 100], ra: [-60, -100], ll: [4, 0], rl: [-4, 0]} as Pose, 0.3))),
    delay(L3.b + 0.2, say(g, 'grin')),
  );
}
function* gDone({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.85);
  const L = S0(S, 0);
  const w = typer('tired');
  const g = G(1000, 1520, 'calm', 0, 1.1);
  const pl = P(c => popLines(c), {position: [400, 820], rotation: -30, scale: 0});
  world.add([g, w, deskSet({stack: () => 0}), pl]);
  yield* all(
    delay(L.b - 0.4, all((function* () { w.typing(0); })(), squash(w, -0.08, 0.2))),
    delay(L.b, all(w.toPose('cheer', 0.25, easeOutBack), say(w, 'happy'), pl.scale(1, 0.25, easeOutBack))),
    delay(L.b, all(g.arms(165, 165, 0.25), say(g, 'happy'))),
    delay(L.b + 0.1, sfxText(world, 'เสร็จ!!', [640, 1060], -8, 110, '#7cff6b', 0.7)),
  );
}

// ---------------------------------------------------------------- องก์ 5
function* gFarewell({world, screen, S, tod}: Ctx): ThreadGenerator {
  const [L0, L1] = [S0(S, 0), S0(S, 1)];
  tod(0.8);
  const w = W(320, 1640, 'stand', 'calm');
  const g = G(780, 1650, 'happy', 0);
  const rays = P(c => {
    const a = seg(lt(), L0.b - 0.4, L0.b + 1) * (1 - seg(lt(), S.D - 1.2, S.D));
    c.save(); c.translate(780, 200); c.globalAlpha = 0.5 * a;
    for (let k = 0; k < 7; k++) { c.rotate(0.13); fs(c, new PB().m(-30, 0).l(30, 0).l(160, 1600).l(-160, 1600).z(), '#fff6c9', 0); }
    c.restore();
  });
  const tr = tear(355, 1015);
  tr.opacity(0);
  world.add([rays, w, g, tr]);
  yield* all(
    tod(0.3, S.D, easeInOutCubic),
    delay(0.3, bgShow('desk_sunset', S.D - 0.5)),
    delay(L0.a, g.glow(2, 1.5)),
    delay(L0.b, all(g.position.y(700, S.D - L0.b - 0.3, easeInQuad), g.opacity(0, S.D - L0.b - 0.2, easeInQuad), g.arms(150, 30, 0.4))),
    delay(L1.a - 0.2, all(say(w, 'tired'), tr.opacity(1, 0.2), w.toPose({la: [8, 4], ra: [-160, -20], ll: [4, 0], rl: [-4, 0]}, 0.3))),
    delay(L1.a, loop(6, () => chain(w.j['ra2'](-40, 0.15), w.j['ra2'](0, 0.15)))),             // โบกมือ
  );
}
function* gMonday({world, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const w = W(320, 1640, 'stand', 'tired');
  const b = B(790, 1640, 'stand', 'happy');
  world.add([w, b]);
  yield* all(
    delay(L1.a + 0.3, b.toPose('point', 0.25, easeOutBack)),
    delay(L2.a - 0.15, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), squash(w, -0.08, 0.3))),
  );
}
function* gTwist({world, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [L0, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const rig = new Node({}); world.add(rig);
  const w = W(300, 1640, 'shock', 'shock');
  const b = B(760, 1640, 'stand', 'grin');
  const g = G(940, 2500, 'grin', 0, 1.3);
  g.extra = (c, hl, hr) => papers(c, (hl[0] + hr[0]) / 2, Math.min(hl[1], hr[1]) - 10, 16, 150);
  const lab = bigText('งานปี 2570', 40, '#141418', '#fff6c9', 6, {position: [940, 1020], scale: 0});
  const sw = P(c => swirl(c), {position: [130, 1530], scale: 1.1, opacity: 0});
  rig.add([w, b, g, lab, sw]);
  yield* all(
    delay(L0.a + 0.3, b.toPose('cheer', 0.3, easeOutBack)),
    delay(L1.a, all(w.toPose('point', 0.25), say(w, 'determined'))),
    delay(L2.a, all(b.toPose('arms_crossed', 0.3), say(b, 'grin'))),
    delay(L2.b - 0.3, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'))),
    delay(L3.a - 0.4, chain(g.position.y(1650, 0.4, easeOutBack))),
    delay(L3.a - 0.4, g.arms(150, 150, 0.3)),
    delay(L3.a, lab.scale(1, 0.25, easeOutBack)),
    delay(L3.b + 0.3, all(w.rotation(-86, 0.35, easeInQuad), w.position.x(560, 0.35, easeInQuad), w.toPose('stand', 0.3))),
    delay(L3.b + 0.55, all(sw.opacity(1, 0.15), say(w, 'dizzy'), shake(rig, 0.3, 10))),
  );
}
function* gOutro({world, tod}: Ctx): ThreadGenerator {
  tod(1);
  const dim = new Rect({position: [540, 960], width: 1400, height: 2400, fill: 'rgba(8,8,20,0.6)'});
  const w = W(320, 1700, 'stand', 'tired', 1.2);
  const g = G(790, 1700, 'grin', 0, 1.15);
  const t1 = bigText('ถ้าต้องอยู่ OT คนเดียว\nจะช่วยพี่ศรีไหม?', 82, '#ffdc3c', '#141418', 10, {position: [540, 560], scale: 0});
  const t2 = bigText('คอมเมนต์เลย!', 80, '#ffffff', '#141418', 9, {position: [540, 850], scale: 0});
  const t3 = bigText('ออฟฟิศผีสิง EP.2 ศุกร์หน้า...', 58, '#9be7ff', '#141418', 8, {position: [540, 960], scale: 0});
  world.add([dim, w, g, t1, t2, t3]);
  yield* all(
    delay(0.1, t1.scale(1, 0.4, easeOutBack)), delay(0.8, t2.scale(1, 0.4, easeOutBack)), delay(1.2, t3.scale(1, 0.4, easeOutBack)),
    delay(1.4, chain(t2.scale(1.08, 0.15), t2.scale(1, 0.15), t2.scale(1.08, 0.15), t2.scale(1, 0.15))),
    delay(0.3, g.arms(150, 20, 0.3)),
  );
}

// ---------------------------------------------------------------- กล้อง (เวลา, ซูม, cx, cy, เอียง°, ตัดชน)
const TALK = (n: number, flip = false): Key[] => {          // สลับกล้องตามคนพูด (WORK ซ้าย / GHOST-BOSS ขวา)
  const k: Key[] = [[0, 1.12, 560, 1150, 0, 0]];
  for (let i = 0; i < n; i++) k.push([`a${i}`, 1.38, (i % 2 === 0) !== flip ? 760 : 360, 1080, 0, 1]);
  k.push([1, 1.15, 560, 1150, 0, 1]);
  return k;
};
const SHOTCAM: Record<string, Key[]> = {
  g_open: [[0, 1.0, 560, 1100, 0, 0], [1, 1.2, 640, 1000, 0, 0]],
  g_alone: [[0, 1.05, 560, 1150, 0, 0], [1, 1.3, 500, 1100, 0, 0]],
  g_bye: [[0, 1.12, 560, 1150, 0, 0], ['a0', 1.45, 760, 1060, 0, 1], ['a1', 1.55, 360, 1060, 0, 1], ['a2', 1.4, 760, 1080, 0, 1], ['b2', 1.1, 560, 1150, 0, 1], [1, 1.12, 560, 1150, 0, 0]],
  g_self: [[0, 1.2, 480, 1100, 0, 0], ['b0', 1.35, 460, 1050, 0, 0], ['b0+0.2', 1.6, 420, 950, 3, 1], [1, 1.65, 420, 950, 3, 0]],
  g_print: [[0, 1.1, 560, 1150, 0, 0], [0.3, 1.5, 800, 1150, 0, 1], ['a0-0.3', 1.45, 360, 1080, 0, 1], [1, 1.5, 360, 1080, 0, 0]],
  g_paper: [[0, 1.0, 540, 1100, 0, 0], ['a1-0.4', 1.05, 540, 1080, 0, 0], ['a1', 1.15, 540, 1050, 0, 1], [1, 1.2, 540, 1050, 0, 0]],
  g_cup: [[0, 1.3, 760, 1150, 0, 0], ['a0-0.3', 1.3, 520, 1100, 0, 1], ['a1', 1.6, 440, 960, -3, 1], [1, 1.65, 440, 960, -3, 0]],
  g_chat: [[0, 1.0, 540, 1056, 0, 0], ['a1', 1.12, 540, 1000, 0, 1], [1, 1.15, 540, 1000, 0, 0]],
  g_hall: [[0, 1.3, 300, 1100, 0, 0], [3.6, 1.35, 600, 1100, 0, 0], [4.5, 1.6, 640, 1000, 0, 1], [1, 1.65, 640, 1000, 0, 0]],
  g_hall2: [[0, 1.6, 560, 1000, 0, 0], ['b0+0.2', 1.2, 560, 1100, 0, 1], [1, 1.2, 560, 1100, 0, 0]],
  g_cold: [[0, 1.2, 360, 1100, 0, 0], ['b0', 1.35, 300, 1080, 0, 0], ['b0+0.1', 1.5, 300, 1050, 2, 1], ['a1', 1.3, 420, 1100, 0, 1], [1, 1.3, 420, 1100, 0, 0]],
  g_peek: [[0, 1.15, 560, 1120, 0, 0], [2.2, 1.4, 760, 1000, 0, 0], [2.85, 1.25, 400, 1100, 0, 1], [1, 1.3, 420, 1100, 0, 0]],
  g_face: [[0, 1.3, 420, 1100, 0, 0], [1.0, 1.5, 480, 1020, 0, 1], ['a1', 1.6, 600, 1000, 4, 1], ['b1+0.1', 1.15, 520, 1150, 0, 1], [1, 1.15, 520, 1150, 0, 0]],
  g_why: TALK(2, false), g_intro: TALK(3), g_dept: TALK(3), g_wish: TALK(2),
  g_stack: [[0, 1.05, 560, 1150, 0, 0], ['a1', 1.35, 800, 1080, 0, 1], ['a2', 1.4, 300, 1080, 0, 1], [1, 1.45, 300, 1080, 0, 0]],
  g_work: [[0, 1.05, 580, 1150, 0, 0], [1, 1.2, 620, 1150, 0, 0]],
  g_fax: [[0, 1.05, 600, 1150, 0, 0], ['a0', 1.35, 760, 1080, 0, 1], ['a1', 1.4, 320, 1080, 0, 1], ['a2', 1.4, 720, 1080, 0, 1],
    ['a3', 1.4, 320, 1080, 0, 1], ['a4', 1.45, 720, 1060, 0, 1], ['b4+0.1', 1.2, 500, 1120, 0, 1], [1, 1.2, 500, 1120, 0, 0]],
  g_noodle: TALK(4),
  g_done: [[0, 1.2, 520, 1100, 0, 0], ['b0', 1.05, 600, 1150, 0, 1], [1, 1.1, 600, 1150, 0, 0]],
  g_farewell: [[0, 1.1, 560, 1150, 0, 0], ['b0', 1.2, 700, 1000, 0, 0], ['a1', 1.4, 360, 1080, 0, 1], [1, 1.45, 360, 1080, 0, 0]],
  g_monday: [[0, 1.05, 560, 1150, 0, 0], ['a1', 1.4, 760, 1080, 0, 1], ['a2', 1.45, 340, 1080, 0, 1], [1, 1.5, 340, 1080, 0, 0]],
  g_twist: [[0, 1.1, 560, 1150, 0, 0], ['a0', 1.4, 740, 1080, 0, 1], ['a1', 1.4, 330, 1080, 0, 1], ['a2', 1.45, 740, 1060, 0, 1],
    ['a3-0.4', 1.15, 640, 1100, 0, 1], ['b3+0.25', 1.05, 560, 1150, 0, 1], [1, 1.08, 560, 1150, 0, 0]],
  outro: [[0, 1.0, 540, 1056, 0, 0], [1, 1.0, 540, 1056, 0, 0]],
};

export default makeEpisode({
  name: 'ghost01', timeline: tl, title: 'OT คืนวันศุกร์... ห้ามอยู่คนเดียว', ep: 'ออฟฟิศผีสิง EP.1',
  SCENES: {g_open: gOpen, g_alone: gAlone, g_bye: gBye, g_self: gSelf, g_print: gPrint, g_paper: gPaper, g_cup: gCup, g_chat: gChat,
    g_hall: gHall, g_hall2: gHall2, g_cold: gCold, g_peek: gPeek, g_face: gFace, g_why: gWhy, g_intro: gIntro, g_dept: gDept, g_wish: gWish,
    g_stack: gStack, g_work: gWork, g_fax: gFax, g_noodle: gNoodle, g_done: gDone, g_farewell: gFarewell, g_monday: gMonday, g_twist: gTwist,
    outro: gOutro},
  SHOTCAM, ONE_BUBBLE: true,
  IMPACT: {g_face: [tl.shots[12].lines[0].a, tl.shots[12].lines[1].a], g_chat: [tl.shots[7].lines[1].a]},
  SHOUT: {g_bye: [1], g_cup: [1], g_chat: [1], g_face: [0, 1], g_stack: [0], g_done: [0], g_twist: [1], g_dept: [1]},
  SHOT_BG: {g_open: 'office_night', g_alone: 'desk_night', g_bye: 'office_night', g_self: 'desk_night', g_print: 'office_night', g_paper: 'desk_night',
    g_cup: 'desk_night', g_chat: 'desk_night', g_hall: 'office_night', g_hall2: 'office_night', g_cold: 'desk_night', g_peek: 'desk_night',
    g_face: 'office_night', g_why: 'office_night', g_intro: 'office_night', g_dept: 'office_night', g_wish: 'office_night', g_stack: 'office_night',
    g_work: 'desk_night', g_fax: 'office_night', g_noodle: 'desk_night', g_done: 'desk_night', g_farewell: 'desk_night', g_monday: 'office_day',
    g_twist: 'office_day', outro: 'office_night'},
  BG_EXTRA: ['desk_sunset'], BOX: ['g_open', 'g_alone', 'g_work'],
});
