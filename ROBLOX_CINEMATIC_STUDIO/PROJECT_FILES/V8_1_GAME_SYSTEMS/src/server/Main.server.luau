--!strict
-- เซิร์ฟเวอร์เป็นเจ้าของความจริงทั้งหมด: ตำแหน่ง ดาเมจ ของ เลเวล
local RS, Players, Run, DSS, Http = game:GetService("ReplicatedStorage"), game:GetService("Players"), game:GetService("RunService"), game:GetService("DataStoreService"), game:GetService("HttpService")
local Sys = RS:WaitForChild("Shared"):WaitForChild("Systems")
local Session, Combat, BossAI, Registry = require(Sys.Session), require(Sys.Combat), require(Sys.BossAI), require(Sys.Registry)
local Build = require(Sys.Build)
local store = DSS:GetDataStore("PlayerV1")
local JOB, LOCK = game.JobId ~= "" and game.JobId or Http:GenerateGUID(false), 180
local folder = Instance.new("Folder"); folder.Name = "Remotes"; folder.Parent = RS
local function remote(class, name) local r = Instance.new(class); r.Name = name; r.Parent = folder; return r end
local Act, State, Req = remote("RemoteEvent", "Act"), remote("RemoteEvent", "State"), remote("RemoteFunction", "Req")
local live: { [any]: any } = {}
local clock = function() return workspace:GetServerTimeNow() end
local function open(player)
	local data, locked
	for try = 1, 6 do
		local ok, err = pcall(function()
			store:UpdateAsync("u" .. player.UserId, function(old)
				locked = false
				if old and old.lock and old.lock.job ~= JOB and os.time() - old.lock.at < LOCK then locked = true; return nil end -- ห้องอื่นยังถืออยู่ ห้ามเขียนทับ
				old = old or {}; old.lock = { job = JOB, at = os.time() }; data = old.data
				return old
			end)
		end)
		if ok and not locked then break end
		if try == 6 then player:Kick("โหลดข้อมูลไม่สำเร็จ ลองเข้าใหม่อีกครั้ง ข้อมูลเดิมยังอยู่ครบ"); return end
		if not ok then warn("load", err) end
		task.wait(try * 2)
	end
	local s, bad
	if data then s, bad = Session.load(data); if not s or #bad > 0 then warn("ข้อมูลผิด", player.UserId, table.concat(bad or {}, ",")); player:Kick("ข้อมูลมีปัญหา ทีมงานเก็บของเดิมไว้แล้ว"); return end
	else s = Session.new("CH02") end
	if not player.Parent then return end
	live[player] = { s = s, f = Session.fighter(s, 0, 0), arena = nil }
	if player.CharacterAdded then player.CharacterAdded:Connect(function(c) c:WaitForChild("RightHand", 10); Build.dress(c, s.inv) end) end
	if player.Character then Build.dress(player.Character, s.inv) end
end
local function save(player, release: boolean): boolean
	local p = live[player]
	if not p then return true end
	local ok, err = pcall(function()
		store:UpdateAsync("u" .. player.UserId, function(old)
			if old and old.lock and old.lock.job ~= JOB then return nil end
			return { data = Session.save(p.s), lock = not release and { job = JOB, at = os.time() } or nil }
		end)
	end)
	if not ok then warn("save", err) end
	return ok
end
local function root(player) local c = player.Character; return c and c:FindFirstChild("HumanoidRootPart") end
Act.OnServerEvent:Connect(function(player, action, arg, ...)
	local p = live[player]
	if not p or select("#", ...) > 0 then return end
	local now = clock()
	local ok, why = Session.handle(p.s, p.f, action, arg, now, { fighting = p.arena ~= nil })
	if not ok then State:FireClient(player, "no", why) elseif not p.arena then local r = root(player); p.f = Session.fighter(p.s, r and r.Position.X or 0, r and r.Position.Z or 0); State:FireClient(player, "me", Session.save(p.s)); if (action == "equip" or action == "unequip") and player.Character then Build.dress(player.Character, p.s.inv) end end
end)
Req.OnServerInvoke = function(player) local p = live[player]; return p and Session.save(p.s) or nil end
-- สนามสู้: Part ชื่อ BossGate ที่มี Attribute Boss = "BS_GORK" หรือศัตรู เช่น "EN_CRATE"
local arenas: { any } = {}
local function start(player, key: string, at)
	local p = live[player]
	if not p or p.arena or not (Registry.Bosses[key] or Registry.Enemies[key]) then return end
	p.f = Session.fighter(p.s, at.X, at.Z)
	local a = { id = Http:GenerateGUID(false), key = key, boss = BossAI.new(key, 2, at.X, at.Z + 14, p.s.growth.level), players = { player }, at = at }
	p.arena = a; table.insert(arenas, a)
	State:FireClient(player, "boss", key, a.boss.maxHp)
