return function(t)
	local R = t.sys("Registry")
	local function J(v: any): string
		if type(v) == "number" then if v ~= v or v == math.huge then return "null" end; return v % 1 == 0 and string.format("%d", v) or string.format("%.5g", v)
		elseif type(v) == "boolean" then return tostring(v) elseif type(v) == "string" then return '"' .. string.gsub(string.gsub(v, "\\", "\\\\"), '"', '\\"') .. '"'
		elseif type(v) ~= "table" then return "null" end
		local o = {}
		if #v > 0 or next(v) == nil then for _, x in v do table.insert(o, J(x)) end; return (#v == 0 and "{" or "[") .. table.concat(o, ",") .. (#v == 0 and "}" or "]") end
		local ks = {}; for k, x in v do if type(x) ~= "function" then table.insert(ks, k) end end; table.sort(ks, function(a, b) return tostring(a) < tostring(b) end)
		for _, k in ks do table.insert(o, '"' .. tostring(k) .. '":' .. J(v[k])) end
		return "{" .. table.concat(o, ",") .. "}"
	end
	local d: any = {}
	for _, k in { "Characters", "Weapons", "Outfits", "Equipment", "Classes", "Status", "Forms", "Items", "Enemies", "Bosses", "Effects", "Audio", "UI" } do d[k] = R[k] end
	d.Styles, d.Skills, d.Elements, d.Quests = R.Styles.List, R.Skills.List, R.Elements.List, R.Quests
	d.Progression = R.Progression; d.Need = {}; for l = 1, 59 do table.insert(d.Need, R.Progression.need(l)) end
	d.Clips = {}
	for id, s in R.Styles.List do d.Clips[id] = {}; for _, c in R.Animations.Clips do local L = R.Animations.length(s, c); local f = {}; for i = 0, math.floor(L * 24) do table.insert(f, R.Animations.clip(s, c, i / 24)) end; d.Clips[id][c] = f end end
	d.Keys = { Moves = R.Animations.Moves, Guards = R.Animations.Guards, Blocks = R.Animations.Blocks }; d.Rest = R.Animations.REST
	d.Grips = R.Animations.Grips
	d.Uses = {}; for k, p in R.Animations.Uses do d.Uses[k] = R.Animations.mix(R.Animations.REST, p, 1) end
	t.dump = J(d)
end
