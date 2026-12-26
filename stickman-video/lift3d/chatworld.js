// ฉาก "โลกแชต": จอมือถือยักษ์ + กล่องข้อความ 3D ที่ตัวละครยืนได้ (หน้าตาออกแบบเอง ไม่อิงแอปจริง)
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export const F = '"Noto Sans Thai","DejaVu Sans"';
export const RB = (w, h, d, r) => new RoundedBoxGeometry(w, h, d, 5, r);
export const mat = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({color: c, roughness: .38}, o));
export function tex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
export function mesh(geo, m, p, par) { const o = new THREE.Mesh(geo, m); o.position.set(...p); o.castShadow = o.receiveShadow = true; par.add(o); return o; }
export function heart(g, X, Y, s, c) { g.fillStyle = c; g.beginPath(); g.moveTo(X, Y + s * .9); g.bezierCurveTo(X - s * 1.6, Y - s * .2, X - s * .7, Y - s * 1.2, X, Y - s * .35); g.bezierCurveTo(X + s * .7, Y - s * 1.2, X + s * 1.6, Y - s * .2, X, Y + s * .9); g.fill(); }
export function label(text, w, h, col, par, p, o = {}) {   // ป้ายตัวหนังสือโปร่งใส
  const t = tex(Math.round(w * 110), Math.round(h * 110), (g, W, H) => { let z = H * .8; g.font = `800 ${z}px ${F}`; z = Math.min(z, z * W * .94 / g.measureText(text).width); g.font = `800 ${z}px ${F}`; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; if (o.stroke) { g.lineWidth = z * .16; g.lineJoin = 'round'; g.strokeStyle = o.stroke; g.strokeText(text, W / 2, H / 2 + z * .3); } g.fillStyle = col; g.fillText(text, W / 2, H / 2 + z * .3); });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({map: t, transparent: true, depthWrite: false})); m.material.color.setScalar(o.glow || 2.6); m.position.set(...p); par.add(m); return m;
}
export const COL = {me: '#f0306e', them: '#f4f1ff', hot: '#ffb52e', mint: '#2ed3a6'};
export function bubble(par, text, {x = 0, y = 0, w = 6, h = 1.7, me = true, col, d = 3.2, tw = .9} = {}) {   // y = ขอบบน (จุดยืน)
  const G = new THREE.Group(); G.position.set(x, y, 0); par.add(G); const c = col || (me ? COL.me : COL.them);
  mesh(RB(w, h, d, .5), mat(c), [0, -h / 2, 0], G);
  const tail = mesh(RB(.8, .8, d * .9, .22), mat(c), [(me ? 1 : -1) * (w / 2 - .25), -h + .28, 0], G); tail.rotation.z = Math.PI / 4;
  if (text) label(text, w * tw, h * .72, me ? '#ffffff' : '#3a2a5c', G, [0, -h / 2, d / 2 + .02]); return G;
}
export function dots(par, {x = 0, y = 0} = {}) {   // "กำลังพิมพ์": กล่องจุดสามจุด ใช้เป็นพื้นเต้น
  const G = bubble(par, '', {x, y, w: 5, h: 1.6, me: false}); G.userData.dots = [-1.2, 0, 1.2].map((X, i) => mesh(new THREE.SphereGeometry(.4, 24, 16), mat(['#ff5d8f', '#ffb52e', '#2ed3a6'][i], {emissive: ['#ff5d8f', '#ffb52e', '#2ed3a6'][i], emissiveIntensity: .35}), [X, -.8, 1.65], G)); return G;
}
export function bear(par, p, s = 1) {   // สติกเกอร์หมี 3D ออกแบบเอง
  const G = new THREE.Group(), b = mat('#c98a52'), l = mat('#f6dcb4'), k = mat('#2b1d18'); G.position.set(...p); G.scale.setScalar(s); par.add(G);
  mesh(RB(1.5, 1.3, 1, .4), b, [0, .65, 0], G); mesh(RB(1.7, 1.4, 1.2, .5), b, [0, 1.85, 0], G); [-1, 1].forEach(q => { mesh(new THREE.SphereGeometry(.34, 20, 14), b, [q * .66, 2.55, 0], G); mesh(new THREE.SphereGeometry(.1, 12, 10), k, [q * .34, 1.95, .6], G); const a = mesh(RB(.42, .95, .45, .2), b, [q * .95, 1.0, .2], G); a.rotation.z = q * .7; });
  mesh(RB(.75, .5, .3, .14), l, [0, 1.6, .56], G); mesh(new THREE.SphereGeometry(.11, 12, 10), k, [0, 1.72, .73], G); mesh(RB(.95, .8, .15, .1), l, [0, .62, .47], G); return G;
}
export function wallTex(c) { return tex(1024, 1910, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); c.forEach((q, i) => gr.addColorStop(i / 2, q)); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.globalAlpha = .09; for (let i = 0; i < 60; i++) { const X = (i * 397) % w, Y = (i * 683) % h; if (i % 3) heart(g, X, Y, 20 + i % 4 * 6, '#fff'); else { g.fillStyle = '#fff'; g.beginPath(); g.roundRect(X, Y, 80, 44, 20); g.fill(); } } }); }
export function phoneWorld(scene) {
  const G = new THREE.Group(); scene.add(G); const W = 13.4, H = 25, wall = wallTex(['#2a1c66', '#4b2a8c', '#a43f86']);
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(W, H), new THREE.MeshStandardMaterial({map: wall, emissive: '#ffffff', emissiveMap: wall, emissiveIntensity: .2, roughness: .6})); scr.position.set(0, 0, -1.7); scr.receiveShadow = true; G.add(scr); G.userData.scr = scr;
  const fr = mat('#17131f', {roughness: .25, metalness: .5}); [[-1, 0], [1, 0]].forEach(([s]) => mesh(RB(.9, H + 1.6, 4.4, .4), fr, [s * (W / 2 + .4), 0, -.6], G)); [-1, 1].forEach(s => mesh(RB(W + 1.6, .9, 4.4, .4), fr, [0, s * (H / 2 + .4), -.6], G));
  return G;
}
export function chatLights(scene) {
  const hemi = new THREE.HemisphereLight('#b9b0ff', '#5a2560', .5); scene.add(hemi); const neon = [];
  const k = new THREE.DirectionalLight('#ffe9d2', 1.75); k.position.set(-7, 13, 16); k.castShadow = true; k.shadow.mapSize.set(2048, 2048); Object.assign(k.shadow.camera, {left: -13, right: 13, top: 15, bottom: -15, near: 1, far: 50}); k.shadow.radius = 4; k.shadow.bias = -.0004; k.shadow.normalBias = .03; scene.add(k);
  [['#ff4f9a', -6, 2, 7], ['#35c9ff', 6, 6, 6]].forEach(([c, X, Y, Z]) => { const p = new THREE.PointLight(c, 70, 24, 1.8); p.position.set(X, Y, Z); scene.add(p); neon.push(p); });
  return {hemi, key: k, neon};
}
