// "ประชุมแป๊บเดียว" — มนุษย์เงินเดือน EP2 (Revideo)
// บท/เสียง: episodes/ep02_meeting.py  ->  python3 make_revideo_episode.py meeting episodes/ep02_meeting.py
import {Node, Rect, Txt} from '@revideo/2d';
import {ThreadGenerator, all, chain, createSignal, delay, easeInCubic, easeInOutCubic, easeInQuad, easeOutBack, easeOutCubic, loop} from '@revideo/core';
import tl from '../timelines/meeting.json';
import {INK, PB, T, fs, lerp, seg} from '../lib/ink';
import {bang, clock, popLines, speedLines, sweat, swirl} from '../lib/props';
import {Stick} from '../lib/stick';
import {Ctx, FONT, Key, P, bgShow, bigText, lt, makeEpisode, puff, sfxText, shake, squash, talk} from '../lib/engine';

// ---------------------------------------------------------------- ของประกอบห้องประชุม
const slide = createSignal(1);                       // เลขสไลด์บนไวท์บอร์ด
/** ไวท์บอร์ด: ถ้า live=D จะอัปเดตเลขสไลด์ทุกเฟรม (ต้องเรียก follow ใน generator) */
let boardTxt: Txt | null = null;
function* follow(D: number): ThreadGenerator {
  while (lt() < D - 0.03) { boardTxt?.text(`สไลด์ ${Math.round(slide())}/248`); yield; }
}
function board(extra = '') {
  const n = new Node({position: [560, 800], children: [
    P(c => {
      fs(c, new PB().rect(-250, -175, 500, 330), '#fbfcff', 9);
      fs(c, new PB().rect(-250, 155, 500, 16), '#c9ced9', 5);
      c.fillStyle = 'rgba(40,80,200,0.55)'; c.fillRect(-200, -60, 130, 16); c.fillRect(-200, -20, 260, 12); c.fillRect(-200, 12, 200, 12);
      // กราฟแท่ง
      const h = [40, 70, 55, 95];
      h.forEach((v, i) => { c.fillStyle = ['#e94b3c', '#f6b93b', '#3cb371', '#3a7bd5'][i]; c.fillRect(90 + i * 34, 120 - v, 24, v); });
      fs(c, new PB().m(-240, 175).l(-280, 330), null, 9); fs(c, new PB().m(240, 175).l(280, 330), null, 9);
    }),
    new Txt({y: -118, fontFamily: FONT, fontWeight: 700, fontSize: 46, fill: '#141418', text: extra || `สไลด์ ${slide()}/248`}),
  ]});
  boardTxt = n.children()[1] as Txt;
  return n;
}
const table = () => P(c => {                         // โต๊ะประชุมฉากหน้า (บังขา)
  fs(c, new PB().m(470, 1430).l(1200, 1430).l(1200, 1475).l(470, 1475).z(), '#9a6b45', 7);
  fs(c, new PB().rect(500, 1475, 700, 700), '#7a5235', 7);
  c.fillStyle = 'rgba(255,255,255,0.18)'; c.fillRect(480, 1436, 700, 8);
  fs(c, new PB().rect(640, 1395, 120, 36), '#ffffff', 4);          // แก้วน้ำ/สมุด
  fs(c, new PB().rect(980, 1400, 150, 30), '#f4f0e6', 4);
});

// ---------------------------------------------------------------- ฉาก
function* scCall({world}: Ctx): ThreadGenerator {
  const work = new Stick({who: 'work', position: [330, 1640], scale: [1.5, 1.5], pose0: 'stand', expr0: 'normal', talkFn: talk('WORK')});
  const boss = new Stick({who: 'boss', position: [1300, 1640], scale: [-1.55, 1.55], pose0: 'run', expr0: 'happy', talkFn: talk('BOSS')});
  const sw = P(c => sweat(c, 420, 880, 1, 2), {opacity: 0});
  world.add([work, boss, sw, puff(800, 1640, 0.55, 0.8)]);
  boss.bob(0);
  yield* all(
    delay(0.05, boss.position.x(790, 0.5, easeOutCubic)), delay(0.05, boss.runSteps(4, 0.12)),
    delay(0.55, chain(boss.toPose('point', 0.25, easeOutBack), (function* () { boss.bob(1); })())),
    delay(0.55, squash(boss, 0.08, 0.3)),
    sfxText(world, 'ฟิ้ว!', [1000, 1150], 8, 96, '#ffffff', 0.3),
    delay(1.2, chain(work.toPose('shock', 0.2, easeOutBack), (function* () { work.expr('shock'); })())),
    delay(1.25, sw.opacity(1, 0.1)),
    delay(tl.shots[0].lines[1].a - 0.2, chain(work.toPose('stand', 0.3), (function* () { work.expr('tired'); })())),
  );
}

