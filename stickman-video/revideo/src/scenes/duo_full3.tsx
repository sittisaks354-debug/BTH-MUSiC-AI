// เออ จริงด้วย: "คำถามกวนๆ ของต้น ภาค 3" (คลิปเดียว 2-3 นาที) — บท/เสียง/มุมกล้อง: episodes/duo_full3.py
import tl from '../timelines/duo_full3.json';
import cuts from '../timelines/duo_full3_cuts.json';
import {Cut, makeDuo} from '../lib/duo';
export default makeDuo('duo_full3', tl, cuts as Cut[]);
