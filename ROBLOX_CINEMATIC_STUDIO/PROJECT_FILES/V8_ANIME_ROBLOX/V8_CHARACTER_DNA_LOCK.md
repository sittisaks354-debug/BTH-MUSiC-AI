# V8 Character DNA Lock

ทุกฉากสร้างตัวละครจาก `src/dna8.py` ไฟล์เดียว หน้า ผม ชุด และสัดส่วนจึงเปลี่ยนเองไม่ได้ ถ้ารหัสล็อกเปลี่ยน แปลว่ามีคนแก้ดีไซน์

| ID | ชื่อ | กลุ่ม | สูง | กว้าง | ทรงผม | รหัสล็อก |
|---|---|---|---|---|---|---|
| CH01 | นที | main | 1 | 1 | hero | `7fee796e9b34` |
| CH02 | เรน | main | 1 | 1 | hero | `508c975c7471` |
| CH07 | ไอริส | main | 0.97 | 0.84 | iris | `1c573ef89321` |
| CH08 | อัลเดน | main | 1.1 | 1.08 | prince | `35ed8b030cdf` |
| CH05 | ผู้ส่ง | main | 1.12 | 1.1 | ฮู้ด | `f93566390bc4` |
| CH09 | มิล่า | support | 0.92 | 0.86 | buns | `32ebef5ab264` |
| CH10 | ลิเวีย | support | 1.0 | 0.83 | braid | `376153e7b6be` |
| CH11 | กอร์ก | support | 1.12 | 1.42 | mohawk | `96e62626042f` |
| CH12 | เซเรน่า | support | 1.03 | 0.82 | witch | `c3ad78abc1ef` |
| CH04 | กันต์ | support | 1.03 | 0.98 | sidepart | `9b9bb5580572` |
| CH03 | แม่มะลิ | support | 0.93 | 0.92 | lowbun | `a093a5237207` |
| BG01 | ลุงชาวเมือง | background | 0.98 | 1.18 | cap | `f2687e74647e` |
| BG02 | นักเรียนหญิง | background | 0.9 | 0.8 | pigtail | `54d02ff6169b` |
| BG03 | นักเรียนชาย | background | 0.95 | 0.9 | curly | `4223eb90959b` |
| BG04 | นักดาบร่วมทีม | background | 1.0 | 0.92 | ponytail | `7ea54ad866b9` |
| BG05 | นักสู้คู่ต่อสู้ | background | 1.08 | 1.22 | topknot | `8fe03cc0c5e6` |
| BG06 | พนักงานกิลด์ | background | 0.96 | 0.82 | bob | `da4cff0e84c1` |
| BG07 | พ่อค้า | background | 0.94 | 1.3 | turban | `0edbcb637c51` |
| BG08 | หญิงชรา | background | 0.82 | 0.9 | lowbun | `61bb5ac5ca0a` |
| BG09 | นักดนตรีหน้ากาก | background | 1.04 | 0.88 | feather | `44499de857ae` |

## ค่าทั้งหมด

<details><summary>CH01 นที</summary>

```json
{
 "id": "CH01",
 "name": "นที",
 "en": "NATHI",
 "role": "พระเอก",
 "group": "main",
 "key": "#FF7A1F",
 "build": {
  "h": 1,
  "w": 1,
  "hip": 0.9
 },
 "face": {
  "skin": "#F4BD90",
  "iris": [
   "#9A4A10",
   "#FFA832"
  ],
  "ew": 152,
  "eh": 192,
  "browc": "#1A1A26",
  "bw": 23,
  "marks": [
   [
    "plaster",
    [
     604,
     560
    ],
    -16
   ]
  ]
 },
 "hair": {
  "style": "hero",
  "c": "#1B2030",
  "tip": "#3D5078",
  "streak": "#F4F6FF"
 },
 "top": {
  "kind": "courier",
  "c": "#F26A1B",
  "c2": "#FFF3E2",
  "c3": "#26304A"
 },
 "legs": {
  "kind": "cargo",
  "c": "#2B3550",
  "c2": "#1F273D"
 },
 "shoes": {
  "c": "#F4F1EA",
  "c2": "#F26A1B",
  "sole": "#2A2D38",
  "kind": "sneaker"
 },
 "hands": {
  "glove": "#23283A",
  "half": 1
 },
 "acc": [
  "bag",
  "headphones",
  "band"
 ],
 "gait": {
  "stride": 1.7,
  "bob": 0.055,
  "sway": 0.05,
  "swing": 0.55,
  "lean": 0.07,
  "elbow": 0.35,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.12,
  "chin": 0.03,
  "toe": 0.12
 },
 "sig": "กำสายกระเป๋าแล้วยิ้มกลบความเหนื่อย",
 "voice": "หนุ่ม นุ่ม สุภาพ ลงท้ายครับ"
}
```
</details>

<details><summary>CH02 เรน</summary>

