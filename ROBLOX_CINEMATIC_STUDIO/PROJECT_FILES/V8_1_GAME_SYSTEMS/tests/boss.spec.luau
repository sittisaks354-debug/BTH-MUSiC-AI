return function(t)
	local R, C, B, S, G = t.sys("Registry"), t.sys("Combat"), t.sys("BossAI"), t.sys("Session"), t.sys("Growth")
	local DT = 1 / 30
	-- ผู้เล่นจำลอง: skill 0 = ยืนตีรัว, 1 = อ่านท่าแล้วหลบ/บล็อก แล้วสวน
	local function fight(who, key, level, smart)
		local s = S.new(who); G.addXp(s.growth, 1); while s.growth.level < level do G.addXp(s.growth, R.Progression.need(s.growth.level)) end
		for _ = 1, 40 do for _, id in R.skillsOf(who) do if R.Skills.List[id].owner == who then G.learn(s.growth, id) end end end
		local p = S.fighter(s, 0, 0); local b = B.new(key, 2, 0, 12, level); local n, tells, parry, dodge = 0, 0, 0, 0; local react
		while n < 420 and p.hp > 0 and b.hp > 0 do
			local e = B.think(b, p, n, DT); if e and e.kind == "tell" then tells += 1; react = { at = n + e.time, r = e.range, a = e.arc, done = false } end
			local dx, dz = b.x - p.x, b.z - p.z; local d = math.sqrt(dx * dx + dz * dz); p.yaw = math.atan2(dx, dz)
			local reach = R.Styles.List[p.stats.style].light[1].range
			if smart and react and not react.done and n >= react.at - .12 then react.done = true; if not C.command(p, "dodge", n) then C.command(p, "block", n) end
			elseif smart and react and not react.done and n > react.at - .55 then C.move(p, dx, dz, d > reach and DT or 0)
			else
				C.command(p, "unblock", n)
				local cast = false; if d < 5 then for _, id in p.skills do if C.cast(p, id, n, s.growth.skills[id]) then cast = true; break end end end
				if not cast then if d > math.min(reach, 5.5) * .85 then C.move(p, dx, dz, DT) elseif smart and p.stamina < 34 then C.move(p, -dx, -dz, d < 7 and DT or 0) else if smart and b.state == "stunned" then C.command(p, "heavy", n) else C.command(p, "light", n) end end end
				if smart and p.hp < p.maxHp * .45 then S.handle(s, p, "use", "IT_BREAD", n) end
			end
			C.step({ p, b }, n, DT); n += DT
		end
		return { win = b.hp <= 0, time = n, hp = p.hp / p.maxHp, bhp = b.hp / b.maxHp, tells = tells, phase = b.phase, form = b.form }
	end
	t.fight = fight
	local lv = { BS_WARDEN = 7, BS_GORK = 17, BS_SERENA = 27, BS_ALDEN = 49, BS_SENDER = 56, BS_ECHO = 52 }
	local bad = ""
	for key, l in lv do
		local a, b = fight("CH02", key, l, true), fight("CH02", key, l, false)
		t.check(R.Bosses[key].name, a.win and a.time > 25 and not (b.win and b.hp > .5), string.format("อ่านท่า: %s %.0f วิ เหลือ %.0f%% ช่วง %d | ตีรัว: %s เลือดบอสเหลือ %.0f%%", a.win and "ชนะ" or "แพ้", a.time, a.hp * 100, a.phase, b.win and "ชนะ" or "แพ้", b.bhp * 100))
	end
	local ok, info = true, ""
	for _, who in { "CH07", "CH09", "CH10", "CH11", "CH12", "BG04", "BG05", "BG07", "CH01" } do local r = fight(who, "BS_WARDEN", 7, true); info ..= string.format("%s %s %.0f วิ, ", R.Characters[who].name, r.win and "ชนะ" or "แพ้", r.time); ok = ok and r.win end; t.check("หลายสายผ่านบอสแรกได้", ok, info)
	for key in R.Enemies do local r = fight("CH02", key, 10, true); if not r.win then bad ..= key .. " " end end; t.check("ศัตรูทุกตัวล้มได้", bad == "", bad)
	local r1, r2 = fight("CH02", "BS_GORK", 17, true), fight("CH02", "BS_GORK", 17, true); t.check("บอสเดินตามลำดับตายตัว เรียนรู้ได้", r1.time == r2.time and r1.tells == r2.tells)
end
