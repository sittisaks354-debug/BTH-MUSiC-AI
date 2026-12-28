--!strict
-- อาวุธ ชุด อุปกรณ์ อยู่ในไฟล์ของตัวเอง ที่นี่มีเฉพาะของที่ซ้อนกันได้
local function i(name, cat, stack, rarity, desc, use) return { name = name, cat = cat, maxStack = stack, rarity = rarity, desc = desc, use = use } end
return {
	IT_ORE = i("แร่เหมืองเก่า", "material", 99, 1, "ใช้ตีบวกอาวุธ"),
	IT_WIRE = i("สายทองแดง", "material", 99, 1, "ใช้ทำอุปกรณ์เทคโนโลยี"),
	IT_CLOTH = i("ผ้าทอ", "material", 99, 1, "ใช้ตีบวกอุปกรณ์"),
	IT_FLOUR = i("แป้งสาลี", "material", 99, 1, "ใช้อบขนมปัง"),
	IT_CORE_FIRE = i("แกนไฟ", "material", 20, 3, "หัวใจของอาวุธลาวา"),
	IT_CORE_VOID = i("เศษความว่าง", "material", 20, 4, "ใช้ตีบวกขั้นสุดท้าย"),
	IT_BREAD = i("ขนมปังครึ่งก้อน", "special", 10, 2, "ฟื้นพลังชีวิต 25%", { heal = .25, cooldown = 12 }),
	IT_TEA = i("ชาเย็นค้างคืน", "special", 10, 1, "ฟื้นแรง 50", { stamina = 50, cooldown = 10 }),
	IT_HERB = i("ยาหญ้าขม", "special", 10, 2, "ล้างสถานะร้ายหนึ่งอย่าง", { cleanse = 1, cooldown = 15 }),
	IT_PARCEL = i("กล่องชิ้นสุดท้าย", "quest", 1, 3, "เบอร์ผู้รับคือเบอร์ของเขาเอง"),
	IT_NOTEBOOK = i("สมุดกันลืม", "quest", 1, 5, "จดชื่อแม่ไว้หน้าแรก"),
	IT_LEDGER = i("บัญชีหนี้ปลอม", "quest", 1, 2, "หลักฐานเอาผิดกอร์ก"),
	IT_LETTER = i("จดหมายของลิเวีย", "quest", 1, 2, "คำขอโทษที่ไม่ได้ส่ง"),
	IT_STONE = i("หินเหรียญกล้าหาญ", "collect", 1, 3, "หินที่ทุกคนเชื่อว่าทำให้หมาป่าสะดุด"),
	IT_STAR = i("ดาวกระดาษ", "collect", 50, 1, "พับจากใบส่งของ มีซ่อนทั่วเมือง"),
	IT_TOOTH = i("ฟันโมจิ", "collect", 1, 4, "หักตอนงับหัวเรนครั้งแรก"),
}
