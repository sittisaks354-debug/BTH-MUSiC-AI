"""CHARACTER DNA LOCK - the only place where a character's looks and manners are defined. The builder reads nothing else."""
SK=dict(fair=0xffd9bd,warm=0xf4bd90,tan=0xdd9a68,deep=0x9a6040,pale=0xf8d6c2,rose=0xf8ccb8)
DNA={}
def add(id,**k):DNA[id]=dict(id=id,**k)
# gait: stride(cycle length) bob sway swing(arms) lean elbow head(lag) pace
G=lambda **k:{**dict(stride=1.75,bob=.045,sway=.05,swing=.5,lean=.04,elbow=.35,duty=.60,lift=.17,twist=.12,chin=0,toe=.12),**k}
add('CH01',name='นที',en='NATHI',role='พระเอก',group='main',key=0xff7a1f,build=dict(h=1,w=1,hip=.9),
 face=dict(skin=SK['warm'],iris=(0x9a4a10,0xffa832),ew=152,eh=192,browc=0x1a1a26,bw=23,marks=[('plaster',(604,560),-16)]),
 hair=dict(style='hero',c=0x1b2030,tip=0x3d5078,streak=0xf4f6ff),
 top=dict(kind='courier',c=0xf26a1b,c2=0xfff3e2,c3=0x26304a),legs=dict(kind='cargo',c=0x2b3550,c2=0x1f273d),shoes=dict(c=0xf4f1ea,c2=0xf26a1b,sole=0x2a2d38,kind='sneaker'),hands=dict(glove=0x23283a,half=1),acc=['bag','headphones','band'],
 gait=G(stride=1.7,bob=.055,swing=.55,lean=.07,chin=.03),sig='กำสายกระเป๋าแล้วยิ้มกลบความเหนื่อย',voice='หนุ่ม นุ่ม สุภาพ ลงท้ายครับ')
add('CH02',name='เรน',en='REN',role='พระเอก (ร่างใหม่)',group='main',key=0xff7a1f,build=dict(h=1,w=1,hip=.9),
 face=dict(DNA['CH01']['face'],marks=[('scar',[(580,500),(606,540),(620,590)],[2,9,2])]),
 hair=dict(style='hero',c=0x1b2030,tip=0x3d5078,streak=0xf4f6ff,wide=1),
 top=dict(kind='rogue',c=0x2c3142,c2=0xc9a063,c3=0x4b5268),legs=dict(kind='slim',c=0x3a3230,c2=0x241f22),shoes=dict(c=0x4a3426,c2=0xc9a063,sole=0x1c1716,kind='boot'),hands=dict(glove=0x3a2a20,half=1),acc=['scarf','cloak','belt'],
 gait=G(stride=1.75,bob=.04,swing=.4,lean=.06),sig='ดึงผ้าพันคอปิดปากก่อนลงมือ',voice='เสียงเดียวกับนที แต่ช้าและนิ่งลง')
add('CH07',name='ไอริส',en='IRIS',role='นางเอก',group='main',key=0x19b98a,build=dict(h=.97,w=.84,hip=.92,fem=1),
 face=dict(skin=SK['fair'],iris=(0xb01858,0xff6fae),ew=158,eh=200,tilt=.55,lash=1,lid=22,pupil='slit',browc=0x7d7a96,bw=13,bgap=42,fang=1,lip=0xe0707c,mw=.8,ink=0x2a1626),
 hair=dict(style='iris',c=0xb4b9e2,tip=0x7a68c0,tie=0x19b98a),horns=dict(c=0x3a2436,tip=0xe05a8c,broken=0),
 top=dict(kind='ranger',c=0xf3f1ea,c2=0x12936e,c3=0xd8a94a),legs=dict(kind='tights',c=0x23222e,c2=0x12936e),shoes=dict(c=0x2a2734,c2=0xd8a94a,sole=0x17151c,kind='tall'),hands=dict(glove=0x23222e,half=1),acc=['cuff','skirt','tail','horns'],
 gait=G(stride=1.6,bob=.03,sway=.085,swing=.32,lean=-.01,twist=.17,chin=-.05,toe=.02,elbow=.25),sig='กอดอก เชิดคาง หางกระดิกเมื่อโกหก',voice='ต่ำ ห้วน แห้ง อ่อนลงเมื่อเผลอ')
