// [PRO] duo + ฉากไล่สีตามหัวข้อ, อนุภาคฉากหน้า, เครื่องหมายอารมณ์ (! / เหงื่อ), ทรานสิชันเปลี่ยนหัวข้อ, กล้องลอยช้า
// คลิปสั้นแนว "คู่หูคุยกันบนม้านั่ง" (มุกเล่นคำ เออ จริงด้วย): พื้นขาว ลายเส้นเรียบ ตัดช็อตเร็ว ซูมหน้าคนพูด หน้าโมโหสุดขีด
// แต่ละช็อต = 1 ประโยค; CUTS[i] กำหนดมุมกล้อง/สีหน้า/ท่า ของช็อตนั้น
import {Layout, Node, Rect, Txt, makeScene2D} from '@revideo/2d';
import {ThreadGenerator, all, createSignal, delay, easeOutBack, useTime} from '@revideo/core';
import {INK, PB, T, fs, line, Paint} from './ink';
import {FONT, P, Shot} from './engine';
import {Pose, Stick} from './stick';

export type Cam = 'W' | 'T' | 'P' | 'TT' | 'PP';            // W = สองคน, T/P = ซูมหน้า, TT/PP = ซูมแน่น (โมโห)
export type Cut = {cam: Cam; t?: string; p?: string; tp?: string; pp?: string; shake?: number; fx?: string; tag?: string; pExit?: boolean; scene?: string};

const SIT: Pose = {la: [30, 40], ra: [-20, -30], ll: [90, -90], rl: [84, -84]};
export const DUO_POSES: Record<string, Pose> = {
  sit: SIT,
  sit_talk: {la: [40, 70], ra: [-10, -20], ll: [90, -90], rl: [84, -84]},
  sit_point: {la: [30, 40], ra: [86, 0], ll: [90, -90], rl: [84, -84]},
  sit_shrug: {la: [70, 90], ra: [-70, -90], ll: [90, -90], rl: [84, -84]},
  sit_rage: {la: [150, 30], ra: [-150, -30], ll: [100, -70], rl: [96, -76], lean: -4},
  sit_think: {la: [20, 20], ra: [130, 70], ll: [90, -90], rl: [84, -84], lean: 4},
};

const TX = 380, PX = 700, FY = 1500;                       // ตำแหน่งเท้าตัวละคร (ม้านั่งสูงพอดีสะโพก)
const HEAD = FY - 432;
const CAMS: Record<Cam, [number, number, number]> = {      // ซูม, cx, cy
  W: [1.4, 540, 1170], T: [2.3, TX + 20, HEAD + 120], P: [2.3, PX - 20, HEAD + 120],
  TT: [3.0, TX + 15, HEAD + 70], PP: [3.0, PX - 15, HEAD + 70],
};

function scenery(c: CanvasRenderingContext2D) {           // ตึกลายเส้น + ม้านั่งไม้ + พื้น
  const g = FY - 88;
  line(c, [[-200, g], [1280, g]], 5, '#c8c8c8');
  fs(c, new PB().rect(250, 520, 580, g - 520 - 260), '#ffffff', 6, '#9a9aa2');               // ตึก
  for (const [x, y] of [[300, 580], [430, 580], [560, 580], [690, 580], [300, 720], [690, 720]])
    fs(c, new PB().rect(x, y, 90, 90), '#ffffff', 5, '#9a9aa2');
  fs(c, new PB().rect(470, 720, 120, g - 260 - 720), '#ffffff', 5, '#9a9aa2');               // ประตู
  fs(c, new PB().rect(130, FY - 300, 820, 40), '#c48a52', 5, INK);                         // พนักพิง
  fs(c, new PB().rect(130, FY - 245, 820, 26), '#c48a52', 5, INK);
  fs(c, new PB().rect(110, FY - 200, 860, 34), '#b07a45', 6, INK);                         // ที่นั่ง
  for (const x of [150, 920]) fs(c, new PB().rect(x, FY - 166, 26, 82), '#8d5f33', 5, INK);
}

