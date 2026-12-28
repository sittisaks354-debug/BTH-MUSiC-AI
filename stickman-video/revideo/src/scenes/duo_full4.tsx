// เออ จริงด้วย: "คำถามกวนๆ ของต้น ภาค 4" (คลิปเดียว 2-3 นาที) — บท/เสียง/มุมกล้อง: episodes/duo_full4.py
import tl from '../timelines/duo_full4.json';
import cuts from '../timelines/duo_full4_cuts.json';
import {Cut, makeDuo} from '../lib/duo';
export default makeDuo('duo_full4', tl, cuts as Cut[]);
