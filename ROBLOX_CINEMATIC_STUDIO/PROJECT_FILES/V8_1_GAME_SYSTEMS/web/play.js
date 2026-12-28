// หน้าเว็บทำแค่รับปุ่ม วาดภาพ และเล่นเสียง กติกาทั้งหมดรันจากไฟล์ Luau ของเกม (game.json)
const $ = i => document.getElementById(i), esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt() + ';')
const store = { get(k) { try { return localStorage.getItem(k) || '' } catch { return '' } }, set(k, v) { try { localStorage.setItem(k, v) } catch { } } }
const RAR = ['#c9c2d6', '#7ddf8c', '#66b7ff', '#d48bff', '#ffc24d'], BOSS = { BS_GORK: { who: 'CH11', name: 'กอร์ก', sub: 'โล่ที่ไม่มีวันแตก', bg: 'town' }, BS_ALDEN: { who: 'CH08', name: 'อัลเดน', sub: 'รุ่งอรุณลวง (ยาก)', bg: 'hall' } }
const HERO = { CH02: { name: 'เรน', sub: 'ดาบคมศูนย์ ชักเร็ว' }, CH07: { name: 'ไอริส', sub: 'ดาบคู่ หลบแล้วสวน' } }
let hero = HERO[store.get('v81hero')] ? store.get('v81hero') : 'CH02', foe = BOSS[store.get('v81foe')] ? store.get('v81foe') : 'BS_GORK'
let call, SPR, IMG = {}, info, live = false, mode = 'home', view, keys = [], held = {}, mx = 0

// ---------- โหลด ----------
const img = u => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = u })
async function boot() {
  const say = t => $('load').textContent = t
  const [g, s] = await Promise.all(['game.json', 'sprites.json'].map(u => fetch(u).then(r => r.json()))); SPR = s
  let n = 0; const all = [...Object.keys(SPR).map(k => [k, k + '.webp']), ['town', 'bg_town.jpg'], ['hall', 'bg_hall.jpg']]
  await Promise.all(all.map(async ([k, u]) => { IMG[k] = await img(u); say(`โหลดภาพ ${++n} จาก ${all.length}`) }))
  say('กำลังเปิดโค้ดเกม')
  const { LuauState } = await import('./luau-web.js'), L = await LuauState.createAsync({}), fns = {}
  for (const [p, code] of Object.entries(g.src)) { const f = L.loadstring('return function(script, require)\n' + code.replace(/^--!strict\n/, '') + '\nend', p, true); fns[p] = (await f())[0] }
  const api = (await (L.loadstring(g.play, 'play', true))(fns, Object.keys(fns).join('\n')))[0]
  call = async (...a) => { const r = await api(...a); return Array.isArray(r) ? r[0] : r }
  $('load').remove(); await pickHero(hero); home()
}
async function pickHero(h) { hero = h; store.set('v81hero', h); await call('start', h, store.get('v81save' + h)); info = JSON.parse(await call('info')) }
const save = s => s && store.set('v81save' + hero, s)

