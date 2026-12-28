--!strict
-- คำขอทุกอย่างจากเครื่องผู้เล่นผ่านที่นี่ เครื่องผู้เล่นส่งได้แค่ "อยากทำอะไร" ไม่มีช่องให้ส่งดาเมจ ตำแหน่ง หรือจำนวนของ
local R = require(script.Parent.Registry)
local I = require(script.Parent.Inventory)
local G = require(script.Parent.Growth)
local C = require(script.Parent.Combat)
local Q = require(script.Parent.Quest)
local S = {}
S.Rate, S.Burst = 14, 20 -- คำขอต่อวินาที
function S.new(who: string): any
	assert(R.Characters[who], "ไม่มีตัวละคร")
	local c = R.Characters[who]
	local s = { version = 1, who = who, inv = I.new(who), growth = G.new(), quest = Q.new(), nextTx = 1, itemCd = {} }
	I.grant(s.inv, "start", { [c.weapon] = 1, [c.outfit] = 1, IT_BREAD = 2 })
	for uid, it in s.inv.items do if it.id == c.weapon then I.equip(s.inv, uid) elseif it.id == c.outfit then I.equip(s.inv, uid) end end
	return s
end
function S.fighter(s, x: number, z: number): any
	local d = G.derive(s.who, s.growth, s.inv)
	local f = C.new(s.who, 1, d, x, z)
	f.level = s.growth.level; f.skills = {}
	f.rage = s.growth.skills.SK_CH02_P and .5 or nil
	f.tell = s.growth.skills.SK_CH07_P and 1.15 or nil
	for id, lv in s.growth.skills do if R.Skills.List[id].kind ~= "passive" and R.Skills.List[id].owner == s.who then table.insert(f.skills, id) end end
	local w = R.Weapons[d.weapon].skill
	if w and s.growth.level >= R.Skills.List[w].level then table.insert(f.skills, w) end
	return f
end
local function limited(s, now): boolean
	local b = s.bucket or { n = S.Burst, at = now }
	b.n = math.min(S.Burst, b.n + (now - b.at) * S.Rate); b.at = now; s.bucket = b
	if b.n < 1 then return true end
	b.n -= 1
	return false
end
local function id(v): boolean return type(v) == "string" and #v < 40 end
local function uid(v): boolean return type(v) == "number" and v == v and v % 1 == 0 and v > 0 and v < 2 ^ 31 end
local COMBAT = { light = true, heavy = true, special = true, block = true, unblock = true, dodge = true }
local FREE = { equip = true, unequip = true, outfit = true, upgrade = true, learn = true, discard = true, craft = true }
function S.handle(s, f, action: any, arg: any, now: number, ctx: any?): (boolean, string?)
	if limited(s, now) then return false, "ส่งถี่เกินไป" end
	if not id(action) then return false, "คำขอผิดรูป" end
	if COMBAT[action] then if arg ~= nil then return false, "คำขอผิดรูป" end; return C.command(f, action, now) end
	if FREE[action] and ctx and ctx.fighting then return false, "ทำไม่ได้ระหว่างต่อสู้" end
	if action == "skill" then if not id(arg) then return false, "คำขอผิดรูป" end; return C.cast(f, arg, now, s.growth.skills[arg])
	elseif action == "form" then if not id(arg) then return false, "คำขอผิดรูป" end; return C.transform(f, arg, now, ctx)
	elseif action == "equip" or action == "outfit" then if not uid(arg) then return false, "คำขอผิดรูป" end; return I.equip(s.inv, arg)
	elseif action == "unequip" then if not id(arg) then return false, "คำขอผิดรูป" end; if arg == "weapon" then return false, "ต้องถืออาวุธไว้หนึ่งชิ้น" end; return I.unequip(s.inv, arg)
	elseif action == "discard" then if not uid(arg) then return false, "คำขอผิดรูป" end; return I.discard(s.inv, arg)
	elseif action == "upgrade" then if not uid(arg) then return false, "คำขอผิดรูป" end; return I.upgrade(s.inv, arg)
	elseif action == "learn" then if not id(arg) then return false, "คำขอผิดรูป" end
		local k = R.Skills.List[arg]
		if not k or (k.owner ~= s.who and k.owner ~= R.Characters[s.who].class) then return false, "ไม่ใช่สกิลของตัวนี้" end
		return G.learn(s.growth, arg)
	elseif action == "craft" then
		if not id(arg) or not R.Weapons[arg] or not R.Weapons[arg].unlock.craft then return false, "สร้างไม่ได้" end
		if I.used(s.inv) >= I.capacity(s.inv) then return false, "กระเป๋าเต็ม" end
		local ok, why = I.take(s.inv, R.Weapons[arg].unlock.craft)
		if not ok then return false, why end
		s.nextTx += 1; return I.grant(s.inv, "craft" .. s.nextTx, { [arg] = 1 })
	elseif action == "use" then
		if not id(arg) then return false, "คำขอผิดรูป" end
		local it = R.Items[arg]
		if not it or not it.use then return false, "ใช้ไม่ได้" end
		if now < (s.itemCd[arg] or 0) then return false, "ยังไม่พร้อม" end
		if f.hp <= 0 then return false, "ล้มแล้ว" end
		local ok, why = I.take(s.inv, { [arg] = 1 })
		if not ok then return false, why end
		s.itemCd[arg] = now + it.use.cooldown
		if it.use.heal then C.heal(f, f.maxHp * it.use.heal) end
		if it.use.stamina then f.stamina = math.min(f.maxStamina, f.stamina + it.use.stamina) end
		if it.use.cleanse then for e in f.status do if (R.Status[e] :: any).kind ~= "buff" then f.status[e] = nil; break end end end
		return true
	elseif action == "accept" then if not id(arg) then return false, "คำขอผิดรูป" end; return Q.accept(s.quest, arg) end
	return false, "ไม่รู้จักคำขอ"
