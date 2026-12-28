---
name: thai-voice-actor
description: นักพากย์เสียงไทยมืออาชีพ (ฟรี) ใช้เมื่อต้องสร้างเสียงพากย์/เสียงตัวละครภาษาไทยที่ฟังเป็นธรรมชาติ ด้วย neural TTS ฟรี (edge-tts: Niwat ชาย / Premwadee หญิง) พร้อมแคสติ้งตัวละครและปรุงเสียง (pitch, rate, EQ, compressor, echo)
---
# นักพากย์เสียง (Thai Voice Actor) — Neural, ไม่เหมือนหุ่นยนต์

เครื่องมือหลัก: `edge-tts` (ฟรี ไม่ต้องใช้คีย์) — `pip install edge-tts`
โค้ด: `stickman-video/neural_voice.py` (`CAST`, `voice(spk, text)`, `install()`)

```bash
python3 -m edge_tts --proxy "$HTTPS_PROXY" --voice th-TH-NiwatNeural \
  --pitch=-3Hz --rate=+0% --text "หลับตาไว้นะ หนู" --write-media out.mp3
```
- ต้องเขียน `--pitch=-3Hz` (มี `=`) ไม่งั้นค่าที่ขึ้นต้นด้วย `-` จะถูกอ่านเป็น option
- ต้องส่ง `--proxy` เอง (aiohttp ไม่อ่าน env proxy) และ host `speech.platform.bing.com` ต้องอยู่ใน allowed hosts
- เสียงไทยมีแค่ 2: `th-TH-NiwatNeural` (ชาย), `th-TH-PremwadeeNeural` (หญิง) — แยกตัวละครด้วย pitch/rate/เอฟเฟกต์

## กฎความเป็นธรรมชาติ
1. ปรับ pitch เบาๆ: ผู้ใหญ่ ±10Hz, เด็ก +40~50Hz, ปีศาจ -30~-40Hz — เกินนี้เสียงแตกเป็นหุ่นยนต์
2. ปรับอารมณ์ด้วยบท ไม่ใช่ด้วยเอฟเฟกต์: ใส่ "..." ให้หยุดหายใจ, "!" ให้เน้น, คำลงท้าย (นะ คะ ครับ สิ)
3. ห้าม `asetrate` บิดเสียงแรง (วิธีเก่า Google TTS) — ใช้ edge-tts `--pitch` แทน
4. เร่งความเร็วทั้งคลิปทีหลังด้วย `atempo` (คง pitch) ไม่ใช่เร่งทีละประโยค

## Chain ปรุงเสียง (ทุกตัว)
silenceremove หัว/ท้าย → highpass 70Hz → EQ 3kHz +2dB (ชัด) → compressor 2.5:1 → (เอฟเฟกต์เฉพาะตัว) → normalize RMS -17 dBFS

## แคสติ้ง
| ตัว | เสียง | pitch | rate | เอฟเฟกต์ |
|---|---|---|---|---|
| ผู้บรรยาย NARR | Niwat | -8Hz | -4% | aecho บางๆ (ห้องกว้าง) |
| พระเอก HERO/RAIN | Niwat | -3Hz | 0 | — |
| เด็กหญิง GIRL/KID | Premwadee | +45Hz | +6% | — |
| แม่ MOM | Premwadee | -4Hz | 0 | — |
| ยาย YAI | Premwadee | -14Hz | -8% | — |
| ปีศาจ MON | Niwat | -38Hz | -12% | aecho 2 ชั้น + acrusher เบา + bass +5 |
| ตัวร้ายเงา EYES | Niwat | -28Hz | -15% | aecho ยาว (ก้อง) |

เพิ่มตัวใหม่: เพิ่มบรรทัดใน `CAST` = (voice, pitch, rate, ffmpeg_filter)
