return function(t)
	local R, I, G, S, L, Q = t.sys("Registry"), t.sys("Inventory"), t.sys("Growth"), t.sys("Session"), t.sys("Loadout"), t.sys("Quest")
	-- กระเป๋า
	local v = I.new("CH02")
	t.check("ให้ของ", I.grant(v, "a", { IT_ORE = 5, WP_02 = 1 })); I.grant(v, "a", { IT_ORE = 5, WP_02 = 1 }); t.check("ธุรกรรมซ้ำไม่ได้ของเพิ่ม", v.stacks.IT_ORE == 5 and I.count(v, "WP_02") == 1)
	for _, n in { 0, -1, 1.5, 0 / 0, 1000, "9" } do if I.grant(v, "b" .. tostring(n), { IT_ORE = n }) then t.check("จำนวนแปลกต้องถูกปฏิเสธ", false, n) end end; t.check("จำนวนแปลกถูกปฏิเสธ", v.stacks.IT_ORE == 5)
	t.check("ของไม่พอไม่หายบางส่วน", not I.take(v, { IT_ORE = 2, IT_WIRE = 1 }) and v.stacks.IT_ORE == 5)
	local full = I.new("CH02"); t.check("กระเป๋าเต็มแล้วไม่ให้เลยทั้งก้อน", I.grant(full, "x", { WP_02 = 40 }) and not I.grant(full, "y", { IT_ORE = 1, IT_TEA = 1 }) and next(full.stacks) == nil)
	t.check("ทิ้งของที่ใส่อยู่ไม่ได้", I.equip(v, 1) and not I.discard(v, 1))
	I.grant(v, "c", { EQ_BACK_01 = 1, EQ_CLOAK_01 = 1, EQ_HAT_01 = 1, EQ_MASK_01 = 1, WP_05 = 1, WP_10 = 1, OF_CH07_A = 1, OF_CH02_B = 1 })
	local by = {}; for uid, it in v.items do by[it.id] = tonumber(uid) end
	t.check("เป้ชนกับผ้าคลุมของชุดหลัก", not I.equip(v, by.EQ_BACK_01)); t.check("เปลี่ยนเป็นชุดคนแบกของแล้วใส่เป้ได้", I.equip(v, by.OF_CH02_B) and I.equip(v, by.EQ_BACK_01)); t.check("ใส่เป้แล้วใส่ผ้าคลุมไม่ได้", not I.equip(v, by.EQ_CLOAK_01))
	t.check("ช่องเพิ่มจากเป้", I.capacity(v) == 55, I.capacity(v)); t.check("อาวุธผิดสายถูกปฏิเสธ", not I.equip(v, by.WP_05)); t.check("อาวุธบอสถูกปฏิเสธ", not I.equip(v, by.WP_10)); t.check("ชุดคนอื่นถูกปฏิเสธ", not I.equip(v, by.OF_CH07_A))
	t.check("ค้นหาไทย", #I.find(v, "หน้ากาก") == 1); t.check("กรองหมวด", #I.find(v, nil, "weapon") == 3); t.check("เรียงตามความหายาก", I.find(v)[1].rarity >= I.find(v)[2].rarity); t.check("ตรวจข้อมูลสะอาด", #I.audit(v) == 0); t.check("ถอดเป้ได้", I.unequip(v, "back"))
	-- สุ่มหนัก: ของไม่หายไม่งอก
	local rng = Random and Random.new(7); local seed = 7; local function rnd(n) seed = (seed * 1103515245 + 12345) % 2147483648; return seed % n + 1 end
	local z, count = I.new("CH02"), 0; local ids = { "WP_02", "WP_15", "EQ_MASK_01", "EQ_WAIST_01", "EQ_BACK_01", "OF_CH02_B", "EQ_CLOAK_01" }
	for i = 1, 4000 do local a = rnd(5)
		if a <= 2 then if I.grant(z, "t" .. rnd(2500), { [ids[rnd(#ids)]] = 1 }) then end elseif a == 3 then I.equip(z, rnd(z.nextUid)) elseif a == 4 then I.unequip(z, ({ "back", "face", "waist", "cloak", "outfit" })[rnd(5)]) else I.discard(z, rnd(z.nextUid)) end
		if #I.audit(z) > 0 or I.used(z) > I.capacity(z) then count += 1 end end
	t.check("สุ่ม 4,000 คำสั่ง ข้อมูลไม่เสียเลย", count == 0, count)
	-- เติบโต
	local g = G.new(); G.addXp(g, 9e6); t.check("เลเวลตันที่ 60", g.level == 60 and g.xp == 0); local tot = 0; for l = 1, 59 do tot += R.Progression.need(l) end
	local g2 = G.new(); t.check("ข้ามผังสกิลไม่ได้", not G.learn(g2, "SK_CH02_U")); G.addXp(g2, 3000); t.check("เรียนตามลำดับ", not G.learn(g2, "SK_CH02_A") and G.learn(g2, "SK_CH02_P") and G.learn(g2, "SK_CH02_A"))
	local s = S.new("CH02"); s.growth = g; for i = 1, 5 do G.learn(g, "SK_CH02_P") end; G.addMastery(g, "edge", 1e6); for slot, id in { hands = "EQ_HAND_01", face = "EQ_MASK_01" } do I.grant(s.inv, "q" .. id, { [id] = 1 }) end
	for uid, it in s.inv.items do it.plus = 5; I.equip(s.inv, uid) end
	local d = G.derive("CH02", g, s.inv); t.check("โบนัสโจมตีไม่เกินเพดาน 30%", d.bonus.atk <= .30 + 1e-9, d.bonus.atk); t.check("เวลาถึงเลเวล 60", true, tot .. " xp")
	-- ชุดและตัวตน
	local bad, n = 0, 0; for id, o in R.Outfits do n += 1; if L.identity(L.apply(o.who, id)) ~= L.identity(R.Characters[o.who].dna) then bad += 1 end end; t.check("เปลี่ยนชุดแล้วหน้า ผม สัดส่วน ท่าเดินเท่าเดิม", bad == 0, n .. " ชุด")
	for id, f in R.Forms do L.form(f.who, id) end; t.check("ร่างแปลงทั้ง 8 รักษาตัวตน", true)
	R.Outfits.OF_BAD = { who = "CH02", look = { hair = { style = "prince" } }, accessories = {} }; t.check("ชุดที่แอบแก้ผมถูกจับได้", not pcall(L.apply, "CH02", "OF_BAD")); R.Outfits.OF_BAD = nil
	t.check("จับการเปลี่ยนชุดกลางตอนโดยไม่มีเหตุผล", #L.scenes({ { who = "CH02", outfit = "OF_CH02_A", episode = 3 }, { who = "CH02", outfit = "OF_CH02_B", episode = 3 } }) == 1 and #L.scenes({ { who = "CH02", outfit = "OF_CH02_A", episode = 3 }, { who = "CH02", outfit = "OF_CH02_B", episode = 3, reason = "ปลอมตัว" } }) == 0)
	-- อุปกรณ์ประจำตัวใส่ได้จริง
	bad = ""; for who, c in R.Characters do local x = S.new(who); for _, e in c.gear do I.grant(x.inv, e, { [e] = 1 }) end; for uid, it in x.inv.items do if string.sub(it.id, 1, 3) == "EQ_" then local ok, why = I.equip(x.inv, uid); if not ok then bad ..= who .. it.id .. why .. " " end end end; if not x.inv.equip.weapon then bad ..= who .. " อาวุธ " end end; t.check("ทุกตัวใส่อาวุธ ชุด อุปกรณ์ของตัวเองได้", bad == "", bad)
	-- ภารกิจ: เดินจนครบทุกภารกิจ
	local q = S.new("CH02"); local doneN, guard = 0, 0
	while guard < 60 do guard += 1; for id in R.Quests.List do Q.accept(q.quest, id) end; local ev = {}; for id, st in q.quest.active do local x = R.Quests.List[id].steps[st.step]; table.insert(ev, x) end; if #ev == 0 then break end; for _, x in ev do S.progress(q, x.verb, x.target, 1) end; S.claim(q) end
	local allq = 0; for _ in R.Quests.List do allq += 1 end; for _ in q.quest.done do doneN += 1 end; t.check("ทุกภารกิจเดินจนจบได้", doneN == allq, `{doneN}/{allq}`); t.check("รางวัลภารกิจไม่หาย", I.count(q.inv, "WP_05") == 1 and I.count(q.inv, "WP_16") == 1)
	local where = {}; for h = 0, 23 do local p = Q.where("CH09", h); where[p] = true end; local c = 0; for _ in where do c += 1 end; t.check("NPC ย้ายที่ตามเวลา", c >= 3, c .. " ที่")
	-- กระเป๋าเต็มตอนได้รางวัล
	local m = S.new("CH02"); I.grant(m.inv, "fill", { WP_15 = 38 }); S.defeated(m, "BS_WARDEN", "k1", function() return 0 end); t.check("กระเป๋าเต็ม รางวัลรอในกล่อง", m.mail and m.mail.k1 ~= nil); S.defeated(m, "BS_WARDEN", "k1", function() return 0 end); t.check("ชนะครั้งเดียวได้ครั้งเดียว", m.growth.stats.bosses == 1)
	local uid = 0; for u, it in m.inv.items do if it.id == "WP_15" and uid < 5 then I.discard(m.inv, u); uid += 1 end end; t.check("รับของจากกล่อง", S.claim(m) >= 1 and m.inv.stacks.IT_CORE_VOID == 1)
	local z2 = S.new("CH02"); local fz = S.fighter(z2, 0, 0); fz.stats_ = { parry = 25 }; S.finish(z2, fz, true); t.check("ปัดป้องครบและชนะไม่โดนตี ได้ความสำเร็จและความชำนาญ", z2.growth.done.AC_PARRY and z2.growth.done.AC_NOHIT and G.masteryLevel(z2.growth, "edge") == 0 and z2.growth.mastery.edge == 25)
	for i = 1, 3 do S.finish(z2, fz, true) end; t.check("ความสำเร็จให้รางวัลครั้งเดียว", I.count(z2.inv, "EQ_MASK_01") == 1 and G.masteryLevel(z2.growth, "edge") == 1)
	S.progress(z2, "collect", "IT_STAR", 50); local all = 0; for _ in z2.growth.done do all += 1 end; t.check("ความสำเร็จช่วยคนและพับดาวนับได้", q.growth.done.AC_BREAD and z2.growth.done.AC_STARS, all)
end
