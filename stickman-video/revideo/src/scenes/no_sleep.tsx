// ถ้าไม่นอน 3 วัน... ร่างกายจะเป็นยังไง? — คลิปเดียวจบ แนวความรู้ + ตลก (Revideo)
// บท/เสียง/แหล่งข้อมูล: episodes/no_sleep.py  ->  python3 make_revideo_episode.py no_sleep episodes/no_sleep.py
import {Node, Rect, Txt} from '@revideo/2d';
import {ThreadGenerator, all, chain, createSignal, delay, easeInCubic, easeOutBack, easeOutCubic, linear, loop} from '@revideo/core';
import tl from '../timelines/no_sleep.json';
import {INK, PB, T, clamp, fs, line} from '../lib/ink';
import {cup, desk, monitor, papers, sweat} from '../lib/props';
import {Stick, face} from '../lib/stick';
import {Ctx, FONT, Key, P, bigText, lt, makeEpisode, puff, sfxText, shake, squash, talk} from '../lib/engine';

// ---------------------------------------------------------------- ตัวละคร
const W = (x: number, y = 1640, pose = 'stand', expr = 'normal', s = 1.5, f = 1) =>
  new Stick({who: 'work', position: [x, y], scale: [f * s, s], pose0: pose, expr0: expr, talkFn: talk('WORK')});
const DOC = (x: number, y = 1640, pose = 'stand', expr = 'calm', s = 1.5, f = -1) =>
  new Stick({who: 'work', shirt: '#f4f6fa', hair: 'bald', glasses: true, position: [x, y], scale: [f * s, s], pose0: pose, expr0: expr, talkFn: talk('DOC')});
const say = (st: {expr: (v: string) => void}, e: string) => (function* () { st.expr(e); })();
const S0 = (S: any, i: number) => S.lines[i];

/** มาสคอต "สมอง" สีชมพู ลอยได้ พูดได้ (expr ใช้ชุดหน้าเดียวกับสติกแมน) */
function brain(x: number, y: number, s = 1, expr0 = 'happy') {
  const expr = createSignal(expr0), mess = createSignal(0), tk = talk('BRAIN');
  const n = P(c => {
    const t = T(), bob = Math.sin(t * 3) * 10;
    c.translate(0, bob);
    fs(c, new PB().m(-120, 20).c(-150, -40, -120, -110, -60, -110).c(-40, -150, 40, -150, 60, -110).c(120, -110, 150, -40, 120, 20)
      .c(130, 80, 60, 100, 0, 90).c(-60, 100, -130, 80, -120, 20).z(), '#ff9ec0', 7);
    for (const [a, b, cc, d] of [[-80, -70, -40, -30], [-20, -110, 0, -60], [40, -80, 80, -40], [-90, 10, -50, 40], [60, 10, 90, 50]])
      fs(c, new PB().m(a, b).c(a + 20, b - 10, cc - 10, d + 10, cc, d), null, 5, '#d0607f');
    c.save(); c.translate(0, -10); c.scale(0.62, 0.62); face(c, expr(), clamp(tk()), t); c.restore();
    const m = mess();
    if (m > 0.01) {                                      // กองกระดาษ/ขยะรอบสมอง
      c.globalAlpha = Math.min(1, m);
      for (let i = 0; i < Math.round(10 * m); i++) {
        const px = -140 + ((i * 53) % 280), py = 70 - (i % 4) * 18;
        c.save(); c.translate(px, py); c.rotate(((i * 31) % 9 - 4) * 0.12);
        fs(c, new PB().rect(-26, -18, 52, 36), i % 3 ? '#ffffff' : '#c7b48a', 3); c.restore();
      }
      c.globalAlpha = 1;
    }
  }, {position: [x, y], scale: 0});
  return {n, expr, mess, s};
}
const pop = (n: Node, s = 1, d = 0.35) => n.scale(s, d, easeOutBack);

