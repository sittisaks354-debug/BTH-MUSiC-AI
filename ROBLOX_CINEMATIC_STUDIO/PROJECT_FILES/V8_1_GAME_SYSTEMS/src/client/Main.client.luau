--!strict
-- เครื่องผู้เล่น: รับปุ่ม เล่นท่า แสดงผล  ไม่ตัดสินอะไรเอง
local RS, Players, Run, UIS, Tween = game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("RunService"), game:GetService("UserInputService"), game:GetService("TweenService")
local Shared = RS:WaitForChild("Shared")
local R = require(Shared.Systems.Registry)
local Quest = require(Shared.Systems.Quest)
local Remotes = RS:WaitForChild("Remotes")
local Act, State, Req = Remotes:WaitForChild("Act"), Remotes:WaitForChild("State"), Remotes:WaitForChild("Req")
local me, T, A = Players.LocalPlayer, R.UI.Theme, R.Animations
local data: any = Req:InvokeServer()
local gui = Instance.new("ScreenGui"); gui.Name = "V81"; gui.ResetOnSpawn = false; gui.IgnoreGuiInset = false; gui.Parent = me:WaitForChild("PlayerGui")
local function hex(n: number) return Color3.fromRGB(bit32.rshift(n, 16) % 256, bit32.rshift(n, 8) % 256, n % 256) end
local function make(class: string, parent, props: any): any
	local o = Instance.new(class); for k, v in props do o[k] = v end
	if class ~= "UICorner" and class ~= "UIListLayout" and class ~= "UIStroke" then o.BorderSizePixel = 0 end
	o.Parent = parent; return o
end
local function round(o, r) make("UICorner", o, { CornerRadius = UDim.new(0, r or T.radius) }) end
local function label(parent, text, size, pos, sz, color) return make("TextLabel", parent, { Text = text, TextSize = size, Position = pos, Size = sz, TextColor3 = hex(color or T.text), BackgroundTransparency = 1, Font = Enum.Font.Kanit, TextXAlignment = Enum.TextXAlignment.Left, TextWrapped = true }) end
local function button(parent, text, props, fn)
	local b = make("TextButton", parent, { Text = text, TextSize = 16, TextColor3 = hex(T.text), BackgroundColor3 = hex(T.panel), Font = Enum.Font.Kanit, AutoButtonColor = true })
	for k, v in props do b[k] = v end
	round(b); b.Activated:Connect(function()
		local s = make("UIScale", b, { Scale = .92 }); Tween:Create(s, TweenInfo.new(R.UI.Motion.press), { Scale = 1 }):Play(); task.delay(.2, function() s:Destroy() end); fn(b)
	end)
	return b
end
-- แถบสถานะด้านบน ไม่ล้ำโซนกลางจอ
local hud = make("Frame", gui, { Size = UDim2.new(1, -24, 0, 64), Position = UDim2.fromOffset(12, 8), BackgroundTransparency = 1 })
local bars = {}
for i, b in { { "hp", T.bad, 14 }, { "st", T.good, 7 }, { "fo", 0x3FA7FF, 7 }, { "me", T.accent, 5 } } do
	local y = ({ 0, 18, 28, 38 })[i]
	local bg = make("Frame", hud, { Size = UDim2.new(.42, 0, 0, b[3]), Position = UDim2.fromOffset(0, y), BackgroundColor3 = hex(T.ink) }); round(bg, 5)
	bars[b[1]] = make("Frame", bg, { Size = UDim2.fromScale(1, 1), BackgroundColor3 = hex(b[2] :: number) }); round(bars[b[1]], 5)
end
local bossBg = make("Frame", hud, { Size = UDim2.new(.5, 0, 0, 14), Position = UDim2.fromScale(.5, 0), BackgroundColor3 = hex(T.ink), Visible = false }); round(bossBg, 5)
bars.boss = make("Frame", bossBg, { Size = UDim2.fromScale(1, 1), BackgroundColor3 = hex(0x9B5CFF) }); round(bars.boss, 5)
local bossName = label(hud, "", 15, UDim2.new(.5, 0, 0, 16), UDim2.new(.5, 0, 0, 20))
local note = label(gui, "", 18, UDim2.new(.1, 0, .12, 0), UDim2.new(.8, 0, 0, 28)); note.TextXAlignment = Enum.TextXAlignment.Center
local noteAt = 0
local function say(t: string) note.Text = t; noteAt = os.clock() + 1.8 end
-- เล่นท่าผ่าน Motor6D ของ R15 จากข้อมูลท่าเดียวกับ Blender
local rig: any = nil
local JOINTS = { RightShoulder = "RightUpperArm", LeftShoulder = "LeftUpperArm", RightElbow = "RightLowerArm", LeftElbow = "LeftLowerArm", RightWrist = "RightHand", LeftWrist = "LeftHand", Waist = "UpperTorso", Neck = "Head", Root = "LowerTorso" }
local function bind(ch)
	local r = {}
	for n, part in JOINTS do local p = ch:WaitForChild(part, 5); local m = p and p:FindFirstChild(n); if m then r[n] = m end end
	rig = r
