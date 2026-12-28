// เออ จริงด้วย #2: "หักเงินเดือน" — บท/เสียง: episodes/duo2.py
import tl from '../timelines/duo2.json';
import {Cut, makeDuo} from '../lib/duo';
const CUTS: Cut[] = [
  {cam: 'W', t: 'normal', tp: 'sit_talk', p: 'deadpan', pp: 'sit'},
  {cam: 'P', p: 'deadpan', pp: 'sit_shrug'},
  {cam: 'T', t: 'shock', tp: 'sit_talk'},
  {cam: 'P', p: 'angry', pp: 'sit_point'},
  {cam: 'T', t: 'grin', tp: 'sit_talk'},
  {cam: 'PP', p: 'rage', pp: 'sit_rage', shake: 18},
  {cam: 'W', t: 'normal', tp: 'sit_think', p: 'deadpan', pp: 'sit'},
  {cam: 'P', p: 'deadpan', pp: 'sit_shrug'},
  {cam: 'T', t: 'happy', tp: 'sit_point'},
  {cam: 'PP', p: 'rage', pp: 'sit_rage', shake: 24},
];
export default makeDuo('duo2', tl, CUTS);
