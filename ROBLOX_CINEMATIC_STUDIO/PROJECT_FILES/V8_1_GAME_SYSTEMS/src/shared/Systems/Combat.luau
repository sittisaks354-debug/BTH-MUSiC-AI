--!strict
-- เครื่องต่อสู้ล้วนๆ ไม่แตะ Roblox API  เซิร์ฟเวอร์เป็นคนเรียก  เวลาทุกค่ามาจากผู้เรียก
local R = require(script.Parent.Registry)
local C = {}
local BLOCK_CHIP, COUNTER, PARRY_STUN, BLOCK_STUN = .5, 1.5, .9, .25
local STAMINA_REGEN, FOCUS_REGEN, DODGE_COST, DODGE_IFRAME = 22, 5, 22, .26
C.DODGE_CD = .75
function C.new(id: string, team: number, stats: any, x: number, z: number): any
	return { id = id, team = team, stats = stats, hp = stats.hp, maxHp = stats.hp, stamina = stats.stamina or 100, maxStamina = stats.stamina or 100, focus = stats.focus or 0, maxFocus = stats.focus or 0, meter = 0, x = x, z = z, yaw = 0, state = "idle", since = 0, untilT = 0, combo = 0, comboAt = -9, cds = {}, status = {}, resist = {}, shield = 0, hitSet = {}, poise = stats.poise or 0, maxPoise = stats.poise or 0, log = {}, invUntil = -1, parryUntil = -1, tookHit = false, dodgeAt = -9, stats_ = {} }
end
local function style(f) return R.Styles.List[f.stats.style] end
function C.mod(f, key: string): number
	local m = 1
	for id in f.status do local v = (R.Status[id] :: any)[key]; if v then m *= v end end
	if f.form then
		local v = R.Forms[f.form].mods; m *= key == "attack" and v.attack or key == "speed" and v.speed or 1
	end
	return m
end
local function has(f, key: string): boolean for id in f.status do if (R.Status[id] :: any)[key] then return true end end; return false end
function C.addStatus(f, id: string, stacks: number, now: number, power: number?)
	local s: any = R.Status[id]
	if s.kind == "control" then -- ติดซ้ำใน 8 วินาที เวลาลดลงครึ่งหนึ่ง แล้วไม่ติด
		local r = f.resist[id]
		if r and now - r.at > 8 then r = nil end
		local n = r and r.n or 0
		if n >= 2 then return false end
		f.resist[id] = { at = now, n = n + 1 }
		f.status[id] = { untilT = now + s.duration / 2 ^ n * (f.maxPoise > 0 and .5 or 1), stacks = 1, power = 0 }
	else
		local cur = f.status[id]
		f.status[id] = { untilT = now + s.duration, stacks = math.min(s.maxStack, (cur and cur.stacks or 0) + stacks), power = math.max(power or 0, cur and cur.power or 0) }
	end
	if s.clearedBy then for _, c in s.clearedBy do if f.status[c] then f.status[c] = nil; f.status[id] = nil end end end
	if s.shield then f.shield = math.max(f.shield, s.shield * (power or f.stats.atk)) end
	if s.stop and f.status[id] then f.state = "stunned"; f.untilT = f.status[id].untilT; f.act = nil end
	return true
