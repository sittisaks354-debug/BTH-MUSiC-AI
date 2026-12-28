--!strict
-- ทุกสายใช้แต้มค่าพลังรวมเท่ากัน: hp/10 + atk*4 + def + speed + stamina/5 + focus/5 = 110
local function c(name, role, pro, con, hp, atk, def, speed, stamina, focus, weapons, outfit, skill, anim)
	return { name = name, role = role, pro = pro, con = con, stats = { hp = hp, atk = atk, def = def, speed = speed, stamina = stamina, focus = focus }, weapons = weapons, outfit = outfit, skill = skill, anim = anim }
end
return {
	CL_WARRIOR = c("นักรบ", "แนวหน้า ทำดาเมจสม่ำเสมอ", "สมดุลทุกด้าน", "ไม่มีระยะไกล", 160, 10, 20, 14, 100, 0, { "sword", "holy", "katana", "axe", "hammer", "spear", "beam" }, "เกราะหรือหนัง", "SK_CL_WARRIOR", "ก้าวหนัก ไหล่นำ"),
	CL_ASSASSIN = c("นักลอบ", "เข้าเร็ว ออกเร็ว", "ความเร็วและจังหวะสวน", "ตัวบาง", 120, 11, 12, 20, 110, 0, { "edge", "dual", "dagger", "scythe", "thrown" }, "ผ้าเบาและผ้าคลุม", "SK_CL_ASSASSIN", "ก้าวเบา ตัวต่ำ"),
	CL_MAGE = c("จอมเวท", "คุมพื้นที่จากระยะไกล", "ท่าวงกว้าง", "ถูกประชิดแล้วลำบาก", 110, 11, 9, 12, 80, 90, { "staff", "wand" }, "ชุดยาวและหมวก", "SK_CL_MAGE", "ยืนนิ่ง มือนำ"),
	CL_GUARDIAN = c("ผู้พิทักษ์", "รับแทนทีม", "ป้องกันสูงสุด", "เคลื่อนที่ช้า", 220, 8, 26, 10, 90, 10, { "shield", "hammer", "spear" }, "เกราะหนัก", "SK_CL_GUARDIAN", "ฐานกว้าง สะโพกส่าย"),
	CL_ARCHER = c("นักยิง", "โจมตีจากระยะ", "ระยะไกลที่สุด", "ป้องกันต่ำ", 120, 11, 11, 17, 90, 40, { "bow", "crossbow", "gun", "thrown" }, "ชุดคล่องตัว", "SK_CL_ARCHER", "ถอยยิง ปลายเท้านำ"),
	CL_SUPPORT = c("ผู้ช่วย", "เสริมพลังและแบ่งของ", "ทำให้ทีมเก่งขึ้น", "สู้คนเดียวช้า", 160, 8, 17, 15, 100, 50, { "ladle", "drone", "roller", "wand" }, "ชุดประจำวัน", "SK_CL_SUPPORT", "เด้งและขยับมือเยอะ"),
	CL_HEALER = c("ผู้รักษา", "ฟื้นพลังและล้างสถานะ", "ทีมอยู่ได้นาน", "ดาเมจต่ำ", 150, 7, 16, 13, 80, 110, { "mace", "wand", "staff" }, "ชุดนักบวช", "SK_CL_HEALER", "ก้าวสั้น มืออยู่หน้าอก"),
	CL_SUMMONER = c("ผู้เรียก", "ให้ตัวช่วยสู้แทน", "โจมตีสองทาง", "ตัวช่วยต้องใช้เวลา", 130, 9, 14, 13, 80, 90, { "scythe", "drone", "bow" }, "ชุดคลุม", "SK_CL_SUMMONER", "ลอยช้า แขนนิ่ง"),
	CL_ELEMENTALIST = c("ผู้ใช้ธาตุ", "ติดสถานะให้ศัตรู", "ได้เปรียบเมื่อเลือกธาตุถูก", "แพ้ธาตุตรงข้าม", 125, 10, 12, 15.5, 80, 70, { "orb", "wand", "axe", "staff" }, "ชุดนักเรียนเวท", "SK_CL_ELEMENTALIST", "หมุนตัวส่งแรง"),
	CL_HYBRID = c("สายผสม", "ปรับตามสถานการณ์", "ทำได้ทุกอย่างพอใช้", "ไม่เก่งที่สุดสักด้าน", 145, 10, 19.5, 16, 100, 0, { "edge", "wood", "parcel", "fist", "gauntlet", "sword" }, "ชุดใดก็ได้", "SK_CL_HYBRID", "ตามตัวละคร"),
}