```json
{
 "id": "CH02",
 "name": "เรน",
 "en": "REN",
 "role": "พระเอก (ร่างใหม่)",
 "group": "main",
 "key": "#FF7A1F",
 "build": {
  "h": 1,
  "w": 1,
  "hip": 0.9
 },
 "face": {
  "skin": "#F4BD90",
  "iris": [
   "#9A4A10",
   "#FFA832"
  ],
  "ew": 152,
  "eh": 192,
  "browc": "#1A1A26",
  "bw": 23,
  "marks": [
   [
    "scar",
    [
     [
      580,
      500
     ],
     [
      606,
      540
     ],
     [
      620,
      590
     ]
    ],
    [
     2,
     9,
     2
    ]
   ]
  ]
 },
 "hair": {
  "style": "hero",
  "c": "#1B2030",
  "tip": "#3D5078",
  "streak": "#F4F6FF",
  "wide": 1
 },
 "top": {
  "kind": "rogue",
  "c": "#2C3142",
  "c2": "#C9A063",
  "c3": "#4B5268"
 },
 "legs": {
  "kind": "slim",
  "c": "#3A3230",
  "c2": "#241F22"
 },
 "shoes": {
  "c": "#4A3426",
  "c2": "#C9A063",
  "sole": "#1C1716",
  "kind": "boot"
 },
 "hands": {
  "glove": "#3A2A20",
  "half": 1
 },
 "acc": [
  "scarf",
  "cloak",
  "belt"
 ],
 "gait": {
  "stride": 1.75,
  "bob": 0.04,
  "sway": 0.05,
  "swing": 0.4,
  "lean": 0.06,
  "elbow": 0.35,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.12,
  "chin": 0,
  "toe": 0.12
 },
 "sig": "ดึงผ้าพันคอปิดปากก่อนลงมือ",
 "voice": "เสียงเดียวกับนที แต่ช้าและนิ่งลง"
}
```
</details>

<details><summary>CH07 ไอริส</summary>

```json
{
 "id": "CH07",
 "name": "ไอริส",
 "en": "IRIS",
 "role": "นางเอก",
 "group": "main",
 "key": "#19B98A",
 "build": {
  "h": 0.97,
  "w": 0.84,
  "hip": 0.92,
  "fem": 1
 },
 "face": {
  "skin": "#FFD9BD",
  "iris": [
   "#B01858",
   "#FF6FAE"
  ],
  "ew": 158,
  "eh": 200,
  "tilt": 0.55,
  "lash": 1,
  "lid": 22,
  "pupil": "slit",
  "browc": "#7D7A96",
  "bw": 13,
  "bgap": 42,
  "fang": 1,
  "lip": "#E0707C",
  "mw": 0.8,
  "ink": "#2A1626"
 },
 "hair": {
  "style": "iris",
  "c": "#B4B9E2",
  "tip": "#7A68C0",
  "tie": "#19B98A"
 },
 "horns": {
  "c": "#3A2436",
  "tip": "#E05A8C",
  "broken": 0
 },
 "top": {
  "kind": "ranger",
  "c": "#F3F1EA",
  "c2": "#12936E",
  "c3": "#D8A94A"
 },
 "legs": {
  "kind": "tights",
  "c": "#23222E",
  "c2": "#12936E"
 },
 "shoes": {
  "c": "#2A2734",
  "c2": "#D8A94A",
  "sole": "#17151C",
  "kind": "tall"
 },
 "hands": {
  "glove": "#23222E",
  "half": 1
 },
 "acc": [
  "cuff",
  "skirt",
  "tail",
  "horns"
 ],
 "gait": {
  "stride": 1.6,
  "bob": 0.03,
  "sway": 0.085,
  "swing": 0.32,
  "lean": -0.01,
  "elbow": 0.25,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.17,
  "chin": -0.05,
  "toe": 0.02
 },
 "sig": "กอดอก เชิดคาง หางกระดิกเมื่อโกหก",
 "voice": "ต่ำ ห้วน แห้ง อ่อนลงเมื่อเผลอ"
}
```
</details>

<details><summary>CH08 อัลเดน</summary>

```json
{
 "id": "CH08",
 "name": "อัลเดน",
 "en": "ALDEN",
 "role": "ตัวร้ายหลัก",
 "group": "main",
 "key": "#8A4BFF",
 "build": {
  "h": 1.1,
  "w": 1.08,
  "hip": 0.92
 },
 "face": {
  "skin": "#F8D6C2",
  "iris": [
   "#5B2FC0",
   "#D9B8FF"
  ],
  "ew": 146,
  "eh": 158,
  "tilt": 0.75,
  "lid": 24,
  "pupil": "ring",
  "browc": "#B08A3C",
  "bw": 17,
  "bgap": 36,
  "btilt": 8,
  "ink": "#231A2E"
 },
 "hair": {
  "style": "prince",
  "c": "#E6B850",
  "tip": "#FFE9A0"
 },
 "top": {
  "kind": "hero_armor",
  "c": "#F4F2EE",
  "c2": "#D9A73C",
  "c3": "#4A2A86"
 },
 "legs": {
  "kind": "armor",
  "c": "#2A2440",
  "c2": "#D9A73C"
 },
 "shoes": {
  "c": "#F4F2EE",
  "c2": "#D9A73C",
  "sole": "#2A2440",
  "kind": "greave"
 },
 "hands": {
  "glove": "#F4F2EE",
  "half": 0
 },
 "acc": [
  "cape",
  "crown",
  "belt"
 ],
 "cape": {
  "c": "#F6F3F0",
  "lin": "#4A2A86",
  "trim": "#D9A73C"
 },
 "gait": {
  "stride": 1.95,
  "bob": 0.022,
  "sway": 0.03,
  "swing": 0.2,
  "lean": -0.03,
  "elbow": 0.2,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.07,
  "chin": -0.06,
  "toe": 0.08
 },
 "sig": "เอียงหัวยิ้มอบอุ่น แต่ตาไม่ยิ้ม แล้ววางมือบนไหล่คนอื่น",
 "voice": "ทุ้ม อบอุ่น พูดชัด ไม่เคยขึ้นเสียง"
}
```
</details>