end
function C.heal(f, n: number) local k = 1; for id in f.status do k *= (R.Status[id] :: any).healIn or 1 end; local b = f.hp; if b > 0 then f.hp = math.min(f.maxHp, f.hp + n * k) end; return f.hp - b end
local function busy(f, now): boolean return f.hp <= 0 or f.state == "stunned" or (f.act ~= nil) or now < f.untilT end
local function begin(f, kind, move, now, skill) f.act = { kind = kind, move = move, at = now, skill = skill, hit = {} }; f.state = kind; f.since = now end
C.begin = begin
-- คำสั่งจากผู้เล่นหรือ AI  คืน ok, เหตุผล
function C.command(f, name: string, now: number): (boolean, string?)
	local st = style(f)
	if f.hp <= 0 then return false, "ล้มแล้ว" end
	if name == "light" or name == "heavy" or name == "special" then
		if f.act then
			local m, t = f.act.move, now - f.act.at
			if name == "light" and f.act.kind == "light" and t >= m.startup + m.active and not f.act.queued then f.act.queued = true; f.queue = "light" return true end
			return false, "ยังไม่จบท่า"
		end
		if busy(f, now) then return false, "ขยับไม่ได้" end
		local cost = name == "light" and st.cost * .5 or st.cost * 1.8
		if f.stamina < cost then return false, "แรงหมด" end
		if name == "special" and now < (f.cds.special or 0) then return false, "ยังไม่พร้อม" end
		f.stamina -= cost; f.blocking = false
		if name == "light" then f.combo = now - f.comboAt < .9 and f.combo % #st.light + 1 or 1; begin(f, "light", st.light[f.combo], now)
		elseif now < (f.counterUntil or -1) then f.counterUntil = nil; begin(f, "counter", st.counter, now)
		else begin(f, name, st[name], now); if name == "special" then f.cds.special = now + 5 end end
		return true
	elseif name == "block" then
		if busy(f, now) then return false, "ขยับไม่ได้" end
		if now - (f.blockAt or -9) > .6 then f.parryUntil = now + st.parry end -- กดรัวไม่ได้ช่องปัดป้องใหม่
		f.blockAt = now; f.blocking = true; f.state = "block"; return true
	elseif name == "unblock" then f.blocking = false; if f.state == "block" then f.state = "idle" end; return true
	elseif name == "dodge" then
		if f.state == "stunned" or (f.act and now - f.act.at < f.act.move.startup + f.act.move.active) then return false, "ขยับไม่ได้" end
		if now - f.dodgeAt < C.DODGE_CD then return false, "ยังไม่พร้อม" end
		if f.stamina < DODGE_COST then return false, "แรงหมด" end
		f.stamina -= DODGE_COST; f.act = nil; f.blocking = false; f.dodgeAt = now; f.state = "dodge"; f.invUntil = now + DODGE_IFRAME; f.untilT = now + R.Animations.Dodges[st.dodge].time; return true
	end
	return false, "ไม่รู้จักคำสั่ง"
end
function C.cast(f, id: string, now: number, level: number?): (boolean, string?)
	local s: any = R.Skills.List[id]
	if not s or s.kind == "passive" then return false, "ใช้ไม่ได้" end
	if not (f.skills and table.find(f.skills, id)) then return false, "ยังไม่ได้เรียน" end
	if busy(f, now) then return false, "ขยับไม่ได้" end
	if has(f, "noSkill") then return false, "ถูกใบ้เวท" end
	if now < (f.cds[id] or 0) then return false, "คูลดาวน์" end
	if f.focus < s.focus then return false, "พลังใจไม่พอ" end
	if f.meter < s.meter then return false, "เกจไม่เต็ม" end
	if id == "SK_CH10_U" and f.hp / f.maxHp <= .25 then return false, "พลังชีวิตต่ำเกินไป" end
	f.focus -= s.focus; f.meter -= s.meter; f.cds[id] = now + s.cooldown; f.blocking = false
	if id == "SK_CH10_U" then f.hp -= f.maxHp * .2 end
	local u = s.kind == "ultimate"
	begin(f, "skill", { anim = s.anim, startup = u and .8 or .35, active = u and .4 or .16, recovery = u and .7 or .4, range = s.range, arc = s.arc, mult = s.power * (1 + R.Progression.SkillPerLevel * ((level or 1) - 1)), lunge = s.extra.dash or 0 }, now, s)
	return true
end
function C.transform(f, id: string, now: number, ctx: any?): (boolean, string?)
	local m = R.Forms[id]
	if not m or m.who ~= f.id then return false, "ไม่ใช่ร่างของตัวนี้" end
	if f.form then return false, "แปลงร่างอยู่" end
	if now < (f.cds[id] or 0) then return false, "คูลดาวน์" end
	local c, r = m.cond, f.hp / f.maxHp
	if c.level and (f.level or 1) < c.level then return false, "ต้องเลเวล " .. c.level end
	if c.hpBelow and r > c.hpBelow then return false, "พลังชีวิตยังสูงไป" end
	if c.hpAbove and r < c.hpAbove then return false, "พลังชีวิตต่ำไป" end
	if c.phase and (f.phase or 1) < c.phase then return false, "ยังไม่ถึงช่วง" end
	if c.bond and not (ctx and ctx.bond == c.bond) then return false, "คู่หูไม่อยู่ใกล้" end
	f.form = id; f.formUntil = now + m.duration; f.cds[id] = now + m.duration + m.cooldown; f.invUntil = now + .8
	return true
end
local function inArc(a, b, range: number, arc: number): boolean
	local dx, dz = b.x - a.x, b.z - a.z
	local d = math.sqrt(dx * dx + dz * dz)
	if d > range + (b.stats.radius or 1) then return false end
	if arc >= 360 or d < .5 then return true end
	local diff = (math.atan2(dx, dz) - a.yaw + math.pi) % (2 * math.pi) - math.pi
	return math.abs(math.deg(diff)) <= arc / 2 + math.deg(math.atan2(b.stats.radius or 1, d))
