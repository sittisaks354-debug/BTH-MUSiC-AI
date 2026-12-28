--!strict
-- เปลี่ยนชุดตามเหตุผลในเรื่องเท่านั้น และตัวตนต้องไม่เปลี่ยน
local R = require(script.Parent.Registry)
local L = {}
local ALLOWED = { top = true, legs = true, shoes = true, hands = true, acc = true, cape = true }
local IDENTITY = { "face", "hair", "horns", "build", "gait" }
local function deep(v: any): any
	if type(v) ~= "table" then return v end
	local r = {}; for k, x in pairs(v) do r[k] = deep(x) end; return r
end
local function encode(v: any): string
	if type(v) ~= "table" then return tostring(v) end
	local keys = {}; for k in pairs(v) do table.insert(keys, k) end
	table.sort(keys, function(a, b) return tostring(a) < tostring(b) end)
	local o = {}; for _, k in keys do table.insert(o, tostring(k) .. "=" .. encode(v[k])) end
	return "{" .. table.concat(o, ",") .. "}"
end
function L.identity(dna: any): string
	local p = {}; for _, k in IDENTITY do table.insert(p, k .. ":" .. encode(dna[k])) end
	return table.concat(p, "|")
end
function L.apply(who: string, outfit: string): any
	local base, o = R.Characters[who].dna, R.Outfits[outfit]
	assert(o.who == who, "ชุดนี้ไม่ใช่ของ " .. who)
	local d = deep(base)
	for k, v in (o.look or {}) :: any do assert(ALLOWED[k], "ชุดห้ามแก้ " .. k); d[k] = deep(v) end
	assert(L.identity(d) == L.identity(base), "ตัวตนเปลี่ยน")
	return d
end
function L.form(who: string, form: string): any -- ร่างแปลง: ตา ออร่า ปลายผม เท่านั้น
	local f, base = R.Forms[form], R.Characters[who].dna
	assert(f.who == who, "ร่างนี้ไม่ใช่ของ " .. who)
	local d = L.apply(who, f.outfit)
	d.face.iris[2] = f.eyes; if d.hair then d.hair.tip = f.hairTip end; d.aura = f.aura
	assert(encode(d.build) == encode(base.build) and encode(d.gait) == encode(base.gait) and (not base.hair or d.hair.style == base.hair.style), "ตัวตนเปลี่ยน")
	return d
end
-- ฉากต่อฉาก: เปลี่ยนชุดได้เมื่อมีเหตุผลหรือข้ามตอน
function L.scenes(list: { any }): { string }
	local last, bad = {}, {}
	for i, s in list do
		local p = last[s.who]
		if p and p.outfit ~= s.outfit and p.episode == s.episode and not s.reason then table.insert(bad, `ฉาก {i} {s.who} เปลี่ยนชุดโดยไม่มีเหตุผล`) end
		if not R.Outfits[s.outfit] or R.Outfits[s.outfit].who ~= s.who then table.insert(bad, `ฉาก {i} ชุดผิดคน`) end
		last[s.who] = s
	end
	return bad
end
return L
