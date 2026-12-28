--!strict
local function q(name, kind, ep, giver, steps, reward, xp, need) return { name = name, kind = kind, episode = ep, giver = giver, steps = steps, reward = reward, xp = xp, need = need } end
local function s(verb, target, n, text) return { verb = verb, target = target, count = n, text = text } end
return {
	List = {
		QS_MAIN_01 = q("โลกใหม่", "Main", 2, "BG06", { s("talk", "BG06", 1, "วัดเลเวลที่กิลด์"), s("reach", "WD_ALLEY", 1, "ช่วยเด็กจากเกวียน") }, { WP_24 = 1 }, 80),
		QS_MAIN_02 = q("ก้นเหว", "Main", 6, nil, { s("defeat", "EN_LOST", 5, "รอดจากฝูงกระดูก"), s("defeat", "BS_WARDEN", 1, "ล้มผู้เฝ้าก้นเหว") }, { WP_02 = 1 }, 260, "QS_MAIN_01"),
		QS_MAIN_03 = q("ขึ้นสู่แสง", "Main", 11, nil, { s("reach", "WD_GATE", 1, "ปีนออกจากเหว"), s("collect", "IT_STAR", 1, "วางดอกไม้หน้ารูปปั้นตัวเอง") }, { EQ_MASK_01 = 1 }, 200, "QS_MAIN_02"),
		QS_BOSS_GORK = q("โล่ที่ไม่มีวันแตก", "Boss Encounter", 17, "CH09", { s("collect", "IT_LEDGER", 1, "หาบัญชีหนี้ปลอม"), s("defeat", "BS_GORK", 1, "ทำโล่ให้ร้าว") }, { WP_05 = 1 }, 400, "QS_MAIN_03"),
		QS_BOSS_SERENA = q("พายุพันบท", "Boss Encounter", 27, "BG02", { s("defeat", "EN_PAGE", 4, "ผ่านองครักษ์กระดาษ"), s("defeat", "BS_SERENA", 1, "พังเครื่องดูดเลเวล") }, { IT_CORE_VOID = 1 }, 600, "QS_BOSS_GORK"),
		QS_BOSS_ALDEN = q("ชื่อสุดท้าย", "Boss Encounter", 49, "CH07", { s("defeat", "BS_ALDEN", 1, "จบเรื่องกับอัลเดน") }, { IT_CORE_VOID = 2 }, 900, "QS_BOSS_SERENA"),
		QS_SIDE_BREAD = q("แป้งหมดร้าน", "Side", 12, "CH09", { s("collect", "IT_FLOUR", 6, "หาแป้งในตลาด"), s("talk", "CH09", 1, "กลับไปที่ร้าน") }, { IT_BREAD = 4 }, 60),
		QS_SIDE_GARDEN = q("ต้นไม้ของยาย", "Side", 31, "BG08", { s("reach", "WD_VILLAGE", 1, "ปลูกต้นไม้สามจุด"), s("talk", "BG08", 1, "กินข้าวกับยาย") }, { WP_20 = 1 }, 90),
		QS_SIDE_ARENA = q("หมัดเดียวพอ", "Side", 25, "BG05", { s("defeat", "EN_GUARD", 6, "ผ่านรอบคัดเลือก"), s("talk", "BG05", 1, "รับคำท้า") }, { WP_12 = 1 }, 140),
		QS_CHAR_IRIS = q("เขาที่หัก", "Character", 23, "CH07", { s("talk", "CH07", 1, "ฟังเรื่องที่เธอไม่เล่า"), s("defeat", "EN_WOLF", 2, "กลับไปแดนเหนือ") }, { WP_03 = 1 }, 220, "QS_MAIN_03"),
		QS_CHAR_MILA = q("ครึ่งก้อน", "Character", 16, "CH09", { s("collect", "IT_BREAD", 2, "ส่งขนมปังให้คนงาน") }, { WP_09 = 1, EQ_NECK_01 = 1 }, 120, "QS_SIDE_BREAD"),
		QS_CHAR_LIVIA = q("จดหมายที่ไม่ได้ส่ง", "Character", 32, "CH10", { s("collect", "IT_LETTER", 1, "หาจดหมายในวิหาร"), s("talk", "CH10", 1, "คืนให้เธอ") }, { WP_08 = 1 }, 260, "QS_BOSS_SERENA"),
		QS_CHAR_KAN = q("ดาบไม้สองเล่ม", "Character", 47, "CH04", { s("reach", "WD_ROOF", 1, "กลับไปบนดาดฟ้า") }, { WP_22 = 1 }, 200, "QS_BOSS_SERENA"),
		QS_CHAR_MALI = q("รสที่จำได้", "Character", 53, "CH03", { s("reach", "WD_HOME", 1, "กลับบ้าน"), s("talk", "CH03", 1, "กินแกงจืด") }, { WP_23 = 1 }, 200, "QS_BOSS_ALDEN"),
		QS_WEAPON_LAVA = q("คมที่ไม่เย็น", "Weapon", 18, "BG07", { s("collect", "IT_CORE_FIRE", 2, "หาแกนไฟ"), s("collect", "IT_ORE", 6, "หาแร่") }, { WP_31 = 1 }, 180, "QS_BOSS_GORK"),
		QS_SKILL_ZERO = q("บทเรียนห้องศูนย์", "Skill", 24, "BG03", { s("defeat", "EN_MOTH", 6, "ฝึกอ่านวงเวท"), s("talk", "BG03", 1, "สอบย่อย") }, { WP_19 = 1 }, 160, "QS_MAIN_03"),
		QS_EXPLORE_STAR = q("ดาวกระดาษทั่วเมือง", "Exploration", 12, nil, { s("collect", "IT_STAR", 10, "เก็บดาวที่ซ่อนอยู่") }, { WP_29 = 1 }, 120),
		QS_EVENT_SONG = q("เพลงก่อนพายุ", "Special Event", 40, "BG09", { s("reach", "WD_SQUARE", 1, "ฟังเพลงตอนค่ำ"), s("defeat", "EN_GOLEM", 2, "กันเวทีจนจบเพลง") }, { WP_16 = 1 }, 180, "QS_MAIN_03"),
		QS_SECRET_ECHO = q("คนก่อนหน้า", "Boss Encounter", 52, nil, { s("defeat", "BS_ECHO", 1, "คุยกับเสียงสะท้อน") }, { IT_TOOTH = 1 }, 900, "QS_BOSS_ALDEN"),
	},
	Places = { WD_ALLEY = "ตรอกตลาด", WD_GATE = "ประตูเมือง", WD_VILLAGE = "หมู่บ้านคนป่วย", WD_ROOF = "ดาดฟ้าโลกเดิม", WD_HOME = "บ้านแม่มะลิ", WD_SQUARE = "ลานกลางเมือง", WD_BAKERY = "ร้านมิล่า", WD_GUILD = "กิลด์", WD_SCHOOL = "สถาบันเวท", WD_ARENA = "สนามประลอง", WD_PIT = "ก้นเหว" },
	-- ตารางชีวิต: ชั่วโมง -> { สถานที่, กิจกรรม } เมืองจึงเปลี่ยนตามเวลา ไม่ใช่ยืนรอผู้เล่น
	Schedule = {
		CH09 = { [5] = { "WD_BAKERY", "นวดแป้ง" }, [8] = { "WD_ALLEY", "ตั้งแผงขนมปัง" }, [18] = { "WD_SQUARE", "แจกขนมปังที่เหลือ" }, [21] = { "WD_BAKERY", "ปิดร้าน" } },
		BG01 = { [6] = { "WD_VILLAGE", "ผ่าฟืน" }, [9] = { "WD_BAKERY", "ซื้อขนมปังแล้วบ่นราคา" }, [17] = { "WD_SQUARE", "เล่าข่าว" } },
		BG02 = { [7] = { "WD_SCHOOL", "ฝึกแสงดวงเล็ก" }, [16] = { "WD_ALLEY", "เลือกลูกอม" }, [20] = { "WD_SCHOOL", "ทำการบ้าน" } },
		BG03 = { [7] = { "WD_SCHOOL", "จดสมการ" }, [16] = { "WD_ALLEY", "รอเพื่อน" }, [20] = { "WD_SCHOOL", "อ่านหนังสือ" } },
		BG04 = { [6] = { "WD_GATE", "เฝ้าประตู" }, [14] = { "WD_ARENA", "ซ้อมดาบ" }, [20] = { "WD_GUILD", "กินข้าว" } },
		BG05 = { [8] = { "WD_ARENA", "ชกกระสอบ" }, [19] = { "WD_GUILD", "ท้างัดข้อ" } },
		BG06 = { [8] = { "WD_GUILD", "ลงทะเบียน" }, [12] = { "WD_BAKERY", "กินมื้อเที่ยง" }, [13] = { "WD_GUILD", "ประทับตรา" }, [18] = { "WD_SQUARE", "เดินกลับบ้าน" } },
		BG07 = { [7] = { "WD_ALLEY", "จัดของ" }, [19] = { "WD_GUILD", "ขายข่าว" } },
		BG08 = { [6] = { "WD_VILLAGE", "รดน้ำต้นไม้" }, [15] = { "WD_SQUARE", "นั่งดูเด็ก" }, [18] = { "WD_VILLAGE", "ก่อไฟ" } },
		BG09 = { [10] = { "WD_SQUARE", "เล่นเพลง" }, [15] = { "WD_ALLEY", "เล่นเพลง" }, [20] = { "WD_GUILD", "เล่านิทาน" } },
	},
}
