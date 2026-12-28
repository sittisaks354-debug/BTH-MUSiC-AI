// เออ จริงด้วย: "คำถามกวนๆ ของต้น" (คลิปเดียว 2-3 นาที) — บท/เสียง/มุมกล้อง: episodes/duo_full.py
import tl from '../timelines/duo_full.json';
import cuts from '../timelines/duo_full_cuts.json';
import {Cut, makeDuo} from '../lib/duo';
export default makeDuo('duo_full', tl, cuts as Cut[]);