// ---------- หน้าแรก ----------
function thumb(cv, who, set, i = 0) { const a = SPR[who], d = cv.width = cv.clientWidth * 2, h = cv.height = 300, x = cv.getContext('2d'), k = a.sets[set][i], s = 1.5; x.drawImage(IMG[who], k % a.cols * a.w, (k / a.cols | 0) * a.h, a.w, a.h, d / 2 - a.ox * s - 12, h - 8 - a.oy * s, a.w * s, a.h * s) }
function home(over) {
  mode = 'home'; live = false; $('pad').hidden = true; $('home').hidden = false; $('say').textContent = ''
  const card = (o, sel, t) => Object.entries(o).map(([k, v]) => `<button data-${t}="${k}" aria-pressed="${k === sel}"><canvas data-w="${v.who || k}"></canvas>${v.name}<small>${v.sub}</small></button>`).join('')
  const S = $('setup'); S.hidden = false; S.style.cssText = 'display:flex;flex-direction:column;gap:14px'
  $('home').firstElementChild.textContent = over ? (over.won ? 'ชนะแล้ว' : 'ล้มแล้ว ลองอ่านท่าอีกครั้ง') : 'เลเวล -0 สนามลองระบบ'
  S.innerHTML = (over && over.won ? `<p>ได้ ${over.xp} ค่าประสบการณ์${over.lv ? ` ขึ้น ${over.lv} เลเวล` : ''}${over.got.length ? ' และ ' + over.got.map(x => `${esc(x[0])} ${x[1]} ชิ้น`).join(', ') : ''}</p>` : '') +
    `<h2>เล่นเป็นใคร</h2><div class="pick">${card(HERO, hero, 'h')}</div><h2>สู้กับใคร</h2><div class="pick">${card(BOSS, foe, 'b')}</div>
    <p>บอสจะบอกชื่อท่าและวิธีรับก่อนออกท่าทุกครั้ง กด “กัน” ให้พอดีจังหวะเพื่อปัดป้อง แล้วกด “หนัก” สวนกลับ</p>
    <button class="go" id="go">เริ่มสู้</button><button id="open">จัดอาวุธ ชุด สกิล</button>
    <p class="note">กติกา ดาเมจ บอส กระเป๋า และสกิลรันจากโค้ดเกมตัวจริง ภาพเป็นตัวละคร V8 ที่ถืออาวุธประจำตัว การเปลี่ยนอาวุธหรือชุดมีผลกับค่าพลังและจังหวะ แต่ภาพในหน้านี้ยังไม่เปลี่ยนตาม</p>`
  S.querySelectorAll('canvas').forEach(c => thumb(c, c.dataset.w, 'idle'))
  S.onclick = async e => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.h) { await pickHero(b.dataset.h); home() } else if (b.dataset.b) { foe = b.dataset.b; store.set('v81foe', foe); home() } else if (b.id === 'go') start(); else if (b.id === 'open') menu(true) }
}

// ---------- ต่อสู้ ----------
let slots = [], last = 0, acc = 0, busy = false, shake = 0, stopT = 0, parts = [], nums = [], cam = 0, trailP = [], ghost = {}
async function start() {
  await call('fight', foe); info = JSON.parse(await call('info')); $('home').hidden = true; mode = 'fight'; live = true; view = null; parts = []; nums = []; keys = []; held = {}; mx = 0; cam = 0; saidAt = 0
  const sk = info.skills.filter(s => s.have && s.kind !== 'passive'); slots = [...sk.filter(s => s.kind !== 'ultimate').slice(0, 2), ...sk.filter(s => s.kind === 'ultimate').slice(0, 1)]
  const f = info.forms[0]
  const B = [['L', 'ซ้าย'], ['R', 'ขวา'], ['dodge', 'หลบ'], ['light', 'ตี', 'hot'], ['block', 'กัน', 'rose'], ['use:IT_BREAD', 'ขนมปัง'], ['special', 'พิเศษ'], ['heavy', 'หนัก', 'hot'], ...slots.map(s => ['skill:' + s.id, s.name]), ...(f && slots.length < 4 ? [['form:' + f.id, f.name]] : [])]
  $('pad').innerHTML = B.map(([k, t, c]) => `<button data-k="${k}" class="${c || ''}">${esc(t)}<span class="cd"></span></button>`).join(''); $('pad').hidden = false; $('pn').textContent = `${HERO[hero].name} เลเวล -0`; $('bn').textContent = BOSS[foe].name
  size(); say('เริ่ม')
}
let saidAt = 0
const say = (a, b, t = 1600) => { $('say').innerHTML = esc(a) + (b ? `<span>${esc(b)}</span>` : ''); saidAt = performance.now() + t }
const toast = t => { $('toast').innerHTML = `<span>${esc(t)}</span>`; clearTimeout(toast.t); toast.t = setTimeout(() => $('toast').textContent = '', 1500) }
function press(k, on, b) {
  audio(); if (b) b.classList.toggle('on', on)
  if (k === 'L' || k === 'R') { held[k] = on; mx = (held.R ? 1 : 0) - (held.L ? 1 : 0); return }
  if (k === 'block') return void keys.push(on ? 'block' : 'unblock')
  if (on) { keys.push(k); if (k === 'light' || k === 'heavy') sfx('whoosh') }
}
$('pad').addEventListener('pointerdown', e => { const b = e.target.closest('button'); if (!b) return; e.preventDefault(); try { b.setPointerCapture(e.pointerId) } catch { } press(b.dataset.k, true, b); b._p = 1 })
for (const t of ['pointerup', 'pointercancel']) $('pad').addEventListener(t, e => { const b = e.target.closest('button'); if (b && b._p) { b._p = 0; press(b.dataset.k, false, b) } })
$('pad').addEventListener('click', e => { if (e.detail === 0) { const b = e.target.closest('button'); if (b) { press(b.dataset.k, true); setTimeout(() => press(b.dataset.k, false), 250) } } })
const KEY = { ArrowLeft: 'L', a: 'L', ArrowRight: 'R', d: 'R', j: 'light', k: 'heavy', q: 'dodge', ' ': 'dodge', f: 'block', l: 'special', 1: 's0', 2: 's1', 3: 's2', b: 'use:IT_BREAD' }
for (const t of ['keydown', 'keyup']) addEventListener(t, e => { let k = KEY[e.key]; if (mode !== 'fight' || !k || e.repeat) return; if (k[0] === 's' && k.length === 2) { k = slots[k[1]]; if (!k) return; k = 'skill:' + k.id } e.preventDefault(); press(k, t === 'keydown') })