<details><summary>CH05 ผู้ส่ง</summary>

```json
{
 "id": "CH05",
 "name": "ผู้ส่ง",
 "en": "THE SENDER",
 "role": "ผู้ผลักนที (ปิดบังตัวตน)",
 "group": "main",
 "key": "#9B5CFF",
 "build": {
  "h": 1.12,
  "w": 1.1,
  "hip": 0.9
 },
 "face": {
  "skin": "#0C0A14",
  "iris": [
   "#7A3CFF",
   "#E6CCFF"
  ],
  "ew": 150,
  "eh": 92,
  "tilt": 1.0,
  "browc": "#0C0A14",
  "bw": 2,
  "ink": "#0C0A14",
  "void": 1
 },
 "hair": null,
 "top": {
  "kind": "shroud",
  "c": "#1D1A2B",
  "c2": "#6A45B8",
  "c3": "#9AA3B8"
 },
 "legs": {
  "kind": "slim",
  "c": "#15131F",
  "c2": "#15131F"
 },
 "shoes": {
  "c": "#15131F",
  "c2": "#6A45B8",
  "sole": "#0A0910",
  "kind": "boot"
 },
 "hands": {
  "glove": "#2A2738",
  "half": 0,
  "ring": 1
 },
 "acc": [
  "hood",
  "cape"
 ],
 "cape": {
  "c": "#1D1A2B",
  "lin": "#3A2466",
  "trim": "#6A45B8"
 },
 "gait": {
  "stride": 2.0,
  "bob": 0.0,
  "sway": 0.02,
  "swing": 0.08,
  "lean": 0.02,
  "elbow": 0.1,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.04,
  "chin": 0,
  "toe": 0.12
 },
 "sig": "เดินช้า ไม่แกว่งแขน",
 "voice": "กระซิบต่ำ"
}
```
</details>

<details><summary>CH09 มิล่า</summary>

```json
{
 "id": "CH09",
 "name": "มิล่า",
 "en": "MILA",
 "role": "ตัวสำรอง เพื่อนคนแรก",
 "group": "support",
 "key": "#FFC02E",
 "build": {
  "h": 0.92,
  "w": 0.86,
  "hip": 0.95,
  "fem": 1
 },
 "face": {
  "skin": "#F8CCB8",
  "iris": [
   "#2E7A34",
   "#9FE05A"
  ],
  "ew": 164,
  "eh": 198,
  "tilt": -0.35,
  "lash": 1,
  "browc": "#9A3A16",
  "bw": 17,
  "freckle": 1,
  "blush0": 0.35,
  "mw": 0.95,
  "ink": "#2C1512"
 },
 "hair": {
  "style": "buns",
  "c": "#E2602A",
  "tip": "#FFA04E",
  "tie": "#FFC02E"
 },
 "top": {
  "kind": "baker",
  "c": "#FFF1D8",
  "c2": "#FFC02E",
  "c3": "#9A5A34"
 },
 "legs": {
  "kind": "tights",
  "c": "#7A4A34",
  "c2": "#7A4A34"
 },
 "shoes": {
  "c": "#8A5434",
  "c2": "#FFC02E",
  "sole": "#3A2418",
  "kind": "boot"
 },
 "hands": {},
 "acc": [
  "skirt",
  "apron"
 ],
 "gait": {
  "stride": 1.35,
  "bob": 0.085,
  "sway": 0.06,
  "swing": 0.7,
  "lean": 0.05,
  "elbow": 0.55,
  "duty": 0.6,
  "lift": 0.22,
  "twist": 0.16,
  "chin": 0,
  "toe": 0.12
 },
 "sig": "เท้าเอว ชี้หน้า แล้วหักขนมปังให้ครึ่งก้อน",
 "voice": "ใส เร็ว มีเสียงหัวเราะปน"
}
```
</details>

<details><summary>CH10 ลิเวีย</summary>

