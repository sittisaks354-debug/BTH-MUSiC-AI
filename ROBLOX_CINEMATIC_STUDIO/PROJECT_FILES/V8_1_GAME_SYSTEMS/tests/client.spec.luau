-- รันสคริปต์ผู้เล่นจริงบน API จำลอง: เปิดทุกหน้า กดทุกปุ่ม เล่นทุกท่า
return function(t)
	local S, R, G = t.sys("Session"), t.sys("Registry"), t.sys("Growth")
	local function sig() local l = {}; return { Connect = function(_, f) table.insert(l, f); return {} end, Once = function(_, f) table.insert(l, f) end, fire = function(...) for _, f in l do f(...) end end } end
	local all, made = {}, 0
	local function inst(class)
		made += 1
		local o = { ClassName = class, kids = {}, Name = class, Text = "", Activated = sig(), InputBegan = sig(), InputEnded = sig(), Visible = true }
		function o.IsA(s, c) return s.ClassName == c end
		function o.GetChildren(s) return table.clone(s.kids) end
		function o.Destroy(s) if s.Parent then local k = table.find(s.Parent.kids, s); if k then table.remove(s.Parent.kids, k) end end; s.dead = true end
		function o.FindFirstChildOfClass(s, c) for _, k in s.kids do if k.ClassName == c then return k end end return nil end
		function o.Emit() end
		local p = setmetatable({}, { __index = o, __newindex = function(self, k, v) if k == "Parent" and type(v) == "table" and v.kids then table.insert(v.kids, self) end; o[k] = v end })
		table.insert(all, p); return p
	end
	local any: any; any = setmetatable({ X = 0, Y = 0, Z = 0 }, { __unm = function() return any end,  __index = function(_, k) return any end, __call = function() return any end, __mul = function() return any end, __add = function() return any end })
	local V = { new = function() return any end, fromRGB = function(r, g, b) assert(r % 1 == 0 and r <= 255 and g <= 255 and b <= 255, "สีผิด"); return any end, fromScale = function(x, y) assert(x == x and x >= -.01, "แถบติดลบ"); return any end, fromOffset = function() return any end, Angles = function(a, b, c) assert(type(a) == "number" and type(b) == "number" and type(c) == "number", "มุมว่าง"); return any end }
	local Enum: any = setmetatable({}, { __index = function(_, a) return setmetatable({}, { __index = function(_, b) return { Name = b, of = a } end }) end })
	local ses = S.new("CH02"); G.addXp(ses.growth, 200000); for _ = 1, 9 do for _, id in R.skillsOf("CH02") do G.learn(ses.growth, id) end end
	local sent = {}; local State, Stepped = sig(), sig()
	local Act = { FireServer = function(_, ...) table.insert(sent, { ... }) end }
	local joints = {}; local parts = {}
	local char = { WaitForChild = function(_, n) parts[n] = parts[n] or { FindFirstChild = function(_, j) joints[j] = joints[j] or {}; return joints[j] end }; return parts[n] end, FindFirstChild = function() return { Position = any, CFrame = any } end }
	local pg = inst("PlayerGui"); local UIS = { TouchEnabled = true, InputBegan = sig(), InputEnded = sig() }
	local rem = { Act = Act, State = { OnClientEvent = State }, Req = { InvokeServer = function() return S.save(ses) end } }
	local svc = { ReplicatedStorage = { WaitForChild = function(_, n) return n == "Shared" and t.shared or { WaitForChild = function(_, k) return rem[k] end } end }, Players = { LocalPlayer = { WaitForChild = function() return pg end, Character = char, CharacterAdded = sig() } }, RunService = { Stepped = Stepped }, UserInputService = UIS, TweenService = { Create = function() local c = sig(); return { Play = function() c.fire() end, Completed = c } end } }
	local now = 0
	local ex = { game = { GetService = function(_, n) return svc[n] end }, workspace = inst("Workspace"), task = { spawn = function(f, ...) f(...) end, delay = function(_, f) f() end, wait = function() end }, Instance = { new = inst }, Enum = Enum, Vector3 = V, CFrame = V, Color3 = V, UDim2 = V, UDim = V, Vector2 = V, TweenInfo = V, NumberSequence = V, ColorSequence = V, NumberRange = V, os = { clock = function() return now end } }
	t.run("src/client/Main.client.luau", ex)
	t.check("สคริปต์ผู้เล่นเริ่มทำงาน สร้างจอ", #pg.kids == 1, made .. " ชิ้น")
	local function find(txt) for _, o in all do if o.ClassName == "TextButton" and o.Text == txt and not o.dead then return o end end return nil end
	local function rows() local n = 0; for _, o in all do if o.ClassName == "Frame" and not o.dead and o.Parent and o.Parent.ClassName == "ScrollingFrame" then n += 1 end end return n end
	find("เมนู").Activated.fire()
	local tabs, info, ok = 0, "", true
	for _, s in R.UI.Screens do if s.tab then local b = find(s.name); if not b then ok = false; info ..= s.name .. " ไม่มีปุ่ม " else local e, er = pcall(b.Activated.fire); if not e then ok = false; info ..= s.id .. ":" .. tostring(er) .. " " end; tabs += 1; info ..= s.name .. "=" .. rows() .. " " end end end
	t.check("เปิดหน้าจอทุกหน้าได้", ok, info)
	find("สกิล").Activated.fire(); local tree = find("เปิด"); tree.Activated.fire(); t.check("เปิดผังสกิลจากหน้าสกิล", find("เรียน") ~= nil)
	sent = {}; find("เรียน").Activated.fire(); t.check("ปุ่มเรียนส่งแค่ชื่อสกิล", #sent == 1 and sent[1][1] == "learn" and #sent[1] == 2)
	-- ปุ่มสัมผัส
	State.fire("boss", "BS_WARDEN", 500); State.fire("hp", 80, 50, 20, 100, 400, 0, 0); State.fire("ev", { { kind = "tell", name = "ฟัน", answer = "ปัด" }, { kind = "phase", line = "x" }, { kind = "hit", to = "CH02", damage = 5 }, { kind = "hit", to = "BS", damage = 9 } })
	sent = {}; find("เมนู").Activated.fire(); local told = false; for _, o in all do if o.Text == "จบการต่อสู้ก่อน" then told = true end end; t.check("ระหว่างสู้เปิดเมนูไม่ได้", told)
	local bad = ""; UIS.InputBegan.fire({ KeyCode = { Name = "none" }, UserInputType = { Name = "none" } }, false)
	State.fire("end", true, {})
	find("โปรไฟล์"); for name, key in R.UI.Keys do if name ~= "bag" and name ~= "close" then
		UIS.InputBegan.fire({ KeyCode = { Name = R.UI.Keys.close }, UserInputType = { Name = "" } }, false)
		UIS.InputBegan.fire({ KeyCode = { Name = key }, UserInputType = { Name = key } }, false)
		for i = 1, 40 do now += 1 / 30; local e, er = pcall(Stepped.fire); if not e then bad ..= name .. ":" .. tostring(er) .. " "; break end end
		UIS.InputEnded.fire({ KeyCode = { Name = key } })
	end end
	local acts = {}; for _, a in sent do acts[a[1]] = true end; local miss = ""; for _, k in { "light", "heavy", "dodge", "block", "unblock", "skill" } do if not acts[k] then miss ..= k .. " " end end; t.check("ทุกปุ่มต่อสู้ส่งคำขอจริง", miss == "", miss .. #sent)
	local moved = 0; for _ in joints do moved += 1 end; t.check("เล่นท่าทุกปุ่ม ไม่มีข้อต่อว่าง", bad == "" and joints.RightShoulder.Transform ~= nil, bad .. moved .. " ข้อต่อ")
	local forged = false; for _, a in sent do if #a > 2 or type(a[2]) == "table" or type(a[2]) == "number" then forged = true end end; t.check("ฝั่งผู้เล่นไม่เคยส่งตัวเลขดาเมจหรือพิกัด", not forged, #sent .. " คำขอ")
end
