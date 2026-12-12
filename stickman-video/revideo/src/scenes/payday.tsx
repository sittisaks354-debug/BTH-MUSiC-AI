// "เงินเดือนออก" — มนุษย์เงินเดือน EP3 (Revideo)
// บท/เสียง: episodes/ep03_payday.py  ->  python3 make_revideo_episode.py payday episodes/ep03_payday.py
import {Node, Rect, Txt} from '@revideo/2d';
import {ThreadGenerator, all, chain, createSignal, delay, easeInCubic, easeInOutCubic, easeInQuad, easeOutBack, easeOutCubic, loop} from '@revideo/core';
import tl from '../timelines/payday.json';
import {INK, PB, T, fs} from '../lib/ink';
import {bang, popLines, sweat, swirl} from '../lib/props';
import {Pose, Stick} from '../lib/stick';
import {Ctx, FONT, Key, P, bigText, lt, makeEpisode, puff, sfxText, shake, squash, talk} from '../lib/engine';

// ---------------------------------------------------------------- ของประกอบ: เงิน มือถือ บิล ปฏิทิน
const PHONE: Pose = {la: [8, 4], ra: [40, 130], ll: [4, 0], rl: [-4, 0]};          // ยกมือถือขึ้นดู
const phoneIn = (c: CanvasRenderingContext2D, _hl: [number, number], hr: [number, number]) => {
  c.save(); c.translate(hr[0] + 8, hr[1] - 30); c.rotate(-0.15);
  fs(c, new PB().rect(-26, -46, 52, 92), '#22263a', 5);
  c.fillStyle = `rgba(140,230,255,${0.75 + 0.25 * Math.sin(T() * 6)})`; c.fillRect(-19, -37, 38, 70);
  c.restore();
};