```json
{
 "id": "CH10",
 "name": "ลิเวีย",
 "en": "LIVIA",
 "role": "ตัวสำรอง ผู้รักษา",
 "group": "support",
 "key": "#6FB7FF",
 "build": {
  "h": 1.0,
  "w": 0.83,
  "hip": 0.95,
  "fem": 1
 },
 "face": {
  "skin": "#F8D6C2",
  "iris": [
   "#2456A8",
   "#8FD0FF"
  ],
  "ew": 154,
  "eh": 196,
  "tilt": -0.6,
  "lash": 1,
  "browc": "#8C6A4A",
  "bw": 12,
  "btilt": -6,
  "mw": 0.75,
  "lip": "#D98080",
  "marks": [
   [
    "mole",
    [
     566,
     522
    ]
   ]
  ]
 },
 "hair": {
  "style": "braid",
  "c": "#C99A68",
  "tip": "#F0D0A0",
  "tie": "#6FB7FF"
 },
 "top": {
  "kind": "priest",
  "c": "#F7F7FB",
  "c2": "#4F8FDC",
  "c3": "#E0B456"
 },
 "legs": {
  "kind": "tights",
  "c": "#E9E6EE",
  "c2": "#E9E6EE"
 },
 "shoes": {
  "c": "#F0E8DC",
  "c2": "#4F8FDC",
  "sole": "#6A5A4A",
  "kind": "boot"
 },
 "hands": {},
 "acc": [
  "longskirt",
  "veil"
 ],
 "gait": {
  "stride": 1.3,
  "bob": 0.02,
  "sway": 0.04,
  "swing": 0.18,
  "lean": 0.05,
  "elbow": 0.6,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.12,
  "chin": 0.1,
  "toe": 0.12
 },
 "sig": "กุมมือหน้าอก หลบตา",
 "voice": "เบา ช้า ลังเลปลายประโยค"
}
```
</details>

<details><summary>CH11 กอร์ก</summary>

```json
{
 "id": "CH11",
 "name": "กอร์ก",
 "en": "GORK",
 "role": "ตัวสำรอง นักรบโล่",
 "group": "support",
 "key": "#C8452E",
 "build": {
  "h": 1.12,
  "w": 1.42,
  "hip": 1.12,
  "arm": 1.35
 },
 "face": {
  "skin": "#DD9A68",
  "iris": [
   "#4A3018",
   "#B07A38"
  ],
  "ew": 118,
  "eh": 124,
  "browc": "#5A2414",
  "bw": 38,
  "bgap": 20,
  "ey": 410,
  "beard": "#7A2F18",
  "marks": [
   [
    "scar",
    [
     [
      180,
      300
     ],
     [
      214,
      380
     ],
     [
      200,
      470
     ]
    ],
    [
     2,
     13,
     2
    ]
   ]
  ]
 },
 "hair": {
  "style": "mohawk",
  "c": "#8A3318",
  "tip": "#D0592A"
 },
 "top": {
  "kind": "heavy",
  "c": "#6A6E7A",
  "c2": "#C8452E",
  "c3": "#5A3A24"
 },
 "legs": {
  "kind": "cargo",
  "c": "#4A3A30",
  "c2": "#33271F"
 },
 "shoes": {
  "c": "#4A4E58",
  "c2": "#C8452E",
  "sole": "#1C1A1A",
  "kind": "greave"
 },
 "hands": {
  "glove": "#5A3A24",
  "half": 1
 },
 "acc": [
  "belt",
  "fur"
 ],
 "gait": {
  "stride": 1.9,
  "bob": 0.06,
  "sway": 0.13,
  "swing": 0.45,
  "lean": 0.03,
  "elbow": 0.5,
  "duty": 0.64,
  "lift": 0.17,
  "twist": 0.14,
  "chin": 0,
  "toe": 0.35
 },
 "sig": "ทุบอกหัวเราะ ไหล่มาก่อนตัว",
 "voice": "ห้าว ดัง หยาบ"
}
```
</details>

<details><summary>CH12 เซเรน่า</summary>

```json
{
 "id": "CH12",
 "name": "เซเรน่า",
 "en": "SERENA",
 "role": "ตัวสำรอง จอมเวท",
 "group": "support",
 "key": "#B04AD8",
 "build": {
  "h": 1.03,
  "w": 0.82,
  "hip": 0.95,
  "fem": 1
 },
 "face": {
  "skin": "#FFD9BD",
  "iris": [
   "#7A4A00",
   "#FFD54A"
  ],
  "ew": 150,
  "eh": 170,
  "tilt": 0.9,
  "lash": 1,
  "browc": "#4A2466",
  "bw": 12,
  "btilt": 10,
  "lip": "#9A2F6A",
  "mw": 0.8
 },
 "hair": {
  "style": "witch",
  "c": "#5A2A80",
  "tip": "#C06AE0"
 },
 "top": {
  "kind": "mage",
  "c": "#33204E",
  "c2": "#B04AD8",
  "c3": "#E0B456"
 },
 "legs": {
  "kind": "tights",
  "c": "#1D1626",
  "c2": "#1D1626"
 },
 "shoes": {
  "c": "#241A30",
  "c2": "#E0B456",
  "sole": "#120D18",
  "kind": "tall"
 },
 "hands": {
  "glove": "#241A30",
  "half": 0
 },
 "acc": [
  "longskirt",
  "hat"
 ],
 "gait": {
  "stride": 1.55,
  "bob": 0.02,
  "sway": 0.09,
  "swing": 0.22,
  "lean": -0.03,
  "elbow": 0.35,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.12,
  "chin": -0.1,
  "toe": 0.0
 },
 "sig": "เขี่ยเล็บ มองจากหางตา",
 "voice": "เรียบ เย้ย ลากเสียง"
}
```
</details>