function* scStart({world, screen, S}: Ctx): ThreadGenerator {
  slide(1);
  const boss = new Stick({who: 'boss', position: [190, 1640], scale: [1.5, 1.5], pose0: 'stand', expr0: 'happy', talkFn: talk('BOSS')});
  const work = new Stick({who: 'work', position: [870, 1640], scale: [-1.4, 1.4], pose0: 'stand', expr0: 'normal', talkFn: talk('WORK')});
  const q = bigText('248 สไลด์!?', 96, '#ff4b3a', '#ffffff', 9, {position: [540, 720], rotation: -6, scale: 0});
  world.add([board(), boss, work, table()]); screen.add(q);
  const L = S.lines[0];
  yield* all(
    delay(0.3, boss.toPose('point', 0.3, easeOutBack)),
    delay(L.b + 0.15, q.scale(1, 0.25, easeOutBack)),
    delay(L.b + 0.15, chain(work.toPose('shock', 0.2, easeOutBack), (function* () { work.expr('shock'); })())),
    delay(L.b + 0.15, squash(work, -0.1, 0.35)),
  );
}

function* scLong({world, screen, S, tod}: Ctx): ThreadGenerator {
  const D = S.D;
  const boss = new Stick({who: 'boss', position: [190, 1640], scale: [1.5, 1.5], pose0: 'point', expr0: 'happy'});
  boss.talkFn = () => 0.5 + 0.5 * Math.sin(T() * 13);              // พูดไม่หยุด
  const work = new Stick({who: 'work', position: [870, 1640], scale: [-1.4, 1.4], pose0: 'stand', expr0: 'tired'});
  const clk = P(c => clock(c, 920, 560, lerp(0, 6 * 2 * Math.PI, seg(lt(), 0.2, D - 0.2))));
  world.add([board(), boss, work, table(), clk]);
  screen.add(P(c => speedLines(c, 0.22)));
  slide(1); tod(0.1);
  yield* all(
    follow(D),
    slide(87, D - 0.4, easeInOutCubic),
    tod(0.6, D, easeInOutCubic),
    delay(0.3, bgShow('meeting_sunset', D - 0.8)),
    delay(0.8, work.lean(-18, 1.4, easeInOutCubic)),                // ค่อยๆ ฟุบ
    delay(1.4, (function* () { work.expr('dizzy'); })()),
    delay(0.9, sfxText(world, 'Zzz', [1000, 930], 10, 70, '#bfe3ff', 0.7)),
    delay(2.1, sfxText(world, 'Zzz...', [1010, 900], -6, 80, '#bfe3ff', 0.7)),
  );
}

function* scQ({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.6); slide(248);
  const boss = new Stick({who: 'boss', position: [190, 1640], scale: [1.5, 1.5], pose0: 'stand', expr0: 'calm', talkFn: talk('BOSS')});
  const work = new Stick({who: 'work', position: [870, 1640], scale: [-1.4, 1.4], pose0: 'stand', expr0: 'dizzy', talkFn: talk('WORK')});
  work.lean(-18);
  const pl = P(c => popLines(c), {position: [700, 860], rotation: -40, scale: 0});
  world.add([board(), boss, work, table(), pl]);
  const L1 = S.lines[1];
  yield* all(
    delay(L1.a - 0.25, all(work.toPose('shock', 0.18, easeOutBack), (function* () { work.expr('determined'); work.gesture(2.5); })())),
    delay(L1.a - 0.25, chain(work.position.y(1590, 0.12, easeOutCubic), work.position.y(1640, 0.14, easeInCubic))),
    delay(L1.a - 0.2, pl.scale(0.9, 0.2, easeOutBack)),
    delay(L1.a, loop(4, () => chain(work.rotation(6, 0.1), work.rotation(-6, 0.1)))),   // ส่ายหัวรัวๆ "ไม่มีครับ"
  );
  work.rotation(0);
}

function* scEnd({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.6); slide(248);
  const rig = new Node({}); world.add(rig);
  const L0 = S.lines[0], L1 = S.lines[1];
  const boss = new Stick({who: 'boss', position: [190, 1640], scale: [1.5, 1.5], pose0: 'stand', expr0: 'grin', talkFn: talk('BOSS')});
  const work = new Stick({who: 'work', position: [870, 1640], scale: [-1.4, 1.4], pose0: 'stand', expr0: 'normal', talkFn: talk('WORK')});
  const b = P(c => bang(c), {position: [930, 700], rotation: 12, scale: 0});
  const sw = P(c => swirl(c), {position: [880, 1330], scale: 1.2, opacity: 0});
  rig.add([board('ภาค 2 !!'), boss, work, table(), b, sw]);
  yield* all(
    delay(L0.a + 0.3, boss.toPose('cheer', 0.3, easeOutBack)),
    delay(L0.b + 0.05, chain(work.toPose('shock', 0.15, easeOutBack), (function* () { work.expr('shock'); })())),
    delay(L0.b + 0.05, b.scale(1, 0.2, easeOutBack)),
    delay(L0.b + 0.05, shake(rig, 0.35, 14)),
    delay(L0.b + 0.3, work.position.y(2000, 0.32, easeInCubic)),                        // ไหลลงใต้โต๊ะ
    delay(L0.b + 0.35, (function* () { work.expr('dizzy'); })()),
    delay(L0.b + 0.65, sw.opacity(1, 0.15)),
    delay(L0.b + 0.55, sfxText(world, 'ตุ้บ!', [700, 1300], -8, 120, '#ffd41a', 0.5)),
    delay(L1.a - 0.3, work.toPose({la: [8, 4], ra: [176, 4], ll: [4, 0], rl: [-4, 0]}, 0.35, easeOutBack)),   // ยกมือสั่นๆ จากใต้โต๊ะ
    delay(L1.a, loop(6, () => chain(work.j['ra2'](12, 0.08), work.j['ra2'](-4, 0.08)))),
    delay(L1.a, (function* () { work.expr('tired'); })()),
  );
}

