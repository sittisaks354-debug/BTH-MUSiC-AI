// "งานด่วน" — มนุษย์เงินเดือน EP1 (Revideo)  เสียง/จังหวะ: python3 revideo/export_timeline.py
import {Node, Rect} from '@revideo/2d';
import {ThreadGenerator, all, chain, delay, easeInCubic, easeInOutCubic, easeInQuad, easeOutBack, easeOutCubic} from '@revideo/core';
import tl from '../timelines/office.json';
import {PB, fs, lerp, seg} from '../lib/ink';
import {bang, clock, cup, desk, flyingPaper, monitor, papers, popLines, speedLines, sweat, swirl} from '../lib/props';
import {Stick} from '../lib/stick';
import {Ctx, Key, P, bgShow, bigText, holdStack, lt, makeEpisode, puff, sfxText, shake, squash, talk} from '../lib/engine';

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

// ---------------------------------------------------------------- ฉาก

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

export default makeEpisode({
  name: 'office', timeline: tl, title: 'เมื่อหัวหน้าสั่ง "งานด่วน"...', ep: 'มนุษย์เงินเดือน EP.1',
  SCENES: {order: scOrder, rush: c => scRush(c), timelapse: c => scRush(c, true), done: scDone, more: scMore,
    collapse: scCollapse, resign: scResign, outro: scOutro},
  SHOTCAM, IMPACT: {order: [0.75], more: [1.75], collapse: [0.75]}, SHOUT: {order: [0], more: [0], resign: [1]},
  SHOT_BG: {order: 'office_day', rush: 'desk_day', timelapse: 'desk_day', done: 'office_night', more: 'office_night',
    collapse: 'office_night', resign: 'office_night', outro: 'office_day'},
  FG: ['order', 'done', 'more'], BOX: ['timelapse'], BG_EXTRA: ['desk_sunset', 'desk_night'],
});