async function step(dt) {
  const k = keys.join(','); keys = []
  const o = JSON.parse(await call('tick', dt, mx, k)); if (!o.p) return
  const old = view; view = o; view.mx = mx
  if (o.no && k && !/คูลดาวน์|ยังไม่จบท่า|ขยับ/.test(o.no)) toast(o.no)
  for (const e of Array.isArray(o.e) ? o.e : []) {
    const toMe = e.to === hero, who = toMe ? o.p : o.b
    if (e.kind === 'tell') { say(e.name, e.answer, e.time * 1000 + 500); sfx('tell') }
    else if (e.kind === 'phase') { say(`“${e.line}”`, 'บอสเปลี่ยนช่วง', 2200); shake = 10; sfx('phase') }
    else if (e.kind === 'dodge') { if (toMe) nums.push({ x: who.x, t: 0, s: 'หลบ', c: '#bfe6ff' }) }
    else if (e.kind === 'parry') { say(toMe ? 'ปัดป้อง' : 'โดนปัด', toMe ? 'กด “หนัก” สวนกลับ' : '', 900); burst(who.x, '#fff2b0', 22); stopT = .12; shake = 6; sfx('parry') }
    else if (e.kind === 'heal') nums.push({ x: who.x, t: 0, s: '+' + Math.round(e.damage), c: '#7ddf8c' })
    else if (e.damage) { const big = e.damage > 40; nums.push({ x: who.x, t: 0, s: Math.round(e.damage) + (e.counter ? ' สวน' : ''), c: toMe ? '#ff8b98' : '#fff', b: big }); burst(who.x, toMe ? '#ff5468' : e.kind === 'block' ? '#c9c2d6' : '#ffb36b', big ? 20 : 11); stopT = Math.max(stopT, big ? .09 : .05); shake = Math.max(shake, big ? 9 : 4); sfx(e.kind === 'block' ? 'block' : big ? 'heavy' : 'hit') }
    if (e.kind === 'guardbreak') say(toMe ? 'เกราะแตก' : 'บอสเสียหลัก', toMe ? '' : 'ตีได้เต็มที่', 1200)
  }
  if (old && old.b.s !== 'stunned' && o.b.s === 'stunned' && o.b.u > 1.5) say('บอสล้ม', 'ตีได้เต็มที่', 1400)
  hud(o)
  if (o.over) { save(o.save); live = false; say(o.over.won ? 'ชนะ' : 'ล้มแล้ว', '', 1500); setTimeout(async () => { info = JSON.parse(await call('info')); home(o.over) }, 1700) }
}
const w = (id, v) => $(id).style.transform = `scaleX(${Math.max(0, Math.min(1, v)) || 0})`
function hud(o) {
  w('hp', o.p.hp / o.p.mh); w('st', o.p.st / o.p.ms); w('fo', o.p.fo / o.p.mf); w('me', o.p.me / 100); w('bh', o.b.hp / o.b.mh)
  $('fx').textContent = (Array.isArray(o.p.fx) ? o.p.fx : []).map(f => f[0]).join(' ')
  const cd = o.p.cd || {}; for (const b of $('pad').children) { const [t, id] = b.dataset.k.split(':'); let v = 0; if (t === 'skill') { const s = slots.find(x => x.id === id); v = Math.max((cd[id] || 0) / s.cd, o.p.fo < s.focus || o.p.me < s.meter ? 1 : 0) } else if (t === 'special') v = (cd.special || 0) / 5; else if (t === 'form') v = Math.min(1, (cd[id] || 0) / 60); b.lastElementChild.style.transform = `scaleY(${Math.min(1, v)})` }
}

