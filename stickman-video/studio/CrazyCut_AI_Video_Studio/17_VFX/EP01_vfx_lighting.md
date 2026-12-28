# VFX / Particles / Lighting rules
- Film grain (ทุกเฟรม, ลายเปลี่ยนตามเฟรม deterministic) + Vignette ขอบมืด 72%
- Glitch: แถบภาพเลื่อน 9 แถบ + แดงทับ ใช้ตอนเปลี่ยนเหตุการณ์ (ไตเติล, 00:00, เฉลย) 0–0.9 วิ
- Screen shake: ตอนไฟดับ (0–1.2 วิ) · Handheld: ตอนตื่นตระหนก
- Light flicker: 9 ครั้ง/วิ สุ่มแบบคงที่จากเวลา + ดับยาวเป็นช่วง · ไฟทางเดินกะพริบไม่พร้อมกัน
- Fog: FogExp2 0.012 (ปกติ) → 0.08 (ดับสนิท)
- Title: ตัวหนังสือแยกสีแดง/ฟ้า (chromatic split) สั่นเล็กน้อย
- Color grading: ACES filmic · ออฟฟิศอุ่น / ทางเดินเย็น / ฉุกเฉินแดง


# จังหวะ VFX + แสงต่อช็อต EP01
| Shot | เริ่ม | แสง | VFX |
|---|---|---|---|
| EP01-SH01 | 0:00.0 | ไฟออฟฟิศอุ่น 3500K จากเพดาน + key ด้านซ้ายบน + rim ฟ้าจากทางเดิน | film grain + vignette (ตลอด), fade in 1s |
| EP01-SH02 | 0:05.0 | ไฟออฟฟิศอุ่น 3500K จากเพดาน + key ด้านซ้ายบน + rim ฟ้าจากทางเดิน | film grain + vignette (ตลอด), glitch RGB slice 0.6 (0–0.9s), title chromatic split |
| EP01-SH03 | 0:11.2 | ไฟออฟฟิศอุ่น 3500K จากเพดาน + key ด้านซ้ายบน + rim ฟ้าจากทางเดิน | film grain + vignette (ตลอด) |
| EP01-SH04 | 0:16.2 | ไฟออฟฟิศอุ่น 3500K จากเพดาน + key ด้านซ้ายบน + rim ฟ้าจากทางเดิน | film grain + vignette (ตลอด) |
| EP01-SH05 | 0:21.2 | ไฟออฟฟิศอุ่น 3500K จากเพดาน + key ด้านซ้ายบน + rim ฟ้าจากทางเดิน | film grain + vignette (ตลอด) |
| EP01-SH06 | 0:26.2 | ไฟออฟฟิศอุ่น 3500K จากเพดาน + key ด้านซ้ายบน + rim ฟ้าจากทางเดิน | film grain + vignette (ตลอด) |
| EP01-SH07 | 0:32.2 | ไฟออฟฟิศอุ่น 3500K จากเพดาน + key ด้านซ้ายบน + rim ฟ้าจากทางเดิน | film grain + vignette (ตลอด) |
| EP01-SH08 | 0:37.2 | ไฟออฟฟิศอุ่น 3500K จากเพดาน + key ด้านซ้ายบน + rim ฟ้าจากทางเดิน | film grain + vignette (ตลอด) |
| EP01-SH09 | 0:43.2 | ไฟเพดานกะพริบแบบสุ่มคงที่ (deterministic) 9 ครั้ง/วินาที + แสงจันทร์ฟ้าจากหน้าต่าง | film grain + vignette (ตลอด), glitch RGB slice 1 (0–0.9s), screen shake (0–1.2s), handheld shake, light flicker |
| EP01-SH10 | 0:48.2 | ไฟฉุกเฉินสีแดงกะพริบช้า หมอกหนาขึ้น จอคอมมืด | film grain + vignette (ตลอด) |
| EP01-SH11 | 0:53.2 | ไฟฉุกเฉินสีแดงกะพริบช้า หมอกหนาขึ้น จอคอมมืด | film grain + vignette (ตลอด) |
| EP01-SH12 | 0:58.2 | ไฟฉุกเฉินสีแดงกะพริบช้า หมอกหนาขึ้น จอคอมมืด | film grain + vignette (ตลอด) |
| EP01-SH13 | 1:03.2 | ไฟฉุกเฉินสีแดงกะพริบช้า หมอกหนาขึ้น จอคอมมืด | film grain + vignette (ตลอด) |
| EP01-SH14 | 1:08.2 | ไฟฉุกเฉินสีแดงกะพริบช้า หมอกหนาขึ้น จอคอมมืด | film grain + vignette (ตลอด) |
| EP01-SH15 | 1:13.2 | ไฟฉุกเฉินสีแดงกะพริบช้า หมอกหนาขึ้น จอคอมมืด | film grain + vignette (ตลอด), handheld shake |
| EP01-SH16 | 1:18.2 | ไฟฉุกเฉินสีแดงกะพริบช้า หมอกหนาขึ้น จอคอมมืด | film grain + vignette (ตลอด) |
| EP01-SH17 | 1:23.2 | ไฟเพดานกะพริบแบบสุ่มคงที่ (deterministic) 9 ครั้ง/วินาที + แสงจันทร์ฟ้าจากหน้าต่าง | film grain + vignette (ตลอด), light flicker |
| EP01-SH18 | 1:29.7 | ไฟเพดานกะพริบแบบสุ่มคงที่ (deterministic) 9 ครั้ง/วินาที + แสงจันทร์ฟ้าจากหน้าต่าง | film grain + vignette (ตลอด), light flicker |
| EP01-SH19 | 1:36.2 | ไฟเพดานกะพริบแบบสุ่มคงที่ (deterministic) 9 ครั้ง/วินาที + แสงจันทร์ฟ้าจากหน้าต่าง | film grain + vignette (ตลอด), handheld shake, light flicker |
| EP01-SH20 | 1:42.4 | ไฟเพดานกะพริบแบบสุ่มคงที่ (deterministic) 9 ครั้ง/วินาที + แสงจันทร์ฟ้าจากหน้าต่าง | film grain + vignette (ตลอด), light flicker |
| EP01-SH21 | 1:48.4 | ไฟเพดานกะพริบแบบสุ่มคงที่ (deterministic) 9 ครั้ง/วินาที + แสงจันทร์ฟ้าจากหน้าต่าง | film grain + vignette (ตลอด), handheld shake, light flicker |
| EP01-SH22 | 1:53.4 | มืดเกือบสนิท แสงจันทร์ฟ้า + แดงจาง | film grain + vignette (ตลอด) |
| EP01-SH23 | 1:59.9 | ดับสนิท เห็นแค่เงาจากแสงจันทร์ | film grain + vignette (ตลอด) |
| EP01-SH24 | 2:06.9 | ไฟออฟฟิศอุ่น 3500K จากเพดาน + key ด้านซ้ายบน + rim ฟ้าจากทางเดิน | film grain + vignette (ตลอด) |
| EP01-SH25 | 2:11.9 | ไฟออฟฟิศอุ่น 3500K จากเพดาน + key ด้านซ้ายบน + rim ฟ้าจากทางเดิน | film grain + vignette (ตลอด) |
| EP01-SH26 | 2:17.9 | ไฟฉุกเฉินสีแดงกะพริบช้า หมอกหนาขึ้น จอคอมมืด | film grain + vignette (ตลอด), glitch RGB slice 0.8 (0–0.9s) |
| EP01-SH27 | 2:24.1 | ไฟฉุกเฉินสีแดงกะพริบช้า หมอกหนาขึ้น จอคอมมืด | film grain + vignette (ตลอด) |
| EP01-SH28 | 2:29.4 | ไฟฉุกเฉินสีแดงกะพริบช้า หมอกหนาขึ้น จอคอมมืด | film grain + vignette (ตลอด), fade out 1s |
