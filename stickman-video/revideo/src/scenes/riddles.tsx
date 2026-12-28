// ปัญหาเชาว์ 10 ข้อ ตอบทันไหม? — เกมโชว์โต้ตอบกับคนดู (Revideo) คลิปเดียวจบ
// บท/เสียง: episodes/riddles.py  ->  python3 make_revideo_episode.py riddles episodes/riddles.py
import {Node, Rect, Txt} from '@revideo/2d';
import {ThreadGenerator, all, chain, createSignal, delay, easeOutBack, easeOutCubic, linear, loop} from '@revideo/core';
import tl from '../timelines/riddles.json';
import {INK, PB, T, fs, line} from '../lib/ink';
import {Stick} from '../lib/stick';
import {Ctx, FONT, Key, P, bigText, lt, makeEpisode, sfxText, shake, squash, talk} from '../lib/engine';

const SPEED_TICK = 1.15;                       // 1 วินาทีจริง = 1.15 วิในไทม์ไลน์ (ก่อนเร่ง)

// ---------------------------------------------------------------- ตัวละคร
const WX = 200, PX = 430, HX = 860;
const mkWork = () => new Stick({who: 'work', position: [WX, 1600], scale: [1.3, 1.3], pose0: 'stand', expr0: 'happy', talkFn: talk('WORK')});
const mkPloy = () => new Stick({who: 'work', shirt: '#f28bb3', hair: 'long', position: [PX, 1600], scale: [1.25, 1.25], pose0: 'stand', expr0: 'calm', talkFn: talk('PLOY')});
const mkHost = () => {
  const h = new Stick({who: 'boss', position: [HX, 1640], scale: [-1.45, 1.45], pose0: 'stand', expr0: 'grin', talkFn: talk('HOST')});
  h.extra = (c, _hl, hr) => { line(c, [[hr[0], hr[1]], [hr[0], hr[1] - 70]], 10); fs(c, new PB().arc(hr[0], hr[1] - 86, 22), '#3a3f50', 5); };
  return h;
};
const say = (st: {expr: (v: string) => void}, e: string) => (function* () { st.expr(e); })();
const run = (f: () => void) => (function* () { f(); })();
const pop = (n: Node, s = 1, d = 0.35) => n.scale(s, d, easeOutBack);

// ---------------------------------------------------------------- คะแนน (ต้นได้ 0 ตลอด = มุกวิ่ง)
const RES: Record<number, {ans: string; res: Record<string, boolean>}> = {
  1: {ans: 'หลุม', res: {WORK: false}},
  2: {ans: 'ต้น', res: {WORK: false}},
  3: {ans: 'ไก่ตัวผู้ไม่ออกไข่!', res: {PLOY: false}},
  4: {ans: 'ทุกเดือน', res: {WORK: false}},
  5: {ans: 'อันดับที่ 2', res: {WORK: false}},
  6: {ans: 'หนักเท่ากัน', res: {WORK: false, PLOY: true}},
  7: {ans: 'ไม้ขีด', res: {WORK: false}},
  8: {ans: 'หวี', res: {WORK: false}},
  9: {ans: 'ผ้าเช็ดตัว', res: {PLOY: true}},
};
const scoreBefore = (n: number, who: string) => {
  let s = 0; for (let i = 1; i < n; i++) if (RES[i]?.res[who]) s++; return s;
};

