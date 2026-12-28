--!strict
-- ร่างแปลงเปลี่ยนได้แค่ ชุด ออร่า สีตา สีปลายผม ส่วนหน้า ทรงผม เขา และสัดส่วนต้องเหมือนเดิม
local p, pi = require(script.Parent.Models).p, math.pi
local F: any = {}
local function f(id, name, who, kind, outfit, eyes, aura, tip, dur, cd, atk, def, speed, skill, cond, limit, after, anim, vfx, sfx)
	F[id] = { id = id, name = name, who = who, kind = kind, outfit = outfit, eyes = eyes, aura = aura, hairTip = tip, duration = dur, cooldown = cd, mods = { attack = atk, defense = def, speed = speed }, skills = skill, cond = cond, limit = limit, after = after, anim = anim, vfx = vfx, sfx = sfx }
end
f("FM_REN", "ศูนย์กลับด้าน", "CH02", "Awakening", "OF_FORM_REN", 0xFF5A00, 0xFF8A30, 0xFF8A30, 10, 120, 1.5, 1, 1.15, { "SK_CH02_A", "SK_CH02_S", "SK_CH02_U" }, { hpBelow = .5, level = 20 }, "จ่ายความทรงจำหนึ่งอย่างทุกครั้ง", { id = "ST_WEAK", mult = 2, memory = 1 }, "raise", "FX_PULSE", "SN_ZERO")
f("FM_IRIS", "เขาที่สองงอกคืน", "CH07", "Special Transformation", "OF_CH07_A", 0xFF2A7A, 0xE05A8C, 0xE05A8C, 14, 110, 1.3, 1.05, 1.15, { "SK_CH07_A", "SK_CH07_S", "SK_CH07_U" }, { bond = "CH02", level = 25 }, "เรนต้องอยู่ในระยะ 20", { id = "ST_SLOW", mult = 1 }, "leap", "FX_SMOKE", "SN_WHISPER")
f("FM_ALDEN", "รุ่งอรุณดำ", "CH08", "Dark Form", "OF_CH08_A", 0xB000FF, 0x7A2BD6, 0x7A2BD6, 20, 90, 1.35, .9, 1.1, { "SK_CH08_A", "SK_CH08_S", "SK_CH08_U" }, { phase = 2 }, "ป้องกันลดลง 10%", { id = "ST_WEAK", mult = 1 }, "raise", "FX_VOID", "SN_VOID")
f("FM_SENDER", "หน้ากากทอง", "CH05", "Ultimate Form", "OF_CH05_A", 0xFFD54A, 0xE8B84A, 0xE8B84A, 40, 60, 1.3, 1.15, 1, { "SK_CH05_A", "SK_CH05_S", "SK_CH05_U" }, { phase = 3 }, "เปิดจุดอ่อนที่หน้ากาก", { id = "ST_STUN", mult = 2 }, "raise", "FX_RAY", "SN_CHOIR")
f("FM_LIVIA", "น้ำพุร่างแท้", "CH10", "Elemental Form", "OF_CH10_A", 0x5AD0FF, 0x6FB7FF, 0x9FE0FF, 12, 100, 1, 1.2, 1.1, { "SK_CH10_A", "SK_CH10_S", "SK_CH10_U" }, { level = 25, hpAbove = .4 }, "เสียพลังชีวิต 2% ต่อวินาที", { id = "ST_SLOW", mult = 1 }, "raise", "FX_RIPPLE", "SN_WATER")
f("FM_GORK", "เลือดขึ้นหน้า", "CH11", "Power Up", "OF_CH11_A", 0xFF3A1A, 0xC8452E, 0xFF6A3A, 12, 80, 1.3, .85, 1.05, { "SK_CH11_A", "SK_CH11_S", "SK_CH11_U" }, { hpBelow = .6, level = 15 }, "ป้องกันลดลง 15%", { id = "ST_WEAK", mult = 1 }, "slam", "FX_ROCK", "SN_ROCK")
f("FM_SERENA", "บทที่ห้ามอ่าน", "CH12", "Ultimate Form", "OF_CH12_A", 0xFF9AF0, 0xC45CFF, 0xFFC0FF, 12, 110, 1.35, .9, 1, { "SK_CH12_A", "SK_CH12_S", "SK_CH12_U" }, { level = 25 }, "ขยับช้าขณะร่าย", { id = "ST_SILENCE", mult = 1 }, "raise", "FX_RUNE", "SN_RUNE")
f("FM_RIVAL", "ยกสุดท้าย", "BG05", "Super Mode", "OF_BG05_A", 0xFF6A3A, 0xFF7A1F, 0xD83A2A, 10, 90, 1.35, 1, 1.1, { "SK_BG05_A" }, { hpBelow = .35, level = 15 }, "หลังหมดเวลาหมดแรง", { id = "ST_WEAK", mult = 1 }, "bash", "FX_EMBER", "SN_FIRE")
-- ของที่ปรากฏเฉพาะตอนแปลงร่าง ติดกับหัว ไม่ใช่การเปลี่ยนหน้า
F.FM_SENDER.mask = {
	p("box", .62, .05, .44, 0, -.50, .38, "gold", 0xE8B84A), p("box", .20, .05, .38, .37, -.47, .40, "gold", 0xD9A437, 0, 0, .35), p("box", .20, .05, .38, -.37, -.47, .40, "gold", 0xD9A437, 0, 0, -.35),
	p("wedge", .34, .05, .16, 0, -.50, .10, "gold", 0xD9A437, pi), p("box", .22, .03, .05, .19, -.53, .46, "glow", 0xFFFFFF, 0, .25), p("box", .22, .03, .05, -.19, -.53, .46, "glow", 0xFFFFFF, 0, -.25),
	p("box", .03, .03, .30, .05, -.53, .26, "glow", 0xC45CFF, 0, .3), p("box", .10, .05, .22, 0, -.50, .68, "gold", 0xFFD54A), p("box", .07, .05, .16, .18, -.50, .64, "gold", 0xFFD54A, 0, .3), p("box", .07, .05, .16, -.18, -.50, .64, "gold", 0xFFD54A, 0, -.3),
}
return F