end
-- รางวัลเกิดจากเซิร์ฟเวอร์เท่านั้น  tx เดิมให้ซ้ำไม่ได้  roll คือเลขสุ่ม 0-1 จากเซิร์ฟเวอร์
function S.defeated(s, key: string, tx: string, roll: () -> number, luck: number?): { [string]: number }
	if s.inv.seenTx[tx .. "/kill"] then return {} end
	local b, e = R.Bosses[key], R.Enemies[key]
	local got: { [string]: number } = {}
	if e then for d, p in e.drop do if roll() < p * (1 + (luck or 0)) then got[d] = 1 end end
	else for d, n in b.reward do if string.sub(d, 1, 3) == "IT_" and R.Items[d].cat ~= "quest" or I.count(s.inv, d) == 0 then got[d] = n end end end
	s.inv.seenTx[tx .. "/kill"] = true; table.insert(s.inv.txOrder, tx .. "/kill")
	G.addXp(s.growth, (e or b).xp)
	S.give(s, tx, got)
	for _, a in G.bump(s.growth, b and "bosses" or "kills", 1) do S.give(s, "ac/" .. a, R.Progression.Achievements[a].reward) end
	S.progress(s, "defeat", key)
	return got
end
-- จบการต่อสู้: ความชำนาญอาวุธและความสำเร็จมาจากสิ่งที่เซิร์ฟเวอร์นับเอง
function S.finish(s, f, won: boolean)
	local function bump(stat, n) if n > 0 then for _, a in G.bump(s.growth, stat, n) do S.give(s, "ac/" .. a, R.Progression.Achievements[a].reward) end end end
	bump("parries", f.stats_.parry or 0)
	if won then G.addMastery(s.growth, f.stats.style, 25); if f.hp >= f.maxHp and not f.form then bump("flawless", 1) end end
	f.stats_ = {}
end
-- กระเป๋าเต็ม: ของไปรออยู่ในกล่องรับของ ไม่หาย
function S.give(s, tx: string, list: { [string]: number })
	if next(list) == nil then return end
	local ok = I.grant(s.inv, tx, list)
	if not ok then s.mail = s.mail or {}; if not s.mail[tx] then s.mail[tx] = list end end
end
function S.claim(s): number
	local n = 0
	for tx, l in s.mail or {} do if I.grant(s.inv, tx, l) then s.mail[tx] = nil; n += 1 end end
	return n
end
function S.progress(s, verb: string, target: string, n: number?)
	local function bump(stat, k) for _, a in G.bump(s.growth, stat, k) do S.give(s, "ac/" .. a, R.Progression.Achievements[a].reward) end end
	if target == "IT_STAR" then bump("stars", n or 1) end
	for _, q in Q.event(s.quest, verb, target, n) do G.addXp(s.growth, R.Quests.List[q].xp); S.give(s, "quest/" .. q, R.Quests.List[q].reward); bump("helped", 1) end
end
function S.save(s): any return { version = s.version, who = s.who, inv = s.inv, growth = s.growth, quest = s.quest, nextTx = s.nextTx, mail = s.mail } end
function S.load(d: any): (any?, { string })
	if type(d) ~= "table" or d.version ~= 1 or not R.Characters[d.who] then return nil, { "รูปแบบข้อมูลไม่รู้จัก" } end
	d.itemCd = {}
	return d, I.audit(d.inv)
end
return S