// ---------------------------------------------------------------- ฉากเกมโชว์
type Set = {w: Stick; p: Stick; h: Stick; bz: Record<string, ReturnType<typeof createSignal<number>>>; sw: Txt; sp: Txt};
function stage(world: Node, screen: Node, n: number | null): Set {
  const w = mkWork(), p = mkPloy(), h = mkHost();
  const bzW = createSignal(0), bzP = createSignal(0);
  const pod = P(c => {
    // ไฟสปอตไลต์
    for (const [x, k] of [[WX, bzW()], [PX, bzP()]] as const) {
      c.fillStyle = `rgba(255,240,150,${0.10 + 0.25 * k})`;
      c.beginPath(); c.moveTo(x - 30, 360); c.lineTo(x + 30, 360); c.lineTo(x + 170, 1640); c.lineTo(x - 170, 1640); c.closePath(); c.fill();
    }
    fs(c, new PB().rect(60, 1330, 520, 330), '#c9302c', 8);
    fs(c, new PB().rect(60, 1330, 520, 34), '#ffd41a', 6);
    for (const [x, k] of [[WX, bzW()], [PX, bzP()]] as const) {
      fs(c, new PB().rect(x - 46, 1300, 92, 34), '#3a3f50', 5);
      fs(c, new PB().m(x - 36, 1302).c(x - 36, 1250, x + 36, 1250, x + 36, 1302).z(), k > 0.5 ? '#ff3b3b' : '#9b1c1c', 5);
    }
  });
  const plate = (x: number, name: string, sc: number, col: string) => {
    const t = new Txt({text: `${name}  ${sc}`, fontFamily: FONT, fontWeight: 700, fontSize: 40, fill: '#ffffff'});
    world.add(new Node({position: [x, 1460], children: [new Rect({width: 190, height: 80, radius: 14, fill: col, stroke: INK, lineWidth: 5}), t]}));
    return t;
  };
  world.add([w, p, pod]);
  const sw = plate(WX, 'ต้น', n ? scoreBefore(n, 'WORK') : 0, '#2f7d3a');
  const sp = plate(PX, 'พลอย', n ? scoreBefore(n, 'PLOY') : 0, '#b03a72');
  world.add(h);
  if (n) {
    const tag = new Node({position: [930, 560], rotation: 6, children: [
      new Rect({width: 210, height: 100, radius: 18, fill: '#141418', stroke: '#ffd41a', lineWidth: 6}),
      new Txt({text: `ข้อ ${n}/10`, fontFamily: FONT, fontWeight: 700, fontSize: 46, fill: '#ffd41a'})]});
    screen.add(tag);
  }
  return {w, p, h, bz: {WORK: bzW, PLOY: bzP}, sw, sp};
}
/** ป้ายนับถอยหลังวงกลม */
function countdown(screen: Node, t0: number): {node: Node; run: ThreadGenerator} {
  const k = createSignal(0);
  const txt = new Txt({text: '5', fontFamily: FONT, fontWeight: 700, fontSize: 130, fill: '#ffffff'});
  const ring = P(c => {
    fs(c, new PB().arc(0, 0, 120), '#141418', 10, '#ffd41a');
    c.strokeStyle = '#ff4d4d'; c.lineWidth = 18; c.lineCap = 'round';
    c.beginPath(); c.arc(0, 0, 100, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (1 - k())); c.stroke();
  });
  const sub = new Txt({y: 170, text: 'คิดทันไหม? ⏳', fontFamily: FONT, fontWeight: 700, fontSize: 46, fill: '#ffffff', stroke: '#141418', lineWidth: 10, strokeFirst: true});
  const node = new Node({position: [540, 800], scale: 0, children: [ring, txt, sub]});
  screen.add(node);
  const total = 5 * SPEED_TICK;
  const runner = (function* (): ThreadGenerator {
    while (lt() < t0) yield;
    yield* node.scale(1, 0.3, easeOutBack);
    const kt = k(1, total, linear);
    yield* all(kt, (function* () {
      while (lt() < t0 + total) { const v = String(Math.max(1, 5 - Math.floor((lt() - t0) / SPEED_TICK))); if (txt.text() !== v) { txt.text(v); } yield; }
      txt.text('0');
    })());
    sub.text('หมดเวลา!');
    yield* squash(node as any, 0.15, 0.3);
  })();
  return {node, run: runner};
}