end
C.inArc = inArc
function C.damage(a, b, mult: number, element: string?): number
	local def = b.stats.def * (b.form and R.Forms[b.form].mods.defense or 1)
	local rage = 1
	if a.rage then rage = 1 + math.min(.25, (1 - a.hp / a.maxHp) * a.rage) end
	return a.stats.atk * mult * C.mod(a, "attack") * rage * R.Elements.multiplier(element, b.stats.guardElement) * 100 / (100 + def)
end
-- a โจมตี b  คืนเหตุการณ์หนึ่งรายการ
function C.strike(a, b, move, now: number, skill: any?): any
	local e: any = { t = now, from = a.id, to = b.id, damage = 0, kind = "hit", anim = move.anim }
	if b.hp <= 0 then return nil end
	if now < b.invUntil then e.kind = "dodge"; b.stats_.dodge = (b.stats_.dodge or 0) + 1; return e end
	local facing = math.abs((math.atan2(a.x - b.x, a.z - b.z) - b.yaw + math.pi) % (2 * math.pi) - math.pi) < 1.4
	local st = R.Styles.List[b.stats.style or "sword"]
	local element = skill and skill.element or (move.status and a.stats.element) or a.stats.element
	local dmg = C.damage(a, b, move.mult, element)
	if b.blocking and facing and now <= b.parryUntil and move.anim ~= "shoot" and move.anim ~= "aim" then
		e.kind = "parry"; b.stats_.parry = (b.stats_.parry or 0) + 1; b.counterUntil = now + .9; b.meter = math.min(100, b.meter + 12); b.focus = math.min(b.maxFocus, b.focus + 10)
		a.act = nil
		if a.maxPoise > 0 then a.poise -= 30; if a.poise <= 0 then C.breakPoise(a, now) else a.untilT = now + .5 end else C.addStatus(a, "ST_STUN", 1, now) end
		return e
	end
	if b.act and now - b.act.at < b.act.move.startup and (b.maxPoise == 0 or b.act.open) then dmg *= COUNTER; e.counter = true end
	if b.broken and now < b.broken then dmg *= 1.35 end
	if b.blocking and facing then
		local cost = dmg * .9 * (1.2 - st.block)
		e.kind = "block"; dmg *= (1 - st.block) * BLOCK_CHIP * 2; b.stamina -= cost
		if b.stamina <= 0 then b.stamina = 0; b.blocking = false; e.kind = "guardbreak"; C.addStatus(b, "ST_STUN", 1, now) else b.untilT = now + BLOCK_STUN end
	end
	if b.shield > 0 then local s = math.min(b.shield, dmg); b.shield -= s; dmg -= s; e.shield = s end
	b.hp = math.max(0, b.hp - dmg); b.tookHit = true; e.damage = dmg
	for id in b.status do if (R.Status[id] :: any).breakOnHit then b.status[id] = nil; if b.state == "stunned" then b.untilT = now; b.state = "idle" end end end
	a.meter = math.min(100, a.meter + math.min(12, 4 + move.mult * 3)); b.meter = math.min(100, b.meter + 3); a.focus = math.min(a.maxFocus, a.focus + 3)
	if e.kind == "hit" or e.kind == "guardbreak" then
		local list = skill and skill.status or move.status
		if list then for id, n in list do local s: any = R.Status[id]; if s.kind ~= "buff" then C.addStatus(b, id, n, now, a.stats.atk) end end end
		if b.maxPoise > 0 then
			b.poise -= dmg * .55 + (move.anim == "slam" and 6 or 0); if b.poise <= 0 then C.breakPoise(b, now); e.kind = "break" end
		else -- เสียหลักเฉพาะช่วงเตรียมหรือยืนเฉย ท่าที่ออกไปแล้วไม่ถูกตัด
			if not (b.act and now - b.act.at >= b.act.move.startup) and b.state ~= "stunned" then b.act = nil; b.state = "hurt"; b.untilT = now + .22 end
			local k = (skill and skill.extra.knock or 1.2) * .5
			local dx, dz = b.x - a.x, b.z - a.z; local d = math.max(.1, math.sqrt(dx * dx + dz * dz)); b.kx, b.kz = dx / d * k, dz / d * k
		end
	end
	if b.hp <= 0 then e.dead = true; b.state = "down"; b.act = nil end
	return e
