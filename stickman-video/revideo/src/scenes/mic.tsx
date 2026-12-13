// "ลืมปิดไมค์" — มนุษย์เงินเดือน EP5 (Revideo)
// บท/เสียง: episodes/ep05_mic.py  ->  python3 make_revideo_episode.py mic episodes/ep05_mic.py
import {Node, Rect, Txt} from '@revideo/2d';
import {ThreadGenerator, all, chain, delay, easeInCubic, easeInQuad, easeOutBack, easeOutCubic, loop} from '@revideo/core';
import tl from '../timelines/mic.json';
import {INK, PB, fs} from '../lib/ink';
import {bang, cup, desk, papers, popLines, sweat, swirl} from '../lib/props';
import {Stick} from '../lib/stick';
import {Ctx, FONT, Key, P, bigText, makeEpisode, puff, sfxText, shake, squash, talk} from '../lib/engine';

// ---------------------------------------------------------------- หน้าจอประชุมออนไลน์ (อยู่ในโลก กล้องซูมได้)
const ON = '#2bb673', OFF = '#e8262f';
function pill(x: number, label: string, on: boolean) {
  const bg = new Rect({x, y: 0, width: 230, height: 62, radius: 31, fill: on ? ON : OFF, stroke: INK, lineWidth: 5});
  const t = new Txt({text: `${label}: ${on ? 'เปิด' : 'ปิด'}`, fontFamily: FONT, fontWeight: 700, fontSize: 32, fill: '#ffffff'});
  bg.add(t);
  return {bg, set: (v: boolean) => { bg.fill(v ? ON : OFF); t.text(`${label}: ${v ? 'เปิด' : 'ปิด'}`); }};
}
function callWindow(pos: [number, number], bossExpr = 'calm') {
  const boss = new Stick({who: 'boss', position: [0, 330], scale: [0.8, 0.8], pose0: 'stand', expr0: bossExpr, talkFn: talk('BOSS')});
  const view = new Rect({y: -10, width: 600, height: 400, radius: 14, fill: '#cfd8e6', clip: true, children: [
    new Rect({y: -60, width: 600, height: 300, fill: '#e9eef6'}),                         // ผนังห้องหัวหน้า
    new Rect({x: -200, y: -90, width: 120, height: 90, fill: '#9fc3e6', stroke: INK, lineWidth: 4}),
    boss,
    new Rect({x: -225, y: 170, width: 130, height: 36, radius: 8, fill: 'rgba(0,0,0,0.55)',
      children: [new Txt({text: 'หัวหน้า', fontFamily: FONT, fontWeight: 700, fontSize: 24, fill: '#ffffff'})]}),
  ]});
  const cam = pill(-130, 'กล้อง', true), mic = pill(130, 'ไมค์', true);
  const bar = new Node({y: 250, children: [cam.bg, mic.bg]});
  const n = new Node({position: pos, children: [
    new Rect({width: 660, height: 560, radius: 26, fill: '#1d2130', stroke: INK, lineWidth: 8}),
    new Txt({y: -248, text: '● ประชุมออนไลน์', fontFamily: FONT, fontWeight: 700, fontSize: 28, fill: '#ff6b6b'}),
    view, bar,
  ]});
  return {n, boss, cam, mic};
}
const deskFront = () => P(c => {
  desk(c, 600, 1470, 1080);
  fs(c, new PB().m(120, 1468).l(260, 1468).l(300, 1390).l(160, 1390).z(), '#3a3f50', 5);   // แล็ปท็อป
  papers(c, 940, 1466, 5, 140); cup(c, 380, 1466);
});

