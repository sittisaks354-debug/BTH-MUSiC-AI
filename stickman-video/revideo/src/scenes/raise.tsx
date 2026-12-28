// "ขอขึ้นเงินเดือน" — มนุษย์เงินเดือน EP4 (Revideo)
// บท/เสียง: episodes/ep04_raise.py  ->  python3 make_revideo_episode.py raise episodes/ep04_raise.py
import {Node, Rect, Txt} from '@revideo/2d';
import {ThreadGenerator, all, chain, delay, easeInCubic, easeInOutCubic, easeInQuad, easeOutBack, easeOutCubic, loop} from '@revideo/core';
import tl from '../timelines/raise.json';
import {INK, PB, T, fs, lerp, seg} from '../lib/ink';
import {bang, clock, cup, desk, monitor, papers, popLines, speedLines, sweat, swirl} from '../lib/props';
import {Pose, Stick} from '../lib/stick';
import {Ctx, FONT, Key, P, bgShow, bigText, holdStack, lt, makeEpisode, puff, sfxText, shake, squash, talk} from '../lib/engine';

// ---------------------------------------------------------------- ของประกอบ
const PHONE: Pose = {la: [8, 4], ra: [40, 130], ll: [4, 0], rl: [-4, 0]};
const phoneIn = (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) => {
  c.save(); c.translate(hr[0] + 8, hr[1] - 30); c.rotate(-0.15);
  fs(c, new PB().rect(-26, -46, 52, 92), '#22263a', 5);
  c.fillStyle = `rgba(140,230,255,${0.75 + 0.25 * Math.sin(T() * 6)})`; c.fillRect(-19, -37, 38, 70);
  c.restore();
};
/** การ์ดแจ้งเตือน HR (บนจอ) */
const hrCard = (pos: [number, number]) => new Node({position: pos, scale: 0, rotation: -3, children: [
  new Rect({width: 580, height: 200, radius: 30, fill: '#ffffff', stroke: INK, lineWidth: 7}),
  new Rect({x: -215, y: -44, width: 70, height: 70, radius: 18, fill: '#3a7bd5', stroke: INK, lineWidth: 4,
    children: [new Txt({text: 'HR', fontFamily: FONT, fontWeight: 700, fontSize: 32, fill: '#ffffff'})]}),
  new Txt({x: 40, y: -46, text: 'แจ้งปรับเงินเดือน', fontFamily: FONT, fontWeight: 700, fontSize: 34, fill: '#6b7280'}),
  new Txt({y: 40, text: 'เงินเดือนขึ้น +50 บาท!', fontFamily: FONT, fontWeight: 700, fontSize: 46, fill: '#13914f'}),
]});
/** ป้าย "โปรเจกต์" ปลิวลงมาทับ */
function folder(label: string, x: number, col: string) {
  return new Node({position: [x, -300], rotation: lerp(-20, 20, (x % 7) / 7), children: [
    new Rect({width: 260, height: 150, radius: 12, fill: col, stroke: INK, lineWidth: 6}),
    new Rect({x: -70, y: -82, width: 110, height: 26, radius: 8, fill: col, stroke: INK, lineWidth: 5}),
    new Txt({text: label, fontFamily: FONT, fontWeight: 700, fontSize: 40, fill: '#141418'}),
  ]});
}