end
function C.breakPoise(b, now) b.poise = b.maxPoise; b.act = nil; b.state = "stunned"; b.untilT = now + 2.2; b.broken = now + 2.2 end
-- เดินเวลา  fighters ทุกตัว คืนรายการเหตุการณ์
function C.step(fs: { any }, now: number, dt: number): { any }
	local ev = {}
	for _, f in fs do
		if f.hp > 0 then
			local rate = f.blocking and .35 or f.act and 0 or 1
			f.stamina = math.min(f.maxStamina, f.stamina + STAMINA_REGEN * rate * C.mod(f, "staminaRegen") * dt); f.focus = math.min(f.maxFocus, f.focus + FOCUS_REGEN * dt)
			for id, s in f.status do
				local d: any = R.Status[id]
				if d.dps then local n = d.dps * s.stacks * s.power * dt; f.hp = math.max(f.maxPoise > 0 and 0 or 1, f.hp - n); f.dot = (f.dot or 0) + n end
				if d.hps then C.heal(f, d.hps * s.power * dt) end
				if now >= s.untilT then f.status[id] = nil; if d.shield then f.shield = 0 end end
			end
			if f.form then
				if f.form == "FM_LIVIA" then f.hp = math.max(1, f.hp - f.maxHp * .02 * dt) end
				if now >= f.formUntil then local a = R.Forms[f.form].after; f.lastForm = f.form; f.form = nil; if a.memory then f.memory = (f.memory or 0) + a.memory end; C.addStatus(f, a.id, 1, now); if f.status[a.id] then f.status[a.id].untilT = now + (R.Status[a.id] :: any).duration * a.mult end; table.insert(ev, { t = now, kind = "formEnd", from = f.id }) end
			end
			if f.kx then f.x += f.kx; f.z += f.kz; f.kx, f.kz = nil, nil end
			if (f.state == "stunned" or f.state == "hurt" or f.state == "dodge") and now >= f.untilT then f.state = "idle" end
			local act = f.act
			if act then
				local m, t = act.move, now - act.at
				if m.lunge ~= 0 and t < m.startup + m.active and t > m.startup * .7 then local v = m.lunge / (m.startup * .3 + m.active) * dt
					if v > 0 then for _, o in fs do if o.team ~= f.team and o.hp > 0 and inArc(f, o, 1.6 + v, 120) then v = 0; break end end end -- ไม่พุ่งทะลุตัวอีกฝ่าย
					f.x += math.sin(f.yaw) * v; f.z += math.cos(f.yaw) * v end
				if t >= m.startup and t < m.startup + m.active + dt then
					local s = act.skill
					if s and not act.done then
						act.done = true
						for _, o in fs do
							if o.team == f.team and o.hp > 0 and (o == f or (s.mode == "support" and inArc(f, o, s.range, 360))) then
								for id, n in s.status do if (R.Status[id] :: any).kind == "buff" then C.addStatus(o, id, n, now, f.stats.atk) end end
								if s.extra.heal then local got = C.heal(o, s.extra.heal * f.stats.atk * (o == f and .5 or 1)); if o ~= f and got > 0 then f.stats_.shared = (f.stats_.shared or 0) + 1 end; table.insert(ev, { t = now, kind = "heal", from = f.id, to = o.id, damage = got }) end
								if s.extra.cleanse then for id in o.status do if (R.Status[id] :: any).kind ~= "buff" then o.status[id] = nil; break end end end
							end
						end
					end
					for _, o in fs do
						if o.team ~= f.team and not act.hit[o] and o.hp > 0 and (m.mult > 0 or s) and inArc(f, o, m.range, m.arc) then
							act.hit[o] = true
							if m.mult > 0 then local e = C.strike(f, o, m, now, s); if e then table.insert(ev, e) end
							elseif s then for id, n in s.status do if (R.Status[id] :: any).kind ~= "buff" then C.addStatus(o, id, n, now, f.stats.atk) end end end
							if s and s.extra.pull and o.maxPoise == 0 then local dx, dz = f.x - o.x, f.z - o.z; local d = math.sqrt(dx * dx + dz * dz); if d > 4 then local k = math.min(s.extra.pull, d - 3) / d; o.x += dx * k; o.z += dz * k end end
							if not f.act then break end
						end
					end
				end
				if f.act and (t >= m.startup + m.active + m.recovery or (f.queue and t >= m.startup + m.active + m.recovery * .55)) then
					f.act = nil; f.state = "idle"; f.comboAt = now
					if f.queue then local q = f.queue; f.queue = nil; C.command(f, q, now) end
				end
			end
		end
	end
	return ev
end
function C.move(f, dx: number, dz: number, dt: number)
	if f.act or f.state == "stunned" or f.state == "hurt" then return end
	local d = math.sqrt(dx * dx + dz * dz)
	if d < .01 then return end
	local v = f.stats.speed * C.mod(f, "speed") * (f.blocking and .45 or 1) * (f.state == "dodge" and 1.6 or 1) * dt
	f.x += dx / d * v; f.z += dz / d * v
end
return C