function seat(c: CanvasRenderingContext2D, col: string, dark: string) {   // ที่นั่งฉากอื่น (ความสูงเท่าม้านั่งเดิม ท่านั่งจึงตรง)
  fs(c, new PB().rect(130, FY - 300, 820, 75), col, 5, INK);
  fs(c, new PB().rect(110, FY - 200, 860, 34), col, 6, INK);
  for (const x of [150, 920]) fs(c, new PB().rect(x, FY - 166, 26, 82), dark, 5, INK);
}
const EDGE = '#9a9aa2';
const SCENES: Record<string, (c: CanvasRenderingContext2D) => void> = {
  bench: scenery,
  bus: c => {                                              // ป้ายรถเมล์: ศาลา เสาป้าย ถนน
    const g = FY - 88;
    fs(c, new PB().rect(-200, g, 1480, 500), '#d5d8de', 5, EDGE);
    for (const x of [-120, 180, 480, 780, 1080]) fs(c, new PB().rect(x, g + 210, 170, 22), '#ffffff', 0, '#ffffff');
    fs(c, new PB().rect(90, 640, 900, 60), '#4f9bd9', 6, INK);
    for (const x of [120, 930]) fs(c, new PB().rect(x, 700, 30, g - 700), '#c3cad3', 5, INK);
    fs(c, new PB().rect(190, 760, 300, 250), '#ffffff', 5, EDGE); fs(c, new PB().rect(590, 760, 300, 250), '#ffffff', 5, EDGE);
    line(c, [[230, 830], [450, 830]], 6, '#c8c8c8'); line(c, [[230, 890], [400, 890]], 6, '#c8c8c8');
    line(c, [[630, 830], [850, 830]], 6, '#c8c8c8'); line(c, [[630, 890], [800, 890]], 6, '#c8c8c8');
    seat(c, '#7fb7e6', '#5c87ab');
  },
  train: c => {                                            // ในรถไฟฟ้า: หน้าต่างเห็นเมือง ราวจับ
    const g = FY - 88;
    fs(c, new PB().rect(-200, 420, 1480, g - 420), '#eef1f5', 5, EDGE);
    fs(c, new PB().rect(-200, g, 1480, 500), '#c9ced6', 5, EDGE);
    for (const x of [-60, 330, 720, 1110]) {
      fs(c, new PB().rect(x, 720, 330, 330), '#bfe3f7', 7, INK);
      for (const [dx, h] of [[30, 120], [110, 190], [210, 90]]) fs(c, new PB().rect(x + dx, 1046 - h, 70, h), '#93b9d0', 0, EDGE);
    }
    line(c, [[-200, 560], [1280, 560]], 14, '#a4acb8');
    for (const x of [110, 300, 540, 780, 970]) { line(c, [[x, 566], [x, 630]], 8, '#a4acb8'); fs(c, new PB().rect(x - 28, 630, 56, 44), '#ffd41a', 5, INK); }
    seat(c, '#6cc3a5', '#4a8e78');
  },
  sea: c => {                                              // ชายหาด: ทะเล พระอาทิตย์ ร่ม
    const g = FY - 88;
    c.save(); c.beginPath(); c.arc(800, 640, 95, 0, Math.PI * 2); c.fillStyle = '#ffcf3f'; c.fill(); c.lineWidth = 6; c.strokeStyle = INK; c.stroke(); c.restore();
    fs(c, new PB().rect(-200, 900, 1480, 260), '#7ccdf0', 5, '#4aa3cc');
    for (const [x, y] of [[40, 960], [360, 1000], [700, 955], [930, 1040], [180, 1070]]) line(c, [[x, y], [x + 110, y]], 7, '#ffffff');
    fs(c, new PB().rect(-200, 1150, 1480, 900), '#f7dfa6', 5, '#d9bb75');
    line(c, [[170, 640], [170, g]], 16, '#8d5f33');
    c.save(); c.beginPath(); c.moveTo(-90, 700); c.quadraticCurveTo(170, 440, 430, 700); c.closePath(); c.fillStyle = '#ef6a5b'; c.fill(); c.lineWidth = 6; c.strokeStyle = INK; c.stroke(); c.restore();
    seat(c, '#fff3d0', '#b07a45');
  },
  airport: c => {                                          // สนามบิน: กระจกใหญ่ เครื่องบิน จอเที่ยวบิน
    const g = FY - 88;
    fs(c, new PB().rect(-200, g, 1480, 500), '#dfe3ea', 5, EDGE);
    fs(c, new PB().rect(-200, 640, 1480, 500), '#cfeafb', 6, INK);
    fs(c, new PB().rect(230, 890, 560, 90), '#ffffff', 6, INK);
    c.save(); c.lineWidth = 6; c.strokeStyle = INK; c.fillStyle = '#ffffff';
    c.beginPath(); c.moveTo(790, 890); c.quadraticCurveTo(880, 920, 790, 980); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = '#ef6a5b'; c.beginPath(); c.moveTo(230, 890); c.lineTo(180, 770); c.lineTo(250, 770); c.lineTo(330, 890); c.closePath(); c.fill(); c.stroke(); c.restore();
    for (const x of [360, 430, 500, 570, 640, 710]) fs(c, new PB().rect(x, 918, 30, 30), '#9bd0ee', 4, INK);
    for (const x of [110, 540, 970]) line(c, [[x, 640], [x, 1140]], 12, INK);
    fs(c, new PB().rect(330, 470, 420, 130), '#2b3550', 6, INK);
    for (const y of [510, 555]) line(c, [[365, y], [715, y]], 9, '#ffd41a');
    seat(c, '#8a94c8', '#5a628f');
  },
  clinic: c => {                                           // ห้องรอตรวจ: เคาน์เตอร์ จอเรียกคิว กากบาท
    const g = FY - 88;
    fs(c, new PB().rect(-200, 420, 1480, g - 420), '#e8f6f3', 5, EDGE); fs(c, new PB().rect(-200, g, 1480, 500), '#d3e2df', 5, EDGE);
    fs(c, new PB().rect(-200, 1080, 1480, 26), '#9fd3c7', 0, EDGE);
    fs(c, new PB().rect(200, 660, 300, 200), '#2b3550', 7, INK);
    c.save(); c.font = '900 110px Waree'; c.textAlign = 'center'; c.fillStyle = '#ffd41a'; c.fillText('A13', 350, 800); c.restore();
    fs(c, new PB().rect(610, 640, 260, 420), '#ffffff', 7, INK);                               // ประตูห้องตรวจ
    fs(c, new PB().rect(715, 700, 50, 150), '#3bb08f', 0, INK); fs(c, new PB().rect(665, 750, 150, 50), '#3bb08f', 0, INK);
    seat(c, '#8ad0c2', '#4f9486');
  },
  pharmacy: c => {                                         // ร้านขายยา: ชั้นวางขวดยา
    const g = FY - 88, col = ['#ef6a5b', '#4f9bd9', '#ffd41a', '#6cc3a5', '#b58ae0'];
    fs(c, new PB().rect(-200, 420, 1480, g - 420), '#fff6e6', 5, EDGE); fs(c, new PB().rect(-200, g, 1480, 500), '#e6d9c3', 5, EDGE);
    for (const [k, y] of [[0, 760], [1, 930], [2, 1100]] as [number, number][]) {
      for (let i = 0; i < 11; i++) { const x = 60 + i * 90, h = 70 + ((i * 7 + k * 5) % 4) * 12;
        fs(c, new PB().rect(x, y - h, 54, h), col[(i + k * 2) % 5], 4, INK); fs(c, new PB().rect(x + 12, y - h - 16, 30, 16), '#ffffff', 4, INK); }
      fs(c, new PB().rect(20, y, 1040, 20), '#b07a45', 5, INK);
    }
    seat(c, '#f2b36b', '#a8713a');
  },
  home: c => {                                             // ห้องนั่งเล่น: หน้าต่าง นาฬิกาแขวน ต้นไม้
    const g = FY - 88;
    fs(c, new PB().rect(-200, 420, 1480, g - 420), '#f6ecdf', 5, EDGE); fs(c, new PB().rect(-200, g, 1480, 500), '#d9b48a', 5, EDGE);
    fs(c, new PB().rect(170, 640, 280, 330), '#bfe3f7', 8, INK); line(c, [[310, 640], [310, 970]], 7, INK); line(c, [[170, 805], [450, 805]], 7, INK);
    c.save(); c.beginPath(); c.arc(720, 760, 110, 0, Math.PI * 2); c.fillStyle = '#ffffff'; c.fill(); c.lineWidth = 9; c.strokeStyle = INK; c.stroke(); c.restore();
    const a = T() * 1.2;
    line(c, [[720, 760], [720, 690]], 10, INK); line(c, [[720, 760], [720 + 82 * Math.sin(a), 760 - 82 * Math.cos(a)]], 6, '#e0403c');
    fs(c, new PB().rect(930, 1240, 110, 110), '#c4714a', 5, INK);
    for (const [x, y] of [[985, 1090], [935, 1130], [1035, 1130]]) line(c, [[985, 1240], [x, y]], 22, '#5aa653');
    seat(c, '#e79a8b', '#9c5a4e');
  },
};

