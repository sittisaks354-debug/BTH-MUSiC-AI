--!strict
-- รูปทรงอาวุธและอุปกรณ์เป็นรายการชิ้นส่วน ใช้ชุดเดียวกันทั้งใน Roblox และ Blender
-- ชิ้น = { รูปทรง, ขนาด{x,y,z}, ตำแหน่ง{x,y,z}, หมุน{x,y,z}, วัสดุ, สี }  แกน z คือขึ้น จุดกำเนิดคือมือจับ
local M = {}
local pi = math.pi
type P = { any }
local function p(shape, sx, sy, sz, x, y, z, mat, col, rx: number?, ry: number?, rz: number?): P
	return { shape, { sx, sy, sz }, { x, y, z }, { rx or 0, ry or 0, rz or 0 }, mat, col }
end
M.p = p
function M.join(...): { P }
	local r = {}
	for _, l in { ... } do for _, q in l do table.insert(r, q) end end
	return r
end
function M.grip(len: number, col: number, z: number?): { P }
	local r = { p("cyl", .06, .06, len, 0, 0, z or 0, "leather", col) }
	for i = 1, 3 do table.insert(r, p("cyl", .072, .072, .018, 0, 0, (z or 0) + (i - 2) * len * .28, "gold", 0xB98A3C)) end
	return r
end
function M.blade(len: number, w: number, col: number, glow: number?, z0: number?): { P }
	local z = z0 or .2
	local r = { p("box", w, .03, len * .82, 0, 0, z + len * .41, "metal", col), p("wedge", w, .03, len * .2, 0, 0, z + len * .92, "metal", col) }
	if glow then table.insert(r, p("box", w * .24, .042, len * .78, 0, 0, z + len * .42, "glow", glow)) end
	return r
end
function M.guard(w: number, mat: string, col: number, gem: number?): { P }
	local r = { p("box", w, .09, .06, 0, 0, .18, mat, col), p("box", .06, .10, .11, w / 2, 0, .20, mat, col, 0, -.3), p("box", .06, .10, .11, -w / 2, 0, .20, mat, col, 0, .3), p("ball", .09, .09, .09, 0, 0, -.18, mat, col) }
	if gem then table.insert(r, p("ball", .09, .13, .09, 0, 0, .18, "gem", gem)) end
	return r
end
function M.pole(len: number, z: number, mat: string, col: number): { P }
	return { p("cyl", .065, .065, len, 0, 0, z, mat, col), p("cyl", .085, .085, .06, 0, 0, z - len / 2, "metal", 0x8A8F9C), p("cyl", .08, .08, .05, 0, 0, z + len / 2 - .08, "gold", 0xC9A063) }
end
function M.gem(size: number, z: number, col: number): { P }
	return { p("box", size, size, size, 0, 0, z, "gem", col, pi / 4, .615, 0) }
end
function M.ring(r: number, z: number, thick: number, mat: string, col: number, n: number?): { P }
	local o, k = {}, n or 12
	for i = 1, k do local a = i / k * 2 * pi; table.insert(o, p("box", 2 * pi * r / k * 1.08, thick, thick, math.cos(a) * r, 0, z + math.sin(a) * r, mat, col, 0, -(a + pi / 2), 0)) end
	return o
end
return M