<details><summary>CH04 กันต์</summary>

```json
{
 "id": "CH04",
 "name": "กันต์",
 "en": "KAN",
 "role": "เพื่อนสนิท",
 "group": "support",
 "key": "#5A8FD8",
 "build": {
  "h": 1.03,
  "w": 0.98,
  "hip": 0.9
 },
 "face": {
  "skin": "#F4BD90",
  "iris": [
   "#5A3A80",
   "#B89AE0"
  ],
  "ew": 146,
  "eh": 172,
  "tilt": 0.15,
  "browc": "#5A3018",
  "bw": 20,
  "bgap": 42
 },
 "hair": {
  "style": "sidepart",
  "c": "#7A4322",
  "tip": "#C27A3E"
 },
 "top": {
  "kind": "shirt",
  "c": "#F4F6FB",
  "c2": "#2F4A78",
  "c3": "#2F4A78"
 },
 "legs": {
  "kind": "slim",
  "c": "#2C3A58",
  "c2": "#2C3A58"
 },
 "shoes": {
  "c": "#5A3A28",
  "c2": "#5A3A28",
  "sole": "#241A14",
  "kind": "sneaker"
 },
 "hands": {},
 "acc": [
  "belt"
 ],
 "gait": {
  "stride": 1.75,
  "bob": 0.045,
  "sway": 0.05,
  "swing": 0.35,
  "lean": -0.02,
  "elbow": 0.35,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.13,
  "chin": 0,
  "toe": 0.12
 },
 "sig": "มือขวาอยู่ในกระเป๋าเสมอ",
 "voice": "เร็ว ร่าเริงเกินไป"
}
```
</details>

<details><summary>CH03 แม่มะลิ</summary>

```json
{
 "id": "CH03",
 "name": "แม่มะลิ",
 "en": "MALI",
 "role": "แม่ของนที",
 "group": "support",
 "key": "#F2C14E",
 "build": {
  "h": 0.93,
  "w": 0.92,
  "hip": 1.0,
  "fem": 1
 },
 "face": {
  "skin": "#F4BD90",
  "iris": [
   "#5A3010",
   "#B8742C"
  ],
  "ew": 138,
  "eh": 158,
  "tilt": -0.5,
  "browc": "#33262A",
  "bw": 15,
  "blush0": 0.2,
  "mw": 0.9,
  "lip": "#C96A60"
 },
 "hair": {
  "style": "lowbun",
  "c": "#2A2228",
  "tip": "#574650",
  "tie": "#E8877A"
 },
 "top": {
  "kind": "shirt",
  "c": "#F6D574",
  "c2": "#E8877A",
  "c3": "#9A5A34"
 },
 "legs": {
  "kind": "slim",
  "c": "#6A5A80",
  "c2": "#6A5A80"
 },
 "shoes": {
  "c": "#C98A6A",
  "c2": "#E8877A",
  "sole": "#5A3A2A",
  "kind": "sneaker"
 },
 "hands": {
  "bandage": 1
 },
 "acc": [
  "apron"
 ],
 "gait": {
  "stride": 1.25,
  "bob": 0.03,
  "sway": 0.05,
  "swing": 0.25,
  "lean": 0.08,
  "elbow": 0.5,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.12,
  "chin": 0,
  "toe": 0.12
 },
 "sig": "เช็ดมือกับผ้ากันเปื้อน",
 "voice": "ช้า นุ่ม อบอุ่น"
}
```
</details>

<details><summary>BG01 ลุงชาวเมือง</summary>

```json
{
 "id": "BG01",
 "name": "ลุงชาวเมือง",
 "en": "TOWNSMAN",
 "role": "ชาวเมือง",
 "group": "background",
 "key": "#C8B48A",
 "build": {
  "h": 0.98,
  "w": 1.18,
  "hip": 1.1
 },
 "face": {
  "skin": "#DD9A68",
  "iris": [
   "#33241A",
   "#7A5A3A"
  ],
  "ew": 104,
  "eh": 112,
  "browc": "#8A8480",
  "bw": 26,
  "beard": "#A09A94"
 },
 "hair": {
  "style": "cap",
  "c": "#8A8480",
  "tip": "#B0AAA4",
  "cap": "#5A6A4A"
 },
 "top": {
  "kind": "vest",
  "c": "#C8B48A",
  "c2": "#5A6A4A",
  "c3": "#7A4A2A"
 },
 "legs": {
  "kind": "cargo",
  "c": "#6A5440",
  "c2": "#4A3A2C"
 },
 "shoes": {
  "c": "#4A3426",
  "c2": "#4A3426",
  "sole": "#1C1614",
  "kind": "boot"
 },
 "hands": {},
 "acc": [
  "belt"
 ],
 "gait": {
  "stride": 1.4,
  "bob": 0.03,
  "sway": 0.11,
  "swing": 0.25,
  "lean": 0.04,
  "elbow": 0.35,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.12,
  "chin": 0,
  "toe": 0.35
 },
 "sig": "ลูบเครา",
 "voice": "เสียงฝูงชน"
}
```
</details>

