// ตัวละครบล็อก 3D (ของเราเอง) ใช้ร่วมกันทั้ง model sheet และวิดีโอ
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export const CAST = {
  WORK: {name: 'ต้น', tag: 'สายตื่นตูม', skin: '#ffd2a6', shirt: '#3f9e72', pants: '#384560', hair: '#4a3128', h: 1.0},
  PLOY: {name: 'พลอย', tag: 'สายใจเย็น ฉลาด', skin: '#ffdcbc', shirt: '#e0668c', pants: '#4a3c66', hair: '#3a2620', h: 1.0},
  BOSS: {name: 'พี่บอส', tag: 'มั่นใจเกินร้อย', skin: '#f0c294', shirt: '#34477a', pants: '#22283b', hair: '#2e2420', h: 1.08},
  MINT: {name: 'น้องมิ้น', tag: 'เด็กฝึกงาน ติดโซเชียล', skin: '#ffe0bf', shirt: '#f2bd3e', pants: '#5a82bf', hair: '#4a3128', h: .94},
};
function noiseTex() {
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); const id = g.createImageData(256, 256);
  let s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < id.data.length; i += 4) { const v = 128 + (r() - .5) * 50; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 255; }
  g.putImageData(id, 0, 0); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2, 2); return t;
}
export const BUMP = noiseTex();
export const mat = (col, o = {}) => new THREE.MeshStandardMaterial(Object.assign({color: col, roughness: .42, metalness: 0, bumpMap: BUMP, bumpScale: .25}, o));
const flat = col => new THREE.MeshStandardMaterial({color: col, roughness: .35});
const SPH = new THREE.SphereGeometry(1, 40, 28);
const RB = (w, h, d, r) => new RoundedBoxGeometry(w, h, d, 5, r);
function M(geo, m, p, s, parent) { const o = new THREE.Mesh(geo, m); if (p) o.position.set(...p); if (s) o.scale.set(...s); o.castShadow = o.receiveShadow = true; parent.add(o); return o; }
// ท่าแขน [ซ้าย, ขวา] (เรเดียน หมุนรอบแกน z; ค่าบวก = กางออก)
export const POSES = {stand: [.08, .08], panic: [2.6, 2.6], point: [.08, 1.5], cheer: [2.8, 2.8], phone: [.08, 2.5], think: [.08, 2.9], wave: [.08, 2.6], jump: [2.7, 2.7]};
// หน้า
function face(hd, ex, C) {
  const ink = flat('#1c1418'), white = flat('#ffffff'), mouthM = flat('#7a1e2a'), z = .372;
  const eye = (x) => {
    if (ex === 'happy') { const a = M(new THREE.TorusGeometry(.07, .022, 10, 20, Math.PI), ink, [x, .04, z], null, hd); return; }
    if (ex === 'dizzy') { [1, -1].forEach(k => { const b = M(RB(.15, .035, .02, .01), ink, [x, .05, z], null, hd); b.rotation.z = k * .785; }); return; }
    if (ex === 'smug') { M(SPH, white, [x, .03, z - .01], [.12, .07, .04], hd); M(RB(.16, .045, .02, .01), mat(C.skin), [x, .085, z + .01], null, hd); M(SPH, ink, [x, .01, z + .02], [.055, .05, .02], hd); return; }
    const big = ex === 'shock' || ex === 'scared';
    M(SPH, white, [x, .04, z - .01], [.12, big ? .16 : .13, .04], hd);
    M(SPH, ink, [x, ex === 'sad' ? .01 : .03, z + .02], [big ? .05 : .065, big ? .06 : .075, .02], hd);
    M(SPH, new THREE.MeshBasicMaterial({color: '#fff'}), [x - .025, .07, z + .035], [.02, .02, .01], hd);
  };
  eye(-.18); eye(.18);
  [-.28, .28].forEach(d => M(SPH, flat('#ff8f9c'), [d, -.13, z - .005], [.085, .045, .015], hd));
  // ปาก
  if (ex === 'shock' || ex === 'scared') M(SPH, mouthM, [0, -.21, z], [.075, .095, .02], hd);
  else if (ex === 'sad') { const m = M(new THREE.TorusGeometry(.09, .022, 10, 20, Math.PI), mouthM, [0, -.25, z], null, hd); }
  else if (ex === 'angry' || ex === 'determined') M(RB(.18, .04, .02, .01), mouthM, [0, -.18, z], null, hd);
  else if (ex === 'smug') { const m = M(RB(.16, .035, .02, .01), mouthM, [.04, -.17, z], null, hd); m.rotation.z = .25; }
  else if (ex === 'happy' || ex === 'grin') { const m = M(new THREE.CircleGeometry(.12, 24, Math.PI, Math.PI), mouthM, [0, -.13, z + .005], null, hd); M(new THREE.CircleGeometry(.09, 24, Math.PI, Math.PI), white, [0, -.135, z + .008], [1, .45, 1], hd); }
  else { const m = M(new THREE.TorusGeometry(.1, .022, 10, 20, Math.PI), mouthM, [0, -.14, z], null, hd); m.rotation.z = Math.PI; }
  // คิ้ว
  const tilt = {angry: -.35, determined: -.3, sad: .35, scared: .3, smug: -.12}[ex] || 0;
  [-1, 1].forEach(s => { const b = M(RB(.16, .04, .02, .01), mat(C.hair), [s * .18, ex === 'shock' || ex === 'scared' ? .27 : .22, z], null, hd); b.rotation.z = -s * tilt; });
}
export function person(who, opt = {}) {
  const C = CAST[who], g = new THREE.Group(), pose = opt.pose || 'stand', ex = opt.expr || 'normal';
  const sk = mat(C.skin), sh = mat(opt.out ? '#8a8792' : C.shirt), pa = mat(C.pants), hr = mat(C.hair);
  const legs = [];
  [-.21, .21].forEach((d, i) => { const L = new THREE.Group(); L.position.set(d, .97, 0); g.add(L); legs.push(L); M(RB(.4, .95, .42, .08), pa, [0, -.47, 0], null, L); M(RB(.44, .18, .5, .07), mat('#33303a'), [0, -.88, .04], null, L); });
  M(RB(.86, .95, .48, .1), sh, [0, 1.45, 0], null, g);
  const arms = [];
  const P = POSES[pose] || POSES.stand;
  [-1, 1].forEach((side, i) => { const a = new THREE.Group(); a.position.set(side * .64, 1.85, 0); a.rotation.z = side * P[i]; g.add(a); arms.push(a); M(RB(.38, .82, .4, .08), sh, [0, -.38, 0], null, a); M(RB(.36, .2, .38, .08), sk, [0, -.86, 0], null, a); });
  if (pose === 'jump') { legs[0].rotation.x = .5; legs[1].rotation.x = -.4; }
  if (pose === 'point') arms[1].rotation.x = -.35;
  if (pose === 'think') { arms[1].rotation.z = 2.25; arms[1].rotation.x = -1.05; }
  if (who === 'BOSS') { M(RB(.12, .55, .04, .02), mat('#c23a44'), [0, 1.55, .26], null, g); M(RB(.5, .12, .04, .02), mat('#f6efe6'), [0, 1.88, .25], null, g); }
  if (who === 'MINT') { M(RB(.4, .24, .04, .03), mat('#d9a52f'), [0, 1.25, .25], null, g); M(RB(.3, .2, .03, .03), mat('#ffffff'), [.22, 1.72, .25], null, g); }  // กระเป๋า + บัตรฝึกงาน
  if (who === 'WORK') M(RB(.86, .08, .49, .03), mat('#2c7552'), [0, 1.1, 0], null, g);
  if (who === 'PLOY') M(RB(.3, .3, .04, .06), mat('#ffd1df'), [0, 1.6, .25], null, g);
  const hd = new THREE.Group(); hd.position.set(0, 2.36, 0); g.add(hd);
  M(RB(.82, .78, .74, .2), sk, [0, 0, 0], null, hd);
  face(hd, ex, C);
  if (who === 'WORK') { M(RB(.88, .2, .8, .05), hr, [0, .44, 0], null, hd); for (let i = 0; i < 4; i++) M(RB(.18, .24, .5, .04), hr, [-.3 + i * .2, .62 + (i % 2) * .07, -.05], null, hd); }
  if (who === 'PLOY') { M(RB(.92, .24, .82, .06), hr, [0, .44, 0], null, hd); [-1, 1].forEach(s => M(RB(.14, .74, .8, .05), hr, [s * .47, .02, -.02], null, hd)); M(RB(.92, .74, .12, .05), hr, [0, .03, -.4], null, hd); }
  if (who === 'BOSS') { M(RB(.88, .2, .8, .05), hr, [0, .45, 0], null, hd); M(RB(.3, .12, .8, .04), hr, [-.25, .58, 0], null, hd);
    [-1, 1].forEach(s => { const r = M(new THREE.TorusGeometry(.14, .022, 8, 4), mat('#2a2a33'), [s * .18, .04, .385], null, hd); r.rotation.z = Math.PI / 4; }); M(RB(.1, .03, .02, .01), mat('#2a2a33'), [0, .06, .385], null, hd); }
  if (who === 'MINT') { M(RB(.88, .2, .8, .05), hr, [0, .44, 0], null, hd); M(RB(.3, .3, .3, .08), hr, [.3, .7, -.2], null, hd); M(RB(.2, .3, .2, .06), hr, [.42, .92, -.3], null, hd); M(RB(.12, .12, .12, .04), mat('#f2a33a'), [.2, .58, -.05], null, hd); }
  if (pose === 'phone') { const ph = M(RB(.26, .44, .06, .04), mat('#2a2730'), [0, -1.0, .22], null, arms[1]); M(new THREE.PlaneGeometry(.2, .36), new THREE.MeshBasicMaterial({color: '#9fd1ff'}), [0, -1.0, .255], null, arms[1]); }
  if (ex === 'dizzy') for (let i = 0; i < 3; i++) { const a = i * 2.1; M(new THREE.OctahedronGeometry(.08), new THREE.MeshBasicMaterial({color: '#ffd34a'}), [Math.cos(a) * .55, .65, Math.sin(a) * .45], null, hd); }
  g.scale.setScalar(C.h);
  g.userData = {head: hd, arms, legs};
  return g;
}
export function studio(scene, bgCol = '#eef1f6') {
  scene.background = new THREE.Color(bgCol);
  scene.add(new THREE.HemisphereLight('#ffffff', '#c9c2d6', 1.1));
  const key = new THREE.DirectionalLight('#fff3e2', 2.2); key.position.set(-4, 8, 7); key.castShadow = true; key.shadow.mapSize.set(1024, 1024);
  Object.assign(key.shadow.camera, {left: -4, right: 4, top: 5, bottom: -2, near: 1, far: 30}); key.shadow.radius = 5; key.shadow.bias = -.0005; scene.add(key);
  const rim = new THREE.DirectionalLight('#bfe0ff', 1.1); rim.position.set(5, 5, -6); scene.add(rim);
  const fl = new THREE.Mesh(new THREE.CircleGeometry(3, 48), new THREE.ShadowMaterial({opacity: .22})); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; scene.add(fl);
}