// ---------------------------------------------------------------- ฉาก
function* rHook({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [L0, L1] = [0, 1].map(i => S.lines[i]);
  const s = stage(world, screen, null);
  const big = bigText('10 ข้อ\nตอบทันไหม?', 110, '#ffd41a', '#141418', 12, {position: [540, 820], scale: 0, rotation: -4});
  screen.add(big);
  yield* all(
    delay(L0.a + 0.2, all(pop(big), s.h.toPose('cheer', 0.25), loop(3, () => chain(big.scale(1.06, 0.2), big.scale(1, 0.2))))),
    delay(L1.a - 0.2, big.scale(0, 0.2)),
    delay(L1.a, all(s.w.toPose('proud', 0.25), say(s.w, 'grin'), s.bz.WORK(1, 0.1))),
    delay(L1.a + 0.4, all(s.p.toPose('facepalm', 0.3), say(s.p, 'deadpan'))),
  );
}
const qScene = (n: number) => function* ({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const L0 = S.lines[0];
  const s = stage(world, screen, n);
  const cd = countdown(screen, L0.b + 0.1);
  yield* all(
    delay(L0.a, s.h.toPose('point', 0.25)),
    cd.run,
    delay(L0.b + 0.5, all(s.w.toPose('facepalm', 0.3), say(s.w, 'dizzy'), s.p.toPose('reach', 0.3), say(s.p, 'calm'))),
    delay(L0.b + 0.6, loop(6, () => chain(s.p.lean(4, 0.45), s.p.lean(-4, 0.45)))),
    delay(L0.b + 1.0, all(s.h.toPose('arms_crossed', 0.3), say(s.h, 'happy'))),
  );
};
const aScene = (n: number) => function* ({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const s = stage(world, screen, n);
  const R = RES[n];
  const hostI = S.lines.findIndex((L: any) => L.spk === 'HOST');
  const HL = S.lines[hostI];
  const ansCard = new Node({position: [500, 660], scale: 0, rotation: -3, children: [
    new Rect({layout: true, padding: [18, 40], radius: 24, fill: '#1f9d55', stroke: INK, lineWidth: 8, children: [
      new Txt({text: `เฉลย: ${R.ans}`, fontFamily: FONT, fontWeight: 700, fontSize: R.ans.length > 10 ? 54 : 68, fill: '#ffffff'})]})]});
  screen.add(ansCard);
  const who = (spk: string) => (spk === 'WORK' ? s.w : s.p);
  const tasks: ThreadGenerator[] = [];
  S.lines.forEach((L: any, i: number) => {
    if (L.spk === 'WORK' || L.spk === 'PLOY') {
      const st = who(L.spk), bz = s.bz[L.spk];
      if (i < hostI) tasks.push(delay(Math.max(0, L.a - 0.25), all(bz(1, 0.08), st.toPose('hold_up', 0.15, easeOutBack), say(st, L.spk === 'WORK' ? 'grin' : 'determined'))));
      else tasks.push(delay(L.a, all(st.toPose(R.res[L.spk] === false ? 'facepalm' : 'arms_crossed', 0.3), say(st, 'deadpan'))));
    }
  });
  // เฉลย: ติ๊ก/กากบาทเหนือหัว + อัปเดตคะแนน
  for (const [spk, ok] of Object.entries(R.res)) {
    const st = who(spk), x = spk === 'WORK' ? WX : PX;
    const mark = bigText(ok ? '✔' : '✘', 150, ok ? '#3ddc84' : '#ff3b3b', '#141418', 12, {position: [x, 850], scale: 0});
    world.add(mark);
    tasks.push(delay(HL.a, all(pop(mark), say(st, ok ? 'happy' : 'shock'), st.toPose(ok ? 'cheer' : 'shock', 0.2, easeOutBack), s.bz[spk](0, 0.2))));
    if (ok) tasks.push(delay(HL.a + 0.3, run(() => { const t = spk === 'WORK' ? s.sw : s.sp; t.text(`${spk === 'WORK' ? 'ต้น' : 'พลอย'}  ${scoreBefore(n, spk) + 1}`); })));
    if (!ok && spk === 'WORK') tasks.push(delay(HL.a + 0.2, shake(st, 0.5, 10)));
  }
  tasks.push(delay(HL.a + 0.35, pop(ansCard)));
  tasks.push(delay(HL.a, all(s.h.toPose(Object.values(R.res).some(v => v) ? 'cheer' : 'point', 0.25), say(s.h, 'grin'))));
  yield* all(...tasks);
};
function* rCliff({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [L0, L1] = [0, 1].map(i => S.lines[i]);
  const s = stage(world, screen, 10);
  const big = bigText('💬 พิมพ์คำตอบ\nในคอมเมนต์!', 84, '#ffffff', '#141418', 11, {position: [540, 820], scale: 0, rotation: -3});
  screen.add(big);
  yield* all(
    delay(Math.max(0, L0.a - 0.25), all(s.bz.WORK(1, 0.08), s.w.toPose('hold_up', 0.15, easeOutBack), say(s.w, 'angry'))),
    delay(L1.a, all(s.h.toPose('point', 0.25), say(s.h, 'grin'), s.w.toPose('facepalm', 0.3), say(s.w, 'deadpan'))),
    delay(L1.a + 0.6, all(pop(big), loop(4, () => chain(big.scale(1.06, 0.2), big.scale(1, 0.2))))),
  );
}
function* rOutro({world, tod}: Ctx): ThreadGenerator {
  tod(0);
  const dim = new Rect({position: [540, 960], width: 1400, height: 2400, fill: 'rgba(8,8,20,0.55)'});
  const w = new Stick({who: 'work', position: [300, 1720], scale: [1.05, 1.05], pose0: 'facepalm', expr0: 'deadpan'});
  const p = new Stick({who: 'work', shirt: '#f28bb3', hair: 'long', position: [520, 1720], scale: [1.0, 1.0], pose0: 'cheer', expr0: 'happy'});
  const h = mkHost(); h.position([780, 1720]); h.scale([-1.05, 1.05]);
  const t1 = bigText('คุณตอบถูก\nกี่ข้อ?', 96, '#ffdc3c', '#141418', 10, {position: [540, 560], scale: 0});
  const t2 = bigText('พิมพ์คะแนน + แท็กเพื่อน!', 62, '#ffffff', '#141418', 9, {position: [540, 860], scale: 0});
  const t3 = bigText('ต้น: 0 คะแนน 😅', 48, '#ff9b9b', '#141418', 8, {position: [300, 1000], scale: 0, rotation: -4});
  world.add([dim, w, p, h, t1, t2, t3]);
  yield* all(
    delay(0.1, pop(t1)), delay(0.8, pop(t2)), delay(1.6, pop(t3)),
    delay(1.4, chain(t2.scale(1.08, 0.15), t2.scale(1, 0.15), t2.scale(1.08, 0.15), t2.scale(1, 0.15))),
  );
}

// ---------------------------------------------------------------- กล้อง
const qCam: Key[] = [[0, 1.0, 540, 1060, 0, 0], ['b0', 1.0, 540, 1060, 0, 0], [1, 1.08, 540, 1000, 0, 0]];
const aCam = (n: number): Key[] => {
  const S = (tl as any).shots.find((x: any) => x.name === `a${n}`);
  const k: Key[] = [[0, 1.0, 540, 1060, 0, 0]];
  S.lines.forEach((L: any, i: number) => {
    const x = L.spk === 'WORK' ? 330 : L.spk === 'PLOY' ? 470 : 540;
    k.push([`a${i}`, L.spk === 'HOST' ? 1.0 : 1.3, x, L.spk === 'HOST' ? 1060 : 1120, 0, 1]);
  });
  k.push([1, 1.04, (k[k.length - 1][2] as number), (k[k.length - 1][3] as number), 0, 0]);
  return k;
};
const SCENES: Record<string, (c: Ctx) => ThreadGenerator> = {r_hook: rHook, q10: qScene(10), r_cliff: rCliff, outro: rOutro};
const SHOTCAM: Record<string, Key[]> = {
  r_hook: [[0, 1.0, 540, 1060, 0, 0], ['a1', 1.3, 330, 1120, 0, 1], [1, 1.32, 330, 1120, 0, 0]],
  q10: qCam,
  r_cliff: [[0, 1.0, 540, 1060, 0, 0], ['a0', 1.3, 330, 1120, 0, 1], ['a1', 1.0, 540, 1060, 0, 1], [1, 1.05, 540, 1040, 0, 0]],
  outro: [[0, 1.0, 540, 1056, 0, 0], [1, 1.0, 540, 1056, 0, 0]],
};
const SHOT_BG: Record<string, string> = {r_hook: 'meeting_day', q10: 'meeting_sunset', r_cliff: 'meeting_sunset', outro: 'meeting_day'};
for (let n = 1; n <= 9; n++) {
  SCENES[`q${n}`] = qScene(n); SCENES[`a${n}`] = aScene(n);
  SHOTCAM[`q${n}`] = qCam; SHOTCAM[`a${n}`] = aCam(n);
  SHOT_BG[`q${n}`] = 'meeting_day'; SHOT_BG[`a${n}`] = 'meeting_day';
}

export default makeEpisode({
  name: 'riddles', timeline: tl, title: 'ปัญหาเชาว์ 10 ข้อ ตอบทันไหม?', ep: 'เกมลับสมอง',
  SCENES, SHOTCAM, ONE_BUBBLE: true, IMPACT: {},
  SHOUT: {r_hook: [0], r_cliff: [1]},
  SHOT_BG,
});