<details><summary>BG02 นักเรียนหญิง</summary>

```json
{
 "id": "BG02",
 "name": "นักเรียนหญิง",
 "en": "STUDENT F",
 "role": "นักเรียน",
 "group": "background",
 "key": "#F5F6FA",
 "build": {
  "h": 0.9,
  "w": 0.8,
  "hip": 0.92,
  "fem": 1
 },
 "face": {
  "skin": "#FFD9BD",
  "iris": [
   "#1A5A6A",
   "#6AD0D8"
  ],
  "ew": 156,
  "eh": 186,
  "lash": 1,
  "browc": "#20242E",
  "bw": 12,
  "mw": 0.8
 },
 "hair": {
  "style": "pigtail",
  "c": "#232838",
  "tip": "#44506E",
  "tie": "#D83A4A"
 },
 "top": {
  "kind": "uniform",
  "c": "#F5F6FA",
  "c2": "#2A3F78",
  "c3": "#D83A4A"
 },
 "legs": {
  "kind": "tights",
  "c": "#E8E8EE",
  "c2": "#20242E"
 },
 "shoes": {
  "c": "#3A2420",
  "c2": "#3A2420",
  "sole": "#1A1210",
  "kind": "sneaker"
 },
 "hands": {},
 "acc": [
  "skirt",
  "backpack"
 ],
 "gait": {
  "stride": 1.3,
  "bob": 0.07,
  "sway": 0.05,
  "swing": 0.45,
  "lean": 0.04,
  "elbow": 0.6,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.12,
  "chin": 0,
  "toe": 0.12
 },
 "sig": "กอดหนังสือ",
 "voice": "เสียงฝูงชน"
}
```
</details>

<details><summary>BG03 นักเรียนชาย</summary>

```json
{
 "id": "BG03",
 "name": "นักเรียนชาย",
 "en": "STUDENT M",
 "role": "นักเรียน",
 "group": "background",
 "key": "#F5F6FA",
 "build": {
  "h": 0.95,
  "w": 0.9,
  "hip": 0.9
 },
 "face": {
  "skin": "#9A6040",
  "iris": [
   "#3A2010",
   "#8A5A2A"
  ],
  "ew": 140,
  "eh": 164,
  "browc": "#120C0C",
  "bw": 22,
  "glasses": 1
 },
 "hair": {
  "style": "curly",
  "c": "#17120F",
  "tip": "#3C2C22"
 },
 "top": {
  "kind": "uniform",
  "c": "#F5F6FA",
  "c2": "#2A3F78",
  "c3": "#D8A03A"
 },
 "legs": {
  "kind": "slim",
  "c": "#2A3F78",
  "c2": "#2A3F78"
 },
 "shoes": {
  "c": "#22222A",
  "c2": "#22222A",
  "sole": "#101014",
  "kind": "sneaker"
 },
 "hands": {},
 "acc": [
  "backpack"
 ],
 "gait": {
  "stride": 1.65,
  "bob": 0.06,
  "sway": 0.05,
  "swing": 0.5,
  "lean": 0.04,
  "elbow": 0.35,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.12,
  "chin": 0,
  "toe": 0.12
 },
 "sig": "ดันแว่น",
 "voice": "เสียงฝูงชน"
}
```
</details>

<details><summary>BG04 นักดาบร่วมทีม</summary>

```json
{
 "id": "BG04",
 "name": "นักดาบร่วมทีม",
 "en": "TEAMMATE",
 "role": "เพื่อนร่วมทีม",
 "group": "background",
 "key": "#7A4A2C",
 "build": {
  "h": 1.0,
  "w": 0.92,
  "hip": 0.92,
  "fem": 1
 },
 "face": {
  "skin": "#DD9A68",
  "iris": [
   "#1F6A3A",
   "#7AD88A"
  ],
  "ew": 146,
  "eh": 166,
  "tilt": 0.4,
  "lash": 1,
  "browc": "#3A1C12",
  "bw": 16
 },
 "hair": {
  "style": "ponytail",
  "c": "#4A2416",
  "tip": "#9A5430",
  "tie": "#3A8A5A"
 },
 "top": {
  "kind": "leather",
  "c": "#7A4A2C",
  "c2": "#3A8A5A",
  "c3": "#C8CCD4"
 },
 "legs": {
  "kind": "slim",
  "c": "#4A4036",
  "c2": "#332B24"
 },
 "shoes": {
  "c": "#3A2A20",
  "c2": "#C8CCD4",
  "sole": "#16100C",
  "kind": "boot"
 },
 "hands": {},
 "acc": [
  "belt"
 ],
 "gait": {
  "stride": 1.8,
  "bob": 0.04,
  "sway": 0.05,
  "swing": 0.45,
  "lean": 0.05,
  "elbow": 0.35,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.12,
  "chin": 0,
  "toe": 0.12
 },
 "sig": "จับด้ามดาบ",
 "voice": "เสียงฝูงชน"
}
```
</details>

