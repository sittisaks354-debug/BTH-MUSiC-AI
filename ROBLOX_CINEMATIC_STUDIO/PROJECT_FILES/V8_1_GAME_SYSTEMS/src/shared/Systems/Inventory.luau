--!strict
-- ของที่ไม่ซ้อน (อาวุธ อุปกรณ์ ชุด) มี uid ของตัวเอง  ทุกการให้ของมีรหัสธุรกรรม ส่งซ้ำกี่ครั้งก็ได้ของครั้งเดียว
local R = require(script.Parent.Registry)
local I = {}
local VERSION = 1
function I.new(who: string): any
	return { version = VERSION, who = who, nextUid = 1, stacks = {}, items = {}, equip = {}, outfit = nil, seenTx = {}, txOrder = {}, base = 40 }
end
local function stackable(id) local _, c = R.item(id); return c == "material" or c == "special" or c == "quest" or c == "collect" end
function I.capacity(v): number
	local n = v.base
	for _, uid in v.equip do local it = v.items[tostring(uid)]; local d = it and R.item(it.id); if d and d.stats then n += d.stats.bag or 0 end end
	return math.min(n, v.base + R.Progression.Cap.bag)
end
function I.used(v): number
	local n = 0
	for id, c in v.stacks do n += math.ceil(c / R.Items[id].maxStack) end
	for _, it in v.items do if string.sub(it.id, 1, 3) ~= "OF_" then n += 1 end end -- ชุดอยู่ในตู้ ไม่กินช่อง
	return n
end
function I.count(v, id): number
	if stackable(id) then return v.stacks[id] or 0 end
	local n = 0; for _, it in v.items do if it.id == id then n += 1 end end
	return n
end
-- ให้ของทั้งก้อนหรือไม่ให้เลย  คืน ok, เหตุผล
function I.grant(v, tx: string, list: { [string]: number }): (boolean, string?)
	if v.seenTx[tx] then return true, "ทำไปแล้ว" end
	local slots = 0
	for id, n in list do
		if not R.item(id) then return false, "ไม่รู้จัก " .. id end
		if type(n) ~= "number" or n < 1 or n % 1 ~= 0 or n > 999 then return false, "จำนวนไม่ถูกต้อง" end
		if stackable(id) then
			local m, have = R.Items[id].maxStack, v.stacks[id] or 0
			if R.Items[id].cat == "quest" and have + n > m then return false, "มีของภารกิจชิ้นนี้แล้ว" end
			slots += math.ceil((have + n) / m) - math.ceil(have / m)
		elseif string.sub(id, 1, 3) ~= "OF_" then slots += n end
	end
	if I.used(v) + slots > I.capacity(v) then return false, "กระเป๋าเต็ม" end
	for id, n in list do
		if stackable(id) then v.stacks[id] = (v.stacks[id] or 0) + n
		else for _ = 1, n do v.items[tostring(v.nextUid)] = { id = id, plus = 0 }; v.nextUid += 1 end end
	end
	v.seenTx[tx] = true; table.insert(v.txOrder, tx)
	if #v.txOrder > 200 then v.seenTx[table.remove(v.txOrder, 1) :: string] = nil end
	return true
end
function I.take(v, list: { [string]: number }): (boolean, string?)
	for id, n in list do
		if type(n) ~= "number" or n < 1 or n % 1 ~= 0 then return false, "จำนวนไม่ถูกต้อง" end
		if not stackable(id) then return false, "ใช้ discard กับของที่มี uid" end
		if (v.stacks[id] or 0) < n then return false, "ของไม่พอ " .. id end
	end
	for id, n in list do local left = v.stacks[id] - n; v.stacks[id] = left > 0 and left or nil end
	return true
end
function I.discard(v, uid): (boolean, string?)
	local key = tostring(uid)
	if not v.items[key] then return false, "ไม่มีของชิ้นนี้" end
	for _, u in v.equip do if tostring(u) == key then return false, "ถอดก่อนทิ้ง" end end
	if v.outfit == tonumber(uid) then return false, "ถอดก่อนทิ้ง" end
	v.items[key] = nil
	return true
