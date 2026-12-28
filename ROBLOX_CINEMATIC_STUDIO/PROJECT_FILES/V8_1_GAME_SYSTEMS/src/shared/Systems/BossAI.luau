--!strict
-- บอสเดินตามลำดับท่าที่ตายตัวในแต่ละช่วง ไม่สุ่ม ไม่แอบอ่านปุ่มผู้เล่น
local R = require(script.Parent.Registry)
local C = require(script.Parent.Combat)
local B = {}
function B.new(id: string, team: number, x: number, z: number, level: number?): any
	local d = R.Bosses[id] or R.Enemies[id]
	local k = 1 + R.Progression.StatPerLevel * ((level or 1) - 1)
	local s = { hp = d.stats.hp * k, atk = d.stats.atk * k, def = d.stats.def, speed = d.stats.speed, stamina = 100, focus = 0, style = "sword", element = d.element, guardElement = d.element, poise = d.poise or 0, radius = d.tier == "Normal" and 1 or 1.6 }
	local f = C.new(d.character or id, team, s, x, z)
	f.def = d; f.key = id; f.phase = 1; f.step = 0; f.rest = 1.2
	return f
end
function B.think(f, target, now: number, dt: number): any?
	if f.hp <= 0 or target.hp <= 0 then return nil end
	local out
	local ph = f.def.phases
	if ph and ph[f.phase + 1] and f.hp / f.maxHp <= ph[f.phase + 1].at and not f.act then
		f.phase += 1; f.step = 0; f.invUntil = now + 1.4; f.untilT = now + 1.4; f.poise = f.maxPoise
		local form = ph[f.phase].form; if form then C.transform(f, form, now); f.formUntil = math.huge end
		out = { t = now, kind = "phase", from = f.id, phase = f.phase, line = ph[f.phase].line, form = form }
	end
	if f.act or now < f.untilT or f.state == "stunned" then return out end
	local dx, dz = target.x - f.x, target.z - f.z
	local d = math.sqrt(dx * dx + dz * dz)
	local list = ph and ph[f.phase].attacks or f.def.attacks
	local order = ph and ph[f.phase].order
	local nxt = order and list[order[f.step % #order + 1]] or list[f.step % #list + 1]
	f.yaw = math.atan2(dx, dz)
	if d > nxt.range * .8 + nxt.lunge * .6 then C.move(f, dx, dz, dt); return out end
	if now - (f.lastEnd or -9) < f.rest * (ph and (1.1 - .2 * f.phase) or 1) then return out end
	f.step += 1
	local tell = nxt.startup * (target.tell or 1) -- พรสวรรค์ของไอริสยืดเวลาเตือน
	C.begin(f, "boss", { anim = nxt.anim, startup = tell, active = nxt.active, recovery = nxt.recovery, range = nxt.range, arc = nxt.arc, mult = nxt.mult, status = nxt.status, lunge = nxt.lunge }, now)
	f.act.open = false
	f.lastEnd = now + tell + nxt.active + nxt.recovery
	return { t = now, kind = "tell", from = f.id, name = nxt.name, time = tell, range = nxt.range, arc = nxt.arc, answer = nxt.answer, anim = nxt.anim, phase = out and f.phase or nil }
end
return B
