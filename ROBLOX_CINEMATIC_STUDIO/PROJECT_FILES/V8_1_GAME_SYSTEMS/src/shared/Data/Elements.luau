--!strict
-- 12 ธาตุ: ทุกธาตุชนะ 2 แพ้ 2 เท่ากันหมด (ตรวจด้วย tests) ตัวคูณอยู่ที่เดียวในไฟล์นี้
local E = {}
E.Strong, E.Weak = 1.25, 0.8
local function e(name, color, vfx, sfx, attack, guard, pro, con, status, beats)
	return { name = name, color = color, vfx = vfx, sfx = sfx, attack = attack, guard = guard, pro = pro, con = con, status = status, beats = beats }
end
E.List = {
	EL_FIRE = e("ไฟ", 0xFF7A1F, "FX_EMBER", "SN_FIRE", "ระเบิดระยะสั้น", "กำแพงไฟเผาคนตีระยะประชิด", "ดาเมจต่อเนื่อง", "กินแรงมาก", "ST_BURN", { EL_ICE = "ความร้อนละลายน้ำแข็ง", EL_NATURE = "ไฟเผาไม้" }),
	EL_WATER = e("น้ำ", 0x3FA7FF, "FX_RIPPLE", "SN_WATER", "คลื่นผลัก", "ม่านน้ำลดแรงปะทะ", "ฟื้นพลังและผลัก", "ดาเมจต่ำ", "ST_SLOW", { EL_FIRE = "น้ำดับไฟ", EL_ENERGY = "น้ำทำให้วงจรลัด" }),
	EL_ICE = e("น้ำแข็ง", 0x9FE8FF, "FX_FROST", "SN_ICE", "หนามจากพื้น", "โล่น้ำแข็งแตกแล้วชะลอ", "หยุดศัตรู", "ช้าก่อนออกท่า", "ST_FREEZE", { EL_WIND = "อากาศเย็นจัดนิ่งสนิท", EL_ARCANE = "ความเย็นหยุดวงเวท" }),
	EL_LIGHTNING = e("สายฟ้า", 0xFFE14A, "FX_BOLT", "SN_BOLT", "ฟาดเร็วเป็นเส้น", "สวนไฟฟ้าใส่คนที่ปะทะ", "ออกท่าเร็วสุด", "ระยะแคบ", "ST_SHOCK", { EL_WATER = "น้ำนำไฟฟ้า", EL_SHADOW = "แสงวาบไล่เงา" }),
	EL_WIND = e("ลม", 0x8FF0C8, "FX_GUST", "SN_WIND", "คมลมระยะไกล", "ปัดกระสุน", "เคลื่อนที่ไว", "ทะลุเกราะไม่ได้", "ST_HASTE", { EL_EARTH = "ลมกัดกร่อนหิน", EL_DARKNESS = "ลมพัดหมอกดำ" }),
	EL_EARTH = e("ดิน", 0xC08A4A, "FX_ROCK", "SN_ROCK", "กระแทกพื้นเป็นวง", "เสาหินบัง", "ทนและทำให้เสียหลัก", "ช้า", "ST_STUN", { EL_LIGHTNING = "ดินสายฟ้าลงดิน", EL_LIGHT = "หินบังแสง" }),
	EL_LIGHT = e("แสง", 0xFFF0B0, "FX_RAY", "SN_CHOIR", "ลำแสงตรง", "โล่แสง", "ลงโทษตรงๆ อ่านง่าย", "ออกท่าสว่าง เห็นล่วงหน้า", "ST_SHIELD", { EL_SHADOW = "แสงลบเงา", EL_LIGHTNING = "แสงกลบประกายไฟ" }),
	EL_SHADOW = e("เงา", 0x6A5ACD, "FX_SMOKE", "SN_WHISPER", "โผล่จากด้านหลัง", "หายตัวชั่วครู่", "ตำแหน่งได้เปรียบ", "ตัวบาง", "ST_SILENCE", { EL_ARCANE = "เงากลืนตัวอักษรเวท", EL_WIND = "ลมพัดเงาไม่ได้" }),
	EL_ARCANE = e("เวทโบราณ", 0xC45CFF, "FX_RUNE", "SN_RUNE", "วงเวทตั้งเวลา", "อักษรเวทดูดท่า", "คุมพื้นที่", "ถูกขัดง่าย", "ST_WEAK", { EL_ENERGY = "เวทเขียนทับวงจร", EL_EARTH = "เวทยกหินได้" }),
	EL_ENERGY = e("พลังงาน", 0xFF9A3C, "FX_PULSE", "SN_PULSE", "พัลส์สะสม", "สนามสะท้อน", "ยิ่งรับยิ่งแรง", "ต้องสะสมก่อน", "ST_POWER", { EL_NATURE = "พลังงานเร่งให้ไหม้แห้ง", EL_ICE = "พลังงานทำให้ร้อน" }),
	EL_NATURE = e("ธรรมชาติ", 0x6BCB4A, "FX_LEAF", "SN_LEAF", "รากจับขา", "เปลือกไม้ฟื้นตัว", "ฟื้นต่อเนื่อง", "เริ่มช้า", "ST_POISON", { EL_DARKNESS = "ชีวิตงอกในที่มืด", EL_WATER = "รากดูดน้ำ" }),
	EL_DARKNESS = e("ความมืด", 0x7A2BD6, "FX_VOID", "SN_VOID", "ดึงเข้าหาจุดกลาง", "กลืนดาเมจบางส่วน", "ดูดพลัง", "ทำร้ายตัวเองถ้าใช้ถี่", "ST_WEAK", { EL_LIGHT = "ความมืดกลืนแสง", EL_FIRE = "ความมืดดับไฟ" }),
}
function E.multiplier(att: string?, def: string?): number
	if not att or not def then return 1 end
	if E.List[att].beats[def] then return E.Strong end
	if E.List[def].beats[att] then return E.Weak end
	return 1
end
return E