// ---------------------------------------------------------------- ฉาก
function* scJoin({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.1);
  const L0 = S.lines[0], L1 = S.lines[1];
  const w = new Stick({who: 'work', position: [230, 1660], scale: [1.4, 1.4], pose0: 'type', expr0: 'happy', talkFn: talk('WORK')});
  const win = callWindow([690, 860]);
  const click = P(c => popLines(c, '#ffffff'), {position: [300, 1330], scale: 0});
  world.add([win.n, w, deskFront(), click]);
  yield* all(
    delay(L0.a, chain(win.boss.toPose('point', 0.25, easeOutBack))),
    delay(L1.a - 0.2, chain(w.nod(1, 0.12), w.nod(0, 0.15))),
    delay(L1.b - 0.2, w.toPose('reach', 0.2, easeOutBack)),                           // เอื้อมไปกด...
    delay(L1.b + 0.1, all(chain(click.scale(0.8, 0.12, easeOutBack), click.scale(0, 0.15)),
      (function* () { win.cam.set(false); })())),                                     // ...แต่ดันปิด "กล้อง"
    delay(L1.b + 0.1, sfxText(world, 'คลิก!', [440, 1300], 6, 70, '#ffffff', 0.4)),
    delay(L1.b + 0.4, all(w.toPose('stand', 0.3), (function* () { w.expr('grin'); })())),
  );
}

function* scRant({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0.15);
  const L = S.lines[0];
  const w = new Stick({who: 'work', position: [230, 1660], scale: [1.4, 1.4], pose0: 'arms_crossed', expr0: 'deadpan', talkFn: talk('WORK')});
  w.lean(-10);
  const win = callWindow([690, 860]); win.cam.set(false);
  const warn = bigText('ไมค์ยังเปิดอยู่!!', 88, '#ffffff', OFF, 12, {position: [540, 1500], rotation: -4, scale: 0});
  const arrow = P(c => { fs(c, new PB().m(0, 0).l(60, -70).l(25, -70).l(25, -150).l(-25, -150).l(-25, -70).l(-60, -70).z(), '#ffd41a', 6); },
    {position: [820, 1150], rotation: 180, scale: 0});
  world.add([win.n, w, deskFront(), arrow]); screen.add(warn);
  yield* all(
    delay(0.2, w.lean(-16, 0.4, easeOutCubic)),
    delay(L.a + 0.6, chain(win.boss.toPose('shock', 0.2, easeOutBack), (function* () { win.boss.expr('shock'); })())),
    delay(L.b + 0.05, all(warn.scale(1, 0.25, easeOutBack), arrow.scale(1, 0.25, easeOutBack))),
    delay(L.b + 0.05, loop(4, () => chain(win.mic.bg.scale(1.15, 0.1), win.mic.bg.scale(1, 0.1)))),
  );
}

function* scCaught({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.2);
  const L = S.lines[0];
  const rig = new Node({}); world.add(rig);
  const w = new Stick({who: 'work', position: [230, 1660], scale: [1.4, 1.4], pose0: 'arms_crossed', expr0: 'deadpan', talkFn: talk('WORK')});
  w.lean(-16);
  const win = callWindow([690, 860], 'grin'); win.cam.set(false);
  const b = P(c => bang(c), {position: [330, 740], rotation: -10, scale: 0});
  const sw = P(c => sweat(c, 330, 930, 1.1, 3), {opacity: 0});
  rig.add([win.n, w, deskFront(), b, sw]);
  yield* all(
    delay(0.05, all(w.toPose('shock', 0.15, easeOutBack), w.lean(0, 0.15), (function* () { w.expr('shock'); })())),
    delay(0.05, b.scale(1, 0.2, easeOutBack)), delay(0.05, shake(rig, 0.35, 14)),
    delay(0.05, squash(w, -0.12, 0.3)),
    delay(0.3, sw.opacity(1, 0.15)),
    delay(L.a + 0.3, win.boss.toPose('point', 0.25, easeOutBack)),
    delay(L.b - 0.4, loop(5, () => chain(w.rotation(3, 0.07), w.rotation(-3, 0.07)))),
  );
  w.rotation(0);
}

