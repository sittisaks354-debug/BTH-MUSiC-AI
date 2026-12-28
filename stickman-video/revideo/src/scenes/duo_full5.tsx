// เออ จริงด้วย: "คำถามกวนๆ ของต้น ภาค 5" (เรื่องกิน) — รุ่น PRO (lib/duo_pro.tsx) — บท/เสียง/มุมกล้อง: episodes/duo_full5.py
import tl from '../timelines/duo_full5.json';
import cuts from '../timelines/duo_full5_cuts.json';
import {Cut, makeDuoPro} from '../lib/duo_pro';
export default makeDuoPro('duo_full5', tl, cuts as Cut[]);
