// เออ จริงด้วย #3: "โอที" — บท/เสียง: episodes/duo3.py
import tl from '../timelines/duo3.json';
import {Cut, makeDuo} from '../lib/duo';
const CUTS: Cut[] = [
  {cam: 'W', t: 'normal', tp: 'sit_talk', p: 'calm', pp: 'sit'},
  {cam: 'P', p: 'calm', pp: 'sit_talk'},
  {cam: 'T', t: 'shock', tp: 'sit_shrug'},
  {cam: 'P', p: 'deadpan', pp: 'sit'},
  {cam: 'T', t: 'normal', tp: 'sit_think'},
  {cam: 'P', p: 'deadpan', pp: 'sit_shrug'},
  {cam: 'TT', t: 'shock', tp: 'sit_talk'},
  {cam: 'PP', p: 'rage', pp: 'sit_rage', shake: 16},
  {cam: 'W', t: 'grin', tp: 'sit_point', p: 'deadpan', pp: 'sit'},
  {cam: 'P', p: 'deadpan', pp: 'sit_think'},
  {cam: 'PP', p: 'rage', pp: 'sit_rage', shake: 24},
];
export default makeDuo('duo3', tl, CUTS);
