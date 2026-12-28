--!strict
local R = require(script.Parent.Registry)
local Q = {}
function Q.new(): any return { active = {}, done = {} } end
function Q.can(s, id: string): (boolean, string?)
	local q = R.Quests.List[id]
	if not q then return false, "ไม่มีภารกิจ" end
	if s.done[id] or s.active[id] then return false, "รับไปแล้ว" end
	if q.need and not s.done[q.need] then return false, "ต้องทำ " .. R.Quests.List[q.need].name .. " ก่อน" end
	return true
end
function Q.accept(s, id: string): (boolean, string?)
	local ok, why = Q.can(s, id)
	if ok then s.active[id] = { step = 1, n = 0 } end
	return ok, why
end
-- เหตุการณ์จากเซิร์ฟเวอร์เท่านั้น  คืนรายการภารกิจที่เพิ่งครบ
function Q.event(s, verb: string, target: string, n: number?): { string }
	local fin = {}
	for id, st in s.active do
		local q = R.Quests.List[id]
		local step = q.steps[st.step]
		if step.verb == verb and step.target == target then
			st.n += n or 1
			if st.n >= step.count then st.step += 1; st.n = 0; if not q.steps[st.step] then table.insert(fin, id) end end
		end
	end
	for _, id in fin do s.active[id] = nil; s.done[id] = true end
	return fin
end
function Q.where(who: string, hour: number): (string?, string?) -- NPC อยู่ไหนตอนนี้
	local t = R.Quests.Schedule[who]
	if not t then return nil end
	local best, latest = nil, nil
	for h in t do if h <= hour and (not best or h > best) then best = h end; if not latest or h > latest then latest = h end end
	local x = t[best or latest]
	return x[1], x[2]
end
return Q
