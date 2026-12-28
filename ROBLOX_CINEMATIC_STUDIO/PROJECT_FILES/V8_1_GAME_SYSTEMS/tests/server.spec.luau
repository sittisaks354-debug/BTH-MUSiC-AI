-- รันสคริปต์เซิร์ฟเวอร์จริงบน Roblox API จำลอง แล้วลองโกง
return function(t)
	local S, R = t.sys("Session"), t.sys("Registry")
	local function sig() local l = {}; return { Connect = function(_, f) table.insert(l, f); return {} end, Once = function(_, f) table.insert(l, f) end, fire = function(...) for _, f in l do f(...) end end } end
	local db, now, sent, kicked = {}, 1000, {}, {}
	local remotes = {}; local dressed = 0
	local function copy(v) if type(v) ~= "table" then return v end; local r = {}; for k, x in v do r[k] = copy(x) end; return r end
	local store = { UpdateAsync = function(_, k, f) local r = f(copy(db[k])); if r ~= nil then db[k] = copy(r) end; return r end }
	local Added, Removing, Beat, close = sig(), sig(), sig(), nil
	local function player(id) local h = { Position = { X = 0, Y = 3, Z = 0 }, CFrame = { LookVector = { X = 0, Y = 0, Z = 1 } } }; local p = { UserId = id, Parent = true, Character = { FindFirstChild = function(_, n) return n ~= "V81Gear" and h or nil end }, hrp = h }; function p.Kick(_, m) table.insert(kicked, m) end; return p end
	local Shared = t.shared
	local RS = { WaitForChild = function(_, n) return n == "Shared" and Shared or remotes[n] end }
	local gate = { Name = "BossGate", Position = { X = 0, Y = 0, Z = 0 }, Touched = sig(), IsA = function() return true end, GetAttribute = function() return "BS_WARDEN" end }
	local svc = { ReplicatedStorage = RS, RunService = { Heartbeat = Beat }, DataStoreService = { GetDataStore = function() return store end }, HttpService = { n = 0, GenerateGUID = function(s) s.n += 1; return "g" .. s.n end }, Players = { PlayerAdded = Added, PlayerRemoving = Removing, GetPlayers = function() return {} end, GetPlayerFromCharacter = function(_, c) return c end } }
	local ex = { game = { JobId = "job1", GetService = function(_, n) return svc[n] end, BindToClose = function(_, f) close = f end }, workspace = { GetServerTimeNow = function() return now end, GetDescendants = function() return { gate } end },
		task = { wait = function() end, spawn = function(f, ...) if select("#", ...) > 0 then f(...) end end }, os = { time = function() return math.floor(now) end, clock = os.clock }, warn = function() end, CFrame = { new = function(x, y, z) return { teleport = true, LookVector = { X = 0, Y = 0, Z = 1 }, x = x, z = z } end },
		Instance = { new = function(c) local o = { ClassName = c }; if c == "RemoteEvent" then o.OnServerEvent = sig(); function o.FireClient(_, p, ...) table.insert(sent, { p = p, ... }) end end; return setmetatable({}, { __index = o, __newindex = function(_, k, v) if k == "Name" then remotes[v] = o end; o[k] = v end }) end } }
	t.stub("Build", { dress = function() dressed += 1 end })
	t.run("src/server/Main.server.luau", ex)
	local p = player(1); Added.fire(p)
	t.check("เข้าเกม ได้ข้อมูลและล็อกห้อง", db.u1 and db.u1.lock.job == "job1" and #kicked == 0)
	local act = remotes.Act.OnServerEvent
	local function me() return remotes.Req.OnServerInvoke(p) end
	local before = me().growth.level
	for _, x in { { "damage", 999999 }, { "grant", "WP_04" }, { "equip", 0 / 0 }, { "equip", -1 }, { "equip", "1" }, { "equip", { 1 } }, { nil, nil }, { {}, {} }, { "learn", "SK_CH02_U" }, { "learn", "SK_CH08_U" }, { "craft", "WP_04" }, { "craft", "WP_31" }, { "use", "IT_CORE_VOID" }, { "skill", "SK_CH05_U" }, { "form", "FM_SENDER" }, { "light", 9999 }, { "unequip", "weapon" }, { string.rep("x", 9999), nil } } do now += 1; act.fire(p, x[1], x[2]) end
	local d = me(); local n = 0; for _ in d.inv.items do n += 1 end; t.check("คำขอโกง 18 แบบไม่มีผล", d.growth.level == before and n == 2 and next(d.growth.skills) == nil)
	sent = {}; for i = 1, 200 do act.fire(p, "use", "IT_TEA") end; local lim = 0; for _, s in sent do if s[2] == "ส่งถี่เกินไป" then lim += 1 end end; t.check("ส่ง 200 คำขอพร้อมกันถูกจำกัด", lim >= 179, lim)
	now += 5; act.fire(p, "use", "IT_BREAD"); act.fire(p, "use", "IT_BREAD"); t.check("ใช้ของซ้ำในคูลดาวน์ไม่ได้", me().inv.stacks.IT_BREAD == 1)
	local d0 = dressed; now += 5; act.fire(p, "equip", 1); t.check("เปลี่ยนอาวุธแล้วประกอบโมเดลใหม่", dressed == d0 + 1 and d0 >= 1, dressed)
	-- เข้าบอส แล้ววาร์ป
	sent = {}; gate.Touched.fire({ Parent = p }); t.check("เริ่มบอสจากเซิร์ฟเวอร์", sent[1] and sent[1][1] == "boss"); now += 1; act.fire(p, "equip", 1); local said = sent[#sent][2]; t.check("เปลี่ยนของกลางการต่อสู้ไม่ได้", said == "ทำไม่ได้ระหว่างต่อสู้", said)
	p.hrp.Position = { X = 500, Y = 3, Z = 500 }; for i = 1, 6 do now += 1 / 30; Beat.fire(1 / 30) end; t.check("วาร์ปถูกดึงกลับ", p.hrp.CFrame.teleport == true)
	p.hrp.Position = { X = 0, Y = 3, Z = 0 }; for i = 1, 30 * 60 do now += 1 / 30; Beat.fire(1 / 30) end; local ended; for _, s in sent do if s[1] == "end" then ended = s end end; t.check("ยืนเฉยแล้วแพ้ ไม่ได้รางวัล", ended and ended[2] == false and ended[3] == nil)
	-- ห้องที่สองแย่งข้อมูล
	db.u2 = { data = nil, lock = { job = "other", at = math.floor(now) } }; Added.fire(player(2)); t.check("ข้อมูลที่ห้องอื่นถืออยู่ ไม่ถูกเขียนทับ", #kicked == 1 and db.u2.lock.job == "other")
	db.u3 = { data = { version = 1, who = "CH02", inv = { stacks = { IT_ORE = -5 }, items = {}, equip = {}, nextUid = 1 }, growth = {}, quest = {} } }; Added.fire(player(3)); t.check("ข้อมูลเสียไม่ถูกบันทึกทับ", #kicked == 2 and db.u3.data.inv.stacks.IT_ORE == -5)
	Removing.fire(p); t.check("ออกจากเกม บันทึกและปลดล็อก", db.u1.lock == nil and db.u1.data.inv.stacks.IT_BREAD == 1); Added.fire(p); t.check("กลับเข้ามา ของอยู่ครบ", me().inv.stacks.IT_BREAD == 1)
end
