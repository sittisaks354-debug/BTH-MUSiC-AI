-- เชื่อมโค้ดเกมจริง (src/shared) กับหน้าเว็บ  หน้าเว็บส่งได้แค่ปุ่ม เหมือนผู้เล่นใน Roblox
local fns, names = ...
local top, loaded, require_ = { kids = {} }, {}, nil
local mt = { __index = function(t, k) return rawget(t, "kids")[k] end }
for p in string.gmatch(names, "[^\n]+") do
	local cur, parts = top, string.split(p, "/")
	for i, x in parts do
		local nm = string.gsub(x, "%.luau$", "")
		if not cur.kids[nm] then cur.kids[nm] = setmetatable({ Name = nm, Parent = cur, kids = {}, path = i == #parts and p or nil }, mt) end
		cur = cur.kids[nm]
	end
end
require_ = function(n) if loaded[n.path] == nil then loaded[n.path] = fns[n.path](n, require_) or true end return loaded[n.path] end
local Sys = top.kids.src.kids.shared.kids.Systems.kids
local R, S, C, B, G, I, Q, L = require_(Sys.Registry), require_(Sys.Session), require_(Sys.Combat), require_(Sys.BossAI), require_(Sys.Growth), require_(Sys.Inventory), require_(Sys.Quest), require_(Sys.Loadout)
local function J(v: any): string
	if type(v) == "number" then return (v ~= v or math.abs(v) == math.huge) and "null" or v % 1 == 0 and string.format("%d", v) or string.format("%.4f", v)
	elseif type(v) == "boolean" then return tostring(v)
	elseif type(v) == "string" then return '"' .. string.gsub(string.gsub(string.gsub(v, "\\", "\\\\"), '"', '\\"'), "\n", "\\n") .. '"'
	elseif type(v) ~= "table" then return "null" end
	local o = {}
	if #v > 0 then for _, x in v do table.insert(o, J(x)) end return "[" .. table.concat(o, ",") .. "]" end
	for k, x in v do if type(x) ~= "function" then table.insert(o, J(tostring(k)) .. ":" .. J(x)) end end
	return "{" .. table.concat(o, ",") .. "}"
end
local function P(s: string): any
	local i = 1
	local function ws() i = string.find(s, "[^ \n\t]", i) or #s + 1 end
	local val
	local function str() local r = {}; i += 1; while true do local a = string.find(s, '["\\]', i); if not a then error("json") end; table.insert(r, string.sub(s, i, a - 1)); if string.sub(s, a, a) == '"' then i = a + 1; return table.concat(r) end; local c = string.sub(s, a + 1, a + 1); table.insert(r, c == "n" and "\n" or c); i = a + 2 end end
	val = function(): any
		ws(); local c = string.sub(s, i, i)
		if c == "{" then local r = {}; i += 1; ws(); if string.sub(s, i, i) == "}" then i += 1; return r end
			while true do ws(); local k = str(); ws(); i += 1; r[k] = val(); ws(); local e = string.sub(s, i, i); i += 1; if e == "}" then return r end; if e ~= "," then error("json") end end
		elseif c == "[" then local r = {}; i += 1; ws(); if string.sub(s, i, i) == "]" then i += 1; return r end
			while true do table.insert(r, val()); ws(); local e = string.sub(s, i, i); i += 1; if e == "]" then return r end; if e ~= "," then error("json") end end
		elseif c == '"' then return str()
		elseif string.sub(s, i, i + 3) == "true" then i += 4; return true elseif string.sub(s, i, i + 4) == "false" then i += 5; return false elseif string.sub(s, i, i + 3) == "null" then i += 4; return nil end
		local n = string.match(s, "^-?[%d%.eE+-]+", i); i += #n; return tonumber(n)
	end
	return val()
end
local ses: any, me: any, boss: any, key: string, now, seq, ended = nil, nil, nil, "", 0, 0, false
local function fresh() me = S.fighter(ses, 0, 0); me.yaw = math.pi / 2 end
local api: any = {}
function api.start(who: string, saved: string?): string
	local msg = "ใหม่"
	ses = nil
	if saved and saved ~= "" then
		local ok, d = pcall(P, saved)
		if ok then local ok2, s, bad = pcall(S.load, d); if ok2 and s and #bad == 0 and s.who == who then ses = s; msg = "โหลดแล้ว" end end
	end
	if not ses then
		ses = S.new(who)
		while ses.growth.level < 18 do G.addXp(ses.growth, R.Progression.need(ses.growth.level)) end -- ตัวอย่างเริ่มที่เลเวล 18 เพื่อให้มีสกิลลอง
		for _ = 1, 3 do for _, id in R.skillsOf(who) do if R.Skills.List[id].owner == who and ses.growth.points > 6 then G.learn(ses.growth, id) end end end
		local gear = { IT_BREAD = 4, IT_TEA = 3, IT_ORE = 30, IT_CLOTH = 10, IT_FLOUR = 5 }
		for _, e in R.Characters[who].gear do gear[e] = 1 end
		gear.EQ_BACK_01 = 1; gear.EQ_CLOAK_01 = 1; gear.EQ_WAIST_01 = 1; gear.EQ_HAND_01 = 1; gear.EQ_NECK_01 = 1
		for id, o in R.Outfits do if o.who == who and string.sub(id, 1, 7) ~= "OF_FORM" then gear[id] = gear[id] or 1 end end
		gear[R.Characters[who].outfit] = nil
		I.grant(ses.inv, "demo", gear)
	end
	fresh(); boss = nil; now = 0
	return msg
end
function api.fight(k: string)
	key = k; now = 0; seq += 1; ended = false; ses.bucket = nil; ses.itemCd = {}; fresh(); me.x = -7
	boss = B.new(k, 2, 7, 0, math.max(1, math.min(ses.growth.level // 2, 30))); boss.yaw = -math.pi / 2
end
local function view(f): any
	local a = f.act; local st = {}
	for id, s in f.status do table.insert(st, { R.Status[id].name, R.Status[id].kind, math.max(0, s.untilT - now) }) end
	local cd = {}; for id, t in f.cds do cd[id] = math.max(0, t - now) end
	return { x = f.x, y = f.yaw, hp = f.hp, mh = f.maxHp, st = f.stamina, ms = f.maxStamina, fo = f.focus, mf = f.maxFocus, me = f.meter, s = f.state, b = f.blocking, a = a and a.move.anim, t = a and now - a.at or now - (f.since or 0), p = a and { a.move.startup, a.move.active, a.move.recovery } or nil, u = f.untilT - now, dg = now - f.dodgeAt, fm = f.form, sh = f.shield, fx = st, cd = cd, ph = f.phase }
end
-- keys: "light,heavy,..." ปุ่มที่เพิ่งกด   mx: เดินซ้ายขวา -1..1
function api.tick(dt: number, mx: number, keys: string): string
	if not boss then return "{}" end
	now += dt
	local ev, no = {}, nil
	for k in string.gmatch(keys, "[^,]+") do
		local a, arg = string.match(k, "^([^:]+):?(.*)$")
		local ok, why = S.handle(ses, me, a, arg ~= "" and arg or nil, now, { fighting = true })
		if not ok then no = why end
	end
	if not ended then
		if not me.act and me.state ~= "stunned" and me.state ~= "hurt" then
			if mx ~= 0 then C.move(me, mx, 0, dt) end
			me.yaw = boss.x >= me.x and math.pi / 2 or -math.pi / 2
		end
		local t = B.think(boss, me, now, dt); if t then table.insert(ev, t) end
	end
	for _, e in C.step({ me, boss }, now, dt) do table.insert(ev, e) end
	me.x = math.clamp(me.x, -20, 20); boss.x = math.clamp(boss.x, -20, 20); me.z = 0; boss.z = 0
	-- เว้นระยะตัว ไม่ให้ภาพซ้อนกัน (หลบทะลุได้)
	if me.state ~= "dodge" and math.abs(me.x - boss.x) < 3 then
		local d = me.x <= boss.x and -1 or 1; local gap = 3 - math.abs(me.x - boss.x)
		me.x = math.clamp(me.x + d * gap * .5, -20, 20); boss.x = math.clamp(boss.x - d * gap * .5, -20, 20)
	end
	local out: any = { p = view(me), b = view(boss), e = ev, no = no, n = now }
	if not ended and (me.hp <= 0 or boss.hp <= 0) then
		ended = true
		local won = boss.hp <= 0; local got = nil; local lv = ses.growth.level
		S.finish(ses, me, won)
		if won then seq += 1; got = S.defeated(ses, key, "web" .. ses.nextTx .. "/" .. seq, math.random); ses.nextTx += 1 end
		local l = {}; for id, n in got or {} do table.insert(l, { R.item(id).name, n }) end
		out.over = { won = won, got = l, lv = ses.growth.level - lv, xp = won and (R.Bosses[key] or R.Enemies[key]).xp or 0 }
		out.save = J(S.save(ses))
	end
	return J(out)
end
function api.act(a: string, arg: string): string
	local v: any = arg; if tonumber(arg) then v = tonumber(arg) end
	now += 1
	local ok, why = S.handle(ses, me, a, v, now, { fighting = false })
	if ok and a ~= "use" then fresh() end
	return J({ ok = ok, why = why or "", save = J(S.save(ses)) })
end
function api.find(q: string, cat: string): string return J(I.find(ses.inv, q ~= "" and q or nil, cat ~= "" and cat or nil)) end
function api.info(): string
	local g, who = ses.growth, ses.who
	local d = G.derive(who, g, ses.inv)
	local on = {}; for slot, uid in ses.inv.equip do on[tostring(uid)] = slot end; if ses.inv.outfit then on[tostring(ses.inv.outfit)] = "outfit" end
	local items = {}
	for uid, it in ses.inv.items do local x, cat = R.item(it.id); table.insert(items, { uid = uid, id = it.id, name = x.name, cat = cat, rarity = x.rarity or 1, plus = it.plus, kind = x.kind or (cat == "weapon" and R.Styles.List[x.style].name) or "", desc = type(x.effect) == "string" and x.effect or type(x.use) == "string" and x.use or x.when or "", on = on[uid] }) end
	table.sort(items, function(a, b) return a.rarity > b.rarity or (a.rarity == b.rarity and a.id < b.id) end)
	local stacks = {}; for id, n in ses.inv.stacks do local x = R.Items[id]; table.insert(stacks, { id = id, name = x.name, n = n, desc = x.desc, rarity = x.rarity, use = x.use ~= nil }) end
	table.sort(stacks, function(a, b) return a.id < b.id end)
	local skills = {}
	for _, id in R.skillsOf(who) do local k = R.Skills.List[id]; if k.owner == who or k.owner == R.Characters[who].class then local can, why = G.canLearn(g, id); table.insert(skills, { id = id, name = k.name, kind = k.kind, level = k.level, desc = k.desc, cd = k.cooldown, focus = k.focus, meter = k.meter, have = g.skills[id] or 0, can = can, why = why }) end end
	local quests = {}
	for id, q in R.Quests.List do local a = ses.quest.active[id]; table.insert(quests, { id = id, name = q.name, ep = q.episode, kind = q.kind, done = ses.quest.done[id] ~= nil, on = a ~= nil, can = (Q.can(ses.quest, id)) == true, text = q.steps[a and a.step or 1].text }) end
	table.sort(quests, function(a, b) return a.ep < b.ep end)
	local ach = {}; for id, a in R.Progression.Achievements do table.insert(ach, { name = a.name, have = g.stats[a.stat] or 0, need = a.need, done = g.done[id] ~= nil }) end
	table.sort(ach, function(a, b) return a.name < b.name end)
	local st = {}; for _, s in R.Status do table.insert(st, { s.name, s.kind, s.out }) end
	table.sort(st, function(a, b) return a[1] < b[1] end)
	local forms = {}; for id, f in R.Forms do if f.who == who then table.insert(forms, { id = id, name = f.name, level = f.cond.level or 1, below = f.cond.hpBelow }) end end
	local c = R.Characters[who]
	local mast = {}; for k, v in g.mastery do table.insert(mast, { R.Styles.List[k].name, G.masteryLevel(g, k), v % 100 }) end
	return J({ who = who, name = c.name, role = c.role, class = R.Classes[c.class].name, level = g.level, xp = g.xp, need = g.level < 60 and R.Progression.need(g.level) or 0, points = g.points, stats = { hp = d.hp, atk = d.atk, def = d.def, speed = d.speed, stamina = d.stamina, focus = d.focus }, weapon = R.Weapons[d.weapon].name, style = R.Styles.List[d.style].feel, items = items, stacks = stacks, used = I.used(ses.inv), cap = I.capacity(ses.inv), skills = skills, slots = me.skills, quests = quests, ach = ach, status = st, forms = forms, mast = mast, mail = ses.mail and (function() local n = 0; for _ in ses.mail do n += 1 end; return n end)() or 0 })
end
function api.claim(): string S.claim(ses); return J({ save = J(S.save(ses)) }) end
return function(name: string, a: any, b: any, c: any): string return api[name](a, b, c) or "" end
