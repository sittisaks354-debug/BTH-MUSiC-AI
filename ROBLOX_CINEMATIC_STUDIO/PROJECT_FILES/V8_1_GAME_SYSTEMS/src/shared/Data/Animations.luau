--!strict
-- ท่าทางเป็นข้อมูลชุดเดียว ใช้ทั้งใน Roblox (Motor6D) และ Blender (V8)
-- pose: aR/aL = { ยกหน้า, กางข้าง, บิดเข้า, งอศอก }  wR = ข้อมือ  sp/hd = { ก้ม, เอียง, บิด }  hip = { ข้าง, หน้า-, สูง }  st = ก้าวขา  yaw = หมุนตัว  up = ลอยจากพื้น  mv = เลื่อนตัวไปหน้า
local A = {}
export type Pose = { aR: { number }?, aL: { number }?, wR: { number }?, sp: { number }?, hd: { number }?, hip: { number }?, st: number?, yaw: number?, up: number?, mv: number? }
local REST = { aR = { .06, .10, .15, .22 }, aL = { .06, .10, .15, .22 }, wR = { 0, 0, 0 }, wL = { 0, 0, 0 }, sp = { .02, 0, 0 }, hd = { 0, 0, 0 }, hip = { 0, 0, -.03 }, st = 0, yaw = 0, up = 0, mv = 0 }
A.REST = REST
local TAU = 2 * math.pi
-- ท่าโจมตี: ง้าง (w) -> ปะทะ (h) -> ตามแรง (f)
A.Moves = {
	slashR = { w = { aR = { 1.5, 1.25, .1, .7 }, aL = { .5, .4, .3, 1.0 }, sp = { .04, 0, -.62 }, hd = { 0, 0, .45 }, hip = { -.05, .03, -.10 }, st = .22 }, h = { aR = { 1.45, .10, .3, .2 }, aL = { -.3, .5, .2, .7 }, sp = { .14, 0, .20 }, hd = { 0, 0, -.1 }, hip = { .03, -.08, -.15 }, st = .34, mv = .12 }, f = { aR = { 1.2, -.55, .6, .45 }, aL = { -.6, .4, .2, .6 }, sp = { .16, 0, .62 }, hd = { 0, 0, -.45 }, hip = { .05, -.10, -.16 }, st = .36, mv = .16 } },
	slashL = { w = { aR = { 1.5, -.60, .9, 1.0 }, aL = { .3, .5, .2, .9 }, sp = { .05, 0, .66 }, hd = { 0, 0, -.45 }, hip = { .05, .02, -.11 }, st = .20 }, h = { aR = { 1.45, .25, .1, .2 }, aL = { .1, .6, .2, .7 }, sp = { .12, 0, -.12 }, hip = { -.02, -.08, -.15 }, st = .34, mv = .12 }, f = { aR = { 1.3, 1.20, -.2, .35 }, aL = { .6, .4, .4, 1.0 }, sp = { .10, 0, -.60 }, hd = { 0, 0, .40 }, hip = { -.05, -.09, -.15 }, st = .36, mv = .15 } },
	over = { w = { aR = { 2.95, .25, .1, 1.1 }, aL = { .7, .3, .4, 1.2 }, sp = { -.18, 0, -.35 }, hd = { -.08, 0, .2 }, hip = { 0, .05, -.05 }, st = .18 }, h = { aR = { 1.55, .06, .2, .12 }, aL = { -.4, .45, .2, .8 }, sp = { .34, 0, .20 }, hd = { -.22, 0, -.1 }, hip = { 0, -.10, -.22 }, st = .42, mv = .16 }, f = { aR = { .65, -.10, .3, .25 }, aL = { -.6, .4, .2, .7 }, sp = { .44, 0, .30 }, hd = { -.28, 0, -.15 }, hip = { 0, -.12, -.27 }, st = .44, mv = .20 } },
	upper = { w = { aR = { -.45, .35, .2, .8 }, aL = { .8, .3, .5, 1.3 }, sp = { .36, .06, -.45 }, hd = { -.26, 0, .3 }, hip = { -.05, -.05, -.30 }, st = .30 }, h = { aR = { 1.5, .10, .2, .35 }, aL = { -.3, .5, .2, .7 }, sp = { 0, 0, .20 }, hd = { -.1, 0, -.1 }, hip = { .03, -.10, -.10 }, st = .34, mv = .12 }, f = { aR = { 2.75, .10, .1, .35 }, aL = { -.5, .5, .2, .6 }, sp = { -.22, 0, .45 }, hd = { -.16, 0, -.25 }, hip = { .04, -.10, .02 }, st = .28, mv = .15 } },
	thrust = { w = { aR = { .25, .75, .1, 1.9 }, aL = { 1.35, .1, .4, .5 }, sp = { .04, 0, -.70 }, hd = { 0, 0, .55 }, hip = { -.06, .10, -.16 }, st = .30 }, h = { aR = { 1.50, .02, .2, .02 }, aL = { -.35, .5, .2, .6 }, sp = { .22, 0, .45 }, hd = { -.12, 0, -.35 }, hip = { .04, -.16, -.24 }, st = .52, mv = .26 }, f = { aR = { 1.48, .02, .2, .10 }, aL = { -.45, .5, .2, .6 }, sp = { .24, 0, .50 }, hd = { -.14, 0, -.38 }, hip = { .04, -.17, -.25 }, st = .53, mv = .28 } },
	stab = { w = { aR = { 2.1, .5, .6, 1.9 }, aL = { 1.0, .2, .6, 1.4 }, sp = { .08, 0, -.40 }, hd = { 0, 0, .3 }, hip = { -.04, .02, -.20 }, st = .22 }, h = { aR = { 1.35, -.10, .5, .7 }, aL = { .5, .4, .4, 1.4 }, sp = { .28, 0, .35 }, hd = { -.15, 0, -.25 }, hip = { .04, -.12, -.24 }, st = .38, mv = .16 }, f = { aR = { 1.0, -.30, .6, .9 }, aL = { .3, .4, .4, 1.3 }, sp = { .30, 0, .45 }, hd = { -.16, 0, -.3 }, hip = { .05, -.12, -.24 }, st = .38, mv = .18 } },
	sweep = { w = { aR = { 1.2, 1.45, 0, .5 }, aL = { 1.2, -.40, .8, .9 }, sp = { .16, .05, -.85 }, hd = { -.05, 0, .6 }, hip = { -.07, .02, -.20 }, st = .30 }, h = { aR = { 1.25, .30, .2, .25 }, aL = { 1.25, .20, .6, .5 }, sp = { .22, 0, .05 }, hd = { -.1, 0, 0 }, hip = { 0, -.08, -.26 }, st = .42, mv = .08 }, f = { aR = { 1.15, -.50, .6, .5 }, aL = { 1.0, 1.10, .1, .5 }, sp = { .20, -.05, .90 }, hd = { -.08, 0, -.6 }, hip = { .07, -.06, -.22 }, st = .40, mv = .10 } },
	spin = { w = { aR = { 1.2, 1.2, 0, .7 }, aL = { .9, .8, .2, .8 }, sp = { .12, 0, -.55 }, hd = { 0, 0, .4 }, hip = { 0, 0, -.22 }, st = .12, yaw = -.35 }, h = { aR = { 1.45, 1.05, 0, .10 }, aL = { 1.2, 1.1, 0, .25 }, sp = { .10, 0, .25 }, hip = { 0, 0, -.12 }, st = .16, yaw = TAU * .55, up = .05 }, f = { aR = { 1.25, .40, .2, .4 }, aL = { .8, .7, .2, .6 }, sp = { .14, 0, .40 }, hd = { 0, 0, -.2 }, hip = { 0, 0, -.22 }, st = .30, yaw = TAU } },
	draw = { w = { aR = { .55, -.65, 1.1, 1.35 }, aL = { .10, .20, .5, .7 }, sp = { .30, 0, .72 }, hd = { -.18, 0, -.55 }, hip = { .04, -.04, -.32 }, st = .36 }, h = { aR = { 1.35, .75, -.1, .05 }, aL = { -.45, .45, .2, .5 }, sp = { .20, 0, -.35 }, hd = { -.1, 0, .2 }, hip = { -.04, -.16, -.30 }, st = .56, mv = .30 }, f = { aR = { 1.45, 1.35, -.2, .05 }, aL = { -.55, .45, .2, .5 }, sp = { .16, 0, -.62 }, hd = { -.08, 0, .45 }, hip = { -.05, -.16, -.29 }, st = .56, mv = .33 } },
	slam = { w = { aR = { 3.0, .10, .1, .8 }, aL = { 3.0, .10, .1, .8 }, sp = { -.28, 0, 0 }, hd = { -.12, 0, 0 }, hip = { 0, .06, .02 }, st = .10, up = .10 }, h = { aR = { 1.10, -.08, .3, .10 }, aL = { 1.10, -.08, .3, .10 }, sp = { .55, 0, 0 }, hd = { -.30, 0, 0 }, hip = { 0, -.06, -.40 }, st = .34, mv = .10 }, f = { aR = { .95, -.08, .3, .18 }, aL = { .95, -.08, .3, .18 }, sp = { .60, 0, 0 }, hd = { -.30, 0, 0 }, hip = { 0, -.06, -.43 }, st = .34, mv = .10 } },
	leap = { w = { aR = { -.6, .5, .1, .7 }, aL = { -.6, .5, .1, .7 }, sp = { .42, 0, 0 }, hd = { -.32, 0, 0 }, hip = { 0, .04, -.46 }, st = .12 }, h = { aR = { 2.3, .3, .1, .4 }, aL = { 2.1, .4, .1, .5 }, sp = { .06, 0, .15 }, hd = { -.05, 0, 0 }, hip = { 0, -.05, 0 }, st = .30, up = .65, mv = .45 }, f = { aR = { .9, .10, .3, .3 }, aL = { .5, .5, .2, .6 }, sp = { .42, 0, .1 }, hd = { -.25, 0, 0 }, hip = { 0, -.06, -.40 }, st = .40, mv = .70 } },
	cross = { w = { aR = { 1.5, 1.2, 0, .8 }, aL = { 1.5, 1.2, 0, .8 }, sp = { -.12, 0, 0 }, hd = { 0, 0, 0 }, hip = { 0, .04, -.12 }, st = .20 }, h = { aR = { 1.35, -.10, .4, .25 }, aL = { 1.25, -.10, .4, .30 }, sp = { .28, 0, .05 }, hd = { -.15, 0, 0 }, hip = { 0, -.12, -.22 }, st = .42, mv = .18 }, f = { aR = { .9, -.55, .6, .5 }, aL = { .8, -.45, .6, .6 }, sp = { .34, 0, .10 }, hd = { -.2, 0, 0 }, hip = { 0, -.14, -.25 }, st = .44, mv = .22 } },
	punchR = { w = { aR = { .30, .35, .4, 2.1 }, aL = { 1.15, .05, .6, 1.7 }, sp = { .06, 0, -.50 }, hd = { 0, 0, .4 }, hip = { -.05, .04, -.14 }, st = .20 }, h = { aR = { 1.52, -.05, .3, .04 }, aL = { .9, .10, .7, 2.0 }, sp = { .16, 0, .48 }, hd = { -.08, 0, -.4 }, hip = { .05, -.10, -.18 }, st = .32, mv = .12 }, f = { aR = { 1.40, -.05, .3, .5 }, aL = { .95, .10, .7, 2.0 }, sp = { .14, 0, .38 }, hd = { -.06, 0, -.3 }, hip = { .04, -.10, -.17 }, st = .32, mv = .13 } },
	punchL = { w = { aL = { .30, .35, .4, 2.1 }, aR = { 1.15, .05, .6, 1.7 }, sp = { .06, 0, .50 }, hd = { 0, 0, -.4 }, hip = { .05, .04, -.14 }, st = .20 }, h = { aL = { 1.52, -.05, .3, .04 }, aR = { .9, .10, .7, 2.0 }, sp = { .16, 0, -.48 }, hd = { -.08, 0, .4 }, hip = { -.05, -.10, -.18 }, st = .32, mv = .12 }, f = { aL = { 1.40, -.05, .3, .5 }, aR = { .95, .10, .7, 2.0 }, sp = { .14, 0, -.38 }, hd = { -.06, 0, .3 }, hip = { -.04, -.10, -.17 }, st = .32, mv = .13 } },
	bash = { w = { aL = { .6, .30, .8, 1.9 }, aR = { -.2, .4, .2, .9 }, sp = { .20, 0, .45 }, hd = { -.1, 0, -.35 }, hip = { .05, .08, -.24 }, st = .26 }, h = { aL = { 1.35, .05, .8, .9 }, aR = { -.6, .5, .2, .7 }, sp = { .32, 0, -.25 }, hd = { -.2, 0, .2 }, hip = { -.04, -.18, -.26 }, st = .50, mv = .34 }, f = { aL = { 1.45, .10, .7, .7 }, aR = { -.5, .5, .2, .7 }, sp = { .28, 0, -.30 }, hd = { -.18, 0, .22 }, hip = { -.04, -.18, -.25 }, st = .50, mv = .38 } },
	throw = { w = { aR = { 2.3, .90, .1, 1.7 }, aL = { 1.3, .10, .3, .4 }, sp = { -.14, 0, -.65 }, hd = { 0, 0, .5 }, hip = { -.05, .08, -.10 }, st = .26 }, h = { aR = { 1.75, .10, .2, .15 }, aL = { -.1, .5, .2, .8 }, sp = { .22, 0, .35 }, hd = { -.12, 0, -.3 }, hip = { .04, -.10, -.16 }, st = .40, mv = .14 }, f = { aR = { .60, -.30, .5, .3 }, aL = { -.4, .5, .2, .7 }, sp = { .34, 0, .55 }, hd = { -.18, 0, -.45 }, hip = { .05, -.12, -.19 }, st = .42, mv = .17 } },
	aim = { w = { aR = { 1.20, .08, .2, .55 }, aL = { 1.10, -.05, .7, 1.05 }, sp = { .12, 0, -.24 }, hd = { -.02, .06, .24 }, hip = { 0, .01, -.14 }, st = .26 }, h = { aR = { 1.62, .04, .2, .10 }, aL = { 1.48, -.08, .7, .55 }, sp = { .02, 0, -.20 }, hd = { 0, .10, .20 }, hip = { 0, .02, -.10 }, st = .28 }, f = { aR = { 1.72, .06, .2, .18 }, aL = { 1.56, -.06, .7, .62 }, sp = { -.12, 0, -.26 }, hd = { .04, .04, .24 }, hip = { 0, .07, -.12 }, st = .30, mv = -.06 } },
	shoot = { w = { aL = { 1.50, .12, .2, .06 }, aR = { 1.45, .55, .7, 2.25 }, sp = { -.02, 0, -.55 }, hd = { 0, .04, .52 }, hip = { 0, .02, -.08 }, st = .24 }, h = { aL = { 1.52, .10, .2, .10 }, aR = { 1.50, .95, .4, 1.75 }, sp = { -.06, 0, -.58 }, hd = { 0, .04, .55 }, hip = { 0, .05, -.08 }, st = .24, mv = -.03 }, f = { aL = { 1.35, .15, .2, .18 }, aR = { 1.20, .90, .3, 1.4 }, sp = { 0, 0, -.45 }, hd = { 0, 0, .42 }, hip = { 0, .04, -.08 }, st = .24, mv = -.04 } },
	cast = { w = { aR = { .9, .60, .5, 1.9 }, aL = { .4, .3, .4, 1.2 }, sp = { -.06, 0, -.35 }, hd = { .05, 0, .25 }, hip = { 0, .04, -.05 }, st = .14 }, h = { aR = { 1.55, .05, .1, .08 }, aL = { -.15, .6, .1, .4 }, sp = { .12, 0, .25 }, hd = { -.08, 0, -.15 }, hip = { 0, -.06, -.09 }, st = .26, mv = .06 }, f = { aR = { 1.65, .15, .1, .18 }, aL = { -.10, .6, .1, .45 }, sp = { .06, 0, .18 }, hd = { -.05, 0, -.1 }, hip = { 0, -.05, -.08 }, st = .26, mv = .05 } },
	raise = { w = { aR = { .4, .15, .7, 1.7 }, aL = { .4, .15, .7, 1.7 }, sp = { .26, 0, 0 }, hd = { .18, 0, 0 }, hip = { 0, .02, -.20 }, st = .10 }, h = { aR = { 2.75, .35, 0, .15 }, aL = { 2.55, .45, 0, .20 }, sp = { -.18, 0, 0 }, hd = { -.22, 0, 0 }, hip = { 0, -.02, .03 }, st = .16, up = .04 }, f = { aR = { 2.5, .55, 0, .25 }, aL = { 2.3, .65, 0, .30 }, sp = { -.14, 0, 0 }, hd = { -.18, 0, 0 }, hip = { 0, -.02, 0 }, st = .16 } },
	flick = { w = { aR = { 1.2, .10, .5, 1.75 }, aL = { .05, .15, .2, .4 }, sp = { 0, 0, -.12 }, hd = { .04, .06, .1 }, st = .06 }, h = { aR = { 1.45, .02, .3, .55 }, aL = { .05, .15, .2, .4 }, wR = { -.5, 0, 0 }, sp = { .04, 0, .08 }, hd = { 0, .06, -.05 }, st = .06 }, f = { aR = { 1.40, .05, .3, .70 }, aL = { .05, .15, .2, .4 }, sp = { .02, 0, .04 }, hd = { 0, .08, 0 }, st = .06 } },
	hook = { w = { aR = { 1.45, .20, .2, .10 }, aL = { 1.2, .10, .4, .7 }, sp = { .24, 0, .20 }, hd = { -.15, 0, -.15 }, hip = { 0, -.12, -.18 }, st = .40, mv = .12 }, h = { aR = { .85, .55, .4, 1.6 }, aL = { .6, .4, .4, 1.6 }, sp = { -.10, 0, -.40 }, hd = { .02, 0, .3 }, hip = { 0, .10, -.18 }, st = .36, mv = .02 }, f = { aR = { .55, .70, .3, 1.5 }, aL = { .4, .5, .4, 1.5 }, sp = { -.12, 0, -.55 }, hd = { .02, 0, .4 }, hip = { 0, .12, -.18 }, st = .36, mv = 0 } },
	slide = { w = { aR = { -.4, .4, .2, .8 }, aL = { .5, .4, .2, 1.0 }, sp = { .3, 0, -.2 }, hd = { -.2, 0, 0 }, hip = { 0, .02, -.24 }, st = .26 }, h = { aR = { .6, .8, .2, .8 }, aL = { -.5, .8, .1, .3 }, sp = { -.30, .10, .2 }, hd = { .15, 0, 0 }, hip = { 0, .10, -.55 }, st = .70, mv = .60 }, f = { aR = { .5, .5, .2, .9 }, aL = { -.2, .5, .2, .6 }, sp = { .1, 0, 0 }, hip = { 0, 0, -.25 }, st = .30, mv = .95 } },
}
-- ท่าตั้งรับของแต่ละวิธีถือ
A.Guards = {
	R = { aR = { 1.05, .20, .5, 1.0 }, aL = { .35, .30, .4, 1.1 }, sp = { .08, 0, -.22 }, hd = { -.02, 0, .18 }, hip = { 0, 0, -.12 }, st = .22 },
	both = { aR = { 1.00, .02, .6, .95 }, aL = { .95, .00, .7, 1.05 }, sp = { .10, 0, -.14 }, hd = { -.04, 0, .1 }, hip = { 0, 0, -.15 }, st = .26 },
	dual = { aR = { .75, .55, .3, 1.2 }, aL = { .95, .40, .4, 1.3 }, sp = { .14, 0, .20 }, hd = { -.08, .05, -.16 }, hip = { 0, 0, -.18 }, st = .24 },
	fist = { aR = { .95, .12, .7, 2.0 }, aL = { 1.20, .06, .7, 1.8 }, sp = { .12, 0, -.24 }, hd = { .03, 0, .2 }, hip = { 0, 0, -.14 }, st = .24 },
	shield = { aL = { 1.15, .10, .9, 1.4 }, aR = { -.15, .45, .2, 1.1 }, sp = { .16, 0, .24 }, hd = { -.1, 0, -.2 }, hip = { 0, 0, -.20 }, st = .30 },
	bow = { aL = { .95, .15, .2, .4 }, aR = { .65, .35, .6, 1.5 }, sp = { .04, 0, -.36 }, hd = { 0, 0, .34 }, hip = { 0, 0, -.06 }, st = .20 },
	gun = { aR = { 1.40, .05, .2, .30 }, aL = { 1.30, -.05, .7, .75 }, sp = { .06, 0, -.20 }, hd = { 0, .05, .18 }, hip = { 0, 0, -.10 }, st = .22 },
	float = { aR = { .75, .45, .1, 1.35 }, aL = { .15, .30, .2, .6 }, sp = { -.02, 0, -.10 }, hd = { 0, 0, .08 }, hip = { 0, 0, -.03 }, st = .08 },
}
A.Blocks = {
	R = { aR = { 1.50, -.10, .9, 1.35 }, aL = { 1.10, .10, .7, 1.7 }, sp = { .04, 0, .10 }, hip = { 0, .04, -.22 }, st = .30 }, both = { aR = { 1.65, .25, .7, 1.25 }, aL = { 1.55, .15, .8, 1.35 }, sp = { -.02, 0, 0 }, hip = { 0, .05, -.22 }, st = .32 },
	dual = { aR = { 1.45, -.12, .9, 1.45 }, aL = { 1.45, -.12, .9, 1.45 }, sp = { .06, 0, 0 }, hip = { 0, .05, -.24 }, st = .28 }, fist = { aR = { 1.35, -.02, .8, 2.2 }, aL = { 1.35, -.02, .8, 2.2 }, sp = { .18, 0, 0 }, hd = { .12, 0, 0 }, hip = { 0, .03, -.22 }, st = .22 },
	shield = { aL = { 1.45, -.05, 1.0, 1.25 }, aR = { -.1, .5, .2, 1.2 }, sp = { .22, 0, .30 }, hd = { -.05, 0, -.25 }, hip = { 0, .02, -.32 }, st = .38 }, bow = { aL = { 1.35, -.10, .9, 1.2 }, aR = { .8, .2, .6, 1.8 }, sp = { -.04, 0, .1 }, hip = { 0, .06, -.18 }, st = .24 },
	gun = { aR = { 1.30, -.05, .8, 1.6 }, aL = { 1.35, -.05, .8, 1.6 }, sp = { .10, 0, 0 }, hip = { 0, .05, -.22 }, st = .26 }, float = { aR = { 1.55, .10, .1, .30 }, aL = { 1.45, .20, .1, .40 }, sp = { -.04, 0, 0 }, hip = { 0, .04, -.10 }, st = .18 },
}
A.Dodges = {
	hop = { time = .42, far = 7, { mv = -.2, up = 0, hip = { 0, .05, -.30 }, sp = { .10, 0, 0 } }, { mv = -.6, up = .35, hip = { 0, .02, -.05 }, sp = { .18, 0, 0 } }, { mv = -1, up = 0, hip = { 0, .02, -.26 }, sp = { .14, 0, 0 } } },
	slide = { time = .46, far = 9, { mv = -.1, hip = { 0, 0, -.30 }, sp = { .25, .1, 0 }, st = .4 }, { mv = -.6, hip = { 0, .04, -.48 }, sp = { .30, .15, .2 }, st = .7 }, { mv = -1, hip = { 0, 0, -.25 }, sp = { .15, 0, 0 }, st = .4 } },
	glide = { time = .50, far = 7, { mv = -.1, hip = { 0, 0, -.12 }, sp = { -.05, 0, 0 } }, { mv = -.6, up = .12, hip = { 0, 0, -.02 }, sp = { .06, 0, .1 } }, { mv = -1, up = 0, hip = { 0, 0, -.10 }, sp = { .02, 0, 0 } } },
	blink = { time = .34, far = 10, { mv = 0, hip = { 0, 0, -.38 }, sp = { .4, 0, 0 } }, { mv = -.9, hip = { 0, 0, -.40 }, sp = { .42, 0, .4 } }, { mv = -1, hip = { 0, 0, -.20 }, sp = { .12, 0, 0 } } },
	roll = { time = .52, far = 8, tumble = true, { mv = .15, hip = { 0, 0, -.55 }, sp = { .7, 0, 0 }, hd = { .5, 0, 0 } }, { mv = .6, hip = { 0, 0, -.75 }, sp = { .9, 0, 0 }, hd = { .6, 0, 0 } }, { mv = 1, hip = { 0, 0, -.35 }, sp = { .3, 0, 0 } } },
}
-- ท่าหยิบ ใช้ ถอด อุปกรณ์ (มือขวาไปหาตำแหน่งนั้นจริง)
A.Uses = {
	take = { aR = { .75, .10, .6, 1.5 }, sp = { .25, 0, .1 }, hd = { .2, 0, 0 } }, stow = { aR = { -.45, .30, .8, 1.6 }, sp = { .05, 0, -.25 }, hd = { .1, 0, -.3 } },
	touch = { aR = { 2.45, .25, .5, 1.75 }, hd = { .1, .08, 0 } }, lift = { aR = { 1.85, .05, .7, 1.95 }, hd = { -.05, 0, 0 } }, push = { aR = { 1.75, .02, .8, 2.05 }, hd = { .03, 0, 0 } }, hold = { aR = { .85, .02, 1.0, 1.95 }, hd = { .25, 0, 0 } },
	flex = { aR = { 1.1, .35, .2, 1.9 }, hd = { .15, 0, .25 } }, pat = { aR = { .25, .12, .6, 1.2 }, hd = { .25, 0, .1 } }, open = { aR = { -.35, .35, .9, 1.7 }, sp = { .1, 0, -.35 }, hd = { .1, 0, -.4 } }, flap = { aR = { .5, 1.2, .1, .4 }, sp = { 0, 0, -.2 } },
	stomp = { aR = { .2, .3, .2, .6 }, hip = { .05, 0, -.10 }, hd = { .3, 0, 0 } }, shake = { aR = { .55, .10, .8, 1.6 }, hd = { .2, .1, 0 } }, press = { aR = { 1.95, .30, .7, 2.15 }, hd = { 0, .10, .1 } }, knock = { aR = { 1.6, -.25, .9, 1.7 }, hd = { .05, 0, .3 } },
}
A.Hurt = { aR = { .3, .55, .2, .8 }, aL = { .2, .60, .2, .8 }, sp = { -.22, .06, .20 }, hd = { .25, .1, -.15 }, hip = { 0, .10, -.12 }, st = .28, mv = -.12 }
A.Stunned = { aR = { .15, .15, .3, .4 }, aL = { .15, .15, .3, .4 }, sp = { .35, .08, 0 }, hd = { .35, .12, 0 }, hip = { .04, 0, -.26 }, st = .14 }
local function mix(a: Pose, b: Pose, u: number): Pose
	local r: any = {}
	for key, d in pairs(REST) do
		local x, y = (a :: any)[key] or d, (b :: any)[key] or d
		if type(d) == "table" then
			local o = {}
			for i = 1, #d do o[i] = x[i] + (y[i] - x[i]) * u end
			r[key] = o
		else r[key] = x + (y - x) * u end
	end
	return r
