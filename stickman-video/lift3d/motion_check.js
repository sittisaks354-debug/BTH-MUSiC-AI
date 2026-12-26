// ตัววัดคุณภาพท่าทาง (หลักฐาน QC): node lift3d/motion_check.js <name> [t0] [t1]
//  - foot slide: เท้าที่แตะพื้น (เท้าต่ำสุด) เลื่อนแนวนอนกี่ ซม./เฟรม ขณะตัวละครเดิน (1 หน่วย = 0.32 ม. ตามสัดส่วนตัวสูง ~1.7 ม.)
//  - gaze: % เวลาที่คนฟังหันหน้า (หัว) ไปทางผู้พูด ภายใน 35° (ไม่นับ ผู้บรรยาย/คนถือมือถือ-กระดาษ/ผู้พูดนอกภาพ)
//  - frozen: ช่วงยาวสุดที่ท่าตัวละครไม่ขยับเลย (วินาที)
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const [name, a0, a1] = process.argv.slice(2);
(async () => {
  const tl = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'lift', 'out', name + '.json')));
  const t0 = +(a0 || 0), t1 = +(a1 || tl.total);
  const b = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
  const p = await b.newPage({viewport: {width: 540, height: 960}});
  await p.goto('http://localhost:8766/lift3d/movie.html'); await p.waitForFunction(() => document.title === 'ready', {timeout: 120000});
  await p.evaluate(t => window.load(t), tl);
  const r = await p.evaluate(({t0, t1, tl}) => {
    const U = .32 * 100, out = {slide: [], gazeOK: 0, gazeN: 0, frozen: {}, ymin: {}}, prev = {}, still = {};
    for (let T = t0; T < t1; T += 1 / 30) {
      window.seek(T);
      const i = tl.shots.findIndex(s => T < s.start + s.D), sh = tl.shots[i < 0 ? tl.shots.length - 1 : i], u = T - sh.start;
      const L = sh.lines.find(l => u >= l.a && u <= l.b);
      for (const w in AV) { const a = AV[w]; if (!a.visible) { delete prev[w]; continue; }
        a.updateMatrixWorld(true); const ud = a.userData;
        const feet = (ud.feet || []).map(f => f.getWorldPosition(new a.position.constructor()));
        const root = a.position.clone(), hd = ud.head.getWorldDirection(new a.position.constructor());
        const sig = [ud.head.rotation.x, ud.head.rotation.y, ...(ud.arms || []).map(x => x.rotation.x), root.x, root.z].map(v => v.toFixed(3)).join();
        if (prev[w]) {
          const moved = Math.hypot(root.x - prev[w].root.x, root.z - prev[w].root.z) > .004;
          if (moved && feet.length === 2) for (let k = 0; k < 2; k++) {   // เท้าที่แตะพื้นจริง: ข้อเท้าสูงไม่เกินระดับต่ำสุด + 1.6 ซม. ทั้งสองเฟรม
            const g = (out.ymin[w] ?? 9) + .05; if (!(feet[k].y < g && prev[w].feet[k].y < g)) continue;
            const sl = Math.hypot(feet[k].x - prev[w].feet[k].x, feet[k].z - prev[w].feet[k].z) * U; out.slide.push(sl); if (sl > 4) (out.big = out.big || []).push([+T.toFixed(2), w, +sl.toFixed(1), k]); }
          still[w] = sig === prev[w].sig ? (still[w] || 0) + 1 / 30 : 0; out.frozen[w] = Math.max(out.frozen[w] || 0, still[w]);
        }
        feet.forEach(f => { out.ymin[w] = Math.min(out.ymin[w] ?? 9, f.y); }); prev[w] = {root, feet, sig, k: feet.length === 2 ? (feet[0].y < feet[1].y ? 0 : 1) : 0};
        if (L && u - L.a > .6 && L.spk !== w && L.spk !== 'NARR' && w !== 'SHADE' && AV[L.spk] && AV[L.spk].visible && !ud.phone.visible && !(ud.paper && ud.paper.visible)) {
          const s = AV[L.spk].position, dx = s.x - root.x, dz = s.z - root.z, n = Math.hypot(dx, dz);
          if (n > .3) { const hn = Math.hypot(hd.x, hd.z) || 1; const cos = (hd.x * dx + hd.z * dz) / (hn * n);
            out.gazeN++; if (cos > Math.cos(50 * Math.PI / 180)) out.gazeOK++; }   // หันหาผู้พูด (มุมไม่เกิน 50° = 3/4 หันเข้ากล้อง)
        }
      }
    }
    return out;
  }, {t0, t1, tl});
  const s = r.slide.sort((x, y) => x - y), q = f => s.length ? s[Math.min(s.length - 1, Math.floor(f * s.length))] : 0;
  const res = {name, t0, t1, walk_frames: s.length, foot_slide_cm_p50: +q(.5).toFixed(2), foot_slide_cm_p95: +q(.95).toFixed(2), foot_slide_cm_max: +(s[s.length - 1] || 0).toFixed(2),
    gaze_listener_pct: r.gazeN ? +(100 * r.gazeOK / r.gazeN).toFixed(1) : null, gaze_samples: r.gazeN, frozen_max_s: r.frozen, big: (r.big || []).slice(0, 12)};
  console.log(JSON.stringify(res, null, 1)); await b.close();
})();