end
-- ตรวจความเข้ากันได้ คืนช่องที่จะใส่
function I.compatible(v, uid): (string?, string?)
	local it = v.items[tostring(uid)]
	if not it then return nil, "ไม่มีของชิ้นนี้" end
	local d, kind = R.item(it.id)
	local c = R.Characters[v.who]
	if kind == "weapon" then
		if d.owner == "CH05" and v.who ~= "CH05" then return nil, "อาวุธของบอสเท่านั้น" end
		if not table.find(R.Classes[c.class].weapons, d.style) then return nil, "สาย" .. R.Classes[c.class].name .. "ใช้ไม่ได้" end
		return "weapon"
	elseif kind == "equipment" then
		local cover = R.Outfits[(v.outfit and v.items[tostring(v.outfit)] or { id = c.outfit }).id]
		for _, b in d.blocks do
			if v.equip[b] then return nil, "ชนกับ" .. R.item(v.items[tostring(v.equip[b])].id).name end
			if table.find(cover.accessories, b) then return nil, "ชนกับชุดที่ใส่อยู่" end
		end
		for slot, u in v.equip do local o = R.item(v.items[tostring(u)].id); if o.blocks and slot ~= d.slot and table.find(o.blocks, d.slot) then return nil, "ชนกับ" .. o.name end end
		if d.slot == "head" and (table.find(cover.accessories, "hat") or table.find(cover.accessories, "hood") or table.find(cover.accessories, "crown") or table.find(cover.accessories, "veil") or table.find(cover.accessories, "horns")) then return nil, "หัวมีของอยู่แล้ว" end
		if (d.slot == "back" or d.slot == "cloak") and (table.find(cover.accessories, "cape") or table.find(cover.accessories, "cloak") or table.find(cover.accessories, "backpack")) then return nil, "หลังมีของอยู่แล้ว" end
		return d.slot
	elseif kind == "outfit" then
		if d.who ~= v.who then return nil, "ชุดของ" .. R.Characters[d.who].name end
		return "outfit"
	end
	return nil, "สวมใส่ไม่ได้"
end
function I.equip(v, uid): (boolean, string?)
	local slot, why = I.compatible(v, uid)
	if not slot then return false, why end
	if slot == "outfit" then v.outfit = tonumber(uid) else v.equip[slot] = tonumber(uid) end
	return true
end
function I.unequip(v, slot: string): (boolean, string?)
	if slot == "outfit" then v.outfit = nil; return true end
	if not v.equip[slot] then return false, "ช่องว่างอยู่แล้ว" end
	local old = v.equip[slot]; v.equip[slot] = nil
	if I.used(v) > I.capacity(v) then v.equip[slot] = old; return false, "เอาของออกก่อนถอดกระเป๋า" end
	return true
end
function I.upgrade(v, uid): (boolean, string?)
	local it = v.items[tostring(uid)]
	if not it or string.sub(it.id, 1, 3) == "OF_" then return false, "ตีบวกไม่ได้" end
	local cost = R.Progression.GearCost[it.plus + 1]
	if not cost then return false, "เต็มขั้นแล้ว" end
	local ok, why = I.take(v, cost)
	if ok then it.plus += 1 end
	return ok, why
end
function I.find(v, query: string?, cat: string?, sortBy: string?): { any }
	local out, q = {}, query and string.lower(query) or ""
	local function add(id, n, uid, plus)
		local d, c = R.item(id)
		if (not cat or c == cat) and (q == "" or string.find(string.lower(d.name .. " " .. id), q, 1, true)) then table.insert(out, { id = id, name = d.name, count = n, uid = uid, plus = plus, cat = c, rarity = d.rarity or 1 }) end
	end
	for id, n in v.stacks do add(id, n) end
	for uid, it in v.items do add(it.id, 1, tonumber(uid), it.plus) end
	table.sort(out, function(a, b)
		if sortBy ~= "name" and a.rarity ~= b.rarity then return a.rarity > b.rarity end
		if a.name ~= b.name then return a.name < b.name end
		return (a.uid or 0) < (b.uid or 0)
	end)
	return out
end
-- ตรวจและซ่อมข้อมูลที่โหลดมา ไม่ทิ้งของเงียบๆ: คืนรายการที่ผิด
function I.audit(v): { string }
	local bad = {}
	for id, n in v.stacks do if not R.Items[id] or n < 1 or n % 1 ~= 0 then table.insert(bad, "กอง " .. id) end end
	for uid, it in v.items do if not R.item(it.id) or tonumber(uid) >= v.nextUid then table.insert(bad, "ชิ้น " .. uid) end end
	local used = {}
	for slot, uid in v.equip do if not v.items[tostring(uid)] or used[uid] then table.insert(bad, "ช่อง " .. slot) end; used[uid] = true end
	return bad
end
return I
