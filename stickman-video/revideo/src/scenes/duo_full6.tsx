// เออ จริงด้วย: "คำถามกวนๆ ของต้น ภาค 6" (เรื่องเดินทาง) — รุ่น PRO (lib/duo_pro.tsx) — บท/เสียง/มุมกล้อง: episodes/duo_full6.py
import tl from '../timelines/duo_full6.json';
import cuts from '../timelines/duo_full6_cuts.json';
import {Cut, makeDuoPro} from '../lib/duo_pro';
export default makeDuoPro('duo_full6', tl, cuts as Cut[]);