end
for _, g in workspace:GetDescendants() do
	if g.Name == "BossGate" and g:IsA("BasePart") then g.Touched:Connect(function(hit) local pl = Players:GetPlayerFromCharacter(hit.Parent); if pl then start(pl, g:GetAttribute("Boss") or "", g.Position) end end) end
end
local rng = Random and Random.new() or { NextNumber = function() return math.random() end }
local sinceSync = 0
Run.Heartbeat:Connect(function(dt)
	dt = math.min(dt, .1); local now = clock(); sinceSync += dt
	local sync = sinceSync > .1; if sync then sinceSync = 0 end
	for i = #arenas, 1, -1 do
		local a = arenas[i]; local fs = { a.boss }
		for _, pl in a.players do
			local p, r = live[pl], root(pl)
			if p and r then
				-- ตำแหน่งอ่านจากเซิร์ฟเวอร์ และตัดความเร็วที่เกินจริง
				local dx, dz = r.Position.X - p.f.x, r.Position.Z - p.f.z; local d = math.sqrt(dx * dx + dz * dz); local lim = (p.f.stats.speed * 1.9 + 20) * dt + 2
				if d > lim then p.far = (p.far or 0) + 1; if p.far > 4 then r.CFrame = CFrame.new(p.f.x, r.Position.Y, p.f.z); p.far = 0 end else p.far = 0; p.f.x, p.f.z = r.Position.X, r.Position.Z end
				if p.f.form ~= p.look then p.look = p.f.form; Build.dress(pl.Character, p.s.inv, p.f.form) end -- เข้า/ออกร่างแปลง
				local l = r.CFrame.LookVector; p.f.yaw = math.atan2(l.X, l.Z); table.insert(fs, p.f)
			end
		end
		local target = fs[2]
		local ev = {}
		if target then local t = BossAI.think(a.boss, target, now, dt); if t then table.insert(ev, t) end; for _, e in Combat.step(fs, now, dt) do table.insert(ev, e) end end
		local over = not target or a.boss.hp <= 0 or target.hp <= 0
		for _, pl in a.players do
			local p = live[pl]
			if p and p.f then
				if #ev > 0 then State:FireClient(pl, "ev", ev) end
				if sync then State:FireClient(pl, "hp", math.floor(p.f.hp), math.floor(p.f.stamina), math.floor(p.f.focus), math.floor(p.f.meter), math.floor(a.boss.hp), a.boss.x, a.boss.z) end
				if over then
					Session.finish(p.s, p.f, a.boss.hp <= 0)
					local got = a.boss.hp <= 0 and Session.defeated(p.s, a.key, a.id, function() return rng:NextNumber() end) or nil
					p.arena = nil; State:FireClient(pl, "end", a.boss.hp <= 0, got); State:FireClient(pl, "me", Session.save(p.s)); p.f = Session.fighter(p.s, p.f.x, p.f.z)
				end
			end
		end
		if over then table.remove(arenas, i) end
	end
end)
Players.PlayerAdded:Connect(open)
for _, pl in Players:GetPlayers() do task.spawn(open, pl) end
Players.PlayerRemoving:Connect(function(pl)
	local p = live[pl]
	if p and p.arena then local k = table.find(p.arena.players, pl); if k then table.remove(p.arena.players, k) end end
	save(pl, true); live[pl] = nil
end)
task.spawn(function() while true do task.wait(60); for pl in live do save(pl, false) end end end)
game:BindToClose(function() for pl in live do save(pl, true) end end)
