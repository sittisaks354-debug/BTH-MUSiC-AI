--!strict
-- ขนาดเป็น px ที่จอกว้าง 390  ปุ่มทุกปุ่ม >= 44  โซนต่อสู้ต้องไม่บังกลางจอ
return {
	Theme = { ink = 0x12141C, panel = 0x1D202B, line = 0x3A3F52, text = 0xF4F1EA, dim = 0xA9AEC0, accent = 0xFF8A30, good = 0x6BCB4A, bad = 0xFF5A5A, radius = 12, minTouch = 48, font = "Kanit" },
	Motion = { open = .22, close = .16, press = .08, ease = "Quad" },
	Screens = {
		{ id = "UI_PROFILE", name = "ตัวละคร", tab = true }, { id = "UI_EQUIP", name = "อุปกรณ์", tab = true }, { id = "UI_BAG", name = "กระเป๋า", tab = true }, { id = "UI_WEAPON", name = "อาวุธ", tab = true },
		{ id = "UI_SKILL", name = "สกิล", tab = true }, { id = "UI_TREE", name = "ผังสกิล", tab = false }, { id = "UI_STATUS", name = "สถานะ", tab = false }, { id = "UI_QUEST", name = "ภารกิจ", tab = true },
		{ id = "UI_GROW", name = "การเติบโต", tab = true }, { id = "UI_OUTFIT", name = "ชุด", tab = true }, { id = "UI_SET", name = "ตั้งค่า", tab = true },
	},
	Touch = { light = { x = .84, y = .80, r = 40 }, heavy = { x = .66, y = .86, r = 30 }, dodge = { x = .90, y = .64, r = 28 }, block = { x = .70, y = .70, r = 28 }, skill1 = { x = .52, y = .92, r = 26 }, skill2 = { x = .38, y = .92, r = 26 }, ultimate = { x = .92, y = .50, r = 26 } },
	Safe = { x0 = .12, x1 = .88, y0 = .14, y1 = .46 },
	Keys = { light = "MouseButton1", heavy = "MouseButton2", dodge = "Q", block = "F", skill1 = "E", skill2 = "R", ultimate = "G", bag = "B", close = "Escape" },
}
