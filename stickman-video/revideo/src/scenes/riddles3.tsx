// ปัญหาเชาว์ ภาค 2 v2 (ไอคอนเฉลย, อีโมจิรีแอค, ขอบแดงนับถอยหลัง, ป้ายคะแนนเด้ง) — ต่อยอดจาก v2 (พลังสูง) — ตัวละคร/เกมโชว์เดิม + เอฟเฟกต์สไตล์ Remotion:
// แสงหมุนเวที, คำถามเด้งทีละคำ, นับถอยหลังเต้น, ตราประทับ ผิด/ถูก, การ์ดเฉลยพลิก, พลุกระดาษ
// บท/เสียง: episodes/riddles3.py  ->  python3 make_revideo_episode.py riddles3 episodes/riddles3.py
import {Layout, Node, Rect, Txt} from '@revideo/2d';
import {ThreadGenerator, all, chain, createSignal, delay, easeInCubic, easeOutBack, easeOutCubic, linear, loop, waitFor} from '@revideo/core';
import tl from '../timelines/riddles3.json';
import {INK, PB, T, fs, line} from '../lib/ink';
import {Stick} from '../lib/stick';
import {Ctx, FONT, Key, P, bigText, lt, makeEpisode, sfxText, shake, squash, talk} from '../lib/engine';

const SPEED_TICK = 1.22;                       // 1 วินาทีจริง = 1.22 วิในไทม์ไลน์ (ก่อนเร่ง)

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

// ---------------------------------------------------------------- คะแนน (ต้นได้คะแนนแรกข้อ 8)
const RES: Record<number, {ans: string; icon?: string; res: Record<string, boolean>}> = {
  1: {ans: 'โต๊ะ', icon: '🪑', res: {WORK: false}},
  2: {ans: 'ดินสอ', icon: '✏️', res: {WORK: false}},
  3: {ans: 'ไม่มีควัน!', icon: '🚆', res: {PLOY: false}},
  4: {ans: 'หัวล้าน', icon: '👨‍🦲', res: {WORK: false}},
  5: {ans: 'แผนที่', icon: '🗺️', res: {WORK: false, PLOY: true}},
  6: {ans: 'อายุ', icon: '🎂', res: {WORK: false}},
  7: {ans: '1 วัน', icon: '🥳', res: {WORK: false}},
  8: {ans: '5 นาที', icon: '⏱️', res: {WORK: true}},
  9: {ans: 'ความมืด', icon: '🙈', res: {PLOY: true}},
};
const scoreBefore = (n: number, who: string) => {
  let s = 0; for (let i = 1; i < n; i++) if (RES[i]?.res[who]) s++; return s;
};