export const PAL = ['#fdf3dc', '#e3f1fb', '#fde6ee', '#e6f5e1', '#efe9fb', '#fff0d6', '#e0f4f1'];
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const fitSize = (r: string) => { const n = [...r.replace(/[\u0E31\u0E34-\u0E3A\u0E47-\u0E4E]/g, '')].length; return n > 19 ? Math.round(74 * 19 / n) : 74; };
const spring = (x: number) => x <= 0 ? 0 : 1 - Math.exp(-6 * x) * Math.cos(10 * x);

export function makeDuoPro(name: string, tl: any, CUTS: Cut[], opts: {tShirt?: string; pShirt?: string} = {}) {
  const SHOTS = tl.shots as Shot[], TOTAL = tl.total as number;
  let cur: Shot = SHOTS[0];
  const talk = (spk: string) => () => {
    const t = T() - cur.start;
    for (const L of cur.lines) if (L.spk.split('_')[0] === spk && L.a <= t && t <= L.b) {
      const i = Math.floor((t - L.a) * 30), e = L.env, w = e.slice(Math.max(0, i - 1), i + 2);
      return w.length ? w.reduce((a, b) => a + b, 0) / w.length : 0;
    }
    return 0;
  };
  return makeScene2D(name, function* (view) {
    const z = createSignal(1), cx = createSignal(540), cy = createSignal(1150), sx = createSignal(0), sy = createSignal(0);
    const ton = new Stick({who: 'work', shirt: opts.tShirt, position: [TX, FY], scale: [1, 1], talkFn: talk('WORK')});
    const ploy = new Stick({who: 'work', shirt: opts.pShirt ?? '#f28bb3', hair: 'long', position: [PX, FY], scale: [-1, 1], talkFn: talk('PLOY')});
    ton.setPose(SIT); ploy.setPose(SIT); ton.bob(0.4); ploy.bob(0.4);
    ton.rotation(1.5); ploy.rotation(1.5);                  // เอียงนิดเดียว = ปิดเงาพื้นของท่ายืน
    let curC: Cut = CUTS[0] ?? {cam: 'W'}; let cutT0 = 0, bit = 0;
    const marks = new Paint({painter: c => {                 // เครื่องหมายอารมณ์เหนือหัว (คำนวณจากเวลาในช็อต)
      const k = spring((T() - cutT0) / 0.5), now = T();
      const mk = (x: number, e: string | undefined, sd: number) => {
        if (!e) return;
        if (e === 'shock' || e === 'rage') {
          c.save(); c.translate(x - sd * 135, HEAD - 70); c.scale(k, k); c.rotate(-sd * 0.15);
          c.font = '900 120px Waree'; c.textAlign = 'center'; c.lineWidth = 14; c.strokeStyle = INK; c.strokeText('!', 0, 0);
          c.fillStyle = e === 'rage' ? '#e0403c' : '#ffd41a'; c.fillText('!', 0, 0); c.restore();
        }
        if (e === 'tired') {                                    // หยดเหงื่อไหลลงช้าๆ
          const y = HEAD - 60 + ((now - cutT0) * 40) % 60;
          c.save(); c.translate(x + sd * 62, y); c.scale(k, k); c.beginPath(); c.moveTo(0, -26); c.quadraticCurveTo(18, 4, 0, 16); c.quadraticCurveTo(-18, 4, 0, -26);
          c.fillStyle = '#7cc8f2'; c.fill(); c.lineWidth = 5; c.strokeStyle = INK; c.stroke(); c.restore();
        }
      };
      mk(TX + 40, curC.t, 1); mk(PX - 40, curC.p, -1);
    }});
    const world = new Node({children: [new Paint({painter: c => (SCENES[curC.scene ?? 'bench'] ?? scenery)(c)}), ton, ploy, marks]});
    const bgCol = createSignal(PAL[0]);
    view.add(new Rect({width: 1080, height: 1920, fill: bgCol}));
    view.add(new Node({position: () => [-540 + sx(), -960 + sy()], children: [
      new Node({position: [540, 960], scale: z, children: [new Node({position: () => [-cx() + Math.sin(T() * 0.55) * 7, -cy() + Math.cos(T() * 0.4) * 5], children: [world]})]}),
    ]}));
    view.add(new Paint({painter: c => {                        // ฉากหน้า: ฟองสีลอยขึ้นช้าๆ (ชั้นความลึกที่ 3)
      const t = T();
      for (let i = 0; i < 16; i++) {
        const sp = 40 + rnd(i * 3) * 50, y = 960 - (((t * sp + rnd(i) * 2300) % 2300) - 150), x = -540 + rnd(i * 7) * 1080 + Math.sin(t * 0.7 + i) * 30;
        c.globalAlpha = 0.16 + rnd(i * 5) * 0.14; c.fillStyle = ['#ffd41a', '#f28bb3', '#7cc8f2', '#8fd694'][i % 4];
        c.beginPath(); c.arc(x, y, 10 + rnd(i * 11) * 26, 0, Math.PI * 2); c.fill();
      }
      c.globalAlpha = 1;
    }}));
    const wipe = new Rect({width: 1300, height: 2100, fill: '#ffd41a', x: -2000, rotation: 8}); 
    const sub = new Layout({layout: true, direction: 'column', alignItems: 'center', position: [0, 470], width: 1000});
    view.add(sub);
    const fx = new Node({}); view.add(fx);
    const tagTxt = new Txt({text: '', fontFamily: FONT, fontWeight: 700, fontSize: 50, fill: '#141418'});
    const tag = new Rect({layout: true, padding: [14, 34], radius: 40, fill: '#ffd41a', stroke: '#141418', lineWidth: 6, position: [0, -800], scale: 0, children: [tagTxt]});
    view.add(tag); view.add(wipe); let tagNow = '';
    view.add(new Rect({x: () => -540 + (1080 * T()) / TOTAL / 2, y: -954, width: () => (1080 * T()) / TOTAL, height: 12, fill: '#ffd41a'}));

    let done = false;
    function* clock(): ThreadGenerator { while (!done) { T(useTime()); yield; } }
    function* shake(amp: number, d: number): ThreadGenerator {
      const t0 = useTime();
      while (useTime() - t0 < d) { const u = (useTime() - t0) / d, k = amp * (1 - u); sx(Math.sin((useTime() - t0) * 83) * k); sy(Math.cos((useTime() - t0) * 71) * k); yield; }
      sx(0); sy(0);
    }
    function* shots(): ThreadGenerator {
      for (const [i, S] of SHOTS.entries()) {
        cur = S; const C = CUTS[i] ?? {cam: 'W'}; curC = C; cutT0 = S.start;
        const [zz, xx, yy] = CAMS[C.cam];
        z(zz); cx(xx); cy(yy);
        if (C.t) ton.expr(C.t); if (C.p) ploy.expr(C.p);
        if (C.tp) ton.setPose(DUO_POSES[C.tp]); if (C.pp) ploy.setPose(DUO_POSES[C.pp]);
        sub.removeChildren();
        const L = S.lines[0];
        if (L?.txt) for (const r of L.txt.split('\n')) sub.add(new Txt({text: r, fontFamily: FONT, fontWeight: 700, fontSize: fitSize(r), fill: '#ffffff',
          stroke: '#141418', lineWidth: 18, strokeFirst: true, lineHeight: 96}));
        sub.scale(0.85);
        const tasks: ThreadGenerator[] = [sub.scale(1, 0.12, easeOutBack), z(zz * 1.04, S.D)];
        if ((C.tag ?? '') !== tagNow) {                         // ป้ายหัวข้อ (เปลี่ยนเรื่อง = เด้งใหม่)
          const first = tagNow === ''; tagNow = C.tag ?? ''; tagTxt.text(tagNow); tag.scale(0);
          if (tagNow) {                                         // ทรานสิชัน: ปาดสีเหลือง + ป้ายใหญ่กลางจอแล้วเลื่อนขึ้นไปมุมบน
            if (!first) { bit++; wipe.x(-1800); tasks.push(wipe.x(1800, 0.42)); }
            tasks.push(bgCol(PAL[bit % PAL.length], 0.35));
            const tight = C.cam === 'TT' || C.cam === 'PP';                       // ซูมแน่น: ป้ายกลางจอจะบังหน้า ให้ขึ้นมุมบนเลย
            tag.position([0, tight ? -800 : -330]);
            if (tight) tasks.push(tag.scale(1, 0.22, easeOutBack));
            else tasks.push((function* () { yield* tag.scale(1.55, 0.22, easeOutBack); yield* delay(0.3, all(tag.scale(1, 0.3), tag.position([0, -800], 0.3))); })());
          }
        }
        if (C.pExit) {                                          // พลอยลุกเดินหนีออกจากจอ
          ploy.rotation(0); ploy.setPose('stand'); ploy.y(FY - 88);
          tasks.push(delay(Math.max(0, (S.lines[0]?.b ?? 0) - 0.2), ploy.position.x(1500, 0.7)));
        }
        if (C.shake) tasks.push(shake(C.shake, Math.min(S.D, 0.9)));
        if (C.fx) {
          const t = new Txt({text: C.fx, fontFamily: FONT, fontWeight: 700, fontSize: 150, fill: '#e0403c', stroke: '#141418', lineWidth: 16,
            strokeFirst: true, position: [300, -560], rotation: 12, scale: 0});
          fx.add(t); tasks.push(t.scale(1, 0.15, easeOutBack));
        }
        tasks.push((function* () { const t0 = S.start + S.D; while (useTime() < t0 - 1e-4) yield; })());
        yield* all(...tasks);
        fx.removeChildren();
      }
      done = true;
    }
    yield* all(clock(), shots());
  });
}