// ---------------------------------------------------------------- ของประกอบ
const deskSet = (cups = 1, x = 600) => P(c => {
  desk(c, x, 1240, 1000); monitor(c, x + 200, 1240, -1, 1);
  fs(c, new PB().rect(x - 80, 1222, 190, 18), '#3a3f50', 4);
  papers(c, x - 380, 1236, 8, 150);
  for (let i = 0; i < cups; i++) cup(c, x - 220 + (i % 4) * 46, 1236 - Math.floor(i / 4) * 64);
});
const card = (text: string, pos: [number, number], w = 420, h = 200, col = '#141418', fill = '#ffffff', size = 40, rot = 3) =>
  new Node({position: pos, scale: 0, rotation: rot, children: [
    new Rect({width: w, height: h, fill, stroke: INK, lineWidth: 7, radius: 14}),
    new Txt({text, fontFamily: FONT, fontWeight: 700, fontSize: size, fill: col, textAlign: 'center', lineHeight: size * 1.3})]});
/** ป้ายชั่วโมงมุมขวา */
const hourTag = (screen: Node, h: number) => {
  const t = new Node({position: [930, 560], rotation: 6, scale: 0, children: [
    new Rect({width: 220, height: 110, radius: 20, fill: '#141418', stroke: '#ffd41a', lineWidth: 6}),
    new Txt({text: `${h} ชม.`, fontFamily: FONT, fontWeight: 700, fontSize: 54, fill: '#ffd41a'})]});
  screen.add(t); return t;
};
/** ถุงใต้ตา/ตาคล้ำ — วาดทับหัวสติกแมน (x,y = ตำแหน่งเท้า, s = สเกล) */
const eyeBags = (x: number, s: number, k: () => number, f = 1) => P(c => {
  const a = k(); if (a < 0.01) return;
  c.globalAlpha = a; c.fillStyle = 'rgba(90,70,140,0.55)';
  for (const dx of [-30, 30]) { c.beginPath(); c.ellipse(x + f * dx * s, 1640 - 418 * s, 22 * s, 9 * s, 0, 0, Math.PI * 2); c.fill(); }
  c.globalAlpha = 1;
});
/** เกจแอลกอฮอล์ในเลือด */
const gauge = (v: () => number) => new Node({position: [540, 820], scale: 0, children: [
  new Rect({width: 640, height: 210, radius: 22, fill: '#ffffff', stroke: INK, lineWidth: 7}),
  new Txt({y: -60, text: 'เทียบเท่าแอลกอฮอล์ในเลือด', fontFamily: FONT, fontWeight: 700, fontSize: 34, fill: '#141418'}),
  P(c => {
    const u = clamp(v() / 0.12);
    fs(c, new PB().rect(-280, -10, 560, 50), '#e6e9ef', 4);
    c.fillStyle = u > 0.42 ? '#e8262f' : '#ffb020'; c.fillRect(-277, -7, 554 * u, 44);
    line(c, [[-280 + 560 * (0.05 / 0.12), -24], [-280 + 560 * (0.05 / 0.12), 54]], 5, '#141418');
  }),
  new Txt({x: -280 + 560 * (0.05 / 0.12), y: 76, text: 'ขีดจำกัดขับรถ 0.05%', fontFamily: FONT, fontWeight: 700, fontSize: 24, fill: '#141418'})]});