end
A.mix = mix
local function ease(u: number) u = math.clamp(u, 0, 1); return u * u * (3 - 2 * u) end
local function snap(u: number) u = math.clamp(u, 0, 1); return 1 - (1 - u) ^ 3 end
-- ท่าโจมตี ณ เวลา t: เตรียม -> ง้างค้าง -> ปะทะ -> ตามแรง -> กลับท่าตั้งรับ
function A.attack(hold: string, move, t: number, from: Pose?): Pose
	local m, g = A.Moves[move.anim], A.Guards[hold]
	local s, ac, rc = move.startup, move.active, move.recovery
	if t < s * .62 then return mix(from or g, m.w, ease(t / (s * .62))) end
	if t < s * .80 then return mix(m.w, m.w, 0) end
	if t < s + ac * .35 then return mix(m.w, m.h, snap((t - s * .80) / (s * .20 + ac * .35))) end
	if t < s + ac then return mix(m.h, m.f, snap((t - s - ac * .35) / (ac * .65))) end
	local u = (t - s - ac) / rc
	if u < .30 then return mix(m.f, m.f, 0) end -- เติมข้อต่อที่ท่าไม่ได้ระบุให้ครบทุกครั้ง
	local e: any = m.f
	if e.yaw then e = table.clone(e); e.yaw = e.yaw % TAU end
	return mix(e, g, ease((u - .30) / .70))
