--!strict
-- กติกาการเติบโต ทุกเพดานอยู่ที่นี่ โบนัสรวมไม่มีทางเกิน Cap
local P = {
	MaxLevel = 60, -- หนึ่งเลเวลต่อหนึ่งตอน
	StatPerLevel = .02,
	SkillMax = 5, SkillPerLevel = .06, SkillPointEvery = 1,
	MasteryMax = 10, MasteryPerLevel = .01,
	GearMax = 5, GearPerLevel = .02,
	Cap = { atk = .30, hp = .30, focus = .30, speed = .20, luck = .20, def = 18, bag = 60 },
	Rarity = { "ธรรมดา", "ดี", "หายาก", "มหากาพย์", "ตำนาน" },
	RarityColor = { 0xB8C0CC, 0x6BCB4A, 0x3FA7FF, 0xC45CFF, 0xFFB02E },
	GearCost = { { IT_ORE = 3 }, { IT_ORE = 6 }, { IT_ORE = 10, IT_CLOTH = 5 }, { IT_ORE = 15, IT_CORE_FIRE = 1 }, { IT_ORE = 20, IT_CORE_VOID = 1 } },
	Achievements = {
		AC_FIRST = { name = "ก้าวแรกจากศูนย์", stat = "kills", need = 1, reward = { IT_BREAD = 2 } },
		AC_PARRY = { name = "ใจนิ่ง", stat = "parries", need = 25, reward = { IT_ORE = 10 } },
		AC_BREAD = { name = "ไม่มีใครอด", stat = "helped", need = 10, reward = { IT_FLOUR = 20 } },
		AC_STARS = { name = "นักพับดาว", stat = "stars", need = 50, reward = { WP_29 = 1 } },
		AC_BOSS = { name = "ขีดชื่อออก", stat = "bosses", need = 4, reward = { IT_CORE_VOID = 2 } },
		AC_NOHIT = { name = "หนึ่งวินาทีของคนอื่น", stat = "flawless", need = 1, reward = { EQ_MASK_01 = 1 } },
	},
	Unlocks = { [1] = "ตีเบา ตีหนัก บล็อก", [2] = "สกิลแรก", [5] = "สกิลอาวุธ", [8] = "ปัดป้องสวนกลับ", [10] = "สนามประลอง", [12] = "สกิลเฉพาะตัว", [15] = "ร่างเสริมพลัง", [20] = "ท่าไม้ตาย", [25] = "ร่างแปลงขั้นสูง" },
}
function P.need(level: number): number -- ค่าประสบการณ์ไปเลเวลถัดไป
	return math.floor(60 + 28 * (level - 1) ^ 1.45)
end
return P