function* scOutro({world, tod}: Ctx): ThreadGenerator {
  tod(0);
  const dim = new Rect({position: [540, 960], width: 1400, height: 2400, fill: 'rgba(13,13,26,0.55)'});
  const w = new Stick({who: 'work', position: [330, 1700], scale: [1.2, 1.2], pose0: 'stand', expr0: 'tired'});
  const boss = new Stick({who: 'boss', position: [790, 1700], scale: [-1.25, 1.25], pose0: 'point', expr0: 'happy'});
  const t1 = bigText('ใครเคยโดน\n"ประชุมแป๊บเดียว"\nบ้าง?', 90, '#ffdc3c', '#141418', 10, {position: [540, 580], scale: 0});
  const t2 = bigText('คอมเมนต์เลย!', 80, '#ffffff', '#141418', 9, {position: [540, 930], scale: 0});
  const t3 = bigText('กดติดตามไว้ EP.3 มาแน่!', 60, '#7ee3ff', '#141418', 8, {position: [540, 1040], scale: 0});
  world.add([dim, w, boss, t1, t2, t3]);
  yield* all(
    delay(0.1, t1.scale(1, 0.4, easeOutBack)), delay(0.8, t2.scale(1, 0.4, easeOutBack)), delay(1.2, t3.scale(1, 0.4, easeOutBack)),
    delay(1.4, chain(t2.scale(1.08, 0.15), t2.scale(1, 0.15), t2.scale(1.08, 0.15), t2.scale(1, 0.15))),
  );
}

// ---------------------------------------------------------------- กล้อง (เวลา, ซูม, cx, cy, เอียง°, ตัดชน)
const SHOTCAM: Record<string, Key[]> = {
  m_call: [[0, 1.12, 560, 1150, 0, 0], ['a0', 1.65, 760, 1000, 0, 1], ['b0', 1.72, 760, 1000, 0, 0], ['a1', 1.7, 340, 1010, 0, 1], [1, 1.8, 340, 1010, 0, 0]],
  m_start: [[0, 1.1, 540, 1150, 0, 0], ['a0', 1.5, 380, 1020, 0, 1], ['b0', 1.55, 400, 1020, 0, 0], ['b0+0.1', 1.9, 640, 820, -4, 1], [1, 2.0, 640, 820, -4, 0]],
  m_long: [[0, 1.12, 540, 1120, 0, 0], [1, 1.3, 600, 1080, 0, 0]],
  m_q: [[0, 1.15, 540, 1150, 0, 0], ['a0', 1.6, 300, 1020, 0, 1], ['b0', 1.65, 300, 1020, 0, 0], ['a1-0.25', 1.75, 860, 1040, 4, 1], [1, 1.85, 860, 1040, 4, 0]],
  m_end: [[0, 1.12, 540, 1150, 0, 0], ['a0', 1.6, 330, 1000, 0, 1], ['b0', 1.65, 330, 1000, 0, 0], ['b0+0.05', 1.2, 600, 1150, 0, 1],
    ['a1', 1.25, 600, 1150, 0, 0], ['a1-0.3', 1.6, 860, 1330, -4, 1], [1, 1.7, 860, 1330, -4, 0]],
  outro: [[0, 1.0, 540, 1056, 0, 0], [1, 1.0, 540, 1056, 0, 0]],
};

export default makeEpisode({
  name: 'meeting', timeline: tl, title: 'เมื่อหัวหน้าบอก "ประชุมแป๊บเดียว"...', ep: 'มนุษย์เงินเดือน EP.2',
  SCENES: {m_call: scCall, m_start: scStart, m_long: scLong, m_q: scQ, m_end: scEnd, outro: scOutro},
  SHOTCAM, IMPACT: {}, SHOUT: {m_call: [0], m_end: [0]},
  SHOT_BG: {m_call: 'office_day', m_start: 'meeting_day', m_long: 'meeting_day', m_q: 'meeting_sunset', m_end: 'meeting_sunset', outro: 'meeting_day'},
  BG_EXTRA: ['meeting_sunset'], FG: ['m_call'], BOX: ['m_long'],
});