/** โดนัทในมือ (n กล่อง) */
const donuts = (n: () => number) => (c: CanvasRenderingContext2D, hl: [number, number], hr: [number, number]) => {
  const x = (hl[0] + hr[0]) / 2, y = Math.max(hl[1], hr[1]) + 10;
  for (let i = 0; i < Math.round(n()); i++) {
    fs(c, new PB().rect(x - 80, y - 60 - i * 64, 160, 60), '#ffe2ef', 5);
    for (let k = -1; k <= 1; k++) { fs(c, new PB().arc(x + k * 46, y - 30 - i * 64, 20), '#c96a2b', 3); fs(c, new PB().arc(x + k * 46, y - 30 - i * 64, 7), '#ffe2ef', 2); }
  }
};
/** ไฟล์ความจำร่วง */
const files = (u: () => number) => P(c => {
  const v = u(); if (v <= 0) return;
  for (let i = 0; i < 14; i++) {
    const x = 200 + (i * 97) % 700, y = 700 + v * (500 + (i % 4) * 120) + Math.sin(i) * 40;
    c.save(); c.translate(x, Math.min(y, 1600 - (i % 3) * 30)); c.rotate((i % 5 - 2) * 0.3 * v);
    fs(c, new PB().rect(-46, -32, 92, 64), ['#ffd166', '#8fd0ff', '#b8f2a0'][i % 3], 4);
    c.fillStyle = INK; c.font = `700 18px ${FONT}`; c.fillText(['ชื่อ', 'งาน', 'รหัส'][i % 3], -18, 6); c.restore();
  }
});
/** ทหารภูมิคุ้มกันจิ๋วนอนหลับ */
const soldiers = (k: () => number) => P(c => {
  const a = k(); if (a < 0.01) return;
  for (let i = 0; i < 5; i++) {
    const x = 300 + i * 120, y = 1620, fall = clamp(a * 1.4 - i * 0.1);
    c.save(); c.translate(x, y); c.scale(1.8, 1.8); c.rotate(-fall * 1.4);
    line(c, [[0, 0], [0, -60]], 6); fs(c, new PB().arc(0, -80, 20), '#ffffff', 5);
    fs(c, new PB().rect(-22, -110, 44, 14), '#2f7d3a', 3);
    c.restore();
  }
});
/** แก้วกาแฟมีหน้า โบกมือ */
const coffeeBuddy = (x: number, y: number) => P(c => {
  c.translate(x, y);
  fs(c, new PB().m(-70, -120).l(70, -120).l(56, 40).l(-56, 40).z(), '#ffffff', 6);
  fs(c, new PB().rect(-74, -140, 148, 24), '#7a4a26', 5);
  c.save(); c.translate(0, -50); c.scale(0.45, 0.45); face(c, 'happy', 0, T()); c.restore();
  const a = Math.sin(T() * 10) * 0.5;
  line(c, [[66, -60], [66 + Math.cos(-1 + a) * 70, -60 + Math.sin(-1 + a) * 70]], 7);
}, {scale: 0});
/** Zzz */
const zzz = (x: number, y: number) => P(c => {
  for (let k = 0; k < 3; k++) {
    const u = ((lt() * 0.6 + k / 3) % 1);
    c.save(); c.globalAlpha = Math.sin(Math.PI * u); c.font = `700 ${50 + k * 14}px ${FONT}`; c.fillStyle = '#ffffff'; c.strokeStyle = INK; c.lineWidth = 8;
    c.strokeText('Z', x + u * 90 + k * 20, y - u * 160); c.fillText('Z', x + u * 90 + k * 20, y - u * 160); c.restore();
  }
}, {opacity: 0});
const dark = (screen: Node, o = 0) => { const r = new Rect({position: [540, 960], width: 1080, height: 1920, fill: '#02030a', opacity: o}); screen.add(r); return r; };

