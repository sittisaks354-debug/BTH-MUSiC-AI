local fns, names, which = ...
local env = {}
local root = { Name = "root" }
local loaded = {}
local mt = {}
mt.__index = function(t, k) local v = rawget(t, "kids") and t.kids[k]; if v == nil and mt.fn[k] then return mt.fn[k] end return v end
mt.fn = { WaitForChild = function(t, k) return t.kids[k] or error("ไม่มี " .. k) end }
local function node(name, parent, path) local n = setmetatable({ Name = name, Parent = parent, kids = {}, path = path }, mt); if parent then parent.kids[name] = n end return n end
local top = node("top")
for p in string.gmatch(names, "[^\n]+") do
	local cur, parts = top, string.split(p, "/")
	for i, x in parts do local nm = i == #parts and string.gsub(x, "%.luau$", "") or x; cur = cur.kids[nm] or node(nm, cur, i == #parts and p or nil) end
end
function env.run(path, extra)
	local n = top; for x in string.gmatch(string.gsub(path, "%.luau$", ""), "[^/]+") do n = n.kids[x] end
	extra = extra or {}
	return fns[path](n, env.require, extra.game, extra.workspace, extra.task, extra.Instance, extra.Enum, extra.Vector3, extra.CFrame, extra.Color3, extra.UDim2, extra.UDim, extra.Vector2, extra.TweenInfo, extra.os or os, extra.warn or print, extra.NumberSequence, extra.ColorSequence, extra.NumberRange)
end
function env.require(n)
	if loaded[n.path] == nil then loaded[n.path] = env.run(n.path) or true end
	return loaded[n.path]
end
env.top = top
function env.stub(n, v) local x = top.kids.src.kids.shared.kids.Systems.kids[n]; loaded[x.path] = v end
function env.fresh(n, extra) return env.run(top.kids.src.kids.shared.kids.Systems.kids[n].path, extra) end
env.shared = top.kids.src.kids.shared
local S, D = env.shared.kids.Systems, env.shared.kids.Data
function env.sys(n) return env.require(S.kids[n]) end
function env.data(n) return env.require(D.kids[n]) end
local pass, fail, out = 0, 0, {}
function env.check(name, ok, info) if ok then pass += 1 else fail += 1 end; table.insert(out, (ok and "PASS  " or "FAIL  ") .. name .. (info and ("  [" .. tostring(info) .. "]") or "")) end
function env.try(name, f) local ok, e = pcall(f); if not ok then env.check(name, false, e) end end
local list = {}
for k, n in top.kids.tests.kids do if string.find(k, "spec") and (which == "" or string.find("," .. which .. ",", "," .. string.gsub(k, "%.spec$", "") .. ",", 1, true)) then table.insert(list, k) end end
table.sort(list)
for _, k in list do table.insert(out, "== " .. k); local ok, e = pcall(function() env.require(top.kids.tests.kids[k])(env) end); if not ok then env.check(k .. " รันไม่จบ", false, e) end end
table.insert(out, `รวม PASS {pass} FAIL {fail}`)
print(table.concat(out, "\n"))
return env.dump or table.concat(out, "\n")