add('CH08',name='อัลเดน',en='ALDEN',role='ตัวร้ายหลัก',group='main',key=0x8a4bff,build=dict(h=1.1,w=1.08,hip=.92),
 face=dict(skin=SK['pale'],iris=(0x5b2fc0,0xd9b8ff),ew=146,eh=158,tilt=.75,lid=24,pupil='ring',browc=0xb08a3c,bw=17,bgap=36,btilt=8,ink=0x231a2e),
 hair=dict(style='prince',c=0xe6b850,tip=0xffe9a0),
 top=dict(kind='hero_armor',c=0xf4f2ee,c2=0xd9a73c,c3=0x4a2a86),legs=dict(kind='armor',c=0x2a2440,c2=0xd9a73c),shoes=dict(c=0xf4f2ee,c2=0xd9a73c,sole=0x2a2440,kind='greave'),hands=dict(glove=0xf4f2ee,half=0),acc=['cape','crown','belt'],cape=dict(c=0xf6f3f0,lin=0x4a2a86,trim=0xd9a73c),
 gait=G(stride=1.95,bob=.022,sway=.03,swing=.2,lean=-.03,twist=.07,chin=-.06,elbow=.2,toe=.08),sig='เอียงหัวยิ้มอบอุ่น แต่ตาไม่ยิ้ม แล้ววางมือบนไหล่คนอื่น',voice='ทุ้ม อบอุ่น พูดชัด ไม่เคยขึ้นเสียง')
add('CH05',name='ผู้ส่ง',en='THE SENDER',role='ผู้ผลักนที (ปิดบังตัวตน)',group='main',key=0x9b5cff,build=dict(h=1.12,w=1.1,hip=.9),
 face=dict(skin=0x0c0a14,iris=(0x7a3cff,0xe6ccff),ew=150,eh=92,tilt=1.,browc=0x0c0a14,bw=2,ink=0x0c0a14,void=1),
 hair=None,top=dict(kind='shroud',c=0x1d1a2b,c2=0x6a45b8,c3=0x9aa3b8),legs=dict(kind='slim',c=0x15131f,c2=0x15131f),shoes=dict(c=0x15131f,c2=0x6a45b8,sole=0x0a0910,kind='boot'),hands=dict(glove=0x2a2738,half=0,ring=1),acc=['hood','cape'],cape=dict(c=0x1d1a2b,lin=0x3a2466,trim=0x6a45b8),
 gait=G(stride=2.,bob=.0,sway=.02,swing=.08,lean=.02,twist=.04,elbow=.1),sig='เดินช้า ไม่แกว่งแขน',voice='กระซิบต่ำ')
add('CH09',name='มิล่า',en='MILA',role='ตัวสำรอง เพื่อนคนแรก',group='support',key=0xffc02e,build=dict(h=.92,w=.86,hip=.95,fem=1),
 face=dict(skin=SK['rose'],iris=(0x2e7a34,0x9fe05a),ew=164,eh=198,tilt=-.35,lash=1,browc=0x9a3a16,bw=17,freckle=1,blush0=.35,mw=.95,ink=0x2c1512),
 hair=dict(style='buns',c=0xe2602a,tip=0xffa04e,tie=0xffc02e),
 top=dict(kind='baker',c=0xfff1d8,c2=0xffc02e,c3=0x9a5a34),legs=dict(kind='tights',c=0x7a4a34,c2=0x7a4a34),shoes=dict(c=0x8a5434,c2=0xffc02e,sole=0x3a2418,kind='boot'),hands=dict(),acc=['skirt','apron'],
 gait=G(stride=1.35,bob=.085,sway=.06,swing=.7,lean=.05,twist=.16,elbow=.55,lift=.22),sig='เท้าเอว ชี้หน้า แล้วหักขนมปังให้ครึ่งก้อน',voice='ใส เร็ว มีเสียงหัวเราะปน')
add('CH10',name='ลิเวีย',en='LIVIA',role='ตัวสำรอง ผู้รักษา',group='support',key=0x6fb7ff,build=dict(h=1.,w=.83,hip=.95,fem=1),
 face=dict(skin=SK['pale'],iris=(0x2456a8,0x8fd0ff),ew=154,eh=196,tilt=-.6,lash=1,browc=0x8c6a4a,bw=12,btilt=-6,mw=.75,lip=0xd98080,marks=[('mole',(566,522))]),
 hair=dict(style='braid',c=0xc99a68,tip=0xf0d0a0,tie=0x6fb7ff),
 top=dict(kind='priest',c=0xf7f7fb,c2=0x4f8fdc,c3=0xe0b456),legs=dict(kind='tights',c=0xe9e6ee,c2=0xe9e6ee),shoes=dict(c=0xf0e8dc,c2=0x4f8fdc,sole=0x6a5a4a,kind='boot'),hands=dict(),acc=['longskirt','veil'],
 gait=G(stride=1.3,bob=.02,sway=.04,swing=.18,lean=.05,chin=.1,elbow=.6),sig='กุมมือหน้าอก หลบตา',voice='เบา ช้า ลังเลปลายประโยค')
