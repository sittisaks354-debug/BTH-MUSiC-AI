// เออ จริงด้วย: "คำถามกวนๆ ของต้น ภาค 2" (คลิปเดียว 2-3 นาที) — บท/เสียง/มุมกล้อง: episodes/duo_full2.py
import tl from '../timelines/duo_full2.json';
import cuts from '../timelines/duo_full2_cuts.json';
import {Cut, makeDuo} from '../lib/duo';
export default makeDuo('duo_full2', tl, cuts as Cut[]);
