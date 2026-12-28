--!strict
-- when = เงื่อนไขที่ติด, out = ผลลัพธ์, tick = สัดส่วนพลังชีวิตต่อวินาทีของพลังโจมตีผู้ใช้
local function s(name, kind, dur, stack, when_, out, o)
	local t = o or {}
	t.name, t.kind, t.duration, t.maxStack, t.when, t.out = name, kind, dur, stack, when_, out
	return t
end
return {
	ST_BURN = s("เผาไหม้", "debuff", 4, 3, "โดนท่าธาตุไฟ", "เสียพลังชีวิตทุกวินาที", { dps = 0.18, clearedBy = { "ST_FREEZE" }, icon = "FX_EMBER" }),
	ST_POISON = s("พิษ", "debuff", 6, 3, "โดนท่าธรรมชาติ", "เสียพลังชีวิตช้าๆ ฟื้นพลังได้ครึ่งเดียว", { dps = 0.11, healIn = 0.5, icon = "FX_LEAF" }),
	ST_FREEZE = s("แช่แข็ง", "control", 1.4, 1, "โดนท่าน้ำแข็งเต็มแรง", "ขยับไม่ได้ โดนตีแล้วหลุด", { stop = true, breakOnHit = true, clearedBy = { "ST_BURN" }, icon = "FX_FROST" }),
	ST_SHOCK = s("ไฟช็อต", "debuff", 3, 2, "โดนท่าสายฟ้า", "ฟื้นแรงช้าลงครึ่งหนึ่ง", { staminaRegen = 0.5, icon = "FX_BOLT" }),
	ST_SLOW = s("ช้าลง", "debuff", 3, 1, "โดนท่าน้ำหรือโคลน", "เดินช้าลง 35%", { speed = 0.65, icon = "FX_RIPPLE" }),
	ST_STUN = s("มึน", "control", 0.9, 1, "โดนปัดป้องหรือเกราะแตก", "ทำอะไรไม่ได้", { stop = true, icon = "FX_ROCK" }),
	ST_SILENCE = s("ใบ้เวท", "control", 2.5, 1, "โดนท่าเงา", "ใช้สกิลไม่ได้ แต่ยังตีได้", { noSkill = true, icon = "FX_SMOKE" }),
	ST_WEAK = s("อ่อนแรง", "debuff", 4, 1, "โดนเวทโบราณหรือความมืด", "ทำดาเมจลดลง 15%", { attack = 0.85, icon = "FX_RUNE" }),
	ST_SHIELD = s("โล่", "buff", 5, 1, "สกิลป้องกัน", "รับดาเมจแทนพลังชีวิตจนโล่หมด", { shield = 0.9, icon = "FX_RAY" }),
	ST_HEAL = s("ฟื้นพลัง", "buff", 4, 1, "สกิลรักษา", "ได้พลังชีวิตคืนทุกวินาที", { hps = 0.3, icon = "FX_RIPPLE" }),
	ST_POWER = s("เสริมพลัง", "buff", 6, 1, "สกิลเสริม", "ทำดาเมจเพิ่ม 15%", { attack = 1.15, icon = "FX_PULSE" }),
	ST_HASTE = s("เร่ง", "buff", 5, 1, "สกิลลม", "เดินเร็วขึ้น 20%", { speed = 1.2, icon = "FX_GUST" }),
}
