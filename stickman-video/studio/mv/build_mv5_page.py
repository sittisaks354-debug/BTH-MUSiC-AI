"""สร้าง lift3d/story_mv5.html จาก story_mv4.html (ไม่แก้ของเดิม) เพิ่มเครื่องมือภาพ MV 3 อย่าง
1) LOOK   สีแยกตามอารมณ์ + ลำแสงจากจุดสว่าง + แสงฟุ้งขอบไฟ + เกรนฟิล์ม   (v.look: 0 = ปิด)
2) LYRICS เนื้อเพลงตัวใหญ่ เด้งทีละบรรทัดตามเสียงร้อง ไล่สี เอียง           (v.lyrold: 1 = แบบเดิม)
3) SPLIT  หลายมุมกล้องพร้อมกันแบบช่องการ์ตูน   v.split: [{p,t,fov,..}, ..] 2-3 ช่อง
ใช้: python3 studio/mv/build_mv5_page.py แล้ว PAGE=story_mv5 ตอน render"""
from pathlib import Path
D = Path(__file__).resolve().parents[2] / 'lift3d'; s = (D / 'story_mv4.html').read_text()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
LOOK = r"""comp.addPass(grade);
// ---------- LOOK (mv5) ----------
const LK = {tDiffuse: {value: null}, sh: {value: new THREE.Color()}, hi: {value: new THREE.Color()}, sun: {value: new THREE.Vector2(.5, 1.05)}, ray: {value: 0}, T: {value: 0}, on: {value: 1}, sat: {value: 1.1}};
const LOOKS = {  // [เงา, สว่าง, ลำแสง, ความสด]
  day: ['#2f7fa0', '#ffe2b0', .35, 1.16], night: ['#1c3f9c', '#ffc890', .55, 1.14], party: ['#4a18b0', '#ffd0a0', .85, 1.18], gold: ['#2a3a80', '#ffc070', .7, 1.1],
  sunset: ['#5a2a8c', '#ffb070', .9, 1.15], lone: ['#1c4a8c', '#c8dcff', .45, .86], red: ['#5c0a30', '#ff9a80', .6, 1.12], dark: ['#122a60', '#a8c8ff', .35, .9]};
const look = new ShaderPass(new THREE.ShaderMaterial({uniforms: LK, vertexShader: V0, fragmentShader: `uniform sampler2D tDiffuse; uniform vec3 sh, hi; uniform vec2 sun; uniform float ray, T, on, sat; varying vec2 v;
 float L(vec3 c){ return dot(c, vec3(.3, .59, .11)); } float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
 void main(){ vec3 c = texture2D(tDiffuse, v).rgb; if (on < .5) { gl_FragColor = vec4(c, 1.); return; }
  float j = h(v * 917. + fract(T)); vec3 g = vec3(0.); vec2 d = (sun - v) * .55; for (int i = 0; i < 28; i++) { float t = (float(i) + j) / 28.; vec3 q = texture2D(tDiffuse, clamp(v + d * t, .002, .998)).rgb; g += q * smoothstep(.72, 1., L(q)) * (1. - t); } g /= 14.;
  vec3 a = vec3(0.); for (int i = 0; i < 16; i++) { float t = float(i) * 2.39996, r = sqrt((float(i) + .5) / 16.) * 46.; vec3 q = texture2D(tDiffuse, v + vec2(cos(t), sin(t)) * r / vec2(1080., 1920.)).rgb; a += q * smoothstep(.8, 1., L(q)); } a /= 16.;
  float l = L(c); c = mix(vec3(l), c, sat);
  c = mix(c, c * (sh * 1.5 + .28), .5 * (1. - smoothstep(0., .55, l))); c = mix(c, c * hi * 1.04, .55 * smoothstep(.45, 1., l));
  c = c * c * (3. - 2. * c) * .42 + c * .58;
  vec3 add = g * hi * ray * .62 + a * vec3(1., .5, .3) * .26; c = 1. - (1. - clamp(c, 0., 1.)) * (1. - clamp(add, 0., .8));
  c += (h(floor(v * vec2(720., 1280.)) + fract(T * 7.13)) - .5) * .035 * (1. - l * .6); gl_FragColor = vec4(clamp(c, 0., 1.), 1.); }`})); look.uniforms = LK; look.material.uniforms = LK; comp.addPass(look);
function lookSet(S) { const q = LOOKS[S.md] || LOOKS.day; LK.on.value = S.v.look === 0 ? 0 : 1; LK.sh.value.setStyle(q[0], THREE.LinearSRGBColorSpace); LK.hi.value.setStyle(q[1], THREE.LinearSRGBColorSpace); LK.ray.value = q[2] * (S.md === 'party' ? .8 + .5 * S.pulse : 1); LK.sat.value = q[3]; LK.T.value = S.T; const n = S.v.sun || [.72, 1.02]; LK.sun.value.set(...n); }"""
rep('comp.addPass(grade);', LOOK)
LYR = r"""// ---------- เนื้อเพลงเด้ง (mv5) ----------
const LCOL = {party: ['#ffe600', '#ff2fa0'], night: ['#ffe600', '#ff7a1a'], gold: ['#ffe600', '#ff7a1a'], lone: ['#8fe3ff', '#2f86ff'], red: ['#ffb02e', '#ff1f45'], sunset: ['#ffe600', '#ff4a4a'], day: ['#ffe600', '#ff6a1a'], dark: ['#8fe3ff', '#3a7bff']};
function kinetic(l, S) {
  const [a, b, text, e] = l; if (S.u < a || S.u > b) return; const lines = text.split('\n'), tot = lines.join('').length, v0 = l[4] ?? a, k = cl((S.u - v0) / (e - v0)), pal = LCOL[S.md] || LCOL.day; let done = 0; const out = cl((b - S.u) / .1), Z = lines.map(s => fit(s, 138, 930)), gap = 24; let Y = (S.v.split ? 1690 : 1610) - (lines.length - 1) * (Z[Z.length - 1] + gap);
  lines.forEach((s, j) => { const z = Z[j], r0 = done / tot, q = cl((k * tot - done) / s.length); done += s.length; const t0 = v0 + (e - v0) * r0, w = S.u - Math.max(a, t0 - .12); const X = W / 2; if (j) Y += z + gap; if (w < 0) return;
    const pop = back(cl(w / .26)), act = q > 0 && q < 1 ? 1 : 0, sc0 = Math.max(.01, pop) * (act ? 1 + .045 * S.pulse : q >= 1 ? .94 : 1); x.save(); x.globalAlpha = out; x.translate(X, Y - z * .3); x.rotate((j % 2 ? .022 : -.03)); x.scale(sc0, sc0); x.translate(0, z * .3); x.font = `800 ${z}px ${F}`; x.textAlign = 'left'; x.lineJoin = 'round'; const tw = x.measureText(s).width, x0 = -tw / 2;
    x.lineWidth = z * .3; x.strokeStyle = '#140a2c'; x.strokeText(s, x0 + 5, 11); x.strokeText(s, x0, 0); x.fillStyle = '#ffffff'; x.fillText(s, x0, 0);
    const g = x.createLinearGradient(0, -z * .85, 0, z * .15); g.addColorStop(0, pal[0]); g.addColorStop(1, pal[1]); x.beginPath(); x.rect(x0 - 12, -z * 1.5, (tw + 24) * q, z * 2.2); x.clip(); x.fillStyle = g; x.fillText(s, x0, 0); x.restore(); });
}
function overlay(S) {
  if (!S.pre) x.drawImage(R.domElement, 0, 0); const v = S.v;"""
