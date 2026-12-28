--!strict
-- จุดเดียวที่ทุกระบบอ่านข้อมูล และตัวตรวจว่า id ทุกตัวเชื่อมถึงกันจริง
local D = script.Parent.Parent.Data
local R: any = {}
R.Characters, R.Weapons, R.Styles, R.Outfits, R.Equipment = require(D.Characters), require(D.Weapons), require(D.WeaponStyles), require(D.Outfits), require(D.Equipment)
R.Skills, R.Elements, R.Classes, R.Status, R.Forms = require(D.Skills), require(D.Elements), require(D.Classes), require(D.StatusEffects), require(D.Forms)
R.Items, R.Progression, R.Enemies, R.Bosses, R.Quests = require(D.Items), require(D.Progression), require(D.Enemies), require(D.Bosses), require(D.Quests)
R.Animations, R.Effects, R.Audio, R.UI = require(D.Animations), require(D.Effects), require(D.Audio), require(D.UI)
function R.item(id: string): any -- ของทุกชนิดที่อยู่ในกระเป๋าได้
	local t = string.sub(id, 1, 3)
	if t == "WP_" then return R.Weapons[id], "weapon" elseif t == "EQ_" then return R.Equipment[id], "equipment" elseif t == "OF_" then return R.Outfits[id], "outfit" end
	local i = R.Items[id]
	return i, i and i.cat
end
function R.skillsOf(who: string, weapon: string?): { string }
	local o, c = {}, R.Characters[who]
	for id, s in R.Skills.List do
		if s.owner == who or s.owner == c.class or (weapon and s.owner == weapon) then table.insert(o, id) end
	end
	table.sort(o)
	return o
end
function R.validate(): { string }
	local bad, seen = {}, {}
	local function need(ok, msg) if not ok then table.insert(bad, msg) end end
	for _, t in { R.Characters, R.Weapons, R.Outfits, R.Equipment, R.Skills.List, R.Elements.List, R.Classes, R.Status, R.Forms, R.Items, R.Enemies, R.Bosses, R.Quests.List, R.Effects, R.Audio } do
		for id in t do need(not seen[id], "id ซ้ำ " .. id); seen[id] = true end
	end
	local M = R.Animations.Moves
	for id, c in R.Characters do
		need(R.Classes[c.class], id .. " class"); need(R.Weapons[c.weapon], id .. " weapon"); need(R.Outfits[c.outfit], id .. " outfit"); need(not c.element or R.Elements.List[c.element], id .. " element")
		need(#c.gear > 0, id .. " gear"); for _, g in c.gear do need(R.Equipment[g], id .. " gear " .. g) end
		local n = 0; for _, s in R.Skills.List do if s.owner == id then n += 1 end end; need(n > 0, id .. " ไม่มีสกิล")
		local w = R.Weapons[c.weapon]; need(w and table.find(R.Classes[c.class].weapons, w.style), id .. " ถืออาวุธไม่ตรงสาย")
	end
	for id, w in R.Weapons do
		need(R.Styles.List[w.style], id .. " style"); need(not w.skill or R.Skills.List[w.skill], id .. " skill"); need(not w.element or R.Elements.List[w.element], id .. " element"); need(R.Audio[w.sfx], id .. " sfx " .. w.sfx); need(R.Effects[w.vfx], id .. " vfx"); need(#w.model > 0, id .. " model")
		local u = w.unlock; need(not u.quest or R.Quests.List[u.quest], id .. " quest"); need(not u.boss or R.Bosses[u.boss], id .. " boss"); if u.craft then for m in u.craft do need(R.Items[m], id .. " craft " .. m) end end
	end
	for id, s in R.Styles.List do
		need(R.Animations.Guards[s.hold], id .. " hold"); need(R.Animations.Dodges[s.dodge], id .. " dodge")
		for _, m in s.light do need(M[m.anim], id .. " anim " .. m.anim) end; for _, k in { "heavy", "special", "counter" } do need(M[s[k].anim], id .. " anim " .. s[k].anim) end
	end
	for id, s in R.Skills.List do
		need(R.Characters[s.owner] or R.Weapons[s.owner] or R.Classes[s.owner], id .. " owner"); need(s.anim == "idle" or M[s.anim], id .. " anim " .. s.anim); need(R.Effects[s.vfx], id .. " vfx"); need(R.Audio[s.sfx], id .. " sfx"); for e in s.status do need(R.Status[e], id .. " status " .. e) end
	end
	for id, e in R.Elements.List do need(R.Effects[e.vfx] and R.Audio[e.sfx] and R.Status[e.status], id .. " refs"); for b in e.beats do need(R.Elements.List[b] and not R.Elements.List[b].beats[id], id .. " ชนะแพ้ขัดกัน " .. b) end end
	for id, o in R.Outfits do need(R.Characters[o.who], id .. " who") end
	for id, f in R.Forms do need(R.Characters[f.who] and R.Outfits[f.outfit] and M[f.anim] and R.Effects[f.vfx] and R.Audio[f.sfx] and R.Status[f.after.id], id .. " refs"); for _, s in f.skills do need(R.Skills.List[s], id .. " skill " .. s) end end
	for id, c in R.Classes do need(R.Skills.List[c.skill], id .. " skill"); for _, w in c.weapons do need(R.Styles.List[w], id .. " style " .. w) end end
	local function atk(id, list) for _, a in list do need(M[a.anim], id .. " anim " .. a.anim); if a.status then for e in a.status do need(R.Status[e], id .. " status") end end end end
	for id, e in R.Enemies do atk(id, e.attacks); for d in e.drop do need(R.item(d), id .. " drop " .. d) end end
	for id, b in R.Bosses do for _, p in b.phases do atk(id, p.attacks); for _, o in p.order do need(p.attacks[o], id .. " order") end; need(not p.form or R.Forms[p.form], id .. " form") end; for d in b.reward do need(R.item(d), id .. " reward " .. d) end end
	for id, q in R.Quests.List do
		need(not q.need or R.Quests.List[q.need], id .. " need"); need(not q.giver or R.Characters[q.giver], id .. " giver"); for r in q.reward do need(R.item(r), id .. " reward " .. r) end
		for _, s in q.steps do need(({ talk = R.Characters[s.target], reach = R.Quests.Places[s.target], collect = R.item(s.target), defeat = R.Enemies[s.target] or R.Bosses[s.target] })[s.verb], id .. " step " .. s.target) end
	end
	for who, t in R.Quests.Schedule do need(R.Characters[who], "schedule " .. who); for _, x in t do need(R.Quests.Places[x[1]], "schedule place " .. x[1]) end end
	for id, a in R.Progression.Achievements do for r in a.reward do need(R.item(r), id .. " reward " .. r) end end
	return bad
end
return R