<details><summary>BG05 นักสู้คู่ต่อสู้</summary>

```json
{
 "id": "BG05",
 "name": "นักสู้คู่ต่อสู้",
 "en": "RIVAL",
 "role": "คู่ต่อสู้",
 "group": "background",
 "key": "#9A2A20",
 "build": {
  "h": 1.08,
  "w": 1.22,
  "hip": 0.98,
  "arm": 1.2
 },
 "face": {
  "skin": "#9A6040",
  "iris": [
   "#8A1A10",
   "#FF6A3A"
  ],
  "ew": 122,
  "eh": 126,
  "tilt": 0.8,
  "browc": "#120C0C",
  "bw": 30,
  "bgap": 24,
  "marks": [
   [
    "paint",
    [
     [
      150,
      470
     ],
     [
      250,
      500
     ],
     [
      330,
      488
     ],
     [
      250,
      530
     ]
    ],
    "#D83A2A"
   ],
   [
    "paint",
    [
     [
      618,
      470
     ],
     [
      518,
      500
     ],
     [
      438,
      488
     ],
     [
      518,
      530
     ]
    ],
    "#D83A2A"
   ]
  ]
 },
 "hair": {
  "style": "topknot",
  "c": "#17120F",
  "tip": "#3A2620",
  "tie": "#D83A2A"
 },
 "top": {
  "kind": "gladiator",
  "c": "#9A2A20",
  "c2": "#3A2A24",
  "c3": "#B08A4A"
 },
 "legs": {
  "kind": "cargo",
  "c": "#2A2422",
  "c2": "#1A1614"
 },
 "shoes": {
  "c": "#3A2A24",
  "c2": "#B08A4A",
  "sole": "#120E0C",
  "kind": "boot"
 },
 "hands": {},
 "acc": [
  "belt"
 ],
 "gait": {
  "stride": 1.9,
  "bob": 0.05,
  "sway": 0.1,
  "swing": 0.4,
  "lean": 0.04,
  "elbow": 0.6,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.12,
  "chin": 0,
  "toe": 0.25
 },
 "sig": "หักนิ้ว",
 "voice": "เสียงฝูงชน"
}
```
</details>

<details><summary>BG06 พนักงานกิลด์</summary>

```json
{
 "id": "BG06",
 "name": "พนักงานกิลด์",
 "en": "GUILD CLERK",
 "role": "NPC",
 "group": "background",
 "key": "#FFFFFF",
 "build": {
  "h": 0.96,
  "w": 0.82,
  "hip": 0.92,
  "fem": 1
 },
 "face": {
  "skin": "#F8CCB8",
  "iris": [
   "#6A3A10",
   "#D89A4A"
  ],
  "ew": 150,
  "eh": 172,
  "lash": 1,
  "browc": "#5A4A6A",
  "bw": 12,
  "glasses": 1,
  "mw": 0.8
 },
 "hair": {
  "style": "bob",
  "c": "#6A5A88",
  "tip": "#A090C8"
 },
 "top": {
  "kind": "vest",
  "c": "#FFFFFF",
  "c2": "#7A2A3A",
  "c3": "#D8A94A"
 },
 "legs": {
  "kind": "tights",
  "c": "#2A2430",
  "c2": "#2A2430"
 },
 "shoes": {
  "c": "#2A2024",
  "c2": "#2A2024",
  "sole": "#120E10",
  "kind": "tall"
 },
 "hands": {},
 "acc": [
  "skirt"
 ],
 "gait": {
  "stride": 1.25,
  "bob": 0.03,
  "sway": 0.05,
  "swing": 0.25,
  "lean": 0.04,
  "elbow": 0.7,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.12,
  "chin": 0,
  "toe": 0.12
 },
 "sig": "พลิกแฟ้ม",
 "voice": "เสียงฝูงชน"
}
```
</details>

<details><summary>BG07 พ่อค้า</summary>