end
function A.dodge(kind: string, hold: string, t: number): Pose
	local d, g: any = A.Dodges[kind], A.Guards[hold]
	local function pose(k) local p = table.clone(g); for key, v in pairs(d[k]) do p[key] = v end; return p end
	local u = math.clamp(t / d.time, 0, 1)
	local p = if u < .25 then mix(g, pose(1), ease(u / .25)) elseif u < .60 then mix(pose(1), pose(2), ease((u - .25) / .35)) elseif u < .85 then mix(pose(2), pose(3), ease((u - .60) / .25)) else mix(pose(3), g, ease((u - .85) / .15))
	p.mv = (d[3].mv) * ease(u) * d.far
	if d.tumble then (p :: any).tumble = TAU * ease((u - .15) / .55) end
	return p
end
A.Clips = { "Draw", "Equip", "Unequip", "Idle", "Attack", "Heavy", "Combo", "Block", "Parry", "Dodge", "Special", "Impact", "Recovery" }
-- คืนท่าของคลิปใดก็ได้ใน 13 ชนิด ของรูปแบบอาวุธใดก็ได้
function A.clip(style, name: string, t: number): Pose
	local h, g = style.hold, A.Guards[style.hold]
	if name == "Draw" or name == "Equip" then
		local d = name == "Draw" and .55 or .8
		return t < d * .45 and mix(REST, A.Uses.stow, ease(t / (d * .45))) or mix(A.Uses.stow, g, snap((t - d * .45) / (d * .55)))
	elseif name == "Unequip" then return t < .4 and mix(g, A.Uses.stow, ease(t / .4)) or mix(A.Uses.stow, REST, ease((t - .4) / .4))
	elseif name == "Idle" then
		local b = math.sin(t * 2.1)
		return mix(g, { aR = { g.aR[1] + .06, g.aR[2], g.aR[3], g.aR[4] + .05 }, aL = { g.aL[1] + .05, g.aL[2], g.aL[3], g.aL[4] + .04 }, sp = { g.sp[1] + .03, g.sp[2], g.sp[3] }, hd = g.hd, wR = g.wR, wL = g.wL, hip = { .02, g.hip[2], g.hip[3] - .02 }, st = g.st }, .5 + .5 * b)
	elseif name == "Attack" then return A.attack(h, style.light[1], t)
	elseif name == "Heavy" then return A.attack(h, style.heavy, t)
	elseif name == "Special" then return A.attack(h, style.special, t)
	elseif name == "Combo" then
		local from: Pose? = nil
		for _, m in style.light do
			local d = m.startup + m.active + m.recovery * .55
			if t < d then return A.attack(h, m, t, from) end
			t -= d; from = A.attack(h, m, d, from)
		end
		return mix(from :: Pose, g, ease(t / .25))
	elseif name == "Block" then return mix(g, A.Blocks[h], snap(t / .14))
	elseif name == "Parry" then return t < .10 and mix(A.Blocks[h], A.Moves[style.counter.anim].h, snap(t / .10)) or mix(A.Moves[style.counter.anim].h, g, ease((t - .22) / .3))
	elseif name == "Dodge" then return A.dodge(style.dodge, h, t)
	elseif name == "Impact" then return mix(A.Moves[style.light[1].anim].h, A.Hurt, .28 * math.exp(-t * 9))
	elseif name == "Recovery" then return mix(A.Hurt, g, ease(t / .45)) end
	error("ไม่มีคลิป " .. name)