rep("function overlay(S) {\n  x.drawImage(R.domElement, 0, 0); const v = S.v;", LYR)
rep("(v.lyr || []).forEach(l => karaoke(l, S));", "(v.lyr || []).forEach(l => (v.lyrold ? karaoke : kinetic)(l, S));")
i = s.index('window.seek = T =>'); j = s.index('window.grab')
s = s[:i] + r"""function draw3d() { if (MIR.visible) { MIR.updateMatrixWorld(); BEAM.forEach(b => b.userData.v = b.visible); const mv = MOTE.visible; MOTE.visible = false; mirDraw(R, sc, cam); MOTE.visible = mv; } comp.render(); }
// ---------- หลายมุมพร้อมกัน แบบช่องการ์ตูน (mv5) ----------
function panels(S) { const P = S.v.split, n = P.length, sk = 70, gap = 9, PH = 1440; x.fillStyle = '#fff'; x.fillRect(0, 0, W, H);
  P.forEach((c, i) => { const y0 = PH * i / n, y1 = PH * (i + 1) / n, dl = i ? sk : 0, dr = sk, dir = i % 2 ? 1 : -1; const S2 = Object.assign({}, S, {v: Object.assign({}, S.v, {cam: c, cams: undefined, hero: c.hero || S.v.hero, tr: undefined})}); camera(S2); draw3d(); const q = 1 - Math.pow(1 - cl((S.u - i * .09) / .22), 3), off = (1 - q) * W * dir, mid = (y0 + y1) / 2;
    x.save(); x.beginPath(); x.moveTo(0, y0 + (i ? gap + dl * .5 : 0)); x.lineTo(W, y0 + (i ? gap - dl * .5 : 0)); x.lineTo(W, y1 - (dr ? gap + dr * .5 : 0)); x.lineTo(0, y1 - (dr ? gap - dr * .5 : 0)); x.closePath(); x.clip(); x.fillStyle = '#1b1030'; x.fillRect(0, y0 - sk, W, y1 - y0 + 2 * sk); x.drawImage(R.domElement, off, mid - H / 2); x.restore(); });
  { x.save(); x.beginPath(); x.moveTo(0, PH + gap + sk * .5); x.lineTo(W, PH + gap - sk * .5); x.lineTo(W, H); x.lineTo(0, H); x.closePath(); x.clip(); const g = x.createLinearGradient(0, PH, W, H); g.addColorStop(0, '#3a1480'); g.addColorStop(1, '#8a1f7a'); x.fillStyle = g; x.fillRect(0, PH - sk, W, H); x.fillStyle = 'rgba(255,255,255,.10)'; const pu = 7 + 5 * S.pulse; for (let a = 0; a < 26; a++) for (let b = 0; b < 12; b++) { x.beginPath(); x.arc(a * 44 + (b % 2) * 22, PH + b * 44, pu * (.4 + b / 14), 0, 7); x.fill(); } x.restore(); } S.pre = 1; }
window.seek = T => { const S = stateAt(T); world(S); chars(S); held(S); lookSet(S); R.shadowMap.needsUpdate = true; if (S.v.split) panels(S); else { camera(S); draw3d(); } overlay(S); };
""" + s[j:]
(D / 'story_mv5.html').write_text(s); print('ok', len(s))
