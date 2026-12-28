--!strict
local R = require(script.Parent.Registry)
local P = R.Progression
local G = {}
function G.new(): any return { level = 1, xp = 0, points = 0, skills = {}, mastery = {}, stats = {}, done = {} } end
function G.addXp(g, n: number): number -- คืนจำนวนเลเวลที่ขึ้น
	assert(n >= 0 and n == n and n < 1e7, "ค่าประสบการณ์ผิด")
	local up = 0
	g.xp += n
	while g.level < P.MaxLevel and g.xp >= P.need(g.level) do g.xp -= P.need(g.level); g.level += 1; g.points += P.SkillPointEvery; up += 1 end
	if g.level == P.MaxLevel then g.xp = 0 end
	return up
end
-- ผังสกิล: ต้องถึงเลเวล และต้องมีสกิลขั้นก่อนหน้าของเจ้าของเดียวกัน
local ORDER = { passive = 0, active = 1, special = 2, ultimate = 3 }
function G.canLearn(g, id: string): (boolean, string?)
	local s = R.Skills.List[id]
	if not s then return false, "ไม่มีสกิลนี้" end
	if (g.skills[id] or 0) >= s.maxLevel then return false, "เต็มแล้ว" end
	if g.level < s.level then return false, "ต้องเลเวล " .. s.level end
	if g.points < 1 then return false, "แต้มไม่พอ" end
	for other, o in R.Skills.List do
		if o.owner == s.owner and ORDER[o.kind] == ORDER[s.kind] - 1 and not g.skills[other] then return false, "ต้องเรียน " .. o.name .. " ก่อน" end
	end
	return true
end
function G.learn(g, id: string): (boolean, string?)
	local ok, why = G.canLearn(g, id)
	if ok then g.skills[id] = (g.skills[id] or 0) + 1; g.points -= 1 end
	return ok, why
end
function G.addMastery(g, style: string, n: number) g.mastery[style] = math.min((g.mastery[style] or 0) + n, P.MasteryMax * 100) end
function G.masteryLevel(g, style: string): number return math.floor((g.mastery[style] or 0) / 100) end
function G.bump(g, stat: string, n: number): { string } -- คืนความสำเร็จที่เพิ่งได้
	g.stats[stat] = (g.stats[stat] or 0) + n
	local got = {}
	for id, a in P.Achievements do if a.stat == stat and not g.done[id] and g.stats[stat] >= a.need then g.done[id] = true; table.insert(got, id) end end
	return got
end
-- ค่าพลังจริง: สาย x เลเวล + โบนัสที่ถูกตัดเพดาน
function G.derive(who: string, g, inv): any
	local c = R.Characters[who]
	local cl = R.Classes[c.class]
	local b: any = { atk = 0, hp = 0, focus = 0, speed = 0, luck = 0, def = 0 }
	local function add(t, k) for key, v in t do if b[key] then b[key] += v * k end end end
	for _, uid in inv.equip do
		local it = inv.items[tostring(uid)]
		local d, kind = R.item(it.id)
		if kind == "equipment" then add(d.stats, 1 + it.plus * .2) elseif kind == "weapon" then b.atk += it.plus * P.GearPerLevel end
	end
	for id, s in R.Skills.List do
		if s.kind == "passive" and s.extra.stat and (s.owner == c.class or (s.owner == who and (g.skills[id] or 0) > 0)) then add(s.extra.stat, 1 + .1 * ((g.skills[id] or 1) - 1)) end
	end
	local wuid = inv.equip.weapon
	local weapon = wuid and inv.items[tostring(wuid)].id or c.weapon
	b.atk += G.masteryLevel(g, R.Weapons[weapon].style) * P.MasteryPerLevel
	for k, cap in P.Cap do if b[k] then b[k] = math.clamp(b[k], -cap, cap) end end
	local m = 1 + P.StatPerLevel * (g.level - 1)
	return { hp = cl.stats.hp * m * (1 + b.hp), atk = cl.stats.atk * m * (1 + b.atk), def = cl.stats.def * (1 + (m - 1) * .5) + b.def, speed = cl.stats.speed * (1 + b.speed), stamina = cl.stats.stamina, focus = (cl.stats.focus + 40) * (1 + b.focus), luck = b.luck, weapon = weapon, style = R.Weapons[weapon].style, element = R.Weapons[weapon].element, bonus = b }
end
return G
