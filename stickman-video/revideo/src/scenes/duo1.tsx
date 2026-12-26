// เออ จริงด้วย #1: "เข้างาน" — บท/เสียง: episodes/duo1.py
import tl from '../timelines/duo1.json';
import {Cut, makeDuo} from '../lib/duo';
const CUTS: Cut[] = [
  {cam: 'W', t: 'normal', tp: 'sit_talk', p: 'deadpan', pp: 'sit'},
  {cam: 'P', p: 'deadpan', pp: 'sit_shrug'},
  {cam: 'T', t: 'shock', tp: 'sit_talk'},
  {cam: 'W', t: 'normal', p: 'angry', pp: 'sit_point'},
  {cam: 'T', t: 'normal', tp: 'sit_think'},
  {cam: 'P', p: 'deadpan', pp: 'sit'},
  {cam: 'W', t: 'shock', tp: 'sit_shrug', p: 'deadpan'},
  {cam: 'TT', t: 'tired', tp: 'sit'},
  {cam: 'PP', p: 'rage', pp: 'sit_rage', shake: 22},
];
export default makeDuo('duo1', tl, CUTS);