// ---------------------------------------------------------------- เอฟเฟกต์ใหม่ (สไตล์ Remotion)
type Mood = 'q' | 'a' | 'c';
const MOOD: Record<Mood, [string, string]> = {
  q: ['rgba(130,70,255,0.50)', 'rgba(30,10,80,0.40)'],     // ม่วง = ช่วงถาม/คิด
  a: ['rgba(255,196,40,0.45)', 'rgba(110,50,0,0.32)'],     // ทอง = เฉลย
  c: ['rgba(255,60,130,0.50)', 'rgba(80,0,40,0.40)'],      // ชมพูแดง = ชวนคอมเมนต์
};
/** ไฟเวทีเกมโชว์: โทนสีตามอารมณ์ + ลำแสงหมุน + โบเก้ลอยขึ้น (อยู่หลังตัวละคร) */
const rays = (m: Mood) => P(c => {
  const t = lt(), [c1, c2] = MOOD[m];
  const g = c.createRadialGradient(540, 760, 60, 540, 760, 1500);
  g.addColorStop(0, c1); g.addColorStop(1, c2); c.fillStyle = g; c.fillRect(-500, -500, 2100, 3000);
  c.save(); c.translate(540, 760); c.rotate(t * 0.35); c.fillStyle = 'rgba(255,255,255,0.09)';
  for (let i = 0; i < 16; i++) { c.rotate((Math.PI * 2) / 16); c.beginPath(); c.moveTo(0, 0); c.lineTo(-140, -1900); c.lineTo(140, -1900); c.closePath(); c.fill(); }
  c.restore();
  c.fillStyle = 'rgba(255,255,255,0.13)';
  for (let i = 0; i < 16; i++) {
    const x = (i * 271) % 1080, y = 2100 - ((((i * 433) % 2100) + t * (50 + (i % 4) * 30)) % 2100);
    c.beginPath(); c.arc(x, y, 10 + (i % 5) * 8, 0, Math.PI * 2); c.fill();
  }
});
/** พลุกระดาษระเบิดจากจุด (x,y) ที่เวลา t0 ของช็อต */
const CONF = ['#ffd41a', '#ff3d6e', '#4dd8ff', '#7cff6b', '#ffffff', '#b07cff'];
const confetti = (x: number, y: number, t0: number, n = 70) => P(c => {
  const t = lt() - t0; if (t < 0 || t > 2.6) return;
  for (let i = 0; i < n; i++) {
    const a = i * 2.39996, v = 650 + (i % 7) * 140;
    const px = x + Math.cos(a) * v * t, py = y + Math.sin(a) * v * t * 0.8 + 1300 * t * t;
    c.save(); c.translate(px, py); c.rotate(i + t * 12); c.globalAlpha = Math.max(0, 1 - t / 2.6);
    c.fillStyle = CONF[i % CONF.length]; c.fillRect(-11, -17, 22, 34); c.restore();
  }
});
/** การ์ดคำถามกระจก + คำเด้งทีละคำตามเสียงพากย์ (แทนลูกโป่งคำพูด) */
function qCard(screen: Node, L: any, n: number, cdT: number): ThreadGenerator {
  const rows = (L.txt as string).split('\n').map((r, i) => (i === 0 ? r.replace(/^ข้อ \d+(\s*\(ยากสุด!\))?:?\s*/, '') : r)).filter(r => r.trim());
  const maxLen = Math.max(...rows.map(r => r.length));
  const size = Math.min(82, Math.floor(900 / (maxLen * 0.52)));
  const words: Txt[] = [];
  const rowNodes = rows.map((r, ri) => new Layout({layout: true, direction: 'row', gap: 18, justifyContent: 'center',
    children: r.split(' ').filter(w => w).map(w => {
      const t = new Txt({text: w, fontFamily: FONT, fontWeight: 700, fontSize: size, fill: ri === rows.length - 1 ? '#ffe14d' : '#ffffff',
        stroke: '#141418', lineWidth: 14, strokeFirst: true, lineHeight: size * 1.32, scale: 0});
      words.push(t); return t;
    })}));
  const head = new Txt({text: n === 10 ? 'ข้อ 10/10 · ยากสุด!' : `ข้อ ${n}/10`, fontFamily: FONT, fontWeight: 700, fontSize: 46,
    fill: n === 10 ? '#ff6b8a' : '#ffd41a'});
  const card = new Rect({layout: true, direction: 'column', alignItems: 'center', gap: 4, padding: [26, 46, 34, 46], radius: 44,
    fill: 'rgba(18,12,40,0.78)', stroke: '#ffd41a', lineWidth: 6, shadowColor: 'rgba(0,0,0,0.4)', shadowOffset: [0, 14],
    children: [head, ...rowNodes]});
  const node = new Node({position: [540, 520], scale: 0, children: [card]});
  screen.add(node);
  const step = Math.max(0.12, (L.b - L.a) / Math.max(1, words.length));
  return all(
    delay(Math.max(0, L.a - 0.3), node.scale(1, 0.3, easeOutBack)),
    ...words.map((w, i) => delay(L.a + i * step, w.scale(1, 0.22, easeOutBack))),
    delay(cdT - 0.25, all(node.position([540, 395], 0.35, easeOutCubic), node.scale(0.7, 0.35, easeOutCubic))),
  );
}
/** ตราประทับ ✘ ผิด! / ✔ ถูก! กระแทกกลางจอ */
function* stamp(screen: Node, ok: boolean): ThreadGenerator {
  const n = bigText(ok ? '✔ ถูก!' : '✘ ผิด!', 180, ok ? '#3ddc84' : '#ff3b3b', '#141418', 15, {position: [540, 760], rotation: -10, scale: 2.6, opacity: 0});
  screen.add(n);
  yield* all(n.scale(1, 0.16, easeInCubic), n.opacity(1, 0.08));
  yield* squash(n as any, 0.1, 0.2);
  yield* waitFor(0.35);
  yield* all(n.opacity(0, 0.2), n.scale(1.25, 0.2));
  n.remove();
}
/** การ์ดเฉลยพลิก: ด้านหลัง "?" สีม่วง -> พลิกเป็นคำตอบสีทอง */
function* flipCard(screen: Node, ans: string, icon?: string): ThreadGenerator {
  const back = new Rect({position: [540, 620], width: 560, height: 300, radius: 40, fill: '#5b3fd6', stroke: INK, lineWidth: 9, scale: [0, 1],
    children: [new Txt({text: '?', fontFamily: FONT, fontWeight: 700, fontSize: 200, fill: '#ffffff'})]});
  const front = new Node({position: [540, 620], scale: [0, 1], children: [
    new Rect({layout: true, direction: 'column', alignItems: 'center', padding: [20, 64, 30, 64], radius: 40, fill: '#ffd23f', stroke: INK, lineWidth: 9,
      shadowColor: 'rgba(0,0,0,0.4)', shadowOffset: [0, 16], children: [
        new Txt({text: 'คำตอบคือ', fontFamily: FONT, fontWeight: 700, fontSize: 44, fill: '#8a5a00'}),
        new Txt({text: ans, fontFamily: FONT, fontWeight: 700, fontSize: ans.length > 10 ? 70 : 104, fill: '#141418', lineHeight: (ans.length > 10 ? 70 : 104) * 1.25}),
      ]})]});
  screen.add([back, front]);
  const ic = icon ? new Txt({text: icon, fontFamily: FONT, fontSize: 190, position: [190, 600], rotation: -10, scale: 0}) : null;
  if (ic) screen.add(ic);
  yield* back.scale([1, 1], 0.14, easeOutCubic);
  yield* back.scale([0, 1], 0.13, easeInCubic);
  back.remove();
  yield* all(front.scale([1, 1], 0.28, easeOutBack), ic ? delay(0.12, ic.scale(1, 0.3, easeOutBack)) : waitFor(0));
  if (ic) yield* all(loop(2, () => chain(front.scale(1.06, 0.18), front.scale(1, 0.18))), loop(2, () => chain(ic.rotation(6, 0.18), ic.rotation(-10, 0.18))));
  else yield* loop(2, () => chain(front.scale(1.06, 0.18), front.scale(1, 0.18)));
}
/** หน้าจอกะพริบขาวสั้นๆ */
function* flashOn(screen: Node, a = 0.6): ThreadGenerator {
  const r = new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#ffffff', opacity: a});
  screen.add(r); yield* r.opacity(0, 0.18); r.remove();
}