add('CH11',name='กอร์ก',en='GORK',role='ตัวสำรอง นักรบโล่',group='support',key=0xc8452e,build=dict(h=1.12,w=1.42,hip=1.12,arm=1.35),
 face=dict(skin=SK['tan'],iris=(0x4a3018,0xb07a38),ew=118,eh=124,browc=0x5a2414,bw=38,bgap=20,ey=410,beard=0x7a2f18,marks=[('scar',[(180,300),(214,380),(200,470)],[2,13,2])]),
 hair=dict(style='mohawk',c=0x8a3318,tip=0xd0592a),
 top=dict(kind='heavy',c=0x6a6e7a,c2=0xc8452e,c3=0x5a3a24),legs=dict(kind='cargo',c=0x4a3a30,c2=0x33271f),shoes=dict(c=0x4a4e58,c2=0xc8452e,sole=0x1c1a1a,kind='greave'),hands=dict(glove=0x5a3a24,half=1),acc=['belt','fur'],
 gait=G(stride=1.9,bob=.06,sway=.13,swing=.45,lean=.03,twist=.14,elbow=.5,toe=.35,duty=.64),sig='ทุบอกหัวเราะ ไหล่มาก่อนตัว',voice='ห้าว ดัง หยาบ')
add('CH12',name='เซเรน่า',en='SERENA',role='ตัวสำรอง จอมเวท',group='support',key=0xb04ad8,build=dict(h=1.03,w=.82,hip=.95,fem=1),
 face=dict(skin=SK['fair'],iris=(0x7a4a00,0xffd54a),ew=150,eh=170,tilt=.9,lash=1,browc=0x4a2466,bw=12,btilt=10,lip=0x9a2f6a,mw=.8),
 hair=dict(style='witch',c=0x5a2a80,tip=0xc06ae0),
 top=dict(kind='mage',c=0x33204e,c2=0xb04ad8,c3=0xe0b456),legs=dict(kind='tights',c=0x1d1626,c2=0x1d1626),shoes=dict(c=0x241a30,c2=0xe0b456,sole=0x120d18,kind='tall'),hands=dict(glove=0x241a30,half=0),acc=['longskirt','hat'],
 gait=G(stride=1.55,bob=.02,sway=.09,swing=.22,lean=-.03,twist=.12,chin=-.1,toe=0.),sig='เขี่ยเล็บ มองจากหางตา',voice='เรียบ เย้ย ลากเสียง')
add('CH04',name='กันต์',en='KAN',role='เพื่อนสนิท',group='support',key=0x5a8fd8,build=dict(h=1.03,w=.98,hip=.9),
 face=dict(skin=SK['warm'],iris=(0x5a3a80,0xb89ae0),ew=146,eh=172,tilt=.15,browc=0x5a3018,bw=20,bgap=42),
 hair=dict(style='sidepart',c=0x7a4322,tip=0xc27a3e),
 top=dict(kind='shirt',c=0xf4f6fb,c2=0x2f4a78,c3=0x2f4a78),legs=dict(kind='slim',c=0x2c3a58,c2=0x2c3a58),shoes=dict(c=0x5a3a28,c2=0x5a3a28,sole=0x241a14,kind='sneaker'),hands=dict(),acc=['belt'],
 gait=G(stride=1.75,bob=.045,swing=.35,lean=-.02,twist=.13),sig='มือขวาอยู่ในกระเป๋าเสมอ',voice='เร็ว ร่าเริงเกินไป')
add('CH03',name='แม่มะลิ',en='MALI',role='แม่ของนที',group='support',key=0xf2c14e,build=dict(h=.93,w=.92,hip=1.0,fem=1),
 face=dict(skin=SK['warm'],iris=(0x5a3010,0xb8742c),ew=138,eh=158,tilt=-.5,browc=0x33262a,bw=15,blush0=.2,mw=.9,lip=0xc96a60),
 hair=dict(style='lowbun',c=0x2a2228,tip=0x574650,tie=0xe8877a),
 top=dict(kind='shirt',c=0xf6d574,c2=0xe8877a,c3=0x9a5a34),legs=dict(kind='slim',c=0x6a5a80,c2=0x6a5a80),shoes=dict(c=0xc98a6a,c2=0xe8877a,sole=0x5a3a2a,kind='sneaker'),hands=dict(bandage=1),acc=['apron'],
 gait=G(stride=1.25,bob=.03,swing=.25,lean=.08,elbow=.5),sig='เช็ดมือกับผ้ากันเปื้อน',voice='ช้า นุ่ม อบอุ่น')