end
if me.Character then task.spawn(bind, me.Character) end
me.CharacterAdded:Connect(bind)
local playing: any = nil
-- อาวุธที่ถืออยู่จริง ไม่ใช่อาวุธเริ่มต้น
local function held(): string
	local it = data and data.inv.equip.weapon and data.inv.items[tostring(data.inv.equip.weapon)]
	return it and it.id or (data and R.Characters[data.who].weapon) or "WP_02"
end
local function play(kind: string, move: any?) local s = R.Styles.List[R.Weapons[held()].style]; playing = { kind = kind, move = move, at = os.clock(), style = s } end
local function pose(p)
	if not rig then return end
	local function arm(sd, a, g) if rig[sd .. "Shoulder"] then rig[sd .. "Shoulder"].Transform = CFrame.Angles(a[1], 0, g * a[2]) * CFrame.Angles(0, -g * a[3], 0) end; if rig[sd .. "Elbow"] then rig[sd .. "Elbow"].Transform = CFrame.Angles(a[4], 0, 0) end end
	arm("Right", p.aR, 1); arm("Left", p.aL, -1)
	local function wrist(j, w, g) if j then j.Transform = CFrame.Angles(0, g * w[3], 0) * CFrame.Angles(w[1], 0, 0) * CFrame.Angles(0, 0, g * w[2]) end end
	wrist(rig.RightWrist, p.wR, 1); wrist(rig.LeftWrist, p.wL, -1)
	if rig.Waist then rig.Waist.Transform = CFrame.Angles(-p.sp[1], p.sp[3], p.sp[2]) end
	if rig.Neck then rig.Neck.Transform = CFrame.Angles(-p.hd[1], p.hd[3], p.hd[2]) end
	if rig.Root then rig.Root.Transform = CFrame.new(p.hip[1], p.hip[3] * 1.3 + p.up, p.hip[2]) * CFrame.Angles(-(p.tumble or 0), p.yaw, 0) end
end
Run.Stepped:Connect(function()
	if note.Text ~= "" and os.clock() > noteAt then note.Text = "" end
	if not playing then return end
	local t, s = os.clock() - playing.at, playing.style
	local m = playing.move
	local len = m and m.startup + m.active + m.recovery or A.length(s, playing.kind)
	if t > len and playing.kind ~= "Block" then playing = nil; return end
	pose(m and A.attack(s.hold, m, t) or A.clip(s, playing.kind, t))
end)
-- เอฟเฟกต์: ใช้ชิ้นเดิมซ้ำ สูงสุด 24 ชุด
local pool, nextFx = {}, 1
local function fx(id: string, at: any, color: number)
	local d = R.Effects[id]
	local p = pool[nextFx]
	if not p then
		p = Instance.new("Part"); p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.CanTouch = false; p.Transparency = 1; p.Size = Vector3.new(1, 1, 1); p.Parent = workspace
		make("ParticleEmitter", p, { Enabled = false, Lifetime = NumberRange.new(.3, .8), Speed = NumberRange.new(4, 14), SpreadAngle = Vector2.new(180, 180) }); pool[nextFx] = p
	end
	nextFx = nextFx % 24 + 1
	p.Position = at; local e = p:FindFirstChildOfClass("ParticleEmitter"); e.Color = ColorSequence.new(hex(color)); e.Size = NumberSequence.new(d.size, 0); e:Emit(d.count)