// ---------- ภาพ ----------
const cv = $('c'), X = cv.getContext('2d'); let W = 0, H = 0, D = 1
function size() { const r = cv.getBoundingClientRect(); D = Math.min(2.5, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = W * D; cv.height = H * D }
new ResizeObserver(size).observe($('stage'))
const burst = (x, c, n) => { for (let i = 0; i < n; i++) { const a = Math.random() * 6.3, v = 3 + Math.random() * 11; parts.push({ x, y: 3 + Math.random() * 1.5, vx: Math.cos(a) * v, vy: Math.sin(a) * v + 3, t: 0, l: .25 + Math.random() * .35, c }) } }
function frame(who, f, dt) {
  const S = SPR[who].sets; let k = 'idle', i = 0; const n = performance.now() / 1000
  if (f.hp <= 0) return ['stun', 0]
  if (f.a && S[f.a]) { const [s, a, r] = f.p, t = f.t; k = f.a; i = t < s * .5 ? 0 : t < s ? 1 : t < s + a * .5 ? 2 : t < s + a ? 3 : t < s + a + r * .4 ? 4 : t < s + a + r * .7 ? 5 : 6 }
  else if (f.a) { k = 'slashR'; i = 2 }
  else if (f.s === 'dodge') { k = 'dodge'; i = Math.min(5, f.dg / .07 | 0) }
  else if (f.s === 'stunned') { k = 'stun'; i = (n * 4 | 0) % 3 }
  else if (f.s === 'hurt') { k = 'hurt'; i = f.u > .12 ? 0 : 1 }
  else if (f.b) { k = 'block'; i = f.t < .09 ? 0 : 1 }
  else if (f.mv) { k = 'run'; i = (n * 14 | 0) % 10 }
  else i = [0, 1, 2, 3, 4, 5, 4, 3, 2, 1][(n * 4 | 0) % 10]
  const L = S[k] || S.idle; return [S[k] ? k : 'idle', Math.min(i, L.length - 1)]
}
function sprite(who, f, px, gy, u, flip, big) {
  const a = SPR[who], [k, i] = frame(who, f), n = a.sets[k][i], s = u * 5.6 / 191 * big
  X.save(); X.translate(px, gy); X.fillStyle = '#0006'; X.beginPath(); X.ellipse(0, 2, u * 1.7 * big, u * .42 * big, 0, 0, 7); X.fill()
  if (f.hp <= 0) { X.rotate((flip ? 1 : -1) * Math.min(1.45, (f.fall = (ghost[who] = (ghost[who] || 0) + .05)) * 1.4)); X.translate(0, -u * .5) } else ghost[who] = 0
  if (flip) X.scale(-1, 1)
  if (f.fm) { X.globalCompositeOperation = 'lighter'; const g = X.createRadialGradient(0, -u * 2.8, 0, 0, -u * 2.8, u * 4.4); g.addColorStop(0, who === 'CH08' ? '#a86cffaa' : '#ff8a30aa'); g.addColorStop(1, '#0000'); X.fillStyle = g; X.fillRect(-u * 5, -u * 8, u * 10, u * 9); X.globalCompositeOperation = 'source-over' }
  X.drawImage(IMG[who], n % a.cols * a.w, (n / a.cols | 0) * a.h, a.w, a.h, -a.ox * s, -a.oy * s, a.w * s, a.h * s); X.restore()
}
const SW = /slash|sweep|over|cross|draw|upper|spin|slam|thrust|hook|leap|stab|bash/
function arc(f, px, gy, u, dir, col) {
  if (!f.a || !SW.test(f.a)) return; const [s, a] = f.p, q = (f.t - s * .9) / (a + .1); if (q < 0 || q > 1) return
  X.save(); X.translate(px + dir * u * .8, gy - u * 2.7); X.scale(dir, 1); X.globalCompositeOperation = 'lighter'; X.globalAlpha = .75 * (1 - q); X.fillStyle = col
  X.beginPath(); if (/thrust|stab|bash/.test(f.a)) { X.ellipse(u * 3 + u * 2 * q, 0, u * 2.6, u * .16, 0, 0, 7) } else { const lo = /upper|slashL/.test(f.a), r = u * 3.4, A = lo ? 1.1 : -1.5, B = lo ? 1.1 - 2.5 * Math.min(1, q * 1.8) : -1.5 + 2.5 * Math.min(1, q * 1.8); X.arc(0, 0, r, A, B, lo); X.arc(-u * .5, 0, r * .84, B, A, !lo) } X.fill(); X.restore()
}
function draw(dt) {
  X.setTransform(D, 0, 0, D, 0, 0); const bg = IMG[BOSS[foe].bg]; if (!bg || !W) return
  const p = view ? view.p : { x: -5, hp: 1, s: 'idle' }, b = view ? view.b : { x: 5, hp: 1, s: 'idle' }
  const mid = (p.x + b.x) / 2; cam += (mid - cam) * Math.min(1, dt * 6); const span = Math.max(13, Math.min(27, Math.abs(p.x - b.x) + 8)); draw.z = (draw.z || span) + (span - (draw.z || span)) * Math.min(1, dt * 4)
  const u = W / draw.z, gy = H * .84, sc = Math.max(H / bg.height * 1.12, W * 1.35 / bg.width), bw = bg.width * sc, bh = bg.height * sc
  const sx = shake ? (Math.random() - .5) * shake : 0, sy = shake ? (Math.random() - .5) * shake : 0; shake = Math.max(0, shake - dt * 40)
  X.save(); X.translate(sx, sy); X.drawImage(bg, (W - bw) / 2 - cam / 20 * (bw - W) * .45, H - bh + H * .04, bw, bh)
  const at = x => W / 2 + (x - cam) * u
  if (view && b.a && b.p) { const q = Math.min(1, b.t / b.p[0]); if (q < 1) { X.fillStyle = `rgba(255,84,104,${.12 + .28 * q})`; X.beginPath(); X.ellipse(at(b.x), gy + 2, u * 4 * q + 6, u * .8 * q + 3, 0, 0, 7); X.fill() } }
  const dir = b.x >= p.x ? 1 : -1; if (view) { p.mv = view.mx && !p.a && p.s !== 'hurt'; b.mv = b.s === 'idle' && Math.abs(b.x - (draw.bx ?? b.x)) > .01; draw.hold = b.mv ? .15 : (draw.hold || 0) - dt; b.mv = draw.hold > 0; draw.bx = b.x }
  if (mode === 'fight') { sprite(BOSS[foe].who, b, at(b.x), gy, u, dir > 0, 1.12); sprite(hero, p, at(p.x), gy + 5, u, dir < 0, 1); arc(b, at(b.x), gy, u * 1.12, -dir, '#e2c8ff'); arc(p, at(p.x), gy, u, dir, hero === 'CH02' ? '#ffb27a' : '#ff9ec4') }
  X.globalCompositeOperation = 'lighter'; parts = parts.filter(q => (q.t += dt) < q.l); for (const q of parts) { q.x += q.vx * dt; q.y += q.vy * dt; q.vy -= 26 * dt; X.globalAlpha = 1 - q.t / q.l; X.strokeStyle = q.c; X.lineWidth = 3; X.beginPath(); X.moveTo(at(q.x), gy - q.y * u); X.lineTo(at(q.x - q.vx * .025), gy - (q.y - q.vy * .025) * u); X.stroke() }
  X.globalCompositeOperation = 'source-over'; X.textAlign = 'center'; nums = nums.filter(q => (q.t += dt) < .9); for (const q of nums) { X.globalAlpha = Math.min(1, (0.9 - q.t) * 3); X.font = `700 ${q.b ? 30 : 21}px Kanit,sans-serif`; X.lineWidth = 5; X.strokeStyle = '#1d1430'; const y = gy - u * 6 - q.t * 46; X.strokeText(q.s, at(q.x), y); X.fillStyle = q.c; X.fillText(q.s, at(q.x), y) }
  X.globalAlpha = 1; X.restore()
}
async function loop(t) {
  const dt = Math.min(.05, (t - last) / 1000 || 0); last = t; if (saidAt && t > saidAt) { $('say').textContent = ''; saidAt = 0 }
  if (live && !busy && $('menu').hidden) { if (stopT > 0) stopT -= dt; else acc += dt; if (acc >= 1 / 60) { busy = true; const d = Math.min(acc, .05); acc = 0; try { for (let i = 0; i < (window.__v81.speed || 1) && live; i++) { if (window.__v81.bot) window.__v81.bot(view); await step(d) } } finally { busy = false } } }
  draw(dt); requestAnimationFrame(loop)
}

// ---------- เสียง (สังเคราะห์ในเครื่อง) ----------
let AC; const audio = () => { if (!AC) try { AC = new (window.AudioContext || window.webkitAudioContext)() } catch { } if (AC && AC.state === 'suspended') AC.resume().catch(() => { }) }
function tone(f0, f1, d, g, type = 'triangle') { const o = AC.createOscillator(), a = AC.createGain(), n = AC.currentTime; o.type = type; o.frequency.setValueAtTime(f0, n); o.frequency.exponentialRampToValueAtTime(f1, n + d); a.gain.setValueAtTime(g, n); a.gain.exponentialRampToValueAtTime(.001, n + d); o.connect(a).connect(AC.destination); o.start(); o.stop(n + d) }
function noise(d, g, f, q = 1, to) { const n = AC.currentTime, b = AC.createBuffer(1, AC.sampleRate * d, AC.sampleRate), c = b.getChannelData(0); for (let i = 0; i < c.length; i++)c[i] = (Math.random() * 2 - 1) * (1 - i / c.length); const s = AC.createBufferSource(), F = AC.createBiquadFilter(), a = AC.createGain(); F.type = 'bandpass'; F.Q.value = q; F.frequency.setValueAtTime(f, n); if (to) F.frequency.exponentialRampToValueAtTime(to, n + d); a.gain.value = g; s.buffer = b; s.connect(F).connect(a).connect(AC.destination); s.start() }
function sfx(k) { if (!AC || AC.state !== 'running') return; ({ whoosh() { noise(.16, .35, 900, 1.2, 2600) }, hit() { noise(.09, .8, 1700, .7); tone(210, 70, .12, .4) }, heavy() { noise(.16, 1, 900, .6); tone(130, 38, .28, .7) }, block() { noise(.07, .5, 700, 1); tone(300, 180, .08, .25, 'square') }, parry() { tone(2100, 1900, .5, .22, 'sine'); tone(3170, 2900, .4, .14, 'sine'); noise(.05, .6, 4200, 2) }, tell() { tone(520, 700, .13, .12, 'sine') }, phase() { tone(90, 45, .9, .5, 'sawtooth'); noise(.6, .3, 300, .6) } })[k]() }

// ---------- เมนู ----------
const TAB = { me: 'ตัวละคร', equipment: 'อุปกรณ์', bag: 'กระเป๋า', weapon: 'อาวุธ', outfit: 'ชุด', skill: 'สกิล', quest: 'ภารกิจ', grow: 'การเติบโต', status: 'สถานะ', set: 'ตั้งค่า' }; let tab = 'me', find = ''
const row = (a, b, btn = '', c) => `<div class="row"><div><strong${c ? ` style="color:${c}"` : ''}>${esc(a)}</strong><span>${esc(b)}</span></div>${btn}</div>`
const bt = (a, v, t, dis) => `<button data-a="${a}" data-v="${esc(v)}"${dis ? ' disabled' : ''}>${t}</button>`
function menu(open) { if (open) $('menu').hidden = false; $('tabs').innerHTML = Object.entries(TAB).map(([k, v]) => `<button role="tab" data-t="${k}" aria-selected="${k === tab}">${v}</button>`).join('') + '<button data-t="x">ปิด</button>'; const s = $('tabs').querySelector('[aria-selected=true]'); s && s.scrollIntoView({ inline: 'center', block: 'nearest' }); page() }
function page() {
  const i = info, S = i.stats, n = x => Math.round(x), KN = { passive: 'ติดตัว', active: 'กดใช้', special: 'พิเศษ', ultimate: 'ไม้ตาย' }; let h = ''
  const it = c => i.items.filter(x => x.cat === c && (!find || x.name.includes(find))).map(x => row(x.name + (x.plus ? ` +${x.plus}` : ''), [x.kind, x.desc].filter(Boolean).join(' · '), x.on && c === 'equipment' ? bt('unequip', x.on, 'ถอด') : x.on ? bt('', '', 'ใช้อยู่', 1) : bt('equip', x.uid, c === 'weapon' ? 'ถือ' : 'สวม'), RAR[x.rarity - 1]) + (c === 'weapon' && x.on && x.plus < 5 ? row('ตีบวกอาวุธนี้', 'ใช้แร่ในกระเป๋า เพิ่มพลังขั้นละ 2%', bt('upgrade', x.uid, 'ตีบวก')) : '')).join('') || row('ไม่พบของ', 'ลองคำค้นอื่น')
  if (tab === 'me') h = `<h2>${i.name}</h2><p class="note">${i.role} · ${i.class} · ถือ${i.weapon} (${i.style})</p><div class="nums">${[['เลเวลที่โชว์', '-0'], ['เลเวลจริง', i.level], ['พลังชีวิต', n(S.hp)], ['โจมตี', S.atk.toFixed(1)], ['ป้องกัน', n(S.def)], ['ความเร็ว', S.speed.toFixed(1)], ['แรง', n(S.stamina)], ['พลังใจ', n(S.focus)], ['ช่องกระเป๋า', i.used + '/' + i.cap]].map(([a, b]) => `<div><b>${b}</b><span>${a}</span></div>`).join('')}</div>` + i.forms.map(f => row('ร่าง ' + f.name, `เลเวล ${f.level}${f.below ? ` และพลังชีวิตต่ำกว่า ${f.below * 100}%` : ''}`)).join('')
  if (tab === 'equipment' || tab === 'weapon' || tab === 'outfit') h = (tab !== 'outfit' ? `<input id="q" placeholder="ค้นหาชื่อ" value="${esc(find)}">` : '') + `<div id="r">${it(tab)}</div>`
  if (tab === 'bag') h = i.stacks.map(x => row(`${x.name} ${x.n} ชิ้น`, x.desc, x.use ? bt('use', x.id, 'ใช้') : '', RAR[x.rarity - 1])).join('') + (i.mail ? row('กล่องรับของ', `มีของรอ ${i.mail} ชุด`, bt('claim', '', 'รับ')) : '')
  if (tab === 'skill') h = `<p class="note">แต้มสกิลเหลือ ${i.points}</p>` + i.skills.map(s => row(`${s.name}${s.have ? ` ขั้น ${s.have}` : ''}`, `${KN[s.kind]} · เลเวล ${s.level} · ${s.desc}${s.cd ? ` · คูลดาวน์ ${s.cd} วิ` : ''}`, bt('learn', s.id, s.have ? 'เพิ่มขั้น' : 'เรียน', !s.can), s.have ? '#7ddf8c' : '')).join('')
  if (tab === 'quest') h = i.quests.map(q => row(q.name, `ตอน ${q.ep} · ${q.text}`, q.done ? 'จบแล้ว' : q.on ? 'กำลังทำ' : q.can ? bt('accept', q.id, 'รับ') : 'ยังไม่ถึง')).join('')
  if (tab === 'grow') h = row('ค่าประสบการณ์', `${i.xp} จาก ${i.need}`) + `<div class="bar"><i style="background:var(--hot);transform:scaleX(${i.need ? i.xp / i.need : 1})"></i></div>` + (Array.isArray(i.mast) ? i.mast : []).map(m => row('ความชำนาญ ' + m[0], `ขั้น ${m[1]} · อีก ${100 - m[2]} แต้มถึงขั้นถัดไป`)).join('') + i.ach.map(a => row(a.name, `${a.have} จาก ${a.need}`, a.done ? 'สำเร็จ' : '')).join('')
  if (tab === 'status') h = i.status.map(s => row(s[0], s[2], s[1] === 'buff' ? 'ช่วย' : s[1] === 'control' ? 'คุม' : 'เสีย')).join('')
  if (tab === 'set') h = row('เริ่มข้อมูลใหม่', 'ลบความคืบหน้าของตัวละครนี้ในเครื่องนี้', bt('reset', '', reset ? 'กดอีกครั้ง' : 'ลบ')) + row('คีย์บอร์ด', 'A D เดิน · J ตี · K หนัก · F กัน · Q หลบ · L พิเศษ · 1 2 3 สกิล · B ขนมปัง')
  $('list').innerHTML = h; const q = $('q'); if (q) q.oninput = () => { find = q.value.trim(); $('r').innerHTML = it(tab) }
}
let reset = false
$('tabs').onclick = e => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.t === 'x') { $('menu').hidden = true; return } tab = b.dataset.t; find = ''; reset = false; menu(); $('list').scrollTop = 0 }
$('list').onclick = async e => { const b = e.target.closest('button'); if (!b || !b.dataset.a) return; const { a, v } = b.dataset; if (a === 'reset') { if (!reset) { reset = true; return page() } reset = false; store.set('v81save' + hero, ''); await pickHero(hero); toast('เริ่มใหม่แล้ว'); return page() } if (a === 'claim') { save(JSON.parse(await call('claim')).save); info = JSON.parse(await call('info')); return page() } const r = JSON.parse(await call('act', a, v)); toast(r.ok ? 'เรียบร้อย' : r.why); if (r.ok) save(r.save); info = JSON.parse(await call('info')); page() }
document.addEventListener('visibilitychange', () => { if (document.hidden) { acc = 0; mx = 0; held = {} } })
window.__v81 = { get view() { return view }, get info() { return info }, key: k => keys.push(k), walk: v => mx = v }
requestAnimationFrame(loop)
boot().catch(e => { const l = $('load'); if (l) l.textContent = 'เปิดโค้ดเกมไม่สำเร็จ: ' + e.message; console.error(e) })
