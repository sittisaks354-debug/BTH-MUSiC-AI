# Motion Library — คลังท่าทางและการแสดง (48 ท่า)
ทุกท่าเป็นโค้ดจริงใน `lift3d/motion.js` (เล่นได้ทันทีใน `lift3d/movie.html` / `motion_sheet.html`) · ภาพอ้างอิง: `output/motion/`
หน่วยมุม: pitch/roll เป็นองศา · pitch ติดลบ = ยื่นไปข้างหน้า · ตัวละครหันหน้า +z · เท้าถูกยึดกับพื้นอัตโนมัติทุกเฟรม (ไม่ลอย ไม่จม)


## BODY ANIMATION

### MO-001 Idle — ยืนหายใจ
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-001` (`idle`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 3 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืนตรง |
| Ending Pose | ยืนตรง (วนได้) |
| Body Position | ยืนกับที่ น้ำหนักกลาง |
| Head Direction | ตรง โยกเบา ±0.04 |
| Eye Direction | มองตรง กะพริบทุก 3.6 วิ |
| Arm Movement | ห้อยข้างตัว แกว่งตามลมหายใจ |
| Hand Movement | ผ่อนคลาย |
| Leg Movement | ตรง ขนานกัน |
| Facial Expression / Emotion | normal |
| Movement Speed | นิ่ง |
| Camera Angle | Medium / Eye level |
| Transition | blend 0.4 วิ |
| Key pose (R15) | แขนซ้าย 0°/5° · แขนขวา 0°/5° · ขาซ้าย 0° · ขาขวา 0° · หัว x1° y2° z0° · ศอก 6°/6° เข่า 0°/0° · เอนตัว 1° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-002 Walking — เดิน
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-002` (`walk`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืนตรง |
| Ending Pose | ก้าวเท้าซ้ายหน้า (วน) |
| Body Position | เคลื่อนไปข้างหน้า 2.4 หน่วย/วิ |
| Head Direction | ตรง ขยับตามจังหวะ |
| Eye Direction | มองทางข้างหน้า |
| Arm Movement | แกว่งสลับกับขา 0.4 rad |
| Hand Movement | กำหลวม |
| Leg Movement | ก้าวสลับ 0.5 rad (R15 งอเข่าตอนยก) |
| Facial Expression / Emotion | normal |
| Movement Speed | ปกติ 1 ก้าว/0.5 วิ |
| Camera Angle | Side tracking / Front 3/4 |
| Transition | blend 0.3 วิ จาก idle |
| Key pose (R15) | แขนซ้าย 23°/5° · แขนขวา -23°/5° · ขาซ้าย -29° · ขาขวา 29° · หัว x-1° y0° z0° · ศอก 14°/14° เข่า 0°/0° · เอนตัว 2° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-003 Running — วิ่ง
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-003` (`run`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1.2 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืน/เดิน |
| Ending Pose | วิ่ง (วน) |
| Body Position | โน้มตัวไปหน้า 0.25 |
| Head Direction | ก้มเล็กน้อย |
| Eye Direction | มองไกลข้างหน้า |
| Arm Movement | แกว่งแรง 1.0 rad (R15 งอศอก 80°) |
| Hand Movement | กำ |
| Leg Movement | ก้าวยาว 0.9 rad (R15 ยกเข่าสูง) |
| Facial Expression / Emotion | determined |
| Movement Speed | เร็ว 6 หน่วย/วิ |
| Camera Angle | Tracking side / Low angle |
| Transition | blend 0.25 วิ |
| Key pose (R15) | แขนซ้าย 57°/5° · แขนขวา -57°/5° · ขาซ้าย -52° · ขาขวา 52° · หัว x-6° y0° z0° · ศอก 80°/80° เข่า 0°/2° · เอนตัว 14° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-004 Sprinting — วิ่งสุดแรง
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-004` (`sprint`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 0.9 วิ · วนลูป |
| Prop | - |
| Starting Pose | วิ่ง |
| Ending Pose | วิ่งสุดแรง (วน) |
| Body Position | โน้มตัวมาก 0.45 |
| Head Direction | ก้มต่ำ หน้าไปหน้า |
| Eye Direction | ตาเบิก มองหน้า |
| Arm Movement | แกว่งสุด 1.3 rad |
| Hand Movement | มือแบนตัดลม |
| Leg Movement | ก้าวสุด 1.2 rad |
| Facial Expression / Emotion | scared |
| Movement Speed | เร็วมาก 10 หน่วย/วิ |
| Camera Angle | Low tracking / Handheld |
| Transition | cut หรือ blend 0.2 วิ |
| Key pose (R15) | แขนซ้าย 74°/5° · แขนขวา -74°/5° · ขาซ้าย -68° · ขาขวา 68° · หัว x-10° y0° z0° · ศอก 92°/92° เข่า 0°/9° · เอนตัว 26° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-005 Jumping — กระโดด
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-005` (`jump`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1.3 วิ |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืน |
| Body Position | ย่อ → ลอย 1.6 หน่วย → ลงพื้น |
| Head Direction | เงยตอนลอย |
| Eye Direction | มองจุดลงพื้น |
| Arm Movement | เหวี่ยงหลัง → ชูขึ้น → กางรับตัว |
| Hand Movement | แบมือ |
| Leg Movement | ย่อ (R15 งอเข่า) → พับขา → ย่อรับแรง |
| Facial Expression / Emotion | happy |
| Movement Speed | เร็ว 1.3 วิ |
| Camera Angle | Low angle / Slow motion ได้ |
| Transition | cut ที่จุดสูงสุด หรือ blend |
| Key pose (R15) | แขนซ้าย -18°/144° · แขนขวา -18°/144° · ขาซ้าย -32° · ขาขวา 19° · หัว x0° y0° z0° · ศอก 0°/0° เข่า 44°/0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-006 Crouching — ย่อตัว/หมอบ
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-006` (`crouch`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1.2 วิ |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | หมอบนิ่ง |
| Body Position | ตัวต่ำลง ~40% |
| Head Direction | เงยมอง แล้วหันขวา |
| Eye Direction | เหลือบมองรอบ |
| Arm Movement | ยื่นหน้าเพื่อทรงตัว |
| Hand Movement | แบมือแตะเข่า |
| Leg Movement | R15 งอเข่า 120° · R6 กางขาไปหน้า (ไม่มีเข่า) |
| Facial Expression / Emotion | scared |
| Movement Speed | ช้า 0.6 วิ |
| Camera Angle | Eye level ต่ำ / Over shoulder |
| Transition | blend 0.4 วิ |
| Key pose (R15) | แขนซ้าย -34°/9° · แขนขวา -34°/9° · ขาซ้าย -69° · ขาขวา -69° · หัว x-11° y16° z0° · ศอก 40°/40° เข่า 120°/120° · เอว 26° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-007 Sitting — นั่งเก้าอี้
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-007` (`sit`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1.2 วิ |
| Prop | chair |
| Starting Pose | ยืนหน้าเก้าอี้ |
| Ending Pose | นั่ง |
| Body Position | สะโพกบนเบาะ สูง 1.2 |
| Head Direction | ตรง |
| Eye Direction | มองตรง |
| Arm Movement | วางบนตัก |
| Hand Movement | วางบนต้นขา |
| Leg Movement | R15 ต้นขาขนานพื้น เข่า 90° เท้าแตะพื้น · R6 ขายื่นตรง เท้าลอย (ลักษณะของ R6) |
| Facial Expression / Emotion | smile |
| Movement Speed | ช้า 1.2 วิ |
| Camera Angle | Medium side / Front |
| Transition | blend 0.5 วิ |
| Key pose (R15) | แขนซ้าย -31°/3° · แขนขวา -31°/3° · ขาซ้าย -89° · ขาขวา -89° · หัว x0° y0° z0° · ศอก 51°/51° เข่า 89°/89° · เอนตัว 0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-008 Standing — ลุกขึ้นยืน
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-008` (`standup`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1.2 วิ |
| Prop | chair |
| Starting Pose | นั่ง |
| Ending Pose | ยืนตรง |
| Body Position | ดันตัวขึ้นจากเก้าอี้ |
| Head Direction | ก้มตอนดันตัว แล้วตั้งตรง |
| Eye Direction | มองหน้า |
| Arm Movement | ดันจากตัก |
| Hand Movement | ยันต้นขา |
| Leg Movement | เหยียดเข่าจาก 90° เป็น 0° |
| Facial Expression / Emotion | normal |
| Movement Speed | ปกติ 1.2 วิ |
| Camera Angle | Medium side |
| Transition | blend 0.3 วิ |
| Key pose (R15) | แขนซ้าย -16°/6° · แขนขวา -16°/6° · ขาซ้าย -49° · ขาขวา -49° · หัว x0° y0° z0° · ศอก 0°/0° เข่า 60°/60° · เอว 27° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-009 Turning — หันหลัง/หมุนตัว
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-009` (`turn`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1.2 วิ |
| Prop | - |
| Starting Pose | หันหน้ากล้อง |
| Ending Pose | หันหลังให้กล้อง |
| Body Position | หมุน 180° กับที่ |
| Head Direction | หัวนำ 0.5 rad ก่อนตัว |
| Eye Direction | มองไปทางที่จะหัน |
| Arm Movement | ตามตัว |
| Hand Movement | ผ่อน |
| Leg Movement | ก้าวหมุน 2 จังหวะ |
| Facial Expression / Emotion | doubt |
| Movement Speed | ปกติ 1.2 วิ |
| Camera Angle | Front medium |
| Transition | blend 0.3 วิ |
| Key pose (R15) | แขนซ้าย 0°/3° · แขนขวา 0°/3° · ขาซ้าย -5° · ขาขวา 2° · หัว x0° y21° z0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-010 Falling — ตกจากที่สูง
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-010` (`fall`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1.6 วิ |
| Prop | - |
| Starting Pose | ลอยกลางอากาศ |
| Ending Pose | ยืนมึน |
| Body Position | ตกจากสูง 4 หน่วย ลงพื้น |
| Head Direction | สะบัดไปมา |
| Eye Direction | ตาเบิก → มึน |
| Arm Movement | ตะกุยอากาศสลับ |
| Hand Movement | กางนิ้ว |
| Leg Movement | ถีบสลับ → ย่อรับแรง |
| Facial Expression / Emotion | shock → dizzy |
| Movement Speed | เร็ว (แรงโน้มถ่วง) |
| Camera Angle | Low angle / Top down |
| Transition | cut + shake ตอนลงพื้น |
| Key pose (R15) | แขนซ้าย -38°/103° · แขนขวา 7°/145° · ขาซ้าย -24° · ขาขวา 12° · หัว x-11° y0° z9° · ศอก 0°/0° เข่า 37°/10° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-011 Crawling — คลาน
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-011` (`crawl`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2.4 วิ · วนลูป |
| Prop | - |
| Starting Pose | หมอบ |
| Ending Pose | คลาน (วน) |
| Body Position | ลำตัวขนานพื้น เคลื่อน 0.8 หน่วย/วิ |
| Head Direction | เงยหน้ามองไปข้างหน้า |
| Eye Direction | มองหน้า |
| Arm Movement | ยันพื้นสลับ |
| Hand Movement | วางราบกับพื้น |
| Leg Movement | R15 คุกเข่าสลับ · R6 ลากขาตรง (ท่าคลานแบบ R6) |
| Facial Expression / Emotion | scared |
| Movement Speed | ช้า |
| Camera Angle | Low angle front / Side |
| Transition | blend 0.5 วิ ผ่าน crouch |
| Key pose (R15) | แขนซ้าย -57°/6° · แขนขวา -97°/6° · ขาซ้าย -83° · ขาขวา -49° · หัว x-63° y0° z0° · ศอก 0°/0° เข่า 86°/86° · เอนตัว 77° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-012 Climbing — ปีนบันได
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-012` (`climb`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2.4 วิ · วนลูป |
| Prop | ladder |
| Starting Pose | ยืนหน้าบันได |
| Ending Pose | ปีน (วน) |
| Body Position | ขึ้น 0.75 หน่วย/วิ ชิดบันได |
| Head Direction | เงยมองขั้นถัดไป |
| Eye Direction | มองขึ้น |
| Arm Movement | เอื้อมจับขั้นสลับ |
| Hand Movement | จับขั้นบันได |
| Leg Movement | ยกเข่าเหยียบขั้นสลับ (R6 ยกขาตรง) |
| Facial Expression / Emotion | determined |
| Movement Speed | ช้า |
| Camera Angle | Low angle / Back |
| Transition | blend 0.4 วิ |
| Key pose (R15) | แขนซ้าย -171°/3° · แขนขวา -138°/3° · ขาซ้าย -50° · ขาขวา 0° · หัว x-20° y0° z0° · ศอก 0°/50° เข่า 78°/0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-013 Waving — โบกมือ
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-013` (`wave`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1.6 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืน |
| Body Position | กับที่ |
| Head Direction | เอียง 0.1 ไปทางมือ |
| Eye Direction | มองคนที่ทัก |
| Arm Movement | ยกแขนขวาเหนือหัว |
| Hand Movement | R15 โบกปลายแขนจากศอก · R6 โบกทั้งแขน |
| Leg Movement | ตรง |
| Facial Expression / Emotion | happy |
| Movement Speed | ปกติ 1.25 ครั้ง/วิ |
| Camera Angle | Medium front |
| Transition | blend 0.3 วิ |
| Key pose (R15) | แขนซ้าย 0°/5° · แขนขวา -11°/146° · ขาซ้าย 0° · ขาขวา 0° · หัว x0° y-6° z6° · ศอก 0°/52° เข่า 0°/0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-014 Pointing — ชี้นิ้ว
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-014` (`point`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1.2 วิ |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ชี้ค้าง |
| Body Position | โน้มไปทางที่ชี้เล็กน้อย |
| Head Direction | หันตามนิ้ว |
| Eye Direction | มองปลายนิ้ว |
| Arm Movement | เหยียดแขนขวาตรงไปหน้า |
| Hand Movement | ชี้นิ้วเดียว |
| Leg Movement | ตรง ถ่ายน้ำหนักไปหน้า |
| Facial Expression / Emotion | surprised → determined |
| Movement Speed | เร็ว 0.35 วิ |
| Camera Angle | Over shoulder ตามทิศชี้ |
| Transition | cut ไปสิ่งที่ถูกชี้ |
| Key pose (R15) | แขนซ้าย 0°/3° · แขนขวา -89°/7° · ขาซ้าย 0° · ขาขวา 0° · หัว x0° y-14° z0° · เอนตัว 3° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-015 Hand Gestures — ท่ามือประกอบการพูด
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-015` (`gesture`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2.4 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืน |
| Body Position | กับที่ |
| Head Direction | พยักตามจังหวะพูด |
| Eye Direction | มองผู้ฟัง |
| Arm Movement | ยกหน้าท้องสลับขึ้นลง |
| Hand Movement | แบมือหงาย (R15 ข้อศอกงอ) |
| Leg Movement | ตรง |
| Facial Expression / Emotion | smile |
| Movement Speed | ปกติตามเสียง |
| Camera Angle | Medium / Two shot |
| Transition | ตามบทพูด |
| Key pose (R15) | แขนซ้าย -41°/17° · แขนขวา -33°/17° · ขาซ้าย 0° · ขาขวา 0° · หัว x0° y4° z2° · ศอก 41°/62° เข่า 0°/0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-016 Head Movement — พยักหน้า/ส่ายหน้า
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-016` (`head`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2.4 วิ |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืน |
| Body Position | กับที่ |
| Head Direction | พยัก 2 ครั้ง → ส่าย 2 ครั้ง |
| Eye Direction | ตามหัว |
| Arm Movement | นิ่ง |
| Hand Movement | ผ่อน |
| Leg Movement | ตรง |
| Facial Expression / Emotion | smile → doubt |
| Movement Speed | ปกติ |
| Camera Angle | Close up |
| Transition | cut |
| Key pose (R15) | แขนซ้าย 0°/3° · แขนขวา 0°/3° · ขาซ้าย 0° · ขาขวา 0° · หัว x0° y0° z0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-017 Looking Around — มองรอบตัว
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-017` (`look`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 3 วิ |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืน |
| Body Position | กับที่ บิดตัวตามหัว |
| Head Direction | ซ้าย → ขวา → เงย |
| Eye Direction | กวาดตาตามหัว |
| Arm Movement | ชิดตัว |
| Hand Movement | กำ |
| Leg Movement | ตรง |
| Facial Expression / Emotion | scared → doubt |
| Movement Speed | ช้า |
| Camera Angle | Close up / POV |
| Transition | cut ไปสิ่งที่เห็น |
| Key pose (R15) | แขนซ้าย 0°/3° · แขนขวา 0°/3° · ขาซ้าย 0° · ขาขวา 0° · หัว x-3° y40° z0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |


## EMOTIONAL ACTING

### MO-018 Happy — ดีใจ
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-018` (`happy`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืน |
| Body Position | เด้งกับที่ |
| Head Direction | เงย โยกซ้ายขวา |
| Eye Direction | ตาโค้ง ^^ |
| Arm Movement | กางออกเล็กน้อย |
| Hand Movement | แบมือ |
| Leg Movement | เด้งปลายเท้า |
| Facial Expression / Emotion | happy |
| Movement Speed | ปกติ |
| Camera Angle | Medium |
| Transition | blend 0.3 วิ |
| Key pose (R15) | แขนซ้าย -17°/29° · แขนขวา -17°/29° · ขาซ้าย 0° · ขาขวา 0° · หัว x-5° y0° z5° · ศอก 29°/29° เข่า 0°/0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-019 Sad — เศร้า
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-019` (`sad`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 3 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืน |
| Body Position | ไหล่ตก หลังค่อม |
| Head Direction | ก้ม 0.38 |
| Eye Direction | มองพื้น |
| Arm Movement | ห้อยชิดตัว |
| Hand Movement | ปล่อยหลวม |
| Leg Movement | ตรง น้ำหนักหลัง |
| Facial Expression / Emotion | sad |
| Movement Speed | ช้ามาก |
| Camera Angle | High angle |
| Transition | blend 0.6 วิ |
| Key pose (R15) | แขนซ้าย 3°/-1° · แขนขวา 3°/-1° · ขาซ้าย 0° · ขาขวา 0° · หัว x22° y3° z0° · ศอก 9°/9° เข่า 0°/0° · เอนตัว 6° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-020 Angry — โกรธ
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-020` (`angry`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืน |
| Body Position | โน้มเข้าหาคู่กรณี |
| Head Direction | ก้มคางลง จ้อง |
| Eye Direction | จ้องเขม็ง |
| Arm Movement | กางศอก (R15 งอ 60°) |
| Hand Movement | กำหมัด |
| Leg Movement | กระทืบเท้าซ้ายทุก 1 วิ |
| Facial Expression / Emotion | angry |
| Movement Speed | เร็ว สั่น |
| Camera Angle | Low angle |
| Transition | cut |
| Key pose (R15) | แขนซ้าย 6°/17° · แขนขวา 6°/17° · ขาซ้าย 0° · ขาขวา 0° · หัว x5° y0° z0° · ศอก 57°/57° เข่า 0°/0° · เอนตัว 7° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-021 Scared — กลัว
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-021` (`scared`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืนตัวสั่น |
| Body Position | ห่อตัว ย่อเล็กน้อย |
| Head Direction | ก้มหลบ |
| Eye Direction | ตาโต ม่านตาเล็ก |
| Arm Movement | ยกแขนบังหน้า |
| Hand Movement | กำแน่น |
| Leg Movement | งอเข่า (R15) ตัวสั่น |
| Facial Expression / Emotion | scared |
| Movement Speed | สั่นเร็ว 9 Hz |
| Camera Angle | High angle / Close up |
| Transition | blend 0.2 วิ |
| Key pose (R15) | แขนซ้าย -86°/-26° · แขนขวา -86°/-26° · ขาซ้าย -14° · ขาขวา -14° · หัว x9° y0° z0° · ศอก 97°/97° เข่า 26°/26° · เอว 9° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-022 Shocked — ตกใจ
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-022` (`shocked`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1.4 วิ |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ค้างตกใจ |
| Body Position | สะดุ้งถอยหลัง 0.5 หน่วย |
| Head Direction | เงยหงาย |
| Eye Direction | ตาเบิกสุด |
| Arm Movement | ชูขึ้นทันที |
| Hand Movement | กางนิ้ว |
| Leg Movement | กระโดดถอย |
| Facial Expression / Emotion | shock |
| Movement Speed | ทันที 0.15 วิ |
| Camera Angle | Snap zoom close up |
| Transition | cut + SFX |
| Key pose (R15) | แขนซ้าย -44°/130° · แขนขวา -44°/130° · ขาซ้าย 0° · ขาขวา 0° · หัว x-5° y0° z0° · เอนตัว -7° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-023 Nervous — ประหม่า
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-023` (`nervous`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2.4 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืน |
| Body Position | ถ่ายน้ำหนักซ้ายขวา |
| Head Direction | สะบัดมองซ้ายขวาเร็ว |
| Eye Direction | ตาไม่นิ่ง |
| Arm Movement | มือประสานหน้าท้อง |
| Hand Movement | บีบนิ้ว |
| Leg Movement | ชิดกัน |
| Facial Expression / Emotion | scared (+เหงื่อ) |
| Movement Speed | กระตุกเร็ว |
| Camera Angle | Medium close up |
| Transition | blend 0.3 วิ |
| Key pose (R15) | แขนซ้าย -32°/-23° · แขนขวา -32°/-23° · ขาซ้าย 0° · ขาขวา 0° · หัว x6° y-13° z0° · ศอก 52°/52° เข่า 0°/0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-024 Confused — งง
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-024` (`confused`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2 วิ |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยักไหล่ |
| Body Position | กับที่ |
| Head Direction | เอียงหัว |
| Eye Direction | มองบน |
| Arm Movement | เกาหัว → ยักไหล่ |
| Hand Movement | แบมือหงาย |
| Leg Movement | ตรง |
| Facial Expression / Emotion | doubt |
| Movement Speed | ปกติ |
| Camera Angle | Medium |
| Transition | blend 0.3 วิ |
| Key pose (R15) | แขนซ้าย -22°/31° · แขนขวา -40°/31° · ขาซ้าย 0° · ขาขวา 0° · หัว x0° y0° z8° · ศอก 0°/14° เข่า 0°/0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-025 Crying — ร้องไห้
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-025` (`crying`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2.4 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืน |
| Body Position | ไหล่สะอื้นขึ้นลง |
| Head Direction | ก้ม |
| Eye Direction | ตาปิด น้ำตาไหล |
| Arm Movement | ยกมือปิดหน้า |
| Hand Movement | ปิดตา |
| Leg Movement | ชิด |
| Facial Expression / Emotion | cry |
| Movement Speed | สะอื้น 2.5 Hz |
| Camera Angle | Close up / High angle |
| Transition | blend 0.6 วิ |
| Key pose (R15) | แขนซ้าย -115°/-32° · แขนขวา -115°/-32° · ขาซ้าย 0° · ขาขวา 0° · หัว x20° y0° z0° · ศอก 109°/109° เข่า 0°/0° · เอนตัว 6° · เอว 9° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-026 Laughing — หัวเราะ
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-026` (`laughing`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืน |
| Body Position | เอนหลังเด้ง |
| Head Direction | แหงนหัว |
| Eye Direction | ตาปิดโค้ง |
| Arm Movement | มือกุมท้อง |
| Hand Movement | กุมท้อง |
| Leg Movement | ตรง |
| Facial Expression / Emotion | laugh |
| Movement Speed | เด้ง 2 Hz |
| Camera Angle | Medium |
| Transition | blend 0.3 วิ |
| Key pose (R15) | แขนซ้าย -11°/11° · แขนขวา -29°/-11° · ขาซ้าย 0° · ขาขวา 0° · หัว x-14° y0° z-2° · ศอก 0°/80° เข่า 0°/0° · เอนตัว -11° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-027 Smiling — ยิ้ม
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-027` (`smiling`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืน |
| Body Position | ผ่อนคลาย |
| Head Direction | เอียงเล็กน้อย |
| Eye Direction | หนังตาลง อ่อนโยน |
| Arm Movement | ห้อย |
| Hand Movement | ผ่อน |
| Leg Movement | ตรง |
| Facial Expression / Emotion | smile |
| Movement Speed | นิ่ง |
| Camera Angle | Close up |
| Transition | blend 0.4 วิ |
| Key pose (R15) | แขนซ้าย 0°/5° · แขนขวา 0°/5° · ขาซ้าย 0° · ขาขวา 0° · หัว x-2° y6° z6° · ศอก 9°/9° เข่า 0°/0° · เอนตัว 1° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-028 Suspicious — สงสัย/จับผิด
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-028` (`suspicious`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2.4 วิ |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | กอดอกจ้อง |
| Body Position | โน้มเข้าหา 0.2 หน่วย |
| Head Direction | หันข้าง เหลือบมอง |
| Eye Direction | หรี่ตา ยิ้มมุมปาก |
| Arm Movement | กอดอก |
| Hand Movement | ซ่อนใต้แขน |
| Leg Movement | ตรง |
| Facial Expression / Emotion | smug |
| Movement Speed | ช้า |
| Camera Angle | Close up 45° |
| Transition | blend 0.5 วิ |
| Key pose (R15) | แขนซ้าย -26°/-22° · แขนขวา -23°/-22° · ขาซ้าย 0° · ขาขวา 0° · หัว x1° y21° z-4° · ศอก 100°/95° เข่า 0°/0° · เอนตัว 6° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-029 Determined — มุ่งมั่น
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-029` (`determined`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1.6 วิ |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ท่าฮีโร่ |
| Body Position | กางขา ยืนมั่น |
| Head Direction | เชิดคาง |
| Eye Direction | มองไกล |
| Arm Movement | กำหมัดยกขึ้นแล้วชี้ไปหน้า |
| Hand Movement | กำ → ชี้ |
| Leg Movement | กางกว้างไหล่ |
| Facial Expression / Emotion | determined |
| Movement Speed | ปกติ |
| Camera Angle | Low angle |
| Transition | cut |
| Key pose (R15) | แขนซ้าย 14°/19° · แขนขวา -86°/3° · ขาซ้าย 0° · ขาขวา 0° · หัว x-3° y4° z0° · ศอก 0°/29° เข่า 0°/0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |


## INTERACTION

### MO-030 Handshake — จับมือ
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-030` (`handshake`) |
| Character ID | ต้น BX-01, พี่บอส BX-03  ·  ท่าคู่ A/B |
| Duration | 2 วิ |
| Prop | - |
| Starting Pose | ยืนหันหน้าเข้าหากัน ห่าง 2.5 |
| Ending Pose | จับมือค้าง |
| Body Position | A ซ้าย B ขวา |
| Head Direction | มองหน้ากัน |
| Eye Direction | สบตา |
| Arm Movement | ยื่นแขนไปหน้า |
| Hand Movement | จับมือเขย่า 2 ครั้ง |
| Leg Movement | ตรง |
| Facial Expression / Emotion | smile |
| Movement Speed | ปกติ |
| Camera Angle | Two shot side |
| Transition | cut |
| Key pose (R15) | แขนซ้าย 0°/3° · แขนขวา -72°/1° · ขาซ้าย 0° · ขาขวา 0° · หัว x0° y0° z0° · ศอก 0°/11° เข่า 0°/0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-031 Hugging — กอด
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-031` (`hug`) |
| Character ID | พลอย BX-02, น้องมิ้น BX-04  ·  ท่าคู่ A/B |
| Duration | 2.4 วิ |
| Prop | - |
| Starting Pose | ยืนห่างกัน |
| Ending Pose | กอดกันโยกเบาๆ |
| Body Position | เดินเข้าหากันจนชิด |
| Head Direction | เอียงหัวพิง |
| Eye Direction | ปิดตา (ดีใจจนน้ำตาไหล) |
| Arm Movement | โอบรอบตัวอีกฝ่าย |
| Hand Movement | แตะหลัง |
| Leg Movement | ก้าวเข้าหา |
| Facial Expression / Emotion | happy → cry |
| Movement Speed | ช้า |
| Camera Angle | Two shot / Orbit |
| Transition | blend 0.5 วิ |
| Key pose (R15) | แขนซ้าย -72°/-32° · แขนขวา -72°/-32° · ขาซ้าย 0° · ขาขวา 0° · หัว x6° y0° z9° · ศอก 52°/52° เข่า 0°/0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-032 Talking — คุยกัน
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-032` (`talking`) |
| Character ID | ต้น BX-01, พลอย BX-02  ·  ท่าคู่ A/B |
| Duration | 4 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืนเยื้อง 30° เข้าหากัน |
| Ending Pose | วนผลัดกันพูด |
| Body Position | ห่าง 3.2 |
| Head Direction | คนพูดขยับหัว คนฟังพยัก |
| Eye Direction | มองหน้าคู่สนทนา |
| Arm Movement | คนพูดใช้มือประกอบ |
| Hand Movement | แบมือ |
| Leg Movement | ตรง |
| Facial Expression / Emotion | smile / normal |
| Movement Speed | ปกติ |
| Camera Angle | Two shot / Shot-reverse-shot |
| Transition | cut ตามผู้พูด |
| Key pose (R15) | แขนซ้าย -34°/17° · แขนขวา -49°/17° · ขาซ้าย 0° · ขาขวา 0° · หัว x0° y0° z-2° · ศอก 52°/52° เข่า 0°/0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-033 Arguing — ทะเลาะกัน
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-033` (`arguing`) |
| Character ID | พี่บอส BX-03, พลอย BX-02  ·  ท่าคู่ A/B |
| Duration | 3 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืนประจันหน้า |
| Ending Pose | วนผลัดกันชี้ |
| Body Position | ห่าง 2.6 โน้มเข้าหาตอนพูด |
| Head Direction | ยื่นหน้า |
| Eye Direction | จ้องกัน |
| Arm Movement | ชี้หน้า / กอดอก |
| Hand Movement | ชี้นิ้ว / กำหมัด |
| Leg Movement | ยืนมั่น |
| Facial Expression / Emotion | angry |
| Movement Speed | เร็ว |
| Camera Angle | Two shot low angle |
| Transition | cut ถี่ทุก 1.5 วิ |
| Key pose (R15) | แขนซ้าย 6°/17° · แขนขวา -86°/6° · ขาซ้าย 0° · ขาขวา 0° · หัว x0° y0° z0° · ศอก 57°/0° เข่า 0°/0° · เอนตัว 10° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-034 Helping — ช่วยพยุงลุก
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-034` (`helping`) |
| Character ID | ต้น BX-01, น้องมิ้น BX-04  ·  ท่าคู่ A/B |
| Duration | 3 วิ |
| Prop | - |
| Starting Pose | B นั่งยองบนพื้น A ยืนก้ม |
| Ending Pose | ยืนทั้งคู่ |
| Body Position | A ดึง B ขึ้น |
| Head Direction | A ก้มมอง B เงยมอง |
| Eye Direction | สบตา |
| Arm Movement | ยื่นแขนจับกัน |
| Hand Movement | จับมือดึง |
| Leg Movement | B เหยียดเข่าลุก |
| Facial Expression / Emotion | sad → smile |
| Movement Speed | ช้า |
| Camera Angle | Two shot side |
| Transition | blend 0.5 วิ |
| Key pose (R15) | แขนซ้าย 0°/3° · แขนขวา -66°/3° · ขาซ้าย 0° · ขาขวา 0° · หัว x17° y0° z0° · ศอก 0°/6° เข่า 0°/0° · เอนตัว 11° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-035 Holding Hands — จูงมือเดิน
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-035` (`holdhands`) |
| Character ID | ต้น BX-01, พลอย BX-02  ·  ท่าคู่ A/B |
| Duration | 2 วิ · วนลูป |
| Prop | - |
| Starting Pose | ยืนเคียงกัน |
| Ending Pose | เดินจูงมือ (วน) |
| Body Position | คู่กัน เดินหน้า 2.2 หน่วย/วิ |
| Head Direction | หันมองกันเป็นระยะ |
| Eye Direction | มองกัน |
| Arm Movement | แขนในจับกัน แขนนอกแกว่ง |
| Hand Movement | จับมือกัน |
| Leg Movement | เดินจังหวะเดียวกัน |
| Facial Expression / Emotion | smile |
| Movement Speed | ปกติ |
| Camera Angle | Front tracking |
| Transition | blend 0.3 วิ |
| Key pose (R15) | แขนซ้าย 17°/5° · แขนขวา -9°/-13° · ขาซ้าย -26° · ขาขวา 26° · หัว x0° y14° z0° · ศอก 11°/17° เข่า 0°/0° · เอนตัว 2° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-036 Opening Door — เปิดประตู
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-036` (`door`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 3 วิ |
| Prop | door |
| Starting Pose | ยืนห่างประตู 2 ก้าว |
| Ending Pose | ก้าวผ่านประตู |
| Body Position | เดินเข้า → หยุด → ผลัก → เดินผ่าน |
| Head Direction | มองลูกบิด → มองช่องประตู |
| Eye Direction | ตามมือ |
| Arm Movement | เอื้อมจับลูกบิด ผลักออก |
| Hand Movement | จับลูกบิด |
| Leg Movement | เดิน → หยุด → ก้าว |
| Facial Expression / Emotion | doubt → surprised |
| Movement Speed | ช้า |
| Camera Angle | Over shoulder / Behind |
| Transition | cut ไปอีกฝั่ง |
| Key pose (R15) | แขนซ้าย 0°/3° · แขนขวา -77°/9° · ขาซ้าย 0° · ขาขวา 0° · หัว x0° y-6° z0° · ศอก 0°/17° เข่า 0°/0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-037 Picking Up Objects — หยิบของจากพื้น
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-037` (`pickup`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 2.6 วิ |
| Prop | box |
| Starting Pose | ยืนหน้ากล่อง |
| Ending Pose | ถือกล่องระดับอก |
| Body Position | ย่อ → ยกขึ้น |
| Head Direction | ก้มมองกล่อง → มองหน้า |
| Eye Direction | มองของ |
| Arm Movement | สองมือจับข้างกล่อง |
| Hand Movement | ประคอง |
| Leg Movement | R15 ย่อเข่า หลังตรง · R6 ก้มทั้งตัว |
| Facial Expression / Emotion | determined → happy |
| Movement Speed | ช้า |
| Camera Angle | Medium side |
| Transition | blend 0.4 วิ |
| Key pose (R15) | แขนซ้าย -43°/-9° · แขนขวา -43°/-9° · ขาซ้าย -63° · ขาขวา -63° · หัว x23° y0° z0° · ศอก 11°/11° เข่า 109°/109° · เอว 43° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-038 Sitting Together — นั่งด้วยกัน
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-038` (`sittogether`) |
| Character ID | พลอย BX-02, น้องมิ้น BX-04  ·  ท่าคู่ A/B |
| Duration | 3 วิ · วนลูป |
| Prop | bench |
| Starting Pose | นั่งข้างกันบนม้านั่ง |
| Ending Pose | นั่ง (วน) |
| Body Position | ไหล่ห่าง 2.3 |
| Head Direction | หันเข้าหากัน |
| Eye Direction | มองหน้ากัน |
| Arm Movement | วางบนตัก |
| Hand Movement | วางบนต้นขา |
| Leg Movement | นั่ง (R15 เข่า 90°) |
| Facial Expression / Emotion | smile / laugh |
| Movement Speed | นิ่ง |
| Camera Angle | Front wide |
| Transition | cut |
| Key pose (R15) | แขนซ้าย -32°/3° · แขนขวา -32°/3° · ขาซ้าย -90° · ขาขวา -90° · หัว x0° y26° z3° · ศอก 52°/52° เข่า 90°/90° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-039 Looking At Each Other — มองหน้ากัน
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-039` (`lookeach`) |
| Character ID | ต้น BX-01, พลอย BX-02  ·  ท่าคู่ A/B |
| Duration | 3 วิ |
| Prop | - |
| Starting Pose | ยืนหันหน้ากล้อง |
| Ending Pose | B หันหลบ (เขิน) |
| Body Position | ห่าง 3 |
| Head Direction | ค่อยๆ หันมาเจอกัน |
| Eye Direction | สบตา 1 วิ → หลบตา |
| Arm Movement | ห้อย → A เกาหัว |
| Hand Movement | ผ่อน |
| Leg Movement | ตรง |
| Facial Expression / Emotion | surprised → smile |
| Movement Speed | ช้า |
| Camera Angle | Two shot / Close up สลับ |
| Transition | cut ตอนสบตา |
| Key pose (R15) | แขนซ้าย 0°/0° · แขนขวา 0°/3° · ขาซ้าย 0° · ขาขวา 0° · หัว x-3° y0° z6° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |


## CINEMATIC ACTION

### MO-040 Chase — ไล่ล่า
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-040` (`chase`) |
| Character ID | น้องมิ้น BX-04, ผู้ไร้หน้า BX-99  ·  ท่าคู่ A/B |
| Duration | 1.2 วิ · วนลูป |
| Prop | - |
| Starting Pose | A วิ่งนำ B เดินตาม |
| Ending Pose | วน |
| Body Position | A หน้า B หลัง ระยะเท่าเดิม (B ไม่เคยวิ่ง) |
| Head Direction | A เหลียวหลัง · B เอียงหัว |
| Eye Direction | A มองหลัง |
| Arm Movement | A แกว่งสุด · B ยื่นมือมา |
| Hand Movement | A กางนิ้ว · B นิ้วงอ |
| Leg Movement | A วิ่งสุดแรง · B ก้าวช้า |
| Facial Expression / Emotion | A scared · B ไร้หน้า |
| Movement Speed | เร็ว / ช้า (ตัดกัน) |
| Camera Angle | Low tracking / Front dolly |
| Transition | cut สลับหน้า-หลัง |
| Key pose (R15) | แขนซ้าย 65°/5° · แขนขวา -65°/5° · ขาซ้าย -60° · ขาขวา 60° · หัว x-6° y29° z0° · ศอก 92°/92° เข่า 0°/47° · เอนตัว 23° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-041 Dodge — หลบ
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-041` (`dodge`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1.2 วิ |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ย่อพร้อมสู้ |
| Body Position | เอียงตัวหลบไปซ้าย 1.6 หน่วย |
| Head Direction | หันตามสิ่งที่พุ่งมา |
| Eye Direction | ตาตามวัตถุ |
| Arm Movement | กางทรงตัว |
| Hand Movement | กางนิ้ว |
| Leg Movement | กระโดดเฉียง → ย่อ |
| Facial Expression / Emotion | shock → determined |
| Movement Speed | เร็ว 0.3 วิ |
| Camera Angle | Front + Slow motion |
| Transition | speed ramp 1x→0.25x→1x |
| Key pose (R15) | แขนซ้าย -33°/66° · แขนขวา -22°/28° · ขาซ้าย -18° · ขาขวา -1° · หัว x0° y22° z11° · ศอก 0°/0° เข่า 52°/2° · เอว 1° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-042 Defensive Pose — ตั้งการ์ด/ป้องกัน
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-042` (`defend`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1 วิ |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | การ์ดค้าง |
| Body Position | ถอยน้ำหนักไปหลัง |
| Head Direction | ก้มหลังแขน |
| Eye Direction | มองผ่านแขน |
| Arm Movement | ไขว้แขนบังหน้า |
| Hand Movement | กำ |
| Leg Movement | ย่อ ขาหน้าขาหลัง |
| Facial Expression / Emotion | scared → determined |
| Movement Speed | เร็ว |
| Camera Angle | Low angle front |
| Transition | cut |
| Key pose (R15) | แขนซ้าย -97°/-34° · แขนขวา -92°/-37° · ขาซ้าย -17° · ขาขวา -6° · หัว x9° y0° z0° · ศอก 86°/80° เข่า 29°/29° · เอนตัว -5° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-043 Fight Choreography — ท่าคาราเต้ (ไม่มีการปะทะจริง)
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-043` (`fight`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 3.2 วิ |
| Prop | - |
| Starting Pose | ยืน |
| Ending Pose | ยืนผ่อน (จบท่า) |
| Body Position | กับที่ หันหน้าคู่ต่อสู้ |
| Head Direction | จ้องหน้า |
| Eye Direction | มองเป้า |
| Arm Movement | การ์ด → ต่อยตรงขวา → การ์ด |
| Hand Movement | กำหมัด |
| Leg Movement | เตะหน้าขวา → กลับการ์ด |
| Facial Expression / Emotion | determined → smug |
| Movement Speed | เร็ว เป็นจังหวะ |
| Camera Angle | Wide 45° (ไม่โชว์การปะทะ) |
| Transition | cut ตามจังหวะท่า |
| Key pose (R15) | แขนซ้าย -74°/-17° · แขนขวา -90°/0° · ขาซ้าย -20° · ขาขวา 14° · หัว x0° y0° z0° · ศอก 97°/0° เข่า 23°/17° · เอนตัว 6° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-044 Surprise Reaction — หันขวับตกใจ
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-044` (`surprise`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 1.2 วิ |
| Prop | - |
| Starting Pose | หันข้าง |
| Ending Pose | ตกใจหันหน้ากล้อง |
| Body Position | หมุนขวับ 100° |
| Head Direction | หัวนำก่อนตัว |
| Eye Direction | ตาเบิก |
| Arm Movement | ชูมือ |
| Hand Movement | กางนิ้ว |
| Leg Movement | กระโดดเล็กน้อย |
| Facial Expression / Emotion | shock |
| Movement Speed | ทันที 0.25 วิ |
| Camera Angle | Snap zoom / Whip pan |
| Transition | cut + hit SFX |
| Key pose (R15) | แขนซ้าย -48°/122° · แขนขวา -48°/122° · ขาซ้าย 0° · ขาขวา 0° · หัว x-2° y4° z0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-045 Slow Motion — กระโดดพุ่งสโลว์
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-045` (`slowmo`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 3 วิ · สโลว์ 0.25x |
| Prop | - |
| Starting Pose | ย่อพร้อมพุ่ง |
| Ending Pose | ลงพื้น |
| Body Position | พุ่งไปหน้า 3 หน่วย สูง 2.2 |
| Head Direction | เงยมองเป้า |
| Eye Direction | ตาเบิก |
| Arm Movement | เหยียดไปหน้า |
| Hand Movement | กางนิ้ว |
| Leg Movement | เหยียดตรงไปหลัง |
| Facial Expression / Emotion | shock |
| Movement Speed | สโลว์ 0.25x (เรนเดอร์จริง 12 วิ) |
| Camera Angle | Side tracking + speed ramp |
| Transition | ramp เข้า-ออก |
| Key pose (R15) | แขนซ้าย -155°/11° · แขนขวา -155°/11° · ขาซ้าย 23° · ขาขวา 6° · หัว x-52° y0° z0° · เอนตัว 60° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-046 Dramatic Reveal — เผยตัว
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-046` (`reveal`) |
| Character ID | พี่บอส BX-03 |
| Duration | 3 วิ |
| Prop | - |
| Starting Pose | หันหลังให้กล้อง |
| Ending Pose | หันหน้า ยิ้มมุมปาก |
| Body Position | หมุนช้า 180° |
| Head Direction | หัวหันทีหลังตัว (ยั่วให้รอ) |
| Eye Direction | มองกล้อง |
| Arm Movement | ยกมือขยับแว่น |
| Hand Movement | แตะกรอบแว่น |
| Leg Movement | ยืนนิ่ง |
| Facial Expression / Emotion | smug |
| Movement Speed | ช้ามาก |
| Camera Angle | Slow push in / Rim light |
| Transition | hold + music hit |
| Key pose (R15) | แขนซ้าย 0°/3° · แขนขวา -74°/-11° · ขาซ้าย 0° · ขาขวา 0° · หัว x-3° y0° z0° · ศอก 0°/86° เข่า 0°/0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน) |

### MO-047 Hero Entrance — ฮีโร่มาถึง
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-047` (`hero`) |
| Character ID | ต้น BX-01  ·  ใช้กับทุกตัวละครได้ |
| Duration | 3 วิ |
| Prop | - |
| Starting Pose | เดินมาจากหลังฉาก |
| Ending Pose | ท่าฮีโร่ |
| Body Position | เดินช้า 3 หน่วย หยุดกลางเฟรม |
| Head Direction | เชิด |
| Eye Direction | มองไกล |
| Arm Movement | แกว่งช้า → ชี้ไปหน้า |
| Hand Movement | กำ → ชี้ |
| Leg Movement | ก้าวมั่น → กางขา |
| Facial Expression / Emotion | determined |
| Movement Speed | ช้า 1.5 หน่วย/วิ |
| Camera Angle | Low angle front + backlight |
| Transition | slow-mo ตอนหยุด |
| Key pose (R15) | แขนซ้าย 14°/20° · แขนขวา -89°/3° · ขาซ้าย 0° · ขาขวา 0° · หัว x-5° y6° z0° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |

### MO-048 Villain Entrance — ตัวร้ายปรากฏ
| ช่อง | ค่า |
|---|---|
| Animation ID | `MO-048` (`villain`) |
| Character ID | ผู้ไร้หน้า BX-99 |
| Duration | 4 วิ |
| Prop | - |
| Starting Pose | ออกจากความมืด |
| Ending Pose | ยืนนิ่ง ยิ้มกว้าง |
| Body Position | เดินช้ามาก ไม่แกว่งแขน |
| Head Direction | หัวค่อยๆ เอียงจนสุด |
| Eye Direction | ไม่มีตา (ไร้หน้า) |
| Arm Movement | ห้อยนิ่ง แล้วยกนิดเดียว |
| Hand Movement | นิ้วงอ |
| Leg Movement | ก้าวสั้น เงียบ |
| Facial Expression / Emotion | blank → smile |
| Movement Speed | ช้ามาก 1 หน่วย/วิ |
| Camera Angle | Front low + fog + flicker |
| Transition | cut to black |
| Key pose (R15) | แขนซ้าย -17°/3° · แขนขวา 0°/3° · ขาซ้าย 0° · ขาขวา 0° · หัว x-6° y0° z26° |
| Rig | R15: ครบทุกข้อต่อ · R6: ทำได้ครบ (ท่าเดียวกัน) |
