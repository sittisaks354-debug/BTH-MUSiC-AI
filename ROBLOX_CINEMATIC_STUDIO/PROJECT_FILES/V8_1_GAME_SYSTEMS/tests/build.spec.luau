-- ประกอบโมเดลจริงด้วย CFrame เชิงตัวเลข ตรวจว่าอยู่ในมือ หันถูกทาง และเปลี่ยนของแล้วไม่ซ้อน
return function(t)
	local R, S, I = t.sys("Registry"), t.sys("Session"), t.sys("Inventory")
	local mt = {}
	local function cf(m, p) return setmetatable({ m = m, p = p }, mt) end
	local function mul(a, b) local r = {}; for i = 1, 3 do r[i] = {}; for j = 1, 3 do r[i][j] = a[i][1] * b[1][j] + a[i][2] * b[2][j] + a[i][3] * b[3][j] end end; return r end
	local function ap(m, v) return { m[1][1] * v[1] + m[1][2] * v[2] + m[1][3] * v[3], m[2][1] * v[1] + m[2][2] * v[2] + m[2][3] * v[3], m[3][1] * v[1] + m[3][2] * v[2] + m[3][3] * v[3] } end
	mt.__mul = function(a, b) local q = ap(a.m, b.p); return cf(mul(a.m, b.m), { q[1] + a.p[1], q[2] + a.p[2], q[3] + a.p[3] }) end
	local sin, cos = math.sin, math.cos
	local CF = { new = function(x, y, z) return cf({ { 1, 0, 0 }, { 0, 1, 0 }, { 0, 0, 1 } }, { x, y, z }) end, Angles = function(a, b, c)
		local X, Y, Z = { { 1, 0, 0 }, { 0, cos(a), -sin(a) }, { 0, sin(a), cos(a) } }, { { cos(b), 0, sin(b) }, { 0, 1, 0 }, { -sin(b), 0, cos(b) } }, { { cos(c), -sin(c), 0 }, { sin(c), cos(c), 0 }, { 0, 0, 1 } }
		return cf(mul(mul(X, Y), Z), { 0, 0, 0 }) end }
	local function inst(c) local o = { ClassName = c, kids = {} }; function o.Destroy(s) s.gone = true; if s.Parent then s.Parent.kids[s.Name] = nil end end; return setmetatable({}, { __index = o, __newindex = function(s, k, v) if k == "Parent" and v.kids then if o.ClassName == "Folder" then v.kids[o.Name] = s else table.insert(v.kids, s) end end; o[k] = v end }) end
	local Enum = setmetatable({}, { __index = function() return setmetatable({}, { __index = function(_, b) return b end }) end })
	local B = t.fresh("Build", { Instance = { new = inst }, CFrame = CF, Vector3 = { new = function(x, y, z) assert(x > 0 and y > 0 and z > 0, "ขนาดชิ้นส่วนผิด"); return { x, y, z } end }, Color3 = { fromRGB = function(r, g, b) return { r, g, b } end }, Enum = Enum })
	local limbs = {}; for _, l in B.Joint do for _, n in l do limbs[n] = { Name = n } end end
	local function char() local c = { kids = {} }; function c.FindFirstChild(s, n) return n == "V81Gear" and s.kids.V81Gear or limbs[n] end; return c end
	-- ทุกอาวุธ: ต้องมีชิ้นส่วนอยู่ในกำมือ
	local bad, mx = "", 0
	for id, w in R.Weapons do for _, g in R.Animations.grip(R.Styles.List[w.style]) do
		local m = B.attach(limbs.RightHand, w.model, g, id); local near = 99
		for _, o in m.kids do local p; for _, k in o.kids do if k.ClassName == "Weld" then p = k.C0.p; assert(k.Part1 == o and k.Part0) end end; near = math.min(near, math.sqrt(p[1] ^ 2 + p[2] ^ 2 + p[3] ^ 2)) end
		if #m.kids ~= #w.model or (near > .6 and R.Styles.List[w.style].hold ~= "float") then bad ..= id .. string.format("=%.2f ", near) end; mx = math.max(mx, #m.kids)
	end end; t.check("อาวุธทุกชิ้นประกอบครบและอยู่ในมือ", bad == "", bad)
	-- ทิศ: ใบดาบต้องชี้ไปข้างหน้าเมื่อแขนห้อย (Roblox หน้า = -z)
	local g = R.Animations.Grips.R[1]; local tip = B.cframe(g.pos, g.rot) * B.cframe({ 0, 0, 1 }, { 0, 0, 0 }); t.check("ปลายดาบชี้ไปข้างหน้า", tip.p[3] < -1 and math.abs(tip.p[1]) < .01, string.format("%.2f %.2f %.2f", tip.p[1], tip.p[2], tip.p[3]))
	local r = B.cframe({ -1, 0, 0 }, { 0, 0, 0 }).p; t.check("ขวามือตัวละครเป็น +x ใน Roblox", r[1] > 1)
	-- สวม/ถอด/สลับ ไม่ซ้อน
	local s, c = S.new("CH02"), char(); local n1 = B.dress(c, s.inv); local n2 = B.dress(c, s.inv); t.check("เรียกซ้ำไม่ได้ของซ้อน", n1 == n2 and #c.kids.V81Gear.kids >= 1, n1 .. " ชิ้น")
	bad = ""; for id, e in R.Equipment do if not B.Joint[e.joint] then bad ..= id .. e.joint .. " " end end; t.check("อุปกรณ์ทุกชิ้นมีข้อต่อปลายทาง", bad == "", bad)
	for who, ch in R.Characters do local x = S.new(who); for _, e in ch.gear do I.grant(x.inv, e, { [e] = 1 }) end; for uid in x.inv.items do I.equip(x.inv, uid) end; local k = B.dress(char(), x.inv); mx = math.max(mx, k) end; t.check("ชิ้นส่วนต่อผู้เล่นไม่เกิน 80", mx <= 80, mx)
	local a, b = B.dress(char(), S.new("CH05").inv), B.dress(char(), S.new("CH05").inv, "FM_SENDER"); t.check("หน้ากากทองขึ้นเฉพาะตอนแปลงร่าง", b - a == #R.Forms.FM_SENDER.mask, a .. " -> " .. b)
	-- ชิ้นส่วนต้องต่อกัน ไม่มีด้ามหลุดหรือชิ้นลอย (กรอบชนกันในระยะ .012) ยกเว้นของที่ตั้งใจให้แยก
	local SPLIT = { WP_12 = "มือคั่นกลาง", WP_24 = "ป้ายลอยด้วยเวท", EQ_EAR_01 = "สองข้าง" }
	local function loose(parts): number
		local box, comp = {}, {}
		for i, q in parts do
			local c, z = {}, {}; for k = 1, 3 do c[k] = cos(q[4][k] or 0); z[k] = sin(q[4][k] or 0) end
			local M = mul(mul({ { c[3], -z[3], 0 }, { z[3], c[3], 0 }, { 0, 0, 1 } }, { { c[2], 0, z[2] }, { 0, 1, 0 }, { -z[2], 0, c[2] } }), { { 1, 0, 0 }, { 0, c[1], -z[1] }, { 0, z[1], c[1] } })
			local lo, hi = {}, {}; for k = 1, 3 do local h = 0; for j = 1, 3 do h += math.abs(M[k][j]) * q[2][j] / 2 end; lo[k] = q[3][k] - h; hi[k] = q[3][k] + h end
			box[i] = { lo, hi }; comp[i] = i
		end
		for i in box do for j = 1, i - 1 do
			local hit = true; for k = 1, 3 do if box[i][1][k] > box[j][2][k] + .012 or box[j][1][k] > box[i][2][k] + .012 then hit = false end end
			if hit and comp[i] ~= comp[j] then local x, y = comp[i], comp[j]; for q in comp do if comp[q] == x then comp[q] = y end end end
		end end
		local seen, n = {}, 0; for _, x in comp do if not seen[x] then seen[x] = true; n += 1 end end; return n
	end
	bad = ""; for _, L in { R.Weapons, R.Equipment } do for id, w in L do if not SPLIT[id] and loose(w.model) > 1 then bad ..= id .. " " end end end
	t.check("ไม่มีชิ้นส่วนหลุดลอย", bad == "" and loose(R.Equipment.EQ_EAR_01.model) == 2, bad)
end