end
local function where() local c = me.Character; local r = c and c:FindFirstChild("HumanoidRootPart"); return r end
local fighting, maxHp, bossMax = false, 100, 1
State.OnClientEvent:Connect(function(kind, a, b, c, d, e, x, z)
	if kind == "no" then say(a)
	elseif kind == "me" then data = a
	elseif kind == "boss" then fighting = true; bossMax = b; bossBg.Visible = true; bossName.Text = (R.Bosses[a] or R.Enemies[a]).name
	elseif kind == "hp" then
		maxHp = math.max(maxHp, a); bars.hp.Size = UDim2.fromScale(a / maxHp, 1); bars.st.Size = UDim2.fromScale(math.min(1, b / 100), 1); bars.fo.Size = UDim2.fromScale(math.min(1, c / 100), 1); bars.me.Size = UDim2.fromScale(d / 100, 1); bars.boss.Size = UDim2.fromScale(e / bossMax, 1)
	elseif kind == "ev" then
		local r = where()
		for _, q in a do
			if q.kind == "tell" then say(q.name .. "  ->  " .. (q.answer or "ระวัง")) elseif q.kind == "phase" then say("“" .. q.line .. "”")
			elseif q.to == (data and data.who) and q.kind == "hit" then play("Recovery") end
			if q.damage and q.damage > 0 and r then fx("FX_IMPACT", r.Position + r.CFrame.LookVector * 4, q.to == (data and data.who) and T.bad or T.accent) end
		end
	elseif kind == "end" then fighting = false; bossBg.Visible = false; bossName.Text = ""; say(a and "ชนะแล้ว" or "ลองใหม่ได้เสมอ") end
end)
-- ปุ่มต่อสู้
local function slot(n: number): string? if not data then return nil end; local l = {}; for id in data.growth.skills do local k = R.Skills.List[id].kind; if (n == 3) == (k == "ultimate") and k ~= "passive" then table.insert(l, id) end end; table.sort(l); return n == 3 and l[1] or l[n] end
local function press(name: string, down: boolean)
	if name == "block" then Act:FireServer(down and "block" or "unblock"); if down then play("Block") else playing = nil end; return end
	if not down then return end
	if name == "skill1" or name == "skill2" or name == "ultimate" then local id = slot(name == "skill1" and 1 or name == "skill2" and 2 or 3); if id then Act:FireServer("skill", id); play("Special") else say("ยังไม่มีสกิลช่องนี้") end; return end
	Act:FireServer(name); play(({ light = "Attack", heavy = "Heavy", dodge = "Dodge" } :: any)[name])
end
if UIS.TouchEnabled then
	for name, p in R.UI.Touch do
		local b = make("TextButton", gui, { Text = ({ light = "ตี", heavy = "หนัก", dodge = "หลบ", block = "กัน", skill1 = "1", skill2 = "2", ultimate = "ไม้ตาย" } :: any)[name], TextSize = 15, Font = Enum.Font.Kanit, TextColor3 = hex(T.text), BackgroundColor3 = hex(T.panel), BackgroundTransparency = .25, AnchorPoint = Vector2.new(.5, .5), Position = UDim2.fromScale(p.x, p.y), Size = UDim2.fromOffset(math.max(T.minTouch, p.r * 2), math.max(T.minTouch, p.r * 2)) }); round(b, 99)
		b.InputBegan:Connect(function(i) if i.UserInputType == Enum.UserInputType.Touch then press(name, true) end end)
		b.InputEnded:Connect(function(i) if i.UserInputType == Enum.UserInputType.Touch then press(name, false) end end)
	end
end
-- หน้าจอเมนู: สร้างจาก UI.Screens
local panel = make("Frame", gui, { Size = UDim2.new(1, 0, .62, 0), Position = UDim2.fromScale(0, 1), BackgroundColor3 = hex(T.panel), Visible = false }); round(panel)
local tabs = make("ScrollingFrame", panel, { Size = UDim2.new(1, -16, 0, 52), Position = UDim2.fromOffset(8, 6), BackgroundTransparency = 1, ScrollBarThickness = 0, AutomaticCanvasSize = Enum.AutomaticSize.X, CanvasSize = UDim2.new(), ScrollingDirection = Enum.ScrollingDirection.X })
make("UIListLayout", tabs, { FillDirection = Enum.FillDirection.Horizontal, Padding = UDim.new(0, 6) })
local body = make("ScrollingFrame", panel, { Size = UDim2.new(1, -16, 1, -68), Position = UDim2.fromOffset(8, 62), BackgroundTransparency = 1, ScrollBarThickness = 4, AutomaticCanvasSize = Enum.AutomaticSize.Y, CanvasSize = UDim2.new() })
make("UIListLayout", body, { Padding = UDim.new(0, 6) })
local function row(title: string, sub: string, color: number?, act: string?, fn: any?)
	local f = make("Frame", body, { Size = UDim2.new(1, -8, 0, 60), BackgroundColor3 = hex(T.ink) }); round(f)
	label(f, title, 17, UDim2.fromOffset(12, 6), UDim2.new(1, -120, 0, 24), color); label(f, sub, 13, UDim2.fromOffset(12, 30), UDim2.new(1, -120, 0, 24), T.dim)
	if act then button(f, act, { Size = UDim2.fromOffset(92, 48), Position = UDim2.new(1, -98, 0, 6), BackgroundColor3 = hex(T.line) }, fn) end
end
local current: string, show: any
local rar = R.Progression.RarityColor
local Draw: any = {}
local function items(cat, act)
	for uid, it in data.inv.items do local d, k = R.item(it.id); if k == cat then local on = data.inv.outfit == tonumber(uid) or table.find((function() local l = {}; for _, u in data.inv.equip do table.insert(l, tostring(u)) end; return l end)(), uid); row(d.name .. (it.plus > 0 and " +" .. it.plus or ""), d.look and type(d.look) == "string" and d.look or d.effect or d.when or "", rar[d.rarity or 1], on and "ใส่อยู่" or act, function() Act:FireServer("equip", tonumber(uid)) end) end end
