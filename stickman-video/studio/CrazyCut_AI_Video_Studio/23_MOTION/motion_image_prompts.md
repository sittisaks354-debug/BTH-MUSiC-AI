# Image Prompt — ภาพท่าหลัก (Key Pose) ทุกท่า
ใช้ร่วมกับ Negative Prompt ใน `negative_prompt.md` · ภาพอ้างอิงจริงจากโมเดล: `output/motion/pose_<cat>_<rig>.jpg`

### MO-001 Idle
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Idle key pose: ห้อยข้างตัว แกว่งตามลมหายใจ; legs: ตรง ขนานกัน; body: ยืนกับที่ น้ำหนักกลาง
[Head/Eyes] ตรง โยกเบา ±0.04; มองตรง กะพริบทุก 3.6 วิ
[Expression] normal
[Camera] Medium / Eye level
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-002 Walking
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Walking key pose: แกว่งสลับกับขา 0.4 rad; legs: ก้าวสลับ 0.5 rad (R15 งอเข่าตอนยก); body: เคลื่อนไปข้างหน้า 2.4 หน่วย/วิ
[Head/Eyes] ตรง ขยับตามจังหวะ; มองทางข้างหน้า
[Expression] normal
[Camera] Side tracking / Front 3/4
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-003 Running
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Running key pose: แกว่งแรง 1.0 rad (R15 งอศอก 80°); legs: ก้าวยาว 0.9 rad (R15 ยกเข่าสูง); body: โน้มตัวไปหน้า 0.25
[Head/Eyes] ก้มเล็กน้อย; มองไกลข้างหน้า
[Expression] determined
[Camera] Tracking side / Low angle
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-004 Sprinting
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Sprinting key pose: แกว่งสุด 1.3 rad; legs: ก้าวสุด 1.2 rad; body: โน้มตัวมาก 0.45
[Head/Eyes] ก้มต่ำ หน้าไปหน้า; ตาเบิก มองหน้า
[Expression] scared
[Camera] Low tracking / Handheld
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-005 Jumping
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Jumping key pose: เหวี่ยงหลัง → ชูขึ้น → กางรับตัว; legs: ย่อ (R15 งอเข่า) → พับขา → ย่อรับแรง; body: ย่อ → ลอย 1.6 หน่วย → ลงพื้น
[Head/Eyes] เงยตอนลอย; มองจุดลงพื้น
[Expression] happy
[Camera] Low angle / Slow motion ได้
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-006 Crouching
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Crouching key pose: ยื่นหน้าเพื่อทรงตัว; legs: R15 งอเข่า 120° · R6 กางขาไปหน้า (ไม่มีเข่า); body: ตัวต่ำลง ~40%
[Head/Eyes] เงยมอง แล้วหันขวา; เหลือบมองรอบ
[Expression] scared
[Camera] Eye level ต่ำ / Over shoulder
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-007 Sitting
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Sitting key pose: วางบนตัก; legs: R15 ต้นขาขนานพื้น เข่า 90° เท้าแตะพื้น · R6 ขายื่นตรง เท้าลอย (ลักษณะของ R6); body: สะโพกบนเบาะ สูง 1.2
[Head/Eyes] ตรง; มองตรง
[Expression] smile
[Camera] Medium side / Front
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-008 Standing
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Standing key pose: ดันจากตัก; legs: เหยียดเข่าจาก 90° เป็น 0°; body: ดันตัวขึ้นจากเก้าอี้
[Head/Eyes] ก้มตอนดันตัว แล้วตั้งตรง; มองหน้า
[Expression] normal
[Camera] Medium side
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-009 Turning
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Turning key pose: ตามตัว; legs: ก้าวหมุน 2 จังหวะ; body: หมุน 180° กับที่
[Head/Eyes] หัวนำ 0.5 rad ก่อนตัว; มองไปทางที่จะหัน
[Expression] doubt
[Camera] Front medium
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-010 Falling
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Falling key pose: ตะกุยอากาศสลับ; legs: ถีบสลับ → ย่อรับแรง; body: ตกจากสูง 4 หน่วย ลงพื้น
[Head/Eyes] สะบัดไปมา; ตาเบิก → มึน
[Expression] shock → dizzy
[Camera] Low angle / Top down
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-011 Crawling
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Crawling key pose: ยันพื้นสลับ; legs: R15 คุกเข่าสลับ · R6 ลากขาตรง (ท่าคลานแบบ R6); body: ลำตัวขนานพื้น เคลื่อน 0.8 หน่วย/วิ
[Head/Eyes] เงยหน้ามองไปข้างหน้า; มองหน้า
[Expression] scared
[Camera] Low angle front / Side
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-012 Climbing
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Climbing key pose: เอื้อมจับขั้นสลับ; legs: ยกเข่าเหยียบขั้นสลับ (R6 ยกขาตรง); body: ขึ้น 0.75 หน่วย/วิ ชิดบันได
[Head/Eyes] เงยมองขั้นถัดไป; มองขึ้น
[Expression] determined
[Camera] Low angle / Back
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-013 Waving
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Waving key pose: ยกแขนขวาเหนือหัว; legs: ตรง; body: กับที่
[Head/Eyes] เอียง 0.1 ไปทางมือ; มองคนที่ทัก
[Expression] happy
[Camera] Medium front
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-014 Pointing
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Pointing key pose: เหยียดแขนขวาตรงไปหน้า; legs: ตรง ถ่ายน้ำหนักไปหน้า; body: โน้มไปทางที่ชี้เล็กน้อย
[Head/Eyes] หันตามนิ้ว; มองปลายนิ้ว
[Expression] surprised → determined
[Camera] Over shoulder ตามทิศชี้
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-015 Hand Gestures
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Hand Gestures key pose: ยกหน้าท้องสลับขึ้นลง; legs: ตรง; body: กับที่
[Head/Eyes] พยักตามจังหวะพูด; มองผู้ฟัง
[Expression] smile
[Camera] Medium / Two shot
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-016 Head Movement
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Head Movement key pose: นิ่ง; legs: ตรง; body: กับที่
[Head/Eyes] พยัก 2 ครั้ง → ส่าย 2 ครั้ง; ตามหัว
[Expression] smile → doubt
[Camera] Close up
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-017 Looking Around
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Looking Around key pose: ชิดตัว; legs: ตรง; body: กับที่ บิดตัวตามหัว
[Head/Eyes] ซ้าย → ขวา → เงย; กวาดตาตามหัว
[Expression] scared → doubt
[Camera] Close up / POV
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-018 Happy
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Happy key pose: กางออกเล็กน้อย; legs: เด้งปลายเท้า; body: เด้งกับที่
[Head/Eyes] เงย โยกซ้ายขวา; ตาโค้ง ^^
[Expression] happy
[Camera] Medium
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-019 Sad
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Sad key pose: ห้อยชิดตัว; legs: ตรง น้ำหนักหลัง; body: ไหล่ตก หลังค่อม
[Head/Eyes] ก้ม 0.38; มองพื้น
[Expression] sad
[Camera] High angle
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-020 Angry
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Angry key pose: กางศอก (R15 งอ 60°); legs: กระทืบเท้าซ้ายทุก 1 วิ; body: โน้มเข้าหาคู่กรณี
[Head/Eyes] ก้มคางลง จ้อง; จ้องเขม็ง
[Expression] angry
[Camera] Low angle
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-021 Scared
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Scared key pose: ยกแขนบังหน้า; legs: งอเข่า (R15) ตัวสั่น; body: ห่อตัว ย่อเล็กน้อย
[Head/Eyes] ก้มหลบ; ตาโต ม่านตาเล็ก
[Expression] scared
[Camera] High angle / Close up
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-022 Shocked
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Shocked key pose: ชูขึ้นทันที; legs: กระโดดถอย; body: สะดุ้งถอยหลัง 0.5 หน่วย
[Head/Eyes] เงยหงาย; ตาเบิกสุด
[Expression] shock
[Camera] Snap zoom close up
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-023 Nervous
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Nervous key pose: มือประสานหน้าท้อง; legs: ชิดกัน; body: ถ่ายน้ำหนักซ้ายขวา
[Head/Eyes] สะบัดมองซ้ายขวาเร็ว; ตาไม่นิ่ง
[Expression] scared (+เหงื่อ)
[Camera] Medium close up
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-024 Confused
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Confused key pose: เกาหัว → ยักไหล่; legs: ตรง; body: กับที่
[Head/Eyes] เอียงหัว; มองบน
[Expression] doubt
[Camera] Medium
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-025 Crying
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Crying key pose: ยกมือปิดหน้า; legs: ชิด; body: ไหล่สะอื้นขึ้นลง
[Head/Eyes] ก้ม; ตาปิด น้ำตาไหล
[Expression] cry
[Camera] Close up / High angle
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-026 Laughing
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Laughing key pose: มือกุมท้อง; legs: ตรง; body: เอนหลังเด้ง
[Head/Eyes] แหงนหัว; ตาปิดโค้ง
[Expression] laugh
[Camera] Medium
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-027 Smiling
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Smiling key pose: ห้อย; legs: ตรง; body: ผ่อนคลาย
[Head/Eyes] เอียงเล็กน้อย; หนังตาลง อ่อนโยน
[Expression] smile
[Camera] Close up
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-028 Suspicious
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Suspicious key pose: กอดอก; legs: ตรง; body: โน้มเข้าหา 0.2 หน่วย
[Head/Eyes] หันข้าง เหลือบมอง; หรี่ตา ยิ้มมุมปาก
[Expression] smug
[Camera] Close up 45°
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-029 Determined
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Determined key pose: กำหมัดยกขึ้นแล้วชี้ไปหน้า; legs: กางกว้างไหล่; body: กางขา ยืนมั่น
[Head/Eyes] เชิดคาง; มองไกล
[Expression] determined
[Camera] Low angle
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-030 Handshake
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans); Boss (tall blocky 3D man, slicked side-part hair with grey temples, black square glasses, navy suit, red tie)
[Pose] Handshake key pose: ยื่นแขนไปหน้า; legs: ตรง; body: A ซ้าย B ขวา
[Head/Eyes] มองหน้ากัน; สบตา
[Expression] smile
[Camera] Two shot side
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-031 Hugging
```
[Character Lock] Ploy (blocky 3D young woman, black bob with straight bangs and pink clip, pink blouse with white collar, purple trousers); Mint (small blocky 3D girl, high bun with orange scrunchie, mustard cardigan, intern ID lanyard, smartphone)
[Pose] Hugging key pose: โอบรอบตัวอีกฝ่าย; legs: ก้าวเข้าหา; body: เดินเข้าหากันจนชิด
[Head/Eyes] เอียงหัวพิง; ปิดตา (ดีใจจนน้ำตาไหล)
[Expression] happy → cry
[Camera] Two shot / Orbit
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-032 Talking
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans); Ploy (blocky 3D young woman, black bob with straight bangs and pink clip, pink blouse with white collar, purple trousers)
[Pose] Talking key pose: คนพูดใช้มือประกอบ; legs: ตรง; body: ห่าง 3.2
[Head/Eyes] คนพูดขยับหัว คนฟังพยัก; มองหน้าคู่สนทนา
[Expression] smile / normal
[Camera] Two shot / Shot-reverse-shot
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-033 Arguing
```
[Character Lock] Boss (tall blocky 3D man, slicked side-part hair with grey temples, black square glasses, navy suit, red tie); Ploy (blocky 3D young woman, black bob with straight bangs and pink clip, pink blouse with white collar, purple trousers)
[Pose] Arguing key pose: ชี้หน้า / กอดอก; legs: ยืนมั่น; body: ห่าง 2.6 โน้มเข้าหาตอนพูด
[Head/Eyes] ยื่นหน้า; จ้องกัน
[Expression] angry
[Camera] Two shot low angle
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-034 Helping
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans); Mint (small blocky 3D girl, high bun with orange scrunchie, mustard cardigan, intern ID lanyard, smartphone)
[Pose] Helping key pose: ยื่นแขนจับกัน; legs: B เหยียดเข่าลุก; body: A ดึง B ขึ้น
[Head/Eyes] A ก้มมอง B เงยมอง; สบตา
[Expression] sad → smile
[Camera] Two shot side
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-035 Holding Hands
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans); Ploy (blocky 3D young woman, black bob with straight bangs and pink clip, pink blouse with white collar, purple trousers)
[Pose] Holding Hands key pose: แขนในจับกัน แขนนอกแกว่ง; legs: เดินจังหวะเดียวกัน; body: คู่กัน เดินหน้า 2.2 หน่วย/วิ
[Head/Eyes] หันมองกันเป็นระยะ; มองกัน
[Expression] smile
[Camera] Front tracking
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-036 Opening Door
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Opening Door key pose: เอื้อมจับลูกบิด ผลักออก; legs: เดิน → หยุด → ก้าว; body: เดินเข้า → หยุด → ผลัก → เดินผ่าน
[Head/Eyes] มองลูกบิด → มองช่องประตู; ตามมือ
[Expression] doubt → surprised
[Camera] Over shoulder / Behind
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-037 Picking Up Objects
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Picking Up Objects key pose: สองมือจับข้างกล่อง; legs: R15 ย่อเข่า หลังตรง · R6 ก้มทั้งตัว; body: ย่อ → ยกขึ้น
[Head/Eyes] ก้มมองกล่อง → มองหน้า; มองของ
[Expression] determined → happy
[Camera] Medium side
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-038 Sitting Together
```
[Character Lock] Ploy (blocky 3D young woman, black bob with straight bangs and pink clip, pink blouse with white collar, purple trousers); Mint (small blocky 3D girl, high bun with orange scrunchie, mustard cardigan, intern ID lanyard, smartphone)
[Pose] Sitting Together key pose: วางบนตัก; legs: นั่ง (R15 เข่า 90°); body: ไหล่ห่าง 2.3
[Head/Eyes] หันเข้าหากัน; มองหน้ากัน
[Expression] smile / laugh
[Camera] Front wide
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-039 Looking At Each Other
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans); Ploy (blocky 3D young woman, black bob with straight bangs and pink clip, pink blouse with white collar, purple trousers)
[Pose] Looking At Each Other key pose: ห้อย → A เกาหัว; legs: ตรง; body: ห่าง 3
[Head/Eyes] ค่อยๆ หันมาเจอกัน; สบตา 1 วิ → หลบตา
[Expression] surprised → smile
[Camera] Two shot / Close up สลับ
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-040 Chase
```
[Character Lock] Mint (small blocky 3D girl, high bun with orange scrunchie, mustard cardigan, intern ID lanyard, smartphone); The Faceless (very tall blocky figure, black hood, blank pale face, long black suit)
[Pose] Chase key pose: A แกว่งสุด · B ยื่นมือมา; legs: A วิ่งสุดแรง · B ก้าวช้า; body: A หน้า B หลัง ระยะเท่าเดิม (B ไม่เคยวิ่ง)
[Head/Eyes] A เหลียวหลัง · B เอียงหัว; A มองหลัง
[Expression] A scared · B ไร้หน้า
[Camera] Low tracking / Front dolly
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-041 Dodge
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Dodge key pose: กางทรงตัว; legs: กระโดดเฉียง → ย่อ; body: เอียงตัวหลบไปซ้าย 1.6 หน่วย
[Head/Eyes] หันตามสิ่งที่พุ่งมา; ตาตามวัตถุ
[Expression] shock → determined
[Camera] Front + Slow motion
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-042 Defensive Pose
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Defensive Pose key pose: ไขว้แขนบังหน้า; legs: ย่อ ขาหน้าขาหลัง; body: ถอยน้ำหนักไปหลัง
[Head/Eyes] ก้มหลังแขน; มองผ่านแขน
[Expression] scared → determined
[Camera] Low angle front
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-043 Fight Choreography
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Fight Choreography key pose: การ์ด → ต่อยตรงขวา → การ์ด; legs: เตะหน้าขวา → กลับการ์ด; body: กับที่ หันหน้าคู่ต่อสู้
[Head/Eyes] จ้องหน้า; มองเป้า
[Expression] determined → smug
[Camera] Wide 45° (ไม่โชว์การปะทะ)
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-044 Surprise Reaction
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Surprise Reaction key pose: ชูมือ; legs: กระโดดเล็กน้อย; body: หมุนขวับ 100°
[Head/Eyes] หัวนำก่อนตัว; ตาเบิก
[Expression] shock
[Camera] Snap zoom / Whip pan
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-045 Slow Motion
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Slow Motion key pose: เหยียดไปหน้า; legs: เหยียดตรงไปหลัง; body: พุ่งไปหน้า 3 หน่วย สูง 2.2
[Head/Eyes] เงยมองเป้า; ตาเบิก
[Expression] shock
[Camera] Side tracking + speed ramp
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-046 Dramatic Reveal
```
[Character Lock] Boss (tall blocky 3D man, slicked side-part hair with grey temples, black square glasses, navy suit, red tie)
[Pose] Dramatic Reveal key pose: ยกมือขยับแว่น; legs: ยืนนิ่ง; body: หมุนช้า 180°
[Head/Eyes] หัวหันทีหลังตัว (ยั่วให้รอ); มองกล้อง
[Expression] smug
[Camera] Slow push in / Rim light
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-047 Hero Entrance
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Pose] Hero Entrance key pose: แกว่งช้า → ชี้ไปหน้า; legs: ก้าวมั่น → กางขา; body: เดินช้า 3 หน่วย หยุดกลางเฟรม
[Head/Eyes] เชิด; มองไกล
[Expression] determined
[Camera] Low angle front + backlight
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```
### MO-048 Villain Entrance
```
[Character Lock] The Faceless (very tall blocky figure, black hood, blank pale face, long black suit)
[Pose] Villain Entrance key pose: ห้อยนิ่ง แล้วยกนิดเดียว; legs: ก้าวสั้น เงียบ; body: เดินช้ามาก ไม่แกว่งแขน
[Head/Eyes] หัวค่อยๆ เอียงจนสุด; ไม่มีตา (ไร้หน้า)
[Expression] blank → smile
[Camera] Front low + fog + flicker
[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical
```