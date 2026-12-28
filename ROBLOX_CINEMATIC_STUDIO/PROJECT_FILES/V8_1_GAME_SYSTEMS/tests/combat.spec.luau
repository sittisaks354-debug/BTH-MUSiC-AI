return function(t)
	local R, C, B, S, G = t.sys("Registry"), t.sys("Combat"), t.sys("BossAI"), t.sys("Session"), t.sys("Growth")
	local DT = 1 / 30
	local function dummy(style, x, z, team) return C.new(style .. team, team, { hp = 1000, atk = 10, def = 15, speed = 15, stamina = 100, focus = 100, style = style }, x, z) end
	local function pair(sa, sb, d) local a, b = dummy(sa, 0, 0, 1), dummy(sb, 0, d or 4, 2); b.yaw = math.pi; return a, b end
	local function run(fs, t0, t1, f) local all = {}; local n = t0; while n < t1 do if f then f(n) end; for _, e in C.step(fs, n, DT) do table.insert(all, e) end; n += DT end; return all end
	-- พื้นฐาน
	local a, b = pair("sword", "sword"); C.command(a, "light", 0); local ev = run({ a, b }, 0, 1); t.check("ตีเบาโดนหนึ่งครั้งต่อท่า", #ev == 1 and ev[1].kind == "hit", #ev)
	a, b = pair("sword", "sword", 30); C.command(a, "light", 0); t.check("นอกระยะไม่โดน", #run({ a, b }, 0, 1) == 0)
	a, b = pair("sword", "sword"); a.yaw = math.pi; C.command(a, "light", 0); t.check("หันหลังตีไม่โดน", #run({ a, b }, 0, 1) == 0)
	a, b = pair("sword", "sword"); C.command(b, "block", 0); b.parryUntil = -1; C.command(a, "light", 0); ev = run({ a, b }, 0, 1); local open = C.damage(a, b, R.Styles.List.sword.light[1].mult); t.check("บล็อกลดดาเมจ", ev[1].kind == "block" and ev[1].damage < open * .5, string.format("%.1f จาก %.1f", ev[1].damage, open))
	a, b = pair("sword", "sword"); C.command(a, "light", 0); ev = run({ a, b }, 0, .5, function(n) if n > .10 and not b.blocking and b.state == "idle" then C.command(b, "block", n) end end); t.check("ปัดป้องทันเวลา ไม่เสียเลือด อีกฝ่ายมึน", ev[1].kind == "parry" and b.hp == 1000 and a.state == "stunned"); t.check("สวนกลับหลังปัดป้อง", C.command(b, "heavy", .4) and b.act.kind == "counter")
	a, b = pair("sword", "sword"); local w = 0; for i = 0, 20 do C.command(b, "unblock", i * .05); C.command(b, "block", i * .05); if b.parryUntil > i * .05 then w += 1 end end; t.check("กดบล็อกรัวไม่ได้ช่องปัดป้องฟรี", w <= 8, w .. "/21")
	a, b = pair("sword", "sword"); C.command(a, "light", 0); C.command(b, "dodge", .05); ev = run({ a, b }, 0, .5); t.check("หลบมีช่วงไม่โดนตี", ev[1].kind == "dodge")
	a, b = pair("sword", "sword"); C.command(a, "heavy", 0); C.command(b, "light", .1); ev = run({ a, b }, .1, .5); t.check("สวนตอนง้าง ดาเมจเพิ่ม และตัดท่า", ev[1].counter and a.act == nil)
	a, b = pair("sword", "hammer"); b.stats.def = 0; C.command(b, "block", 0); local broke = false; local n = 0; while n < 20 and not broke do b.parryUntil = -1; b.blocking = b.state ~= "stunned"; C.command(a, "heavy", n); for _, e in C.step({ a, b }, n, DT) do if e.kind == "guardbreak" then broke = true end end; a.x, a.z, b.x, b.z = 0, 0, 0, 4; a.stamina = 100; a.stats.atk = 40; n += DT end; t.check("บล็อกจนแรงหมดแล้วเกราะแตก", broke)
	a, b = pair("sword", "sword"); ev = {}; n = 0; while n < 2 do C.command(a, "light", n); for _, e in C.step({ a, b }, n, DT) do table.insert(ev, e) end; b.x, b.z = 0, 4; n += DT end; local kinds = {}; for _, e in ev do kinds[e.anim] = true end; t.check("คอมโบต่อท่าไม่ซ้ำ", kinds.slashR and kinds.slashL and kinds.over)
	n = 0; a, b = pair("hammer", "sword"); local cnt = 0; while n < 12 do if C.command(a, "heavy", n) then cnt += 1 end; C.step({ a, b }, n, DT); n += DT end; t.check("แรงจำกัดการตีหนักรัว", cnt < 12 / 1.66, cnt)
	-- สถานะครบ
	for id, s in R.Status do local f = dummy("sword", 0, 0, 1); f.hp = 500; C.addStatus(f, id, 1, 0, 10); local on = f.status[id] ~= nil; local h = f.hp; run({ f }, 0, s.duration + .2); local ok = on and f.status[id] == nil and (not s.dps or f.hp < h) and (not s.hps or f.hp > h) and (not s.shield or f.shield == 0) and f.state ~= "stunned"; if not ok then t.check(id, false, f.state) end end; t.check("สถานะทั้ง 12 ติด ทำงาน และหมดเวลาเอง", true)
	local f = dummy("sword", 0, 0, 1); C.addStatus(f, "ST_STUN", 1, 0); local l1 = f.status.ST_STUN.untilT; C.addStatus(f, "ST_STUN", 1, 1); local l2 = f.status.ST_STUN.untilT - 1; t.check("มึนซ้ำสั้นลงแล้วติดไม่ได้", l2 < l1 and C.addStatus(f, "ST_STUN", 1, 2) == false); f = dummy("sword", 0, 0, 1); C.addStatus(f, "ST_BURN", 1, 0, 10); C.addStatus(f, "ST_FREEZE", 1, 0); t.check("ไฟกับน้ำแข็งล้างกัน", not f.status.ST_BURN and not f.status.ST_FREEZE)
	f = dummy("sword", 0, 0, 1); f.skills = { "SK_CH02_A" }; C.addStatus(f, "ST_SILENCE", 1, 0); t.check("ใบ้เวทใช้สกิลไม่ได้ แต่ตีได้", not C.cast(f, "SK_CH02_A", 0) and C.command(f, "light", 0))
	-- สกิลทุกตัวใช้ได้จริง
	local bad, used = "", 0
	for id, s in R.Skills.List do if s.kind ~= "passive" then local x, y = pair("sword", "sword", math.min(4, s.range)); local ally = dummy("sword", 1, 1, 1); ally.hp = 300; x.maxFocus = 400; x.skills = { id }; x.focus = 400; x.meter = 100; x.hp = 900; C.addStatus(ally, "ST_SLOW", 1, 0); local h, al = y.hp, ally.hp; local ok, why = C.cast(x, id, 0); local ev2 = run({ x, y, ally }, 0, 2.2); used += 1
		local hurt, helped, st = y.hp < h, ally.hp > al, false; for e in s.status do st = true end
		if not ok or (s.power > 0 and not hurt) or (s.extra.heal and not helped) or C.cast(x, id, 2.5) then bad ..= id .. (why or "") .. " " end end end
	t.check("สกิลใช้งานได้จริงทุกตัว มีผล และติดคูลดาวน์", bad == "", used .. " สกิล " .. bad)
	local rat = {}; for id, s in R.Skills.List do if s.kind == "active" or s.kind == "special" then table.insert(rat, s.value / s.cooldown) end end; table.sort(rat); t.check("ความแรงต่อคูลดาวน์อยู่ในช่วงเดียวกัน", rat[#rat] / rat[1] < 3.2, string.format("%.2f-%.2f", rat[1], rat[#rat]))
	-- ร่าง
	local okF = true; for id, m in R.Forms do local x = dummy("sword", 0, 0, 1); x.id = m.who; x.level = 60; x.phase = 3; x.hp = m.cond.hpBelow and 100 or 900; okF = okF and C.transform(x, id, 0, { bond = "CH02" }) and x.form == id; run({ x }, 0, m.duration + .2); okF = okF and x.form == nil and next(x.status) ~= nil and not C.transform(x, id, m.duration + 1, { bond = "CH02" }) end; t.check("ร่างแปลง 8 แบบ เข้า หมดเวลา มีผลเสียตามหลัง และติดคูลดาวน์", okF)
	local x = dummy("edge", 0, 0, 1); x.id = "CH02"; x.level = 60; t.check("เรนแปลงร่างตอนเลือดเต็มไม่ได้", not C.transform(x, "FM_REN", 0)); x.hp = 100; C.transform(x, "FM_REN", 0); run({ x }, 0, 11); t.check("จ่ายความทรงจำหนึ่งอย่าง", x.memory == 1)
	-- สมดุลอาวุธ: ดาเมจต่อวินาทีบนหุ่น แรงจำกัดจริง
	local lo, hi, li, hiN, tbl = 1e9, 0, "", "", {}
	for id, st in R.Styles.List do a, b = pair(id, "sword", 3.5); b.hp = 1e9; b.maxHp = 1e9; n = 0; while n < 30 do C.command(a, "light", n); C.step({ a, b }, n, DT); b.x, b.z, a.x, a.z = 0, 3.5, 0, 0; n += DT end; local dps = (1e9 - b.hp) / 30; table.insert(tbl, id .. string.format("=%.1f", dps)); if dps < lo then lo = dps; li = id end; if dps > hi then hi = dps; hiN = id end end
	table.sort(tbl); t.check("ดาเมจต่อวินาทีของอาวุธทุกแบบห่างกันไม่เกิน 1.8 เท่า", hi / lo < 1.8, string.format("%s %.1f - %s %.1f", li, lo, hiN, hi)); t.dps = tbl
end