// ---------------------------------------------------------------- ฉาก
function* scAsk({world, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const w = new Stick({who: 'work', position: [-150, 1640], scale: [1.5, 1.5], pose0: 'run', expr0: 'determined', talkFn: talk('WORK')});
  const boss = new Stick({who: 'boss', position: [800, 1640], scale: [-1.55, 1.55], pose0: 'arms_crossed', expr0: 'calm', talkFn: talk('BOSS')});
  const sw = P(c => sweat(c, 420, 870, 1, 3), {opacity: 0});
  world.add([w, boss, sw]);
  w.bob(0);
  const L = S.lines[0];
  yield* all(
    w.position.x(340, 0.6, easeOutCubic), w.runSteps(4, 0.13),
    delay(0.65, all(w.toPose({la: [30, 120], ra: [-30, -120], ll: [4, 0], rl: [-4, 0]}, 0.25, easeOutBack),   // มือประสาน เขินๆ
      (function* () { w.bob(1); w.expr('normal'); })())),
    delay(0.75, squash(w, 0.08, 0.3)),
    delay(0.8, sw.opacity(1, 0.15)),
    delay(L.a - 0.3, w.lean(14, 0.3, easeOutBack)),                                   // ก้มหัวขอ
    delay(L.b + 0.1, chain(boss.nod(1, 0.12), boss.nod(0, 0.15))),
    delay(L.b + 0.1, (function* () { boss.expr('grin'); })()),
  );
}

function* scDeal({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.05);
  const L0 = S.lines[0], L1 = S.lines[1];
  const rig = new Node({}); world.add(rig);
  const w = new Stick({who: 'work', position: [340, 1640], scale: [1.5, 1.5], pose0: 'stand', expr0: 'happy', talkFn: talk('WORK')});
  const boss = new Stick({who: 'boss', position: [800, 1640], scale: [-1.55, 1.55], pose0: 'stand', expr0: 'grin', talkFn: talk('BOSS')});
  const fs3 = [folder('โปรเจกต์ A', 230, '#ffd166'), folder('โปรเจกต์ B', 420, '#8fd3ff'), folder('โปรเจกต์ C', 320, '#ff9aa2')];
  const b = P(c => bang(c), {position: [560, 820], rotation: -10, scale: 0});
  rig.add([w, boss, ...fs3, b]);
  yield* all(
    delay(0.2, boss.toPose('cheer', 0.3, easeOutBack)),
    delay(0.25, (function* () { w.expr('happy'); })()),
    delay(0.25, chain(w.position.y(1580, 0.15, easeOutCubic), w.position.y(1640, 0.15, easeInCubic))),
    delay(L0.b - 0.6, boss.toPose('point', 0.25, easeOutBack)),
    ...fs3.map((f, i) => delay(L0.b - 0.25 + i * 0.12, all(
      f.position.y(790 - i * 50, 0.28, easeInQuad), f.rotation((i - 1) * 6, 0.28)))),
    delay(L0.b + 0.05, all(w.toPose('hold_up', 0.15, easeOutBack), (function* () { w.expr('shock'); })())),
    delay(L0.b + 0.05, squash(w, -0.12, 0.35)),
    delay(L0.b + 0.05, shake(rig, 0.35, 14)),
    delay(L0.b + 0.05, b.scale(1, 0.2, easeOutBack)),
    delay(L1.a, loop(5, () => chain(w.rotation(4, 0.08), w.rotation(-4, 0.08)))),        // ขาสั่น
  );
  w.rotation(0);
}

function* scMonth({world, screen, S, tod}: Ctx): ThreadGenerator {
  const D = S.D;
  const w = new Stick({who: 'work', position: [380, 1600], scale: [1.5, 1.5], pose0: 'type', expr0: 'determined'});
  w.typing(1); w.bob(0);
  const deskP = P(c => {
    const t = lt();
    desk(c, 600, 1240, 1000); monitor(c, 800, 1240, -1, 1);
    fs(c, new PB().rect(520, 1222, 190, 18), '#3a3f50', 4);
    const n = 30 - Math.floor(24 * seg(t, 0.3, D - 0.3));
    papers(c, 220, 1236, n, 150);
    const cups = 1 + Math.floor(5 * seg(t, 0.2, D - 0.4));
    for (let k = 0; k < cups; k++) cup(c, 420 + (k % 3) * 62, 1236 - Math.floor(k / 3) * 70);
    clock(c, 170, 1000, lerp(0, 16 * Math.PI, seg(t, 0.2, D - 0.2)));
  });
  world.add([w, deskP]);
  screen.add(P(c => speedLines(c, 0.25)));
  tod(0);
  yield* all(
    delay(0.3, tod(1, D - 0.9, easeInOutCubic)),
    delay(0.2, chain(bgShow('desk_sunset', (D - 0.6) * 0.45), bgShow('desk_night', (D - 0.6) * 0.45))),
    delay(D * 0.55, (function* () { w.expr('tired'); })()),
    delay(0.6, sfxText(world, 'แป๊ะๆๆ', [640, 1130], 8, 64, '#ffffff', 0.5)),
    delay(1.9, sfxText(world, 'แป๊ะๆๆ', [660, 1100], -6, 64, '#ffffff', 0.5)),
  );
}

function* scRaise({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const L0 = S.lines[0], L1 = S.lines[1];
  const rig = new Node({}); world.add(rig);
  const w = new Stick({who: 'work', position: [360, 1640], scale: [1.5, 1.5], pose0: 'stand', expr0: 'tired', talkFn: talk('WORK')});
  w.extra = phoneIn; w.setPose(PHONE);
  const boss = new Stick({who: 'boss', position: [1350, 1640], scale: [-1.55, 1.55], pose0: 'run', expr0: 'happy', talkFn: talk('BOSS')});
  const card = hrCard([600, 470]);
  const big = bigText('+50 ฿', 150, '#ff4b3a', '#ffffff', 12, {position: [560, 720], rotation: -8, scale: 0});
  const pl = P(c => popLines(c), {position: [600, 860], rotation: -30, scale: 0});
  const sw = P(c => swirl(c), {position: [240, 1550], scale: 1.3, opacity: 0});
  rig.add([w, boss, pl, sw, puff(400, 1660, L1.b + 0.6, 1.3)]); screen.add([card, big]);
  boss.bob(0);
  yield* all(
    delay(0.3, card.scale(1, 0.25, easeOutBack)),
    delay(0.3, sfxText(world, 'ติ๊ง!', [700, 1180], 8, 90, '#7ee3ff', 0.35)),
    delay(0.45, (function* () { w.expr('happy'); })()),
    delay(0.45, squash(w, 0.08, 0.25)),
    delay(L0.a - 0.15, card.scale(0, 0.15)),
    delay(L0.a - 0.1, all(w.toPose('shock', 0.18, easeOutBack), (function* () { w.expr('shock'); w.extra = null; })())),
    delay(L0.a - 0.1, big.scale(1, 0.25, easeOutBack)),
    delay(L0.a - 0.1, pl.scale(0.9, 0.2, easeOutBack)),
    delay(L0.a - 0.1, shake(rig, 0.3, 12)),
    delay(L0.b - 0.2, all(big.scale(0, 0.2), pl.scale(0, 0.2))),
    delay(L1.a - 0.5, boss.position.x(820, 0.45, easeOutCubic)), delay(L1.a - 0.5, boss.runSteps(4, 0.11)),
    delay(L1.a - 0.05, chain(boss.toPose('cheer', 0.25, easeOutBack), (function* () { boss.bob(1); })())),
    delay(L1.a - 0.05, (function* () { w.expr('tired'); })()),
    delay(L1.a, w.toPose('drop', 0.3)),
    delay(L1.b + 0.3, w.rotation(-86, 0.35, easeInQuad)),                              // หงายหลังล้ม (ไปทางขวา→ซ้าย)
    delay(L1.b + 0.3, w.position.x(770, 0.35, easeInQuad)),
    delay(L1.b + 0.3, w.toPose('stand', 0.3)),
    delay(L1.b + 0.55, all(sw.opacity(1, 0.15), (function* () { w.expr('dizzy'); boss.expr('grin'); })())),
    delay(L1.b + 0.5, sfxText(world, 'ตุ้บ!', [420, 1380], -8, 110, '#ffd41a', 0.5)),
  );
}

function* scOutro({world, tod}: Ctx): ThreadGenerator {
  tod(0);
  const dim = new Rect({position: [540, 960], width: 1400, height: 2400, fill: 'rgba(13,13,26,0.55)'});
  const w = new Stick({who: 'work', position: [330, 1700], scale: [1.2, 1.2], pose0: 'drop', expr0: 'tired'});
  w.extra = holdStack(10, 130);
  const boss = new Stick({who: 'boss', position: [790, 1700], scale: [-1.25, 1.25], pose0: 'cheer', expr0: 'happy'});
  const t1 = bigText('ใครเคยได้\nขึ้นเงินเดือนแบบนี้บ้าง?', 84, '#ffdc3c', '#141418', 10, {position: [540, 600], scale: 0});
  const t2 = bigText('คอมเมนต์เลย!', 80, '#ffffff', '#141418', 9, {position: [540, 900], scale: 0});
  const t3 = bigText('กดติดตามไว้ EP.5 มาแน่!', 60, '#7ee3ff', '#141418', 8, {position: [540, 1010], scale: 0});
  world.add([dim, w, boss, t1, t2, t3]);
  yield* all(
    delay(0.1, t1.scale(1, 0.4, easeOutBack)), delay(0.8, t2.scale(1, 0.4, easeOutBack)), delay(1.2, t3.scale(1, 0.4, easeOutBack)),
    delay(1.4, chain(t2.scale(1.08, 0.15), t2.scale(1, 0.15), t2.scale(1.08, 0.15), t2.scale(1, 0.15))),
  );
}

// ---------------------------------------------------------------- กล้อง (เวลา, ซูม, cx, cy, เอียง°, ตัดชน)
const SHOTCAM: Record<string, Key[]> = {
  r_ask: [[0, 1.1, 560, 1150, 0, 0], ['a0', 1.55, 400, 1020, 0, 1], ['b0', 1.6, 400, 1020, 0, 0], ['b0+0.05', 1.6, 790, 1010, 0, 1], [1, 1.65, 790, 1010, 0, 0]],
  r_deal: [[0, 1.12, 560, 1150, 0, 0], ['a0', 1.55, 780, 1010, 0, 1], ['b0-0.3', 1.6, 780, 1010, 0, 0], ['b0-0.25', 1.1, 540, 1100, 0, 1],
    ['a1', 1.15, 450, 1100, 0, 1], [1, 1.2, 450, 1100, -3, 0]],
  r_month: [[0, 1.12, 540, 1120, 0, 0], [1, 1.3, 560, 1080, 0, 0]],
  r_raise: [[0, 1.15, 500, 1150, 0, 0], ['a0', 1.35, 450, 1120, 0, 1], ['a1-0.5', 1.1, 560, 1120, 0, 1],
    ['a1', 1.4, 780, 1060, 0, 1], ['b1', 1.45, 780, 1060, 0, 0], ['b1+0.25', 1.05, 560, 1130, 0, 1], [1, 1.1, 560, 1140, 0, 0]],
  outro: [[0, 1.0, 540, 1056, 0, 0], [1, 1.0, 540, 1056, 0, 0]],
};

export default makeEpisode({
  name: 'raise', timeline: tl, title: 'เมื่อกล้า "ขอขึ้นเงินเดือน"...', ep: 'มนุษย์เงินเดือน EP.4',
  SCENES: {r_ask: scAsk, r_deal: scDeal, r_month: scMonth, r_raise: scRaise, outro: scOutro},
  SHOTCAM, IMPACT: {r_deal: [tl.shots[1].lines[0].b + 0.05]}, SHOUT: {r_deal: [0, 1], r_raise: [0]},
  SHOT_BG: {r_ask: 'office_day', r_deal: 'office_day', r_month: 'desk_day', r_raise: 'desk_night', outro: 'office_day'},
  BG_EXTRA: ['desk_sunset', 'desk_night'], FG: ['r_ask'], BOX: ['r_month'],
});
