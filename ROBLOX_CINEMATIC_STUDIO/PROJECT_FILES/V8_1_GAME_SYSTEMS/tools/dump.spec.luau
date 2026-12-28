return function(t)
	local R = t.sys("Registry")
	local function J(v: any): string
		if type(v) == "number" then if v ~= v or v == math.huge then return "null" end; return v % 1 == 0 and string.format("%d", v) or string.format("%.5g", v)
		elseif type(v) == "boolean" then return tostring(v) elseif type(v) == "string" then return '"' .. string.gsub(string.gsub(v, "\\", "\\\\"), '"', '\\"') .. '"'
		elseif type(v) ~= "table" then return "null" end
		local o = {}
		if #v > 0 or next(v) == nil then for _, x in v do table.insert(o, J(x)) end; return (#v == 0 and "{" or "[") .. table.concat(o, ",") .. (#v == 0 and "}" or "]") end
		local ks = {}; for k, x in v do if type(x) ~= "function" then table.insert(ks, k) end end; table.sort(ks, function(a, b) return tostring(a) < tostring(b) end)
		for _, k in ks do table.insert(o, '"' .. tostring(k) .. '":' .. J(v[k])) end
		return "{" .. table.concat(o, ",") .. "}"
	end
	local d: any = {}
	for _, k in { "Characters", "Weapons", "Outfits", "Equipment", "Classes", "Status", "Forms", "Items", "Enemies", "Bosses", "Effects", "Audio", "UI" } do d[k] = R[k] end
	d.Styles, d.Skills, d.Elements, d.Quests = R.Styles.List, R.Skills.List, R.Elements.List, R.Quests
	d.Progression = R.Progression; d.Need = {}; for l = 1, 59 do table.insert(d.Need, R.Progression.need(l)) end
	d.Clips = {}
	for id, s in R.Styles.List do d.Clips[id] = {}; for _, c in R.Animations.Clips do local L = R.Animations.length(s, c); local f = {}; for i = 0, math.floor(L * 24) do table.insert(f, R.Animations.clip(s, c, i / 24)) end; d.Clips[id][c] = f end end
	d.Keys = { Moves = R.Animations.Moves, Guards = R.Animations.Guards, Blocks = R.Animations.Blocks }; d.Rest = R.Animations.REST
	d.Grips = R.Animations.Grips
	d.Uses = {}; for k, p in R.Animations.Uses do d.Uses[k] = R.Animations.mix(R.Animations.REST, p, 1) end
	-- ภาพตัวละครสำหรับตัวอย่างเล่นได้: ทุกท่าที่ใช้จริง ตัดเป็น 7 จังหวะ
	d.Sprites = {}
	for who, boss in { CH02 = false, CH07 = false, CH11 = "BS_GORK", CH08 = "BS_ALDEN" } :: any do
		local st = R.Styles.List[R.Weapons[R.Characters[who].weapon].style]; local A = R.Animations; local o: any = {}
		local function add(k, m) local f = {}; for _, t in { m.startup * .35, m.startup * .78, m.startup + m.active * .3, m.startup + m.active, m.startup + m.active + m.recovery * .3, m.startup + m.active + m.recovery * .55, m.startup + m.active + m.recovery * .8 } do table.insert(f, A.attack(st.hold, m, t)) end; o[k] = f end
		if boss then for _, p in R.Bosses[boss].phases do for _, a in p.attacks do add(a.anim, a) end end
		else
			for _, m in st.light do add(m.anim, m) end; add(st.heavy.anim, st.heavy); add(st.special.anim, st.special); add(st.counter.anim, st.counter)
			for _, k in R.Skills.List do if k.owner == who and k.kind ~= "passive" then add(k.anim, { anim = k.anim, startup = .4, active = .2, recovery = .5 }) end end
		end
		local function seq(k, clip, ts) local f = {}; for _, t in ts do table.insert(f, A.clip(st, clip, t)) end; o[k] = f end
		seq("idle", "Idle", { 0, .5, 1, 1.5, 2, 2.5 }); seq("block", "Block", { .06, .2 }); local dt = A.Dodges[st.dodge].time; seq("dodge", "Dodge", { dt * .12, dt * .3, dt * .45, dt * .6, dt * .75, dt * .9 })
		o.hurt = { A.mix(A.Hurt, A.Hurt, 1), A.mix(A.Hurt, A.Guards[st.hold], .5) }; o.stun = { A.mix(A.Stunned, A.Stunned, 1), A.mix(A.Stunned, A.REST, .25), A.mix(A.Stunned, A.REST, .1) }
		d.Sprites[who] = { weapon = R.Characters[who].weapon, sets = o }
	end
	t.dump = J(d)
end