/** ธนบัตร (wing=true มีปีกกระพือ บินหนี) */
function note(c: CanvasRenderingContext2D, wing = false) {
  if (wing) {
    const f = Math.sin(T() * 28) * 0.6;
    for (const s of [-1, 1]) {
      c.save(); c.translate(s * 46, -18); c.rotate(s * (-0.5 + f));
      fs(c, new PB().arc(s * 32, -8, 40, 17).z(), '#ffffff', 4); c.restore();
    }
  }
  fs(c, new PB().rect(-60, -32, 120, 64), '#5cbf6a', 5);
  fs(c, new PB().arc(0, 0, 19).z(), '#9be8a6', 3);
  c.fillStyle = INK; c.font = `700 28px ${FONT}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('฿', 0, 2);
}
/** ฝนแบงก์ร่วง (เริ่มที่ t0 วินาทีในช็อต) */
const moneyRain = (t0: number) => P(c => {
  const u = lt() - t0; if (u < 0) return;
  for (let k = 0; k < 16; k++) {
    const x = 60 + ((k * 137) % 960), y = 250 + u * 650 - ((k * 211) % 520);
    if (y < 200 || y > 1700) continue;
    c.save(); c.translate(x + Math.sin(u * 3 + k) * 30, y); c.rotate(Math.sin(u * 4 + k) * 0.7); c.scale(0.8, 0.8); note(c); c.restore();
  }
});

const bal = createSignal(15000);
const fmt = (v: number) => Math.round(v).toLocaleString('en-US');
/** กล่องยอดเงิน (บนจอ) */
let balTxt: Txt | null = null;
function* followBal(D: number): ThreadGenerator {
  while (lt() < D - 0.03) { balTxt?.text(`฿ ${fmt(bal())}`); balTxt?.fill(bal() < 2000 ? '#ff5a5a' : '#5dff9a'); yield; }
}
const counter = (pos: [number, number]) => {
  balTxt = new Txt({y: 24, text: '฿ 15,000', fontFamily: FONT, fontWeight: 700, fontSize: 76, fill: '#5dff9a'});
  return new Node({position: pos, scale: 0, children: [
    new Rect({width: 640, height: 160, radius: 32, fill: '#141826', stroke: '#7ee3ff', lineWidth: 6}),
    new Txt({y: -42, text: 'ยอดเงินคงเหลือ', fontFamily: FONT, fontWeight: 700, fontSize: 34, fill: '#9fb3d9'}),
    balTxt,
  ]});
};
/** การ์ดแจ้งเตือนธนาคาร (บนจอ) */
const bankCard = (pos: [number, number]) => new Node({position: pos, scale: 0, rotation: 3, children: [
  new Rect({width: 470, height: 190, radius: 30, fill: '#ffffff', stroke: INK, lineWidth: 7}),
  new Rect({x: -170, y: -40, width: 70, height: 70, radius: 18, fill: '#2bb673', stroke: INK, lineWidth: 4,
    children: [new Txt({text: '฿', fontFamily: FONT, fontWeight: 700, fontSize: 46, fill: '#ffffff'})]}),
  new Txt({x: 40, y: -42, text: 'แจ้งเตือนธนาคาร', fontFamily: FONT, fontWeight: 700, fontSize: 32, fill: '#6b7280'}),
  new Txt({y: 38, text: 'เงินเข้า +15,000 บาท', fontFamily: FONT, fontWeight: 700, fontSize: 50, fill: '#13914f'}),
]});
/** บิล: บินเข้ามาแปะรอบตัว */
function bill(name: string, amt: number, pos: [number, number], rot: number) {
  return new Node({position: [pos[0] + (pos[0] < 540 ? -800 : 800), pos[1] - 250], rotation: rot * 4, children: [
    new Rect({width: 300, height: 176, radius: 10, fill: '#fffdf5', stroke: INK, lineWidth: 6}),
    new Rect({y: -64, width: 294, height: 44, fill: '#e8262f'}),
    new Txt({y: -64, text: 'ใบแจ้งหนี้', fontFamily: FONT, fontWeight: 700, fontSize: 28, fill: '#ffffff'}),
    new Txt({y: -6, text: name, fontFamily: FONT, fontWeight: 700, fontSize: 40, fill: '#141418'}),
    new Txt({y: 50, text: `-${amt.toLocaleString('en-US')}`, fontFamily: FONT, fontWeight: 700, fontSize: 48, fill: '#e8262f'}),
  ]});
}
/** ปฏิทินบนผนัง: วันที่ 1 (เงินเดือนออก) */
function calendar(pos: [number, number]) {
  const left = new Txt({y: 100, text: 'อีก 29 วัน!!', fontFamily: FONT, fontWeight: 700, fontSize: 40, fill: '#e8262f', opacity: 0});
  const n = new Node({position: pos, rotation: -3, children: [
    new Rect({width: 230, height: 270, radius: 10, fill: '#ffffff', stroke: INK, lineWidth: 7}),
    new Rect({y: -105, width: 224, height: 54, fill: '#e8262f'}),
    new Txt({y: -105, text: 'วันที่', fontFamily: FONT, fontWeight: 700, fontSize: 32, fill: '#ffffff'}),
    new Txt({y: 0, text: '1', fontFamily: FONT, fontWeight: 700, fontSize: 130, fill: '#141418'}),
    left,
  ]});
  return {n, left};
}

// ---------------------------------------------------------------- ฉาก
function* scPay({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0); bal(15000);
  const w = new Stick({who: 'work', position: [420, 1640], scale: [1.5, 1.5], pose0: 'stand', expr0: 'normal', talkFn: talk('WORK')});
  w.extra = phoneIn; w.setPose(PHONE);
  const card = bankCard([560, 560]);
  world.add([w, moneyRain(S.lines[0].a + 0.1)]); screen.add(card);
  const L = S.lines[0];
  yield* all(
    delay(0.3, card.scale(1, 0.25, easeOutBack)),
    delay(0.3, sfxText(world, 'ติ๊ง!', [760, 1230], 8, 90, '#7ee3ff', 0.35)),
    delay(0.45, () => w.expr('shock')),
    delay(0.45, squash(w, -0.08, 0.3)),
    delay(L.a - 0.15, all(w.toPose('cheer', 0.25, easeOutBack), (function* () { w.expr('happy'); w.extra = null; })())),
    delay(L.a - 0.15, chain(w.position.y(1560, 0.18, easeOutCubic), w.position.y(1640, 0.18, easeInCubic), squash(w, 0.12, 0.3))),
    delay(L.a - 0.1, card.scale(0, 0.2)),
    delay(L.a + 0.1, sfxText(world, 'เย้!!', [180, 1050], -10, 100, '#7cff6b', 0.6)),
  );
}

const BILLS: [string, number, [number, number], number][] = [
  ['ค่าเช่าห้อง', 5000, [230, 1000], -8], ['บัตรเครดิต', 6000, [850, 1040], 7],
  ['ผ่อนมือถือ', 2500, [235, 1360], 6], ['ค่าน้ำค่าไฟ', 1200, [855, 1390], -6],
];
const LAND = [0.35, 0.95, 1.55, 2.15];

function* scBills({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0.15); bal(15000);
  const w = new Stick({who: 'work', position: [540, 1640], scale: [1.5, 1.5], pose0: 'stand', expr0: 'happy', talkFn: talk('WORK')});
  w.extra = phoneIn; w.setPose(PHONE);
  const cnt = counter([540, 330]); cnt.scale(1);
  const sw = P(c => sweat(c, 630, 880, 1, 3), {opacity: 0});
  const bills = BILLS.map(b => bill(b[0], b[1], b[2], b[3]));
  world.add([w, ...bills, sw]); screen.add(cnt);
  let left = 15000;
  const hits = BILLS.map((b, i) => {
    left -= b[1]; const v = left;
    return delay(LAND[i] - 0.3, all(
      bills[i].position(b[2], 0.3, easeOutCubic), bills[i].rotation(b[3], 0.3, easeOutCubic),
      delay(0.3, all(bal(v, 0.3, easeOutCubic), squash(w, -0.06, 0.25), shake(world, 0.2, 8),
        chain(cnt.scale(1.12, 0.08), cnt.scale(1, 0.15)))),
    ));
  });
  const L = S.lines[0];
  yield* all(
    followBal(S.D),
    ...hits,
    delay(LAND[1], all(w.toPose('shock', 0.2, easeOutBack), (function* () { w.expr('shock'); })())),
    delay(LAND[1] + 0.1, sw.opacity(1, 0.1)),
    delay(LAND[3] + 0.3, sfxText(screen, 'เหลือ ฿300!?', [540, 520], -5, 84, '#ff4b3a', 0.7)),
    delay(L.a, loop(4, () => chain(w.rotation(5, 0.09), w.rotation(-5, 0.09)))),
  );
  w.rotation(0);
}

function* scLeft({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.45); bal(300);
  const L = S.lines[0];
  const cal = calendar([300, 1200]);
  const w = new Stick({who: 'work', position: [960, 1700], scale: [1.3, 1.3], rotation: -88, pose0: 'stand', expr0: 'tired', talkFn: talk('WORK')});
  w.extra = phoneIn;
  world.add([cal.n, w, puff(720, 1700, 0.05, 1.2)]);
  yield* all(
    delay(0.25, w.toPose('reach', 0.4, easeOutBack)),
    delay(0.3, sfxText(world, '฿300', [640, 1340], -8, 96, '#ff4b3a', 0.8)),
    delay(L.b - 0.6, cal.left.opacity(1, 0.25)),
    delay(L.b - 0.6, chain(cal.n.scale(1.15, 0.15, easeOutBack), cal.n.scale(1, 0.2))),
  );
}

function* scBoss({world, S, tod}: Ctx): ThreadGenerator {
  tod(0.5);
  const L0 = S.lines[0], L1 = S.lines[1];
  const rig = new Node({}); world.add(rig);
  const w = new Stick({who: 'work', position: [330, 1640], scale: [1.5, 1.5], pose0: 'stand', expr0: 'tired', talkFn: talk('WORK')});
  w.setPose('drop');
  const boss = new Stick({who: 'boss', position: [1300, 1640], scale: [-1.55, 1.55], pose0: 'run', expr0: 'happy', talkFn: talk('BOSS')});
  const b = P(c => bang(c), {position: [560, 960], rotation: 10, scale: 0});
  const fly = P(c => note(c, true), {position: [420, 1200], scale: 0});
  const sw = P(c => swirl(c), {position: [760, 1540], scale: 1.3, opacity: 0});
  rig.add([w, boss, b, fly, sw, puff(800, 1640, 0.55, 0.8), puff(560, 1660, L1.b + 0.8, 1.3)]);
  boss.bob(0);
  yield* all(
    delay(0.05, boss.position.x(800, 0.5, easeOutCubic)), delay(0.05, boss.runSteps(4, 0.12)),
    delay(0.55, chain(boss.toPose('point', 0.25, easeOutBack), (function* () { boss.bob(1); })())),
    sfxText(world, 'ฟิ้ว!', [1000, 1150], 8, 90, '#ffffff', 0.3),
    delay(L0.b + 0.05, all(w.toPose('shock', 0.18, easeOutBack), (function* () { w.expr('shock'); })())),
    delay(L0.b + 0.05, b.scale(1, 0.2, easeOutBack)),
    delay(L0.b + 0.05, shake(rig, 0.35, 14)),
    delay(L1.a - 0.2, all(w.toPose('drop', 0.3), (function* () { w.expr('tired'); })())),
    delay(L1.b + 0.1, all(fly.scale(1, 0.2, easeOutBack), fly.position([1250, 760], 1.2, easeInQuad))),      // เงิน 300 บินหนี
    delay(L1.b + 0.15, sfxText(world, 'บ๊ายบาย~', [640, 1130], 6, 70, '#ffffff', 0.7)),
    delay(L1.b + 0.5, w.rotation(88, 0.35, easeInQuad)),
    delay(L1.b + 0.5, w.position.x(190, 0.35, easeInQuad)),
    delay(L1.b + 0.2, boss.position.x(950, 0.35, easeOutCubic)),
    delay(L1.b + 0.5, w.toPose('stand', 0.3)),
    delay(L1.b + 0.8, all(sw.opacity(1, 0.15), (function* () { w.expr('dizzy'); boss.expr('grin'); })())),
  );
}

function* scOutro({world, tod}: Ctx): ThreadGenerator {
  tod(0);
  const dim = new Rect({position: [540, 960], width: 1400, height: 2400, fill: 'rgba(13,13,26,0.55)'});
  const w = new Stick({who: 'work', position: [330, 1700], scale: [1.2, 1.2], pose0: 'drop', expr0: 'tired'});
  const boss = new Stick({who: 'boss', position: [790, 1700], scale: [-1.25, 1.25], pose0: 'arms_crossed', expr0: 'grin'});
  const t1 = bigText('ใครเงินเดือนหมดไว\nแบบนี้บ้าง?', 96, '#ffdc3c', '#141418', 10, {position: [540, 600], scale: 0});
  const t2 = bigText('คอมเมนต์เลย!', 80, '#ffffff', '#141418', 9, {position: [540, 900], scale: 0});
  const t3 = bigText('กดติดตามไว้ EP.4 มาแน่!', 60, '#7ee3ff', '#141418', 8, {position: [540, 1010], scale: 0});
  world.add([dim, w, boss, t1, t2, t3]);
  yield* all(
    delay(0.1, t1.scale(1, 0.4, easeOutBack)), delay(0.8, t2.scale(1, 0.4, easeOutBack)), delay(1.2, t3.scale(1, 0.4, easeOutBack)),
    delay(1.4, chain(t2.scale(1.08, 0.15), t2.scale(1, 0.15), t2.scale(1.08, 0.15), t2.scale(1, 0.15))),
  );
}

// ---------------------------------------------------------------- กล้อง (เวลา, ซูม, cx, cy, เอียง°, ตัดชน)
const SHOTCAM: Record<string, Key[]> = {
  p_pay: [[0, 1.12, 540, 1150, 0, 0], [0.3, 1.2, 520, 1120, 0, 0], ['a0', 1.35, 440, 1080, 0, 1], [1, 1.45, 440, 1080, 3, 0]],
  p_bills: [[0, 1.08, 540, 1100, 0, 0], ['a0', 1.3, 540, 1080, 0, 1], [1, 1.36, 540, 1080, 0, 0]],
  p_left: [[0, 1.12, 560, 1300, 0, 0], ['a0', 1.3, 560, 1380, 0, 1], [1, 1.36, 560, 1380, 2, 0]],
  p_boss: [[0, 1.12, 560, 1150, 0, 0], ['a0', 1.6, 790, 1010, 0, 1], ['b0', 1.65, 790, 1010, 0, 0], ['b0+0.05', 1.2, 560, 1150, 0, 1],
    ['a1', 1.6, 340, 1010, 0, 1], ['b1+0.05', 1.65, 340, 1010, 0, 0], ['b1+0.1', 1.0, 560, 1100, 0, 1], [1, 1.04, 560, 1120, 0, 0]],
  outro: [[0, 1.0, 540, 1056, 0, 0], [1, 1.0, 540, 1056, 0, 0]],
};

export default makeEpisode({
  name: 'payday', timeline: tl, title: 'เมื่อ "เงินเดือนออก"...', ep: 'มนุษย์เงินเดือน EP.3',
  SCENES: {p_pay: scPay, p_bills: scBills, p_left: scLeft, p_boss: scBoss, outro: scOutro},
  SHOTCAM, IMPACT: {p_boss: [tl.shots[3].lines[0].b + 0.05]}, SHOUT: {p_bills: [0], p_boss: [0]},
  SHOT_BG: {p_pay: 'office_day', p_bills: 'desk_day', p_left: 'desk_sunset', p_boss: 'desk_sunset', outro: 'office_day'},
  FG: ['p_pay'],
});
