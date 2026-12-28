--!strict
-- ประกอบอาวุธและอุปกรณ์จากรายการชิ้นส่วน (ข้อมูลชุดเดียวกับที่ Blender ใช้เรนเดอร์) แล้วเชื่อมเข้าข้อต่อ R15
-- แกนข้อมูล: z ขึ้น -y หน้า ขวามือตัวละคร = -x   ->   Roblox: y ขึ้น -z หน้า ขวา = +x
local R = require(script.Parent.Registry)
local B = {}
B.Scale = 1.15 -- ขนาดเทียบกับ R15 มาตรฐาน ต้องจูนใน Studio
B.Joint = { head = { "Head" }, neck = { "UpperTorso" }, chest = { "UpperTorso" }, hips = { "LowerTorso" }, wr = { "RightHand", "LeftHand" }, ft = { "RightFoot", "LeftFoot" }, sh = { "RightUpperArm", "LeftUpperArm" }, el = { "LeftLowerArm" }, wrL = { "LeftHand" }, wrR = { "RightHand" } }
local MATERIAL = { metal = "Metal", gold = "Metal", wood = "Wood", leather = "Leather", cloth = "Fabric", glow = "Neon", gem = "Glass", stone = "Slate" }
function B.cframe(pos, rot): any
	local s = B.Scale
	return CFrame.new(-pos[1] * s, pos[3] * s, pos[2] * s) * CFrame.Angles(0, rot[3] or 0, 0) * CFrame.Angles(0, 0, rot[2] or 0) * CFrame.Angles(-(rot[1] or 0), 0, 0)
end
local function part(p, name: string): any
	local s, sz = B.Scale, p[2]
	local o: any = Instance.new(p[1] == "wedge" and "WedgePart" or "Part")
	o.Name = name; o.Size = p[1] == "cyl" and Vector3.new(sz[3] * s, sz[1] * s, sz[1] * s) or Vector3.new(sz[1] * s, sz[3] * s, sz[2] * s)
	o.Material = (Enum.Material :: any)[MATERIAL[p[5]] or "SmoothPlastic"]
	o.Color = Color3.fromRGB(bit32.rshift(p[6], 16) % 256, bit32.rshift(p[6], 8) % 256, p[6] % 256)
	o.Anchored = false; o.CanCollide = false; o.CanTouch = false; o.CanQuery = false; o.Massless = true; o.CastShadow = false
	if p[1] == "cyl" then o.Shape = Enum.PartType.Cylinder elseif p[1] == "ball" then local m: any = Instance.new("SpecialMesh"); m.MeshType = Enum.MeshType.Sphere; m.Parent = o end
	return o
end
-- เชื่อมทั้งชิ้นเข้ากับส่วนของตัวละครที่จุดจับ
function B.attach(limb, parts, grip, name: string): any
	local g: any = Instance.new("Model"); g.Name = name
	local base = B.cframe(grip.pos, grip.rot)
	for i, p in parts do
		local o = part(p, name .. i)
		local w: any = Instance.new("Weld"); w.Part0 = limb; w.Part1 = o
		w.C0 = base * B.cframe(p[3], p[4]) * (p[1] == "cyl" and CFrame.Angles(0, 0, math.pi / 2) or CFrame.Angles(0, 0, 0))
		w.Parent = o; o.Parent = g
	end
	return g
end
local ZERO = { pos = { 0, 0, 0 }, rot = { 0, 0, 0 } }
-- ถอดของเก่าทั้งหมดก่อนใส่ใหม่ เรียกซ้ำกี่ครั้งก็ได้ของชุดเดียว
function B.dress(char, inv, form: string?): number
	local old = char:FindFirstChild("V81Gear"); if old then old:Destroy() end
	local f: any = Instance.new("Folder"); f.Name = "V81Gear"
	local n = 0
	for slot, uid in inv.equip do
		local it = inv.items[tostring(uid)]
		if slot == "weapon" then
			local w = R.Weapons[it.id]
			for _, g in R.Animations.grip(R.Styles.List[w.style]) do local limb = char:FindFirstChild(g.hand == "R" and "RightHand" or "LeftHand"); if limb then B.attach(limb, w.model, g, it.id).Parent = f; n += #w.model end end
		else
			local e = R.Equipment[it.id]
			for _, j in B.Joint[e.joint] do local limb = char:FindFirstChild(j); if limb then B.attach(limb, e.model, ZERO, it.id).Parent = f; n += #e.model end end
		end
	end
	local fm = form and R.Forms[form]
	if fm and fm.mask then local h = char:FindFirstChild("Head"); if h then B.attach(h, fm.mask, ZERO, form :: string).Parent = f; n += #fm.mask end end
	f.Parent = char
	return n
end
return B