// ---------------------------------------------------------------- ฉากเกมโชว์
type Set = {w: Stick; p: Stick; h: Stick; bz: Record<string, ReturnType<typeof createSignal<number>>>; sw: Txt; sp: Txt};
function stage(world: Node, screen: Node, n: number | null, mood: Mood = 'q', tag = true): Set {
  world.add(rays(mood));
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
  if (n && tag) {
    const tag = new Node({position: [975, 222], rotation: 6, scale: 0.72, children: [
      new Rect({width: 210, height: 100, radius: 18, fill: '#141418', stroke: '#ffd41a', lineWidth: 6}),
      new Txt({text: `ข้อ ${n}/10`, fontFamily: FONT, fontWeight: 700, fontSize: 46, fill: '#ffd41a'})]});
    screen.add(tag);
  }
  return {w, p, h, bz: {WORK: bzW, PLOY: bzP}, sw, sp};
}
/** ป้ายนับถอยหลังวงกลม: เต้นทุกวินาที, 2 วิสุดท้ายเป็นสีแดง, หมดเวลา = จอกะพริบ */
function countdown(screen: Node, t0: number): {node: Node; run: ThreadGenerator} {
  const k = createSignal(0), base = createSignal(0);
  const sec = () => (lt() - t0) / SPEED_TICK;
  const urgent = () => sec() >= 3;
  const txt = new Txt({text: '5', fontFamily: FONT, fontWeight: 700, fontSize: 140, fill: () => (urgent() ? '#ff5a5a' : '#ffffff')});
  const ring = P(c => {
    fs(c, new PB().arc(0, 0, 128), '#141418', 10, urgent() ? '#ff3b3b' : '#ffd41a');
    c.strokeStyle = 'rgba(255,255,255,0.18)'; c.lineWidth = 20; c.beginPath(); c.arc(0, 0, 104, 0, Math.PI * 2); c.stroke();
    c.strokeStyle = urgent() ? '#ff3b3b' : '#ffd41a'; c.lineWidth = 20; c.lineCap = 'round';
    c.beginPath(); c.arc(0, 0, 104, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (1 - k())); c.stroke();
  });
  const sub = new Txt({y: -178, text: 'คิดทันไหม? ⏳', fontFamily: FONT, fontWeight: 700, fontSize: 50, fill: '#ffffff', stroke: '#141418', lineWidth: 12, strokeFirst: true});
  const node = new Node({position: [540, 815], scale: () => {
    const v = sec(), fr = v > 0 && v < 5 ? v - Math.floor(v) : 1;
    return base() * (1 + (urgent() ? 0.3 : 0.2) * Math.exp(-fr * 7));
  }, children: [ring, txt, sub]});
  const vig = P(c => {
    const v = sec(); if (v < 3 || v > 5.3) return;
    const a = 0.85 * (0.35 + 0.65 * Math.exp(-(v - Math.floor(v)) * 3));
    const g = c.createRadialGradient(540, 960, 300, 540, 960, 1050);
    g.addColorStop(0, 'rgba(255,0,40,0)'); g.addColorStop(1, `rgba(255,0,40,${a})`);
    c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
  });
  screen.add(vig);
  screen.add(node);
  const total = 5 * SPEED_TICK;
  const runner = (function* (): ThreadGenerator {
    while (lt() < t0) yield;
    yield* base(1, 0.3, easeOutBack);
    const kt = k(1, total, linear);
    yield* all(kt, (function* () {
      while (lt() < t0 + total) { const v = String(Math.max(1, 5 - Math.floor((lt() - t0) / SPEED_TICK))); if (txt.text() !== v) { txt.text(v); } yield; }
      txt.text('0');
    })());
    sub.text('หมดเวลา!'); sub.fill('#ff5a5a');
    yield* all(flashOn(screen, 0.5), squash(node as any, 0.15, 0.3));
  })();
  return {node, run: runner};
}