function* scEnd({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.2);
  const L = S.lines[0];
  const w = new Stick({who: 'work', position: [230, 1660], scale: [1.4, 1.4], pose0: 'facepalm', expr0: 'tired', talkFn: talk('WORK')});
  const win = callWindow([690, 860], 'happy'); win.cam.set(false);
  const sw = P(c => swirl(c), {position: [230, 1180], scale: 1.1, opacity: 0});
  world.add([win.n, w, sw, deskFront(), puff(240, 1490, L.b + 0.45, 1)]);
  yield* all(
    delay(0.1, chain(win.boss.toPose('cheer', 0.3, easeOutBack))),
    delay(L.b + 0.2, w.position.y(2150, 0.4, easeInCubic)),                            // ไหลลงใต้โต๊ะ
    delay(L.b + 0.4, sfxText(world, 'ตุ้บ!', [420, 1340], -8, 110, '#ffd41a', 0.5)),
    delay(L.b + 0.25, (function* () { w.expr('dizzy'); })()),
    delay(L.b + 0.5, (function* () { win.mic.set(false); })()),                           // ...สายไปแล้ว
    delay(L.b + 0.5, sfxText(world, 'ปิดไมค์... (สายไปแล้ว)', [690, 1220], 0, 48, '#ffffff', 0.8)),
  );
}

function* scOutro({world, tod}: Ctx): ThreadGenerator {
  tod(0);
  const dim = new Rect({position: [540, 960], width: 1400, height: 2400, fill: 'rgba(13,13,26,0.55)'});
  const w = new Stick({who: 'work', position: [330, 1700], scale: [1.2, 1.2], pose0: 'facepalm', expr0: 'tired'});
  const boss = new Stick({who: 'boss', position: [790, 1700], scale: [-1.25, 1.25], pose0: 'point', expr0: 'grin'});
  const t1 = bigText('ใครเคย\nลืมปิดไมค์บ้าง?', 96, '#ffdc3c', '#141418', 10, {position: [540, 600], scale: 0});
  const t2 = bigText('คอมเมนต์เลย!', 80, '#ffffff', '#141418', 9, {position: [540, 900], scale: 0});
  const t3 = bigText('กดติดตามไว้ EP.6 มาแน่!', 60, '#7ee3ff', '#141418', 8, {position: [540, 1010], scale: 0});
  world.add([dim, w, boss, t1, t2, t3]);
  yield* all(
    delay(0.1, t1.scale(1, 0.4, easeOutBack)), delay(0.8, t2.scale(1, 0.4, easeOutBack)), delay(1.2, t3.scale(1, 0.4, easeOutBack)),
    delay(1.4, chain(t2.scale(1.08, 0.15), t2.scale(1, 0.15), t2.scale(1.08, 0.15), t2.scale(1, 0.15))),
  );
}

// ---------------------------------------------------------------- กล้อง (เวลา, ซูม, cx, cy, เอียง°, ตัดชน)
const SHOTCAM: Record<string, Key[]> = {
  z_join: [[0, 1.05, 560, 1120, 0, 0], ['a0', 1.3, 690, 960, 0, 1], ['b0', 1.32, 690, 960, 0, 0], ['a1', 1.25, 450, 1150, 0, 1], [1, 1.3, 450, 1150, 0, 0]],
  z_rant: [[0, 1.2, 360, 1150, 0, 0], ['b0', 1.3, 380, 1130, 0, 0], ['b0+0.05', 1.15, 600, 1150, 0, 1], [1, 1.2, 620, 1150, 0, 0]],
  z_caught: [[0, 1.15, 560, 1100, 0, 0], ['a0', 1.5, 690, 900, 0, 1], ['b0', 1.55, 690, 900, 0, 0], ['b0+0.05', 1.3, 380, 1150, 3, 1], [1, 1.35, 380, 1150, 3, 0]],
  z_end: [[0, 1.2, 420, 1150, 0, 0], ['b0+0.15', 1.05, 560, 1150, 0, 1], [1, 1.1, 560, 1150, 0, 0]],
  outro: [[0, 1.0, 540, 1056, 0, 0], [1, 1.0, 540, 1056, 0, 0]],
};

export default makeEpisode({
  name: 'mic', timeline: tl, title: 'เมื่อ "ลืมปิดไมค์" ตอนประชุม...', ep: 'มนุษย์เงินเดือน EP.5',
  SCENES: {z_join: scJoin, z_rant: scRant, z_caught: scCaught, z_end: scEnd, outro: scOutro},
  SHOTCAM, IMPACT: {z_caught: [0.1]}, SHOUT: {z_caught: [0]},
  SHOT_BG: {z_join: 'desk_day', z_rant: 'desk_day', z_caught: 'desk_day', z_end: 'desk_day', outro: 'office_day'},
});
