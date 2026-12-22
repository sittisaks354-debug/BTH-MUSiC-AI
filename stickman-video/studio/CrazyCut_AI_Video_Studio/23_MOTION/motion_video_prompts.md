# Video Prompt — แอนิเมชันทุกท่า

### MO-001 Idle (3 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืนตรง
[Motion] ห้อยข้างตัว แกว่งตามลมหายใจ; ผ่อนคลาย; ตรง ขนานกัน; body: ยืนกับที่ น้ำหนักกลาง
[Head/Eyes] ตรง โยกเบา ±0.04; มองตรง กะพริบทุก 3.6 วิ
[Face] normal, natural blinking, lip sync if talking
[Speed] นิ่ง
[End Pose] ยืนตรง (วนได้)
[Camera] Medium / Eye level
[Transition] blend 0.4 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-002 Walking (2 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืนตรง
[Motion] แกว่งสลับกับขา 0.4 rad; กำหลวม; ก้าวสลับ 0.5 rad (R15 งอเข่าตอนยก); body: เคลื่อนไปข้างหน้า 2.4 หน่วย/วิ
[Head/Eyes] ตรง ขยับตามจังหวะ; มองทางข้างหน้า
[Face] normal, natural blinking, lip sync if talking
[Speed] ปกติ 1 ก้าว/0.5 วิ
[End Pose] ก้าวเท้าซ้ายหน้า (วน)
[Camera] Side tracking / Front 3/4
[Transition] blend 0.3 วิ จาก idle
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-003 Running (1.2 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน/เดิน
[Motion] แกว่งแรง 1.0 rad (R15 งอศอก 80°); กำ; ก้าวยาว 0.9 rad (R15 ยกเข่าสูง); body: โน้มตัวไปหน้า 0.25
[Head/Eyes] ก้มเล็กน้อย; มองไกลข้างหน้า
[Face] determined, natural blinking, lip sync if talking
[Speed] เร็ว 6 หน่วย/วิ
[End Pose] วิ่ง (วน)
[Camera] Tracking side / Low angle
[Transition] blend 0.25 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-004 Sprinting (0.9 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] วิ่ง
[Motion] แกว่งสุด 1.3 rad; มือแบนตัดลม; ก้าวสุด 1.2 rad; body: โน้มตัวมาก 0.45
[Head/Eyes] ก้มต่ำ หน้าไปหน้า; ตาเบิก มองหน้า
[Face] scared, natural blinking, lip sync if talking
[Speed] เร็วมาก 10 หน่วย/วิ
[End Pose] วิ่งสุดแรง (วน)
[Camera] Low tracking / Handheld
[Transition] cut หรือ blend 0.2 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-005 Jumping (1.3 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] เหวี่ยงหลัง → ชูขึ้น → กางรับตัว; แบมือ; ย่อ (R15 งอเข่า) → พับขา → ย่อรับแรง; body: ย่อ → ลอย 1.6 หน่วย → ลงพื้น
[Head/Eyes] เงยตอนลอย; มองจุดลงพื้น
[Face] happy, natural blinking, lip sync if talking
[Speed] เร็ว 1.3 วิ
[End Pose] ยืน
[Camera] Low angle / Slow motion ได้
[Transition] cut ที่จุดสูงสุด หรือ blend
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-006 Crouching (1.2 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] ยื่นหน้าเพื่อทรงตัว; แบมือแตะเข่า; R15 งอเข่า 120° · R6 กางขาไปหน้า (ไม่มีเข่า); body: ตัวต่ำลง ~40%
[Head/Eyes] เงยมอง แล้วหันขวา; เหลือบมองรอบ
[Face] scared, natural blinking, lip sync if talking
[Speed] ช้า 0.6 วิ
[End Pose] หมอบนิ่ง
[Camera] Eye level ต่ำ / Over shoulder
[Transition] blend 0.4 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-007 Sitting (1.2 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืนหน้าเก้าอี้
[Motion] วางบนตัก; วางบนต้นขา; R15 ต้นขาขนานพื้น เข่า 90° เท้าแตะพื้น · R6 ขายื่นตรง เท้าลอย (ลักษณะของ R6); body: สะโพกบนเบาะ สูง 1.2
[Head/Eyes] ตรง; มองตรง
[Face] smile, natural blinking, lip sync if talking
[Speed] ช้า 1.2 วิ
[End Pose] นั่ง
[Camera] Medium side / Front
[Transition] blend 0.5 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-008 Standing (1.2 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] นั่ง
[Motion] ดันจากตัก; ยันต้นขา; เหยียดเข่าจาก 90° เป็น 0°; body: ดันตัวขึ้นจากเก้าอี้
[Head/Eyes] ก้มตอนดันตัว แล้วตั้งตรง; มองหน้า
[Face] normal, natural blinking, lip sync if talking
[Speed] ปกติ 1.2 วิ
[End Pose] ยืนตรง
[Camera] Medium side
[Transition] blend 0.3 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-009 Turning (1.2 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] หันหน้ากล้อง
[Motion] ตามตัว; ผ่อน; ก้าวหมุน 2 จังหวะ; body: หมุน 180° กับที่
[Head/Eyes] หัวนำ 0.5 rad ก่อนตัว; มองไปทางที่จะหัน
[Face] doubt, natural blinking, lip sync if talking
[Speed] ปกติ 1.2 วิ
[End Pose] หันหลังให้กล้อง
[Camera] Front medium
[Transition] blend 0.3 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-010 Falling (1.6 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ลอยกลางอากาศ
[Motion] ตะกุยอากาศสลับ; กางนิ้ว; ถีบสลับ → ย่อรับแรง; body: ตกจากสูง 4 หน่วย ลงพื้น
[Head/Eyes] สะบัดไปมา; ตาเบิก → มึน
[Face] shock → dizzy, natural blinking, lip sync if talking
[Speed] เร็ว (แรงโน้มถ่วง)
[End Pose] ยืนมึน
[Camera] Low angle / Top down
[Transition] cut + shake ตอนลงพื้น
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-011 Crawling (2.4 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] หมอบ
[Motion] ยันพื้นสลับ; วางราบกับพื้น; R15 คุกเข่าสลับ · R6 ลากขาตรง (ท่าคลานแบบ R6); body: ลำตัวขนานพื้น เคลื่อน 0.8 หน่วย/วิ
[Head/Eyes] เงยหน้ามองไปข้างหน้า; มองหน้า
[Face] scared, natural blinking, lip sync if talking
[Speed] ช้า
[End Pose] คลาน (วน)
[Camera] Low angle front / Side
[Transition] blend 0.5 วิ ผ่าน crouch
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-012 Climbing (2.4 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืนหน้าบันได
[Motion] เอื้อมจับขั้นสลับ; จับขั้นบันได; ยกเข่าเหยียบขั้นสลับ (R6 ยกขาตรง); body: ขึ้น 0.75 หน่วย/วิ ชิดบันได
[Head/Eyes] เงยมองขั้นถัดไป; มองขึ้น
[Face] determined, natural blinking, lip sync if talking
[Speed] ช้า
[End Pose] ปีน (วน)
[Camera] Low angle / Back
[Transition] blend 0.4 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-013 Waving (1.6 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] ยกแขนขวาเหนือหัว; R15 โบกปลายแขนจากศอก · R6 โบกทั้งแขน; ตรง; body: กับที่
[Head/Eyes] เอียง 0.1 ไปทางมือ; มองคนที่ทัก
[Face] happy, natural blinking, lip sync if talking
[Speed] ปกติ 1.25 ครั้ง/วิ
[End Pose] ยืน
[Camera] Medium front
[Transition] blend 0.3 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-014 Pointing (1.2 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] เหยียดแขนขวาตรงไปหน้า; ชี้นิ้วเดียว; ตรง ถ่ายน้ำหนักไปหน้า; body: โน้มไปทางที่ชี้เล็กน้อย
[Head/Eyes] หันตามนิ้ว; มองปลายนิ้ว
[Face] surprised → determined, natural blinking, lip sync if talking
[Speed] เร็ว 0.35 วิ
[End Pose] ชี้ค้าง
[Camera] Over shoulder ตามทิศชี้
[Transition] cut ไปสิ่งที่ถูกชี้
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-015 Hand Gestures (2.4 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] ยกหน้าท้องสลับขึ้นลง; แบมือหงาย (R15 ข้อศอกงอ); ตรง; body: กับที่
[Head/Eyes] พยักตามจังหวะพูด; มองผู้ฟัง
[Face] smile, natural blinking, lip sync if talking
[Speed] ปกติตามเสียง
[End Pose] ยืน
[Camera] Medium / Two shot
[Transition] ตามบทพูด
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-016 Head Movement (2.4 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] นิ่ง; ผ่อน; ตรง; body: กับที่
[Head/Eyes] พยัก 2 ครั้ง → ส่าย 2 ครั้ง; ตามหัว
[Face] smile → doubt, natural blinking, lip sync if talking
[Speed] ปกติ
[End Pose] ยืน
[Camera] Close up
[Transition] cut
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-017 Looking Around (3 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] ชิดตัว; กำ; ตรง; body: กับที่ บิดตัวตามหัว
[Head/Eyes] ซ้าย → ขวา → เงย; กวาดตาตามหัว
[Face] scared → doubt, natural blinking, lip sync if talking
[Speed] ช้า
[End Pose] ยืน
[Camera] Close up / POV
[Transition] cut ไปสิ่งที่เห็น
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-018 Happy (2 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] กางออกเล็กน้อย; แบมือ; เด้งปลายเท้า; body: เด้งกับที่
[Head/Eyes] เงย โยกซ้ายขวา; ตาโค้ง ^^
[Face] happy, natural blinking, lip sync if talking
[Speed] ปกติ
[End Pose] ยืน
[Camera] Medium
[Transition] blend 0.3 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-019 Sad (3 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] ห้อยชิดตัว; ปล่อยหลวม; ตรง น้ำหนักหลัง; body: ไหล่ตก หลังค่อม
[Head/Eyes] ก้ม 0.38; มองพื้น
[Face] sad, natural blinking, lip sync if talking
[Speed] ช้ามาก
[End Pose] ยืน
[Camera] High angle
[Transition] blend 0.6 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-020 Angry (2 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] กางศอก (R15 งอ 60°); กำหมัด; กระทืบเท้าซ้ายทุก 1 วิ; body: โน้มเข้าหาคู่กรณี
[Head/Eyes] ก้มคางลง จ้อง; จ้องเขม็ง
[Face] angry, natural blinking, lip sync if talking
[Speed] เร็ว สั่น
[End Pose] ยืน
[Camera] Low angle
[Transition] cut
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-021 Scared (2 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] ยกแขนบังหน้า; กำแน่น; งอเข่า (R15) ตัวสั่น; body: ห่อตัว ย่อเล็กน้อย
[Head/Eyes] ก้มหลบ; ตาโต ม่านตาเล็ก
[Face] scared, natural blinking, lip sync if talking
[Speed] สั่นเร็ว 9 Hz
[End Pose] ยืนตัวสั่น
[Camera] High angle / Close up
[Transition] blend 0.2 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-022 Shocked (1.4 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] ชูขึ้นทันที; กางนิ้ว; กระโดดถอย; body: สะดุ้งถอยหลัง 0.5 หน่วย
[Head/Eyes] เงยหงาย; ตาเบิกสุด
[Face] shock, natural blinking, lip sync if talking
[Speed] ทันที 0.15 วิ
[End Pose] ค้างตกใจ
[Camera] Snap zoom close up
[Transition] cut + SFX
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-023 Nervous (2.4 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] มือประสานหน้าท้อง; บีบนิ้ว; ชิดกัน; body: ถ่ายน้ำหนักซ้ายขวา
[Head/Eyes] สะบัดมองซ้ายขวาเร็ว; ตาไม่นิ่ง
[Face] scared (+เหงื่อ), natural blinking, lip sync if talking
[Speed] กระตุกเร็ว
[End Pose] ยืน
[Camera] Medium close up
[Transition] blend 0.3 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-024 Confused (2 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] เกาหัว → ยักไหล่; แบมือหงาย; ตรง; body: กับที่
[Head/Eyes] เอียงหัว; มองบน
[Face] doubt, natural blinking, lip sync if talking
[Speed] ปกติ
[End Pose] ยักไหล่
[Camera] Medium
[Transition] blend 0.3 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-025 Crying (2.4 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] ยกมือปิดหน้า; ปิดตา; ชิด; body: ไหล่สะอื้นขึ้นลง
[Head/Eyes] ก้ม; ตาปิด น้ำตาไหล
[Face] cry, natural blinking, lip sync if talking
[Speed] สะอื้น 2.5 Hz
[End Pose] ยืน
[Camera] Close up / High angle
[Transition] blend 0.6 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-026 Laughing (2 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] มือกุมท้อง; กุมท้อง; ตรง; body: เอนหลังเด้ง
[Head/Eyes] แหงนหัว; ตาปิดโค้ง
[Face] laugh, natural blinking, lip sync if talking
[Speed] เด้ง 2 Hz
[End Pose] ยืน
[Camera] Medium
[Transition] blend 0.3 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-027 Smiling (2 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] ห้อย; ผ่อน; ตรง; body: ผ่อนคลาย
[Head/Eyes] เอียงเล็กน้อย; หนังตาลง อ่อนโยน
[Face] smile, natural blinking, lip sync if talking
[Speed] นิ่ง
[End Pose] ยืน
[Camera] Close up
[Transition] blend 0.4 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-028 Suspicious (2.4 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] กอดอก; ซ่อนใต้แขน; ตรง; body: โน้มเข้าหา 0.2 หน่วย
[Head/Eyes] หันข้าง เหลือบมอง; หรี่ตา ยิ้มมุมปาก
[Face] smug, natural blinking, lip sync if talking
[Speed] ช้า
[End Pose] กอดอกจ้อง
[Camera] Close up 45°
[Transition] blend 0.5 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-029 Determined (1.6 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] กำหมัดยกขึ้นแล้วชี้ไปหน้า; กำ → ชี้; กางกว้างไหล่; body: กางขา ยืนมั่น
[Head/Eyes] เชิดคาง; มองไกล
[Face] determined, natural blinking, lip sync if talking
[Speed] ปกติ
[End Pose] ท่าฮีโร่
[Camera] Low angle
[Transition] cut
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-030 Handshake (2 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans); Boss (tall blocky 3D man, slicked side-part hair with grey temples, black square glasses, navy suit, red tie)
[Start Pose] ยืนหันหน้าเข้าหากัน ห่าง 2.5
[Motion] ยื่นแขนไปหน้า; จับมือเขย่า 2 ครั้ง; ตรง; body: A ซ้าย B ขวา
[Head/Eyes] มองหน้ากัน; สบตา
[Face] smile, natural blinking, lip sync if talking
[Speed] ปกติ
[End Pose] จับมือค้าง
[Camera] Two shot side
[Transition] cut
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-031 Hugging (2.4 วิ)
```
[Character Lock] Ploy (blocky 3D young woman, black bob with straight bangs and pink clip, pink blouse with white collar, purple trousers); Mint (small blocky 3D girl, high bun with orange scrunchie, mustard cardigan, intern ID lanyard, smartphone)
[Start Pose] ยืนห่างกัน
[Motion] โอบรอบตัวอีกฝ่าย; แตะหลัง; ก้าวเข้าหา; body: เดินเข้าหากันจนชิด
[Head/Eyes] เอียงหัวพิง; ปิดตา (ดีใจจนน้ำตาไหล)
[Face] happy → cry, natural blinking, lip sync if talking
[Speed] ช้า
[End Pose] กอดกันโยกเบาๆ
[Camera] Two shot / Orbit
[Transition] blend 0.5 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-032 Talking (4 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans); Ploy (blocky 3D young woman, black bob with straight bangs and pink clip, pink blouse with white collar, purple trousers)
[Start Pose] ยืนเยื้อง 30° เข้าหากัน
[Motion] คนพูดใช้มือประกอบ; แบมือ; ตรง; body: ห่าง 3.2
[Head/Eyes] คนพูดขยับหัว คนฟังพยัก; มองหน้าคู่สนทนา
[Face] smile / normal, natural blinking, lip sync if talking
[Speed] ปกติ
[End Pose] วนผลัดกันพูด
[Camera] Two shot / Shot-reverse-shot
[Transition] cut ตามผู้พูด
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-033 Arguing (3 วิ loop)
```
[Character Lock] Boss (tall blocky 3D man, slicked side-part hair with grey temples, black square glasses, navy suit, red tie); Ploy (blocky 3D young woman, black bob with straight bangs and pink clip, pink blouse with white collar, purple trousers)
[Start Pose] ยืนประจันหน้า
[Motion] ชี้หน้า / กอดอก; ชี้นิ้ว / กำหมัด; ยืนมั่น; body: ห่าง 2.6 โน้มเข้าหาตอนพูด
[Head/Eyes] ยื่นหน้า; จ้องกัน
[Face] angry, natural blinking, lip sync if talking
[Speed] เร็ว
[End Pose] วนผลัดกันชี้
[Camera] Two shot low angle
[Transition] cut ถี่ทุก 1.5 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-034 Helping (3 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans); Mint (small blocky 3D girl, high bun with orange scrunchie, mustard cardigan, intern ID lanyard, smartphone)
[Start Pose] B นั่งยองบนพื้น A ยืนก้ม
[Motion] ยื่นแขนจับกัน; จับมือดึง; B เหยียดเข่าลุก; body: A ดึง B ขึ้น
[Head/Eyes] A ก้มมอง B เงยมอง; สบตา
[Face] sad → smile, natural blinking, lip sync if talking
[Speed] ช้า
[End Pose] ยืนทั้งคู่
[Camera] Two shot side
[Transition] blend 0.5 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-035 Holding Hands (2 วิ loop)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans); Ploy (blocky 3D young woman, black bob with straight bangs and pink clip, pink blouse with white collar, purple trousers)
[Start Pose] ยืนเคียงกัน
[Motion] แขนในจับกัน แขนนอกแกว่ง; จับมือกัน; เดินจังหวะเดียวกัน; body: คู่กัน เดินหน้า 2.2 หน่วย/วิ
[Head/Eyes] หันมองกันเป็นระยะ; มองกัน
[Face] smile, natural blinking, lip sync if talking
[Speed] ปกติ
[End Pose] เดินจูงมือ (วน)
[Camera] Front tracking
[Transition] blend 0.3 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-036 Opening Door (3 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืนห่างประตู 2 ก้าว
[Motion] เอื้อมจับลูกบิด ผลักออก; จับลูกบิด; เดิน → หยุด → ก้าว; body: เดินเข้า → หยุด → ผลัก → เดินผ่าน
[Head/Eyes] มองลูกบิด → มองช่องประตู; ตามมือ
[Face] doubt → surprised, natural blinking, lip sync if talking
[Speed] ช้า
[End Pose] ก้าวผ่านประตู
[Camera] Over shoulder / Behind
[Transition] cut ไปอีกฝั่ง
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-037 Picking Up Objects (2.6 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืนหน้ากล่อง
[Motion] สองมือจับข้างกล่อง; ประคอง; R15 ย่อเข่า หลังตรง · R6 ก้มทั้งตัว; body: ย่อ → ยกขึ้น
[Head/Eyes] ก้มมองกล่อง → มองหน้า; มองของ
[Face] determined → happy, natural blinking, lip sync if talking
[Speed] ช้า
[End Pose] ถือกล่องระดับอก
[Camera] Medium side
[Transition] blend 0.4 วิ
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-038 Sitting Together (3 วิ loop)
```
[Character Lock] Ploy (blocky 3D young woman, black bob with straight bangs and pink clip, pink blouse with white collar, purple trousers); Mint (small blocky 3D girl, high bun with orange scrunchie, mustard cardigan, intern ID lanyard, smartphone)
[Start Pose] นั่งข้างกันบนม้านั่ง
[Motion] วางบนตัก; วางบนต้นขา; นั่ง (R15 เข่า 90°); body: ไหล่ห่าง 2.3
[Head/Eyes] หันเข้าหากัน; มองหน้ากัน
[Face] smile / laugh, natural blinking, lip sync if talking
[Speed] นิ่ง
[End Pose] นั่ง (วน)
[Camera] Front wide
[Transition] cut
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-039 Looking At Each Other (3 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans); Ploy (blocky 3D young woman, black bob with straight bangs and pink clip, pink blouse with white collar, purple trousers)
[Start Pose] ยืนหันหน้ากล้อง
[Motion] ห้อย → A เกาหัว; ผ่อน; ตรง; body: ห่าง 3
[Head/Eyes] ค่อยๆ หันมาเจอกัน; สบตา 1 วิ → หลบตา
[Face] surprised → smile, natural blinking, lip sync if talking
[Speed] ช้า
[End Pose] B หันหลบ (เขิน)
[Camera] Two shot / Close up สลับ
[Transition] cut ตอนสบตา
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-040 Chase (1.2 วิ loop)
```
[Character Lock] Mint (small blocky 3D girl, high bun with orange scrunchie, mustard cardigan, intern ID lanyard, smartphone); The Faceless (very tall blocky figure, black hood, blank pale face, long black suit)
[Start Pose] A วิ่งนำ B เดินตาม
[Motion] A แกว่งสุด · B ยื่นมือมา; A กางนิ้ว · B นิ้วงอ; A วิ่งสุดแรง · B ก้าวช้า; body: A หน้า B หลัง ระยะเท่าเดิม (B ไม่เคยวิ่ง)
[Head/Eyes] A เหลียวหลัง · B เอียงหัว; A มองหลัง
[Face] A scared · B ไร้หน้า, natural blinking, lip sync if talking
[Speed] เร็ว / ช้า (ตัดกัน)
[End Pose] วน
[Camera] Low tracking / Front dolly
[Transition] cut สลับหน้า-หลัง
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-041 Dodge (1.2 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] กางทรงตัว; กางนิ้ว; กระโดดเฉียง → ย่อ; body: เอียงตัวหลบไปซ้าย 1.6 หน่วย
[Head/Eyes] หันตามสิ่งที่พุ่งมา; ตาตามวัตถุ
[Face] shock → determined, natural blinking, lip sync if talking
[Speed] เร็ว 0.3 วิ
[End Pose] ย่อพร้อมสู้
[Camera] Front + Slow motion
[Transition] speed ramp 1x→0.25x→1x
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-042 Defensive Pose (1 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] ไขว้แขนบังหน้า; กำ; ย่อ ขาหน้าขาหลัง; body: ถอยน้ำหนักไปหลัง
[Head/Eyes] ก้มหลังแขน; มองผ่านแขน
[Face] scared → determined, natural blinking, lip sync if talking
[Speed] เร็ว
[End Pose] การ์ดค้าง
[Camera] Low angle front
[Transition] cut
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-043 Fight Choreography (3.2 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ยืน
[Motion] การ์ด → ต่อยตรงขวา → การ์ด; กำหมัด; เตะหน้าขวา → กลับการ์ด; body: กับที่ หันหน้าคู่ต่อสู้
[Head/Eyes] จ้องหน้า; มองเป้า
[Face] determined → smug, natural blinking, lip sync if talking
[Speed] เร็ว เป็นจังหวะ
[End Pose] ยืนผ่อน (จบท่า)
[Camera] Wide 45° (ไม่โชว์การปะทะ)
[Transition] cut ตามจังหวะท่า
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-044 Surprise Reaction (1.2 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] หันข้าง
[Motion] ชูมือ; กางนิ้ว; กระโดดเล็กน้อย; body: หมุนขวับ 100°
[Head/Eyes] หัวนำก่อนตัว; ตาเบิก
[Face] shock, natural blinking, lip sync if talking
[Speed] ทันที 0.25 วิ
[End Pose] ตกใจหันหน้ากล้อง
[Camera] Snap zoom / Whip pan
[Transition] cut + hit SFX
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-045 Slow Motion (3 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] ย่อพร้อมพุ่ง
[Motion] เหยียดไปหน้า; กางนิ้ว; เหยียดตรงไปหลัง; body: พุ่งไปหน้า 3 หน่วย สูง 2.2
[Head/Eyes] เงยมองเป้า; ตาเบิก
[Face] shock, natural blinking, lip sync if talking
[Speed] สโลว์ 0.25x (เรนเดอร์จริง 12 วิ)
[End Pose] ลงพื้น
[Camera] Side tracking + speed ramp
[Transition] ramp เข้า-ออก
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-046 Dramatic Reveal (3 วิ)
```
[Character Lock] Boss (tall blocky 3D man, slicked side-part hair with grey temples, black square glasses, navy suit, red tie)
[Start Pose] หันหลังให้กล้อง
[Motion] ยกมือขยับแว่น; แตะกรอบแว่น; ยืนนิ่ง; body: หมุนช้า 180°
[Head/Eyes] หัวหันทีหลังตัว (ยั่วให้รอ); มองกล้อง
[Face] smug, natural blinking, lip sync if talking
[Speed] ช้ามาก
[End Pose] หันหน้า ยิ้มมุมปาก
[Camera] Slow push in / Rim light
[Transition] hold + music hit
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-047 Hero Entrance (3 วิ)
```
[Character Lock] Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)
[Start Pose] เดินมาจากหลังฉาก
[Motion] แกว่งช้า → ชี้ไปหน้า; กำ → ชี้; ก้าวมั่น → กางขา; body: เดินช้า 3 หน่วย หยุดกลางเฟรม
[Head/Eyes] เชิด; มองไกล
[Face] determined, natural blinking, lip sync if talking
[Speed] ช้า 1.5 หน่วย/วิ
[End Pose] ท่าฮีโร่
[Camera] Low angle front + backlight
[Transition] slow-mo ตอนหยุด
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```
### MO-048 Villain Entrance (4 วิ)
```
[Character Lock] The Faceless (very tall blocky figure, black hood, blank pale face, long black suit)
[Start Pose] ออกจากความมืด
[Motion] ห้อยนิ่ง แล้วยกนิดเดียว; นิ้วงอ; ก้าวสั้น เงียบ; body: เดินช้ามาก ไม่แกว่งแขน
[Head/Eyes] หัวค่อยๆ เอียงจนสุด; ไม่มีตา (ไร้หน้า)
[Face] blank → smile, natural blinking, lip sync if talking
[Speed] ช้ามาก 1 หน่วย/วิ
[End Pose] ยืนนิ่ง ยิ้มกว้าง
[Camera] Front low + fog + flicker
[Transition] cut to black
[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter
[Aspect Ratio] 9:16
```