// ---------------------------------------------------------------- ฉาก
function* nHook({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1] = [0, 1].map(i => S0(S, i));
  const w = W(330, 1640, 'stand', 'determined');
  const cl = card('ภารกิจ: ไม่นอน 72 ชม.', [540, 820], 520, 110, '#e8262f', '#ffffff', 44, -3);
  world.add([deskSet(1), w, cl]);
  yield* all(
    delay(L0.a + 0.2, all(w.toPose('cheer', 0.25, easeOutBack), say(w, 'grin'))),
    delay(L0.a + 1.2, pop(cl)),
    delay(L1.a, all(cl.scale(0, 0.2), w.toPose('type', 0.3), say(w, 'determined'))),
  );
}
function* nH16({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const w = W(300, 1640, 'type', 'happy');
  const d = DOC(1400, 1640, 'stand', 'calm');
  const c7 = card('ผู้ใหญ่ควรนอน\n7-9 ชม./คืน', [540, 820], 440, 180, '#2a5bd7', '#ffffff', 42, 3);
  const tag = card('หมอ', [0, 0], 110, 54, '#ffffff', '#2a9d8f', 30, 0);
  world.add([deskSet(1), w, d, c7]);
  const ht = hourTag(screen, 16);
  yield* all(
    pop(ht),
    loop(Math.max(1, Math.floor(L1.a / 0.36)), () => chain(w.lean(5, 0.18), w.lean(-3, 0.18))),
    delay(L1.a, all(w.toPose('proud', 0.25), w.lean(0, 0.2))),
    delay(L2.a - 0.6, all(d.position.x(820, 0.5, easeOutCubic), (function* () { world.add(puff(820, 1620, L2.a - 0.6)); })())),
    delay(L2.a, d.toPose('point', 0.25)),
    delay(L2.a + 0.8, pop(c7)),
  );
  tag.remove();
}
function* nH18({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const bags = createSignal(0.4);
  const w = W(300, 1640, 'type', 'tired');
  const d = DOC(830, 1640, 'stand', 'calm');
  const g = gauge(() => 0.05);
  const typo = card('ชื่อ: ต้ลนน', [680, 1000], 300, 90, '#141418', '#e8f4ff', 40, 0);
  world.add([deskSet(3), w, d, eyeBags(300, 1.5, () => bags()), g, typo]);
  const ht = hourTag(screen, 18);
  yield* all(
    pop(ht),
    delay(L1.a + 0.6, all(pop(g), d.toPose('point', 0.25))),
    delay(L2.a - 0.2, all(g.scale(0, 0.2), pop(typo))),
    delay(L2.a, all(w.toPose('facepalm', 0.3), say(w, 'dizzy'))),
  );
}
function* nH24({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [, L1, L2, L3] = [0, 1, 2, 3].map(i => S0(S, i));
  const v = createSignal(0.05);
  const w = W(300, 1640, 'stand', 'tired');
  const d = DOC(820, 1640, 'stand', 'calm');
  const g = gauge(() => v());
  const key = P(c => {
    fs(c, new PB().arc(0, 0, 26), '#ffd41a', 5); fs(c, new PB().rect(20, -8, 70, 16), '#ffd41a', 4); fs(c, new PB().rect(70, 6, 12, 18), '#ffd41a', 3);
  }, {position: [430, 1250], scale: 0});
  world.add([w, d, eyeBags(300, 1.5, () => 0.6), g, key]);
  const ht = hourTag(screen, 24);
  yield* all(
    pop(ht),
    delay(L1.a + 0.5, all(pop(g), v(0.10, 1.4, easeOutCubic), d.toPose('point', 0.25))),
    delay(L2.a, all(squash(g, 0.12, 0.3), say(d, 'angry'))),
    delay(L3.a - 0.2, g.scale(0, 0.2)),
    delay(L3.a, all(w.toPose('reach', 0.3), pop(key), say(w, 'deadpan'))),
    delay(L3.a + 1.0, all(key.position.x(760, 0.6, easeOutCubic), d.toPose('reach', 0.3), say(d, 'happy'))),
  );
}
function* nHungry({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const nd = createSignal(1);
  const w = W(300, 1640, 'type', 'tired');
  w.extra = donuts(() => nd());
  const d = DOC(860, 1640, 'stand', 'calm', 1.4);
  const b = brain(560, 760, 1, 'shock');
  const hrm = new Node({position: [560, 1100], scale: 0, children: [
    card('ฮอร์โมนหิว ▲', [-150, 0], 270, 80, '#e8262f', '#ffffff', 34, -4),
    card('ฮอร์โมนอิ่ม ▼', [150, 20], 270, 80, '#2a5bd7', '#ffffff', 34, 4)]});
  hrm.children().forEach(k => k.scale(1));
  world.add([w, d, b.n, hrm]);
  yield* all(
    delay(L0.a - 0.3, pop(b.n)),
    delay(L0.a, shake(b.n, 1.0, 8)),
    delay(L1.a, all(b.n.scale(0.7, 0.3), b.n.position([760, 700], 0.3), d.toPose('point', 0.25))),
    delay(L1.a + 0.6, pop(hrm)),
    delay(L2.a - 0.2, hrm.scale(0, 0.2)),
    delay(L2.a, chain(nd(2, 0.15), nd(3, 0.15))),
    delay(L2.a, all(say(w, 'deadpan'), (function* () { b.expr('happy'); })())),
  );
}
function* nMicro({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const w = W(300, 1640, 'type', 'tired');
  const d = DOC(830, 1640, 'stand', 'calm');
  const z = zzz(420, 960);
  world.add([deskSet(5), w, d, eyeBags(300, 1.5, () => 0.8), z]);
  const blk = dark(screen);
  const ht = hourTag(screen, 30);
  const lab = bigText('3 วินาทีที่หายไป...', 70, '#ffffff', '#141418', 9, {position: [540, 960], scale: 0});
  screen.add(lab);
  yield* all(
    pop(ht),
    delay(L1.a + 1.2, chain(all(blk.opacity(0.95, 0.15), w.rotation(14, 0.2), z.opacity(1, 0.2), pop(lab)), delay(1.3, all(blk.opacity(0, 0.1), lab.scale(0, 0.1), z.opacity(0, 0.1), w.rotation(0, 0.1))))),
    delay(L2.a, all(w.toPose('shock', 0.15, easeOutBack), say(w, 'shock'), d.toPose('point', 0.25))),
  );
}
function* nMemory({world, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const u = createSignal(0);
  const w = W(300, 1640, 'stand', 'tired');
  const d = DOC(860, 1640, 'stand', 'calm', 1.4);
  const b = brain(600, 740, 1, 'happy');
  world.add([w, d, b.n, files(() => u())]);
  yield* all(
    delay(L0.a + 0.4, all(pop(b.n, 0.9), d.toPose('point', 0.25))),
    delay(L1.a, all((function* () { b.expr('shock'); })(), u(1, 1.4, easeInCubic), shake(b.n, 0.8, 8))),
    delay(L2.a, all(w.toPose('facepalm', 0.3), say(w, 'dizzy'))),
  );
}
function* nClean({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const w = W(280, 1640, 'stand', 'tired', 1.35);
  const d = DOC(870, 1640, 'stand', 'calm', 1.35);
  const b = brain(560, 900, 1.3, 'calm');
  const mop = card('🧹 หลับ = ล้างสมอง', [540, 1260], 470, 100, '#1f9d55', '#ffffff', 40, -2);
  world.add([w, d, b.n, mop]);
  const ht = hourTag(screen, 40);
  yield* all(
    pop(ht),
    delay(0.3, pop(b.n, 1.3)),
    delay(L1.a + 0.5, all(pop(mop), d.toPose('point', 0.25))),
    delay(L2.a, all(mop.scale(0, 0.2), b.mess(1, 1.2, easeOutCubic), (function* () { b.expr('angry'); })(), shake(b.n, 1.0, 6))),
  );
}
function* nCold({world, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const k = createSignal(0);
  const w = W(300, 1640, 'stand', 'tired');
  const d = DOC(840, 1640, 'stand', 'calm');
  const b = brain(600, 760, 0.8, 'tired');
  const c4 = card('นอน < 6 ชม.\nเสี่ยงหวัด ≈ 4 เท่า', [560, 1000], 420, 170, '#e8262f', '#ffffff', 40, 3);
  world.add([w, d, c4, soldiers(() => k()), b.n]);
  yield* all(
    delay(L0.a + 0.6, all(pop(c4), d.toPose('point', 0.25))),
    delay(L1.a - 0.2, c4.scale(0, 0.2)),
    delay(L1.a + 0.5, all(w.toPose('shock', 0.1), squash(w, 0.15, 0.3), sfxText(world, 'ฮัดชิ้ว!', [470, 960], -8, 90, '#9be7ff', 0.6))),
    delay(L2.a - 0.3, pop(b.n, 0.8)),
    delay(L2.a + 0.4, k(1, 1.4, easeOutCubic)),
  );
}
function* nH48({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(1);
  const [, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const w = W(280, 1640, 'stand', 'dizzy');
  const d = DOC(870, 1640, 'stand', 'calm', 1.4);
  const cb = coffeeBuddy(560, 1240);
  world.add([P(c => desk(c, 560, 1240, 420)), cb, w, d, eyeBags(280, 1.5, () => 1)]);
  const ht = hourTag(screen, 48);
  yield* all(
    pop(ht),
    loop(6, () => chain(w.lean(6, 0.5), w.lean(-6, 0.5))),
    delay(L1.a + 0.2, pop(cb, 1.2)),
    delay(L1.a + 1.0, all(w.toPose('point', 0.25), say(w, 'happy'))),
    delay(L2.a, all(d.toPose('facepalm', 0.3), say(d, 'deadpan'))),
  );
}
function* nRecord({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const big = bigText('264 ชม.', 170, '#ffd41a', '#141418', 14, {position: [540, 820], scale: 0});
  const yr = card('บันทึกจริง • ปี 1964', [540, 640], 420, 80, '#ffffff', '#141418', 36, -2);
  const sy = new Node({position: [360, 1090], scale: 0, children: [
    card('พูดติดขัด', [-20, -110], 260, 84, '#141418', '#ffe08a', 36, -4),
    card('อารมณ์แปรปรวน', [20, 0], 320, 84, '#141418', '#ffb3c7', 36, 3),
    card('ภาพหลอน', [-10, 110], 250, 84, '#141418', '#b8e4ff', 36, -3)]});
  sy.children().forEach(k => k.scale(1));
  const d = DOC(880, 1640, 'stand', 'calm', 1.3);
  const stop = card('⛔ ห้ามลองทำตาม!', [540, 1280], 480, 110, '#ffffff', '#e8262f', 50, 0);
  world.add([yr, big, sy, d, stop]);
  yield* all(
    delay(0.2, pop(yr)), delay(L0.a + 1.4, pop(big)),
    delay(L1.a, all(big.scale(0.6, 0.3), big.position.y(780, 0.3), pop(sy))),
    delay(L2.a, all(pop(stop), d.toPose('point', 0.25), say(d, 'angry'), sy.scale(0, 0.2))),
  );
}
function* nTips({world, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const Ls = [0, 1, 2, 3].map(i => S0(S, i));
  const d = DOC(930, 1660, 'stand', 'happy', 1.15);
  const items = ['⏰ ตื่นเวลาเดิมทุกวัน', '☕ งดกาแฟหลังบ่ายสอง', '📵 วางมือถือก่อนนอน 30 นาที', '🌙 ห้องมืด เงียบ เย็น'];
  const rows = items.map((t, i) => new Node({position: [420, 700 + i * 150], scale: 0, children: [
    new Rect({width: 700, height: 120, radius: 20, fill: ['#fff3c4', '#ffe0cc', '#d9f0ff', '#e6ddff'][i], stroke: INK, lineWidth: 6}),
    new Txt({text: t, fontFamily: FONT, fontWeight: 700, fontSize: 36, fill: '#141418'})]}));
  world.add([...rows, d]);
  yield* all(
    ...rows.map((r, i) => delay(Ls[i].a, pop(r))),
    ...Ls.map((L, i) => delay(L.a, d.toPose(i % 2 ? 'point' : 'proud', 0.25))),
  );
}
function* nEnd({world, screen, S, tod}: Ctx): ThreadGenerator {
  tod(0);
  const [L0, L1, L2] = [0, 1, 2].map(i => S0(S, i));
  const w = W(320, 1640, 'stand', 'happy');
  const b = brain(780, 760, 0.85, 'happy');
  const done = card('✅ งานเสร็จ!', [640, 1020], 300, 100, '#1f9d55', '#ffffff', 46, 4);
  world.add([deskSet(0), w, b.n, done]);
  yield* all(
    delay(L1.a, all(w.toPose('cheer', 0.25, easeOutBack), say(w, 'grin'), pop(done))),
    delay(L2.a - 0.3, pop(b.n, 0.85)),
  );
}
function* nOutro({world, tod}: Ctx): ThreadGenerator {
  tod(0);
  const dim = new Rect({position: [540, 960], width: 1400, height: 2400, fill: 'rgba(8,8,20,0.55)'});
  const w = W(300, 1720, 'point', 'grin', 1.1), d = DOC(780, 1720, 'stand', 'happy', 1.1);
  const b = brain(540, 1220, 0.8, 'happy');
  const t1 = bigText('คุณนอนวันละ\nกี่ชั่วโมง?', 90, '#ffdc3c', '#141418', 10, {position: [540, 560], scale: 0});
  const t2 = bigText('คอมเมนต์บอกหน่อย!', 70, '#ffffff', '#141418', 9, {position: [540, 860], scale: 0});
  const t3 = new Txt({position: [540, 1860], text: '* ข้อมูลทั่วไป ไม่ใช่คำแนะนำทางการแพทย์', fontFamily: FONT, fontWeight: 700, fontSize: 26, fill: '#d0d4dc'});
  world.add([dim, w, d, b.n, t1, t2, t3]);
  yield* all(
    delay(0.1, pop(t1)), delay(0.8, pop(t2)), delay(0.3, pop(b.n, 0.8)),
    delay(1.4, chain(t2.scale(1.08, 0.15), t2.scale(1, 0.15), t2.scale(1.08, 0.15), t2.scale(1, 0.15))),
  );
}

// ---------------------------------------------------------------- กล้อง
const Lx = 340, Rx = 760;
const SHOTCAM: Record<string, Key[]> = {
  n_hook: [[0, 1.3, Lx, 1080, 0, 0], ['a0+1.1', 1.0, 540, 1060, 0, 1], [1, 1.1, 540, 1080, 0, 0]],
  n_h16: [[0, 1.0, 540, 1080, 0, 0], ['a1', 1.3, Lx, 1080, 0, 1], ['a2-0.6', 1.0, 540, 1080, 0, 1], [1, 1.05, 540, 1080, 0, 0]],
  n_h18: [[0, 1.0, 540, 1080, 0, 0], ['a1', 1.05, 600, 1060, 0, 1], ['a2', 1.3, 460, 1060, 0, 1], [1, 1.34, 460, 1060, 0, 0]],
  n_h24: [[0, 1.0, 540, 1080, 0, 0], ['a1', 1.0, 540, 1040, 0, 1], ['a3', 1.15, 560, 1080, 0, 1], [1, 1.18, 560, 1080, 0, 0]],
  n_hungry: [[0, 1.0, 540, 1060, 0, 0], ['a0', 1.2, 560, 900, 0, 1], ['a1', 1.0, 540, 1060, 0, 1], ['a2', 1.3, Lx, 1060, 0, 1], [1, 1.34, Lx, 1060, 0, 0]],
  n_micro: [[0, 1.0, 540, 1080, 0, 0], ['a1', 1.3, Lx, 1080, 0, 1], ['a2', 1.0, 560, 1080, 0, 1], [1, 1.05, 560, 1080, 0, 0]],
  n_memory: [[0, 1.0, 540, 1060, 0, 0], ['a1', 1.2, 600, 920, 0, 1], ['a2', 1.3, Lx, 1060, 0, 1], [1, 1.34, Lx, 1060, 0, 0]],
  n_clean: [[0, 1.0, 540, 1060, 0, 0], ['a2', 1.3, 560, 960, 0, 1], [1, 1.36, 560, 960, 0, 0]],
  n_cold: [[0, 1.0, 540, 1060, 0, 0], ['a1', 1.3, Lx, 1080, 0, 1], ['a2', 1.0, 560, 1080, 0, 1], [1, 1.05, 560, 1080, 0, 0]],
  n_h48: [[0, 1.0, 540, 1080, 0, 0], ['a1', 1.2, 440, 1080, 0, 1], ['a2', 1.3, Rx, 1080, 0, 1], [1, 1.34, Rx, 1080, 0, 0]],
  n_record: [[0, 1.0, 540, 1056, 0, 0], [1, 1.06, 540, 1040, 0, 0]],
  n_tips: [[0, 1.0, 540, 1056, 0, 0], [1, 1.04, 540, 1056, 0, 0]],
  n_end: [[0, 1.0, 540, 1080, 0, 0], ['a1', 1.25, 460, 1060, 0, 1], ['a2', 1.0, 540, 1060, 0, 1], [1, 1.05, 540, 1060, 0, 0]],
  outro: [[0, 1.0, 540, 1056, 0, 0], [1, 1.0, 540, 1056, 0, 0]],
};

export default makeEpisode({
  name: 'no_sleep', timeline: tl, title: 'ไม่นอน 3 วัน... ร่างกายจะเป็นยังไง?', ep: 'รู้ไว้ใช่ว่า',
  SCENES: {n_hook: nHook, n_h16: nH16, n_h18: nH18, n_h24: nH24, n_hungry: nHungry, n_micro: nMicro, n_memory: nMemory, n_clean: nClean,
    n_cold: nCold, n_h48: nH48, n_record: nRecord, n_tips: nTips, n_end: nEnd, outro: nOutro},
  SHOTCAM, ONE_BUBBLE: true,
  IMPACT: {},
  SHOUT: {n_hook: [0], n_hungry: [0], n_clean: [2], n_cold: [1], n_h24: [2], n_record: [2]},
  SHOT_BG: {n_hook: 'desk_night', n_h16: 'desk_night', n_h18: 'desk_night', n_h24: 'office_night', n_hungry: 'office_night', n_micro: 'desk_night',
    n_memory: 'office_night', n_clean: 'office_night', n_cold: 'office_day', n_h48: 'desk_sunset', n_record: 'meeting_day', n_tips: 'meeting_day',
    n_end: 'desk_day', outro: 'office_day'},
});
