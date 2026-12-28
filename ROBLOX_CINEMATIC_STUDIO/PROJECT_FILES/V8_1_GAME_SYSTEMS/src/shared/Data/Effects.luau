--!strict
-- งบมือถือ: อนุภาคต่อครั้งไม่เกิน 40 แสงไม่เกิน 1 และเก็บไว้ใช้ซ้ำ  hideFace=false หมายถึงห้ามเกิดหน้าตัวละคร
local function f(shape, n, life, size, light) return { shape = shape, count = n, life = life, size = size, light = light, hideFace = false } end
return {
	FX_TRAIL = f("ribbon", 1, .18, 1, 0), FX_IMPACT = f("spark", 24, .35, .3, 1), FX_WARD = f("ring", 8, .5, 2, 0), FX_DASH = f("streak", 12, .25, .5, 0), FX_MOTE = f("mote", 20, .9, .2, 0), FX_ZONE = f("ring", 14, .8, 3, 1),
	FX_EMBER = f("spark", 28, .7, .25, 1), FX_RIPPLE = f("ring", 6, .8, 2, 0), FX_FROST = f("shard", 18, .6, .4, 0), FX_BOLT = f("bolt", 6, .16, 1, 1), FX_GUST = f("streak", 16, .4, .6, 0), FX_ROCK = f("shard", 16, .7, .5, 0),
	FX_RAY = f("beam", 3, .5, 1, 1), FX_SMOKE = f("puff", 14, .8, .8, 0), FX_RUNE = f("glyph", 12, .9, .5, 1), FX_PULSE = f("ring", 5, .4, 2.5, 1), FX_LEAF = f("leaf", 18, 1.1, .2, 0), FX_VOID = f("puff", 16, .9, 1, 1),
}