```json
{
 "id": "BG07",
 "name": "พ่อค้า",
 "en": "MERCHANT",
 "role": "พ่อค้า",
 "group": "background",
 "key": "#E0A83A",
 "build": {
  "h": 0.94,
  "w": 1.3,
  "hip": 1.2,
  "arm": 1.05
 },
 "face": {
  "skin": "#F4BD90",
  "iris": [
   "#2A1A10",
   "#6A4A2A"
  ],
  "ew": 110,
  "eh": 96,
  "browc": "#2A1A14",
  "bw": 18,
  "mw": 1.15,
  "marks": []
 },
 "hair": {
  "style": "turban",
  "c": "#2A1A14",
  "tip": "#4A3024",
  "cap": "#8A3A8A",
  "tie": "#F0C040"
 },
 "top": {
  "kind": "robe",
  "c": "#E0A83A",
  "c2": "#8A3A8A",
  "c3": "#F0D890"
 },
 "legs": {
  "kind": "cargo",
  "c": "#6A4A7A",
  "c2": "#5A3A6A"
 },
 "shoes": {
  "c": "#8A3A3A",
  "c2": "#F0C040",
  "sole": "#3A1A1A",
  "kind": "sneaker"
 },
 "hands": {},
 "acc": [
  "belt"
 ],
 "gait": {
  "stride": 1.3,
  "bob": 0.05,
  "sway": 0.14,
  "swing": 0.3,
  "lean": 0.04,
  "elbow": 0.35,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.12,
  "chin": 0,
  "toe": 0.4
 },
 "sig": "ถูมือ",
 "voice": "เสียงฝูงชน"
}
```
</details>

<details><summary>BG08 หญิงชรา</summary>

```json
{
 "id": "BG08",
 "name": "หญิงชรา",
 "en": "GRANNY",
 "role": "ผู้คนในฉาก",
 "group": "background",
 "key": "#5A8A9A",
 "build": {
  "h": 0.82,
  "w": 0.9,
  "hip": 1.05,
  "fem": 1
 },
 "face": {
  "skin": "#DD9A68",
  "iris": [
   "#4A3A3A",
   "#8A7A7A"
  ],
  "ew": 112,
  "eh": 88,
  "tilt": -0.8,
  "browc": "#D8D4D8",
  "bw": 14,
  "mw": 0.8
 },
 "hair": {
  "style": "lowbun",
  "c": "#CFCBD2",
  "tip": "#F0EEF4",
  "tie": "#5A8A9A"
 },
 "top": {
  "kind": "shirt",
  "c": "#5A8A9A",
  "c2": "#C87A5A",
  "c3": "#8A5A4A"
 },
 "legs": {
  "kind": "tights",
  "c": "#5A4A4A",
  "c2": "#5A4A4A"
 },
 "shoes": {
  "c": "#6A4A3A",
  "c2": "#6A4A3A",
  "sole": "#2A1C14",
  "kind": "sneaker"
 },
 "hands": {},
 "acc": [
  "longskirt"
 ],
 "gait": {
  "stride": 0.85,
  "bob": 0.02,
  "sway": 0.05,
  "swing": 0.12,
  "lean": 0.28,
  "elbow": 0.7,
  "duty": 0.6,
  "lift": 0.17,
  "twist": 0.12,
  "chin": 0,
  "toe": 0.12
 },
 "sig": "ค้อมตัวเดินช้า",
 "voice": "เสียงฝูงชน"
}
```
</details>

<details><summary>BG09 นักดนตรีหน้ากาก</summary>

```json
{
 "id": "BG09",
 "name": "นักดนตรีหน้ากาก",
 "en": "MASKED BARD",
 "role": "ตัวละครพิเศษ",
 "group": "background",
 "key": "#1F6A74",
 "build": {
  "h": 1.04,
  "w": 0.88,
  "hip": 0.88
 },
 "face": {
  "skin": "#F8D6C2",
  "iris": [
   "#0A7A8A",
   "#7AF0F0"
  ],
  "ew": 140,
  "eh": 150,
  "tilt": 0.5,
  "browc": "#1A4A5A",
  "bw": 14,
  "marks": [
   [
    "paint",
    [
     [
      110,
      300
     ],
     [
      384,
      262
     ],
     [
      658,
      300
     ],
     [
      650,
      470
     ],
     [
      560,
      520
     ],
     [
      400,
      440
     ],
     [
      368,
      440
     ],
     [
      208,
      520
     ],
     [
      118,
      470
     ]
    ],
    "#1F8A94"
   ]
  ]
 },
 "hair": {
  "style": "feather",
  "c": "#1A4A5A",
  "tip": "#3AC0C0",
  "cap": "#1F6A74",
  "tie": "#FF7A5A"
 },
 "top": {
  "kind": "mage",
  "c": "#1F6A74",
  "c2": "#FF7A5A",
  "c3": "#F0D060"
 },
 "legs": {
  "kind": "slim",
  "c": "#3A2A4A",
  "c2": "#3A2A4A"
 },
 "shoes": {
  "c": "#4A2A3A",
  "c2": "#F0D060",
  "sole": "#1A1016",
  "kind": "boot"
 },
 "hands": {},
 "acc": [
  "belt"
 ],
 "gait": {
  "stride": 1.6,
  "bob": 0.09,
  "sway": 0.08,
  "swing": 0.6,
  "lean": 0.04,
  "elbow": 0.35,
  "duty": 0.6,
  "lift": 0.24,
  "twist": 0.12,
  "chin": 0,
  "toe": 0.12
 },
 "sig": "โค้งตัวสะบัดหมวก",
 "voice": "เสียงฝูงชน"
}
```
</details>