// ---------------------------------------------------------------- ฉาก
function* rHook({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [L0, L1] = [0, 1].map(i => S.lines[i]);
  const s = stage(world, screen, null);
  const big = bigText('ภาค 2\n10 ข้อใหม่!', 120, '#ffd41a', '#141418', 13, {position: [540, 820], scale: 0, rotation: -4});
  screen.add(big);
  screen.add(confetti(540, 760, L0.a + 0.3));
  yield* all(
    delay(L0.a + 0.2, flashOn(screen, 0.55)),
    delay(L0.a + 0.2, all(pop(big), s.h.toPose('cheer', 0.25), loop(3, () => chain(big.scale(1.06, 0.2), big.scale(1, 0.2))))),
    delay(L1.a - 0.2, big.scale(0, 0.2)),
    delay(L1.a, all(s.w.toPose('proud', 0.25), say(s.w, 'grin'), s.bz.WORK(1, 0.1))),
    delay(L1.a + 0.4, all(s.p.toPose('facepalm', 0.3), say(s.p, 'deadpan'))),
  );
}
const qScene = (n: number) => function* ({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const L0 = S.lines[0];
  const s = stage(world, screen, n, n === 10 ? 'c' : 'q', false);
  const cd = countdown(screen, L0.b + 0.1);
  yield* all(
    qCard(screen, L0, n, L0.b + 0.1),
    delay(L0.a, all(s.h.toPose('point', 0.25), squash(s.h as any, 0.1, 0.3))),
    cd.run,
    delay(L0.b + 0.5, all(s.w.toPose('facepalm', 0.3), say(s.w, 'dizzy'), s.p.toPose('reach', 0.3), say(s.p, 'calm'))),
    delay(L0.b + 0.6, loop(6, () => chain(s.p.lean(4, 0.45), s.p.lean(-4, 0.45)))),
    delay(L0.b + 1.0, all(s.h.toPose('arms_crossed', 0.3), say(s.h, 'happy'))),
  );
};
const aScene = (n: number) => function* ({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const s = stage(world, screen, n, 'a');
  const R = RES[n];
  const hostI = S.lines.findIndex((L: any) => L.spk === 'HOST');
  const HL = S.lines[hostI];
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
    if (ok) { const pl = (spk === 'WORK' ? s.sw : s.sp).parent() as Node; tasks.push(delay(HL.a + 0.3, chain(pl.scale(1.35, 0.15, easeOutBack), pl.scale(1, 0.25)))); }
    const re = new Txt({text: ok ? '⭐' : '💦', fontFamily: FONT, fontSize: 90, position: [x + 105, 1060], scale: 0});
    world.add(re);
    tasks.push(delay(HL.a + 0.15, all(re.scale(1, 0.25, easeOutBack), re.position.y(985, 1.4, easeOutCubic), delay(1.0, re.scale(0, 0.3)))));
    if (!ok && spk === 'WORK') tasks.push(delay(HL.a + 0.2, shake(st, 0.5, 10)));
  }
  const right = Object.values(R.res).some(v => v);
  tasks.push(delay(HL.a, stamp(screen, right)));
  tasks.push(delay(HL.a + 0.05, shake(world, 0.4, 16)));
  tasks.push(delay(HL.a + 0.65, flipCard(screen, R.ans, R.icon)));
  screen.add(confetti(540, 620, HL.a + 0.95));
  if (R.res.WORK) { screen.add(confetti(WX, 900, HL.a + 0.2)); screen.add(confetti(PX, 700, HL.a + 0.5)); tasks.push(delay(HL.a + 0.1, flashOn(screen, 0.5))); }
  tasks.push(delay(HL.a, all(s.h.toPose(Object.values(R.res).some(v => v) ? 'cheer' : 'point', 0.25), say(s.h, 'grin'))));
  yield* all(...tasks);
};
function* rCliff({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [L0, L1] = [0, 1].map(i => S.lines[i]);
  const s = stage(world, screen, 10, 'c');
  screen.add(confetti(540, 820, L1.a + 0.6));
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
  const dim = new Rect({position: [540, 960], width: 1400, height: 2400, fill: 'rgba(8,8,20,0.35)'});
  const w = new Stick({who: 'work', position: [300, 1720], scale: [1.05, 1.05], pose0: 'facepalm', expr0: 'deadpan'});
  const p = new Stick({who: 'work', shirt: '#f28bb3', hair: 'long', position: [520, 1720], scale: [1.0, 1.0], pose0: 'cheer', expr0: 'happy'});
  const h = mkHost(); h.position([780, 1720]); h.scale([-1.05, 1.05]);
  const t1 = bigText('คุณตอบถูก\nกี่ข้อ?', 96, '#ffdc3c', '#141418', 10, {position: [540, 560], scale: 0});
  const t2 = bigText('พิมพ์คะแนน + แท็กเพื่อน!', 62, '#ffffff', '#141418', 9, {position: [540, 860], scale: 0});
  const t3 = bigText('ต้น: 1 คะแนน (ครั้งแรก!) 🎉', 48, '#ff9b9b', '#141418', 8, {position: [540, 1000], scale: 0, rotation: -3});
  world.add([rays('c'), dim, w, p, h, t1, t2, t3, confetti(540, 560, 0.15)]);
  yield* all(
    delay(0.1, pop(t1)), delay(0.8, pop(t2)), delay(1.6, pop(t3)),
    delay(1.4, chain(t2.scale(1.08, 0.15), t2.scale(1, 0.15), t2.scale(1.08, 0.15), t2.scale(1, 0.15))),
  );
}

// ---------------------------------------------------------------- กล้อง
const qCam: Key[] = [[0, 1.0, 540, 1060, 0, 0], ['a0', 1.06, 560, 1040, 0, 1], ['b0', 1.0, 540, 1060, 0, 1], [1, 1.1, 540, 1000, 0, 0]];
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

const IMPACT: Record<string, number[]> = {};
for (let n = 1; n <= 9; n++) {
  const S = (tl as any).shots.find((x: any) => x.name === `a${n}`);
  const HL = S.lines.find((L: any) => L.spk === 'HOST'); IMPACT[`a${n}`] = [HL.a + 0.02];
}
export default makeEpisode({
  name: 'riddles3', timeline: tl, title: 'ปัญหาเชาว์ ภาค 2 ตอบทันไหม?', ep: 'เกมลับสมอง',
  SCENES, SHOTCAM, ONE_BUBBLE: true, IMPACT,
  NO_BUBBLE: Array.from({length: 10}, (_, i) => `q${i + 1}`),
  SHOUT: {r_hook: [0], r_cliff: [1]},
  SHOT_BG,
});
