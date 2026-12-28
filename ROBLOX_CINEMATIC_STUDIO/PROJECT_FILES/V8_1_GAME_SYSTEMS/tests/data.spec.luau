return function(t)
	local R = t.sys("Registry")
	local bad = R.validate(); t.check("ลิงก์ id ทั้งหมดถูกต้องและไม่ซ้ำ", #bad == 0, table.concat(bad, " | "))
	local function n(x) local c = 0; for _ in x do c += 1 end return c end
	t.check("จำนวนข้อมูล", true, `ตัวละคร {n(R.Characters)} อาวุธ {n(R.Weapons)} แบบต่อสู้ {n(R.Styles.List)} ชุด {n(R.Outfits)} อุปกรณ์ {n(R.Equipment)} สกิล {n(R.Skills.List)} ธาตุ {n(R.Elements.List)} สาย {n(R.Classes)} ร่าง {n(R.Forms)} ศัตรู {n(R.Enemies)} บอส {n(R.Bosses)} ภารกิจ {n(R.Quests.List)}`)
	-- ธาตุ
	local lose = {}; for id, e in R.Elements.List do local k = 0; for b in e.beats do k += 1; lose[b] = (lose[b] or 0) + 1 end; if k ~= 2 then t.check(id .. " ชนะ 2", false) end end
	local ok = true; for id in R.Elements.List do ok = ok and lose[id] == 2 end; t.check("ทุกธาตุชนะ 2 แพ้ 2", ok)
	-- สาย
	ok = true; local info = ""; for id, c in R.Classes do local s = c.stats; local b = s.hp / 10 + s.atk * 4 + s.def + s.speed + s.stamina / 5 + s.focus / 5; if math.abs(b - 110) > .01 then ok = false; info ..= id .. "=" .. b .. " " end end; t.check("แต้มพลังทุกสายเท่ากัน 110", ok, info)
	-- รูปแบบดาบไม่ซ้ำ
	local seen, dup = {}, ""
	for id, s in R.Styles.List do local k = ""; for _, m in s.light do k ..= m.anim .. m.startup .. "," end; k ..= s.heavy.anim .. s.special.anim .. s.counter.anim .. s.dodge; if seen[k] then dup ..= id .. "=" .. seen[k] .. " " end; seen[k] = id end
	t.check("ไม่มีสองแบบที่ท่าเหมือนกัน", dup == "", dup)
	local sw = {}; ok = true; for id, w in R.Weapons do if string.find(w.name, "ดาบ") then if sw[w.style] then ok = false end; sw[w.style] = id end end; t.check("ดาบทุกเล่มใช้ท่าคนละชุด", ok)
	-- ประเภทที่ขอ
	local kinds = {}; for _, e in R.Equipment do kinds[e.kind] = true end
	local miss = ""; for _, k in { "หมวก", "หน้ากาก", "แว่นตา", "ต่างหู", "สร้อยคอ", "ถุงมือ", "ปลอกแขน", "เข็มขัด", "กระเป๋า", "ผ้าคลุม", "รองเท้า", "เครื่องประดับ", "อุปกรณ์สื่อสาร", "อุปกรณ์เทคโนโลยี", "อุปกรณ์เวทมนตร์", "อุปกรณ์ป้องกัน" } do if not kinds[k] then miss ..= k .. " " end end
	t.check("อุปกรณ์ครบ 16 ประเภท", miss == "", miss)
	kinds = {}; for _, e in R.Outfits do kinds[e.kind] = true end; miss = ""
	for _, k in { "ชุดประจำตัว", "ชุดประจำวัน", "ชุดนักเรียน", "ชุดต่อสู้", "ชุดเกราะ", "ชุดแฟนตาซี", "ชุดเทคโนโลยี", "ชุดลำลอง", "ชุดฤดูหนาว", "ชุดฤดูร้อน", "ชุดภารกิจ", "ชุดพิเศษ", "ชุดปลดล็อก", "ชุดร่างพลังพิเศษ" } do if not kinds[k] then miss ..= k .. " " end end
	t.check("ชุดครบ 14 ประเภท", miss == "", miss)
	-- บอสอ่านทันและมีช่องสวน
	ok = true; info = ""
	local function atk(id, a, boss) if a.startup < .55 or a.recovery < .55 or (boss and not a.answer) then ok = false; info ..= id .. ":" .. a.name .. " " end end
	for id, e in R.Enemies do for _, a in e.attacks do atk(id, a, false) end end; for id, b in R.Bosses do for _, p in b.phases do for _, a in p.attacks do atk(id, a, true) end end end
	t.check("ท่าศัตรูทุกท่าเตือน >= .55 วิ และเปิดช่องให้สวน", ok, info)
	-- เอฟเฟกต์ในงบมือถือ
	ok = true; for _, f in R.Effects do ok = ok and f.count <= 40 and f.light <= 1 end; t.check("เอฟเฟกต์อยู่ในงบมือถือ", ok)
	local mx, tot, c = 0, 0, 0; for _, w in R.Weapons do mx = math.max(mx, #w.model); tot += #w.model; c += 1 end; t.check("ชิ้นส่วนต่ออาวุธ <= 32", mx <= 32, `มากสุด {mx} เฉลี่ย {string.format("%.1f", tot / c)}`)
	-- UI
	ok = true; for _, b in R.UI.Touch do local s = R.UI.Safe; if b.x > s.x0 and b.x < s.x1 and b.y > s.y0 and b.y < s.y1 then ok = false end end; t.check("ปุ่มไม่ทับโซนตัวละคร", ok)
	-- ปุ่มไม่ทับกันเองที่จอ 390x844
	ok = true; info = ""; for a, p in R.UI.Touch do for b, q in R.UI.Touch do if a < b then local dx, dy = (p.x - q.x) * 390, (p.y - q.y) * 844; if math.sqrt(dx * dx + dy * dy) < math.max(24, p.r) + math.max(24, q.r) then ok = false; info ..= a .. "/" .. b .. " " end end end end; t.check("ปุ่มมือถือไม่ทับกัน", ok, info)
	-- ท่า: ค่าอยู่ในช่วงข้อต่อ และไม่กระตุก
	local A = R.Animations; local worst, clips, wn = 0, 0, ""; local hole = ""
	for id, s in R.Styles.List do for _, clip in A.Clips do
		clips += 1; local last, L = nil, A.length(s, clip)
		for i = 0, math.floor(L * 960) do local p = A.clip(s, clip, i / 960); for k, d in A.REST do if p[k] == nil or (type(d) == "table" and #p[k] ~= #d) then hole = id .. clip .. k end end
			for _, k in { "aR", "aL" } do if p[k][1] < -1.1 or p[k][1] > 3.1 or p[k][4] < 0 or p[k][4] > 2.4 then t.check(id .. clip .. " ข้อต่อเกิน", false, p[k][1] .. "/" .. p[k][4]) end end
			if last then local d = math.abs(p.aR[1] - last.aR[1]) + math.abs(p.sp[3] - last.sp[3]); if d > worst then worst = d; wn = id .. clip end end; last = p end
	end end
	t.check("คลิปครบ 13 ชนิดทุกแบบ ไม่กระตุก", worst < .25, `{clips} คลิป ขยับมากสุดต่อ 1/960 วิ (รอยต่อกระโดดจะเห็นเป็นค่าสูง) {string.format("%.2f", worst)} {wn}`)
	t.check("ทุกเฟรมมีค่าข้อต่อครบ", hole == "", hole)
end