end
function Draw.UI_PROFILE() local c = R.Characters[data.who]; row(c.name, c.role .. " · " .. R.Classes[c.class].name, T.accent); row("เลเวล -0", "ค่าจริง " .. data.growth.level); row("ท่าประจำตัว", c.pose) end
function Draw.UI_EQUIP() items("equipment", "สวม") end
function Draw.UI_WEAPON() items("weapon", "ถือ") end
function Draw.UI_OUTFIT() items("outfit", "ใส่") end
function Draw.UI_BAG() for id, n in data.inv.stacks do local d = R.Items[id]; row(d.name .. " x" .. n, d.desc, rar[d.rarity], d.use and "ใช้" or nil, function() Act:FireServer("use", id) end) end end
function Draw.UI_SKILL() for id, lv in data.growth.skills do local s = R.Skills.List[id]; row(s.name .. " Lv." .. lv, s.desc .. (s.cooldown > 0 and " · " .. s.cooldown .. " วิ" or "")) end; row("ผังสกิล", "แต้มเหลือ " .. data.growth.points, T.accent, "เปิด", function() show("UI_TREE") end) end
function Draw.UI_TREE() for _, id in R.skillsOf(data.who) do local s = R.Skills.List[id]; row(s.name, "เลเวล " .. s.level .. " · " .. s.desc, data.growth.skills[id] and T.good or T.text, "เรียน", function() Act:FireServer("learn", id) end) end end
function Draw.UI_STATUS() for _, s in R.Status do row(s.name, s.out) end end
function Draw.UI_QUEST() for id, q in R.Quests.List do if not data.quest.done[id] then local a = data.quest.active[id]; local can = Quest.can(data.quest, id); if a or can then row(q.name, q.steps[a and a.step or 1].text, a and T.accent or T.text, not a and "รับ" or nil, function() Act:FireServer("accept", id) end) end end end end
function Draw.UI_GROW() local g = data.growth; row("เลเวล " .. g.level, `ค่าประสบการณ์ {g.xp} / {R.Progression.need(g.level)}`); for id, a in R.Progression.Achievements do row(a.name, `{g.stats[a.stat] or 0} / {a.need}`, g.done[id] and T.good or T.text) end end
local quality = 1
function Draw.UI_SET() row("คุณภาพเอฟเฟกต์", quality == 1 and "ปกติ" or "ประหยัด", nil, "สลับ", function() quality = quality == 1 and .4 or 1; for _, p in pool do p:FindFirstChildOfClass("ParticleEmitter").Rate = 0 end; for _, f in R.Effects do f.count = math.max(1, math.floor(f.count * (quality == 1 and 2.5 or .4))) end; show("UI_SET") end) end
current = "UI_PROFILE"
show = function(id: string)
	if not data then return end
	current = id
	for _, c in body:GetChildren() do if c:IsA("Frame") then c:Destroy() end end
	Draw[id]()
	if #body:GetChildren() <= 1 then row("ยังว่างอยู่", "ของที่ได้จากภารกิจและบอสจะมาอยู่ตรงนี้") end
	if not panel.Visible then panel.Visible = true; Tween:Create(panel, TweenInfo.new(R.UI.Motion.open, Enum.EasingStyle.Quad), { Position = UDim2.fromScale(0, .38) }):Play() end
end
local function hide() local t = Tween:Create(panel, TweenInfo.new(R.UI.Motion.close, Enum.EasingStyle.Quad), { Position = UDim2.fromScale(0, 1) }); t.Completed:Once(function() panel.Visible = false end); t:Play() end
for _, s in R.UI.Screens do if s.tab then button(tabs, s.name, { Size = UDim2.fromOffset(86, 48), BackgroundColor3 = hex(T.line) }, function() show(s.id) end) end end
button(gui, "เมนู", { Size = UDim2.fromOffset(64, 48), Position = UDim2.new(0, 12, 0, 78) }, function() if fighting then say("จบการต่อสู้ก่อน") elseif panel.Visible then hide() else show(current) end end)
UIS.InputBegan:Connect(function(i, busy)
	if busy then return end
	for name, key in R.UI.Keys do
		if i.KeyCode.Name == key or i.UserInputType.Name == key then
			if name == "bag" then if panel.Visible then hide() else show("UI_BAG") end elseif name == "close" then hide() elseif not panel.Visible then press(name, true) end
		end
	end
end)
UIS.InputEnded:Connect(function(i) if i.KeyCode.Name == R.UI.Keys.block then press("block", false) end end)