end
function A.length(style, name: string): number
	local function d(m) return m.startup + m.active + m.recovery end
	if name == "Attack" then return d(style.light[1]) elseif name == "Heavy" then return d(style.heavy) elseif name == "Special" then return d(style.special) end
	if name == "Combo" then local s = 0; for _, m in style.light do s += m.startup + m.active + m.recovery * .55 end; return s + .3 end
	return ({ Draw = .55, Equip = .8, Unequip = .8, Idle = 3, Block = .5, Parry = .55, Dodge = A.Dodges[style.dodge].time, Impact = .4, Recovery = .5 } :: any)[name]
end
-- ตำแหน่งจับอาวุธเทียบกับข้อมือ (ใช้ร่วมกันทั้ง Roblox และ Blender)
A.Grips = {
	R = { { hand = "R", pos = { 0, 0, -0.08 }, rot = { 1.5708, -0, 0 } } },
	gun = { { hand = "R", pos = { 0, 0, -0.08 }, rot = { 1.5708, -0, 0 } } },
	dual = { { hand = "R", pos = { 0, 0, -0.08 }, rot = { 1.5708, -0, 0 } }, { hand = "L", pos = { 0, 0, -0.08 }, rot = { -1.5708, -1.22465e-16, 3.14159 } } },
	reverse = { { hand = "R", pos = { 0, 0, -0.08 }, rot = { -1.5708, -0, 0 } } },
	shield = { { hand = "L", pos = { 0, -0.24, 0.05 }, rot = { -1.5708, -0, 0 } } },
	bow = { { hand = "L", pos = { 0, 0, -0.08 }, rot = { -1.5708, -1.5708, 0 } } },
	float = { { hand = "R", pos = { 0, -0.05, -0.62 }, rot = { 3.14159, -0, 0 } } },
	fist = { { hand = "R", pos = { 0, 0, -0.06 }, rot = { 0, -0, 0 } }, { hand = "L", pos = { 0, 0, -0.06 }, rot = { 0, -0, 0 } } },
}
function A.grip(style) return A.Grips[style.grip or style.hold] or A.Grips.R end
-- แขนและข้อมือที่คำนวณแล้วว่าอาวุธไม่จมหัวและลำตัว (สร้างด้วย tools/fit_poses.py)
for path, fix in require(script.Parent.PoseFix) do
	local group, name, phase = table.unpack(string.split(path, "."))
	local p: any = (A :: any)[group][name]; if phase then p = p[phase] end
	for k, v in fix do p[k] = v end
end
return A