# ---- background people: every one differs in build, hair, clothes, face and walk ----
def bg(i,name,en,role,build,face,hair,top,legs,shoes,acc,gait,**k):add('BG%02d'%i,name=name,en=en,role=role,group='background',key=top['c'],build=build,face=face,hair=hair,top=top,legs=legs,shoes=shoes,hands={},acc=acc,gait=G(**gait),sig=k.pop('sig',''),voice='เสียงฝูงชน',**k)
bg(1,'ลุงชาวเมือง','TOWNSMAN','ชาวเมือง',dict(h=.98,w=1.18,hip=1.1),dict(skin=SK['tan'],iris=(0x33241a,0x7a5a3a),ew=104,eh=112,browc=0x8a8480,bw=26,beard=0xa09a94),dict(style='cap',c=0x8a8480,tip=0xb0aaa4,cap=0x5a6a4a),dict(kind='vest',c=0xc8b48a,c2=0x5a6a4a,c3=0x7a4a2a),dict(kind='cargo',c=0x6a5440,c2=0x4a3a2c),dict(c=0x4a3426,c2=0x4a3426,sole=0x1c1614,kind='boot'),['belt'],dict(stride=1.4,bob=.03,sway=.11,swing=.25,toe=.35),sig='ลูบเครา')
bg(2,'นักเรียนหญิง','STUDENT F','นักเรียน',dict(h=.9,w=.8,hip=.92,fem=1),dict(skin=SK['fair'],iris=(0x1a5a6a,0x6ad0d8),ew=156,eh=186,lash=1,browc=0x20242e,bw=12,mw=.8),dict(style='pigtail',c=0x232838,tip=0x44506e,tie=0xd83a4a),dict(kind='uniform',c=0xf5f6fa,c2=0x2a3f78,c3=0xd83a4a),dict(kind='tights',c=0xe8e8ee,c2=0x20242e),dict(c=0x3a2420,c2=0x3a2420,sole=0x1a1210,kind='sneaker'),['skirt','backpack'],dict(stride=1.3,bob=.07,swing=.45,elbow=.6),sig='กอดหนังสือ')
bg(3,'นักเรียนชาย','STUDENT M','นักเรียน',dict(h=.95,w=.9,hip=.9),dict(skin=SK['deep'],iris=(0x3a2010,0x8a5a2a),ew=140,eh=164,browc=0x120c0c,bw=22,glasses=1),dict(style='curly',c=0x17120f,tip=0x3c2c22),dict(kind='uniform',c=0xf5f6fa,c2=0x2a3f78,c3=0xd8a03a),dict(kind='slim',c=0x2a3f78,c2=0x2a3f78),dict(c=0x22222a,c2=0x22222a,sole=0x101014,kind='sneaker'),['backpack'],dict(stride=1.65,bob=.06,swing=.5),sig='ดันแว่น')
bg(4,'นักดาบร่วมทีม','TEAMMATE','เพื่อนร่วมทีม',dict(h=1.,w=.92,hip=.92,fem=1),dict(skin=SK['tan'],iris=(0x1f6a3a,0x7ad88a),ew=146,eh=166,tilt=.4,lash=1,browc=0x3a1c12,bw=16),dict(style='ponytail',c=0x4a2416,tip=0x9a5430,tie=0x3a8a5a),dict(kind='leather',c=0x7a4a2c,c2=0x3a8a5a,c3=0xc8ccd4),dict(kind='slim',c=0x4a4036,c2=0x332b24),dict(c=0x3a2a20,c2=0xc8ccd4,sole=0x16100c,kind='boot'),['belt'],dict(stride=1.8,bob=.04,swing=.45,lean=.05),sig='จับด้ามดาบ')
bg(5,'นักสู้คู่ต่อสู้','RIVAL','คู่ต่อสู้',dict(h=1.08,w=1.22,hip=.98,arm=1.2),dict(skin=SK['deep'],iris=(0x8a1a10,0xff6a3a),ew=122,eh=126,tilt=.8,browc=0x120c0c,bw=30,bgap=24,marks=[('paint',[(150,470),(250,500),(330,488),(250,530)],0xd83a2a),('paint',[(618,470),(518,500),(438,488),(518,530)],0xd83a2a)]),dict(style='topknot',c=0x17120f,tip=0x3a2620,tie=0xd83a2a),dict(kind='gladiator',c=0x9a2a20,c2=0x3a2a24,c3=0xb08a4a),dict(kind='cargo',c=0x2a2422,c2=0x1a1614),dict(c=0x3a2a24,c2=0xb08a4a,sole=0x120e0c,kind='boot'),['belt'],dict(stride=1.9,bob=.05,sway=.1,swing=.4,elbow=.6,toe=.25),sig='หักนิ้ว')
bg(6,'พนักงานกิลด์','GUILD CLERK','NPC',dict(h=.96,w=.82,hip=.92,fem=1),dict(skin=SK['rose'],iris=(0x6a3a10,0xd89a4a),ew=150,eh=172,lash=1,browc=0x5a4a6a,bw=12,glasses=1,mw=.8),dict(style='bob',c=0x6a5a88,tip=0xa090c8),dict(kind='vest',c=0xffffff,c2=0x7a2a3a,c3=0xd8a94a),dict(kind='tights',c=0x2a2430,c2=0x2a2430),dict(c=0x2a2024,c2=0x2a2024,sole=0x120e10,kind='tall'),['skirt'],dict(stride=1.25,bob=.03,sway=.05,swing=.25,elbow=.7),sig='พลิกแฟ้ม')
bg(7,'พ่อค้า','MERCHANT','พ่อค้า',dict(h=.94,w=1.3,hip=1.2,arm=1.05),dict(skin=SK['warm'],iris=(0x2a1a10,0x6a4a2a),ew=110,eh=96,browc=0x2a1a14,bw=18,mw=1.15,marks=[]),dict(style='turban',c=0x2a1a14,tip=0x4a3024,cap=0x8a3a8a,tie=0xf0c040),dict(kind='robe',c=0xe0a83a,c2=0x8a3a8a,c3=0xf0d890),dict(kind='cargo',c=0x6a4a7a,c2=0x5a3a6a),dict(c=0x8a3a3a,c2=0xf0c040,sole=0x3a1a1a,kind='sneaker'),['belt'],dict(stride=1.3,bob=.05,sway=.14,swing=.3,toe=.4),sig='ถูมือ')
bg(8,'หญิงชรา','GRANNY','ผู้คนในฉาก',dict(h=.82,w=.9,hip=1.05,fem=1),dict(skin=SK['tan'],iris=(0x4a3a3a,0x8a7a7a),ew=112,eh=88,tilt=-.8,browc=0xd8d4d8,bw=14,mw=.8),dict(style='lowbun',c=0xcfcbd2,tip=0xf0eef4,tie=0x5a8a9a),dict(kind='shirt',c=0x5a8a9a,c2=0xc87a5a,c3=0x8a5a4a),dict(kind='tights',c=0x5a4a4a,c2=0x5a4a4a),dict(c=0x6a4a3a,c2=0x6a4a3a,sole=0x2a1c14,kind='sneaker'),['longskirt'],dict(stride=.85,bob=.02,sway=.05,swing=.12,lean=.28,elbow=.7),sig='ค้อมตัวเดินช้า')
bg(9,'นักดนตรีหน้ากาก','MASKED BARD','ตัวละครพิเศษ',dict(h=1.04,w=.88,hip=.88),dict(skin=SK['pale'],iris=(0x0a7a8a,0x7af0f0),ew=140,eh=150,tilt=.5,browc=0x1a4a5a,bw=14,marks=[('paint',[(110,300),(384,262),(658,300),(650,470),(560,520),(400,440),(368,440),(208,520),(118,470)],0x1f8a94)]),dict(style='feather',c=0x1a4a5a,tip=0x3ac0c0,cap=0x1f6a74,tie=0xff7a5a),dict(kind='mage',c=0x1f6a74,c2=0xff7a5a,c3=0xf0d060),dict(kind='slim',c=0x3a2a4a,c2=0x3a2a4a),dict(c=0x4a2a3a,c2=0xf0d060,sole=0x1a1016,kind='boot'),['belt'],dict(stride=1.6,bob=.09,sway=.08,swing=.6,lift=.24),sig='โค้งตัวสะบัดหมวก')
import hashlib,json
def lock(i):return hashlib.sha256(json.dumps(DNA[i],sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:12]
