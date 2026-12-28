"""V8 dna8.py is the only source of looks. This writes src/shared/Data/Characters.luau from it."""
import sys,os;H=os.path.dirname(os.path.abspath(__file__));V8=os.environ.get('V8_SRC',H+'/../../V8_ANIME_ROBLOX/src');sys.path.insert(0,V8)
from dna8 import DNA,lock
A=dict(CH01='HYBRID WP_21 ENERGY EQ_COMM_01 EQ_FEET_01',CH02='ASSASSIN WP_02 ENERGY EQ_MASK_01 EQ_WAIST_01',CH07='ASSASSIN WP_03 SHADOW EQ_ARM_01',CH08='WARRIOR WP_04 LIGHT EQ_GUARD_01',CH05='SUMMONER WP_10 DARKNESS EQ_MAGIC_01',CH09='SUPPORT WP_09 FIRE EQ_NECK_01',CH10='HEALER WP_08 WATER EQ_EAR_01',CH11='GUARDIAN WP_05 EARTH EQ_HAND_01',CH12='MAGE WP_07 ARCANE EQ_MAGIC_01',CH04='HYBRID WP_22 WIND EQ_TECH_01',CH03='SUPPORT WP_23 NATURE EQ_TRINK_01',BG01='WARRIOR WP_14 EARTH EQ_BACK_01',BG02='ELEMENTALIST WP_18 LIGHT EQ_MAGIC_01',BG03='ELEMENTALIST WP_19 ICE EQ_NECK_01',BG04='WARRIOR WP_11 WIND EQ_GUARD_01',BG05='HYBRID WP_12 FIRE EQ_ARM_01',BG06='SUPPORT WP_24 ARCANE EQ_COMM_01',BG07='ARCHER WP_17 ENERGY EQ_WAIST_01',BG08='HEALER WP_20 NATURE EQ_CLOAK_01',BG09='ARCHER WP_16 LIGHTNING EQ_TRINK_01')
def lu(v):
    if v is None:return 'nil'
    if isinstance(v,bool):return str(v).lower()
    if isinstance(v,int):return '0x%06X'%v if v>0xffff else str(v)
    if isinstance(v,float):return repr(round(v,5))
    if isinstance(v,str):return '"%s"'%v.replace('"','\\"')
    if isinstance(v,dict):return '{ '+', '.join(f'{k} = {lu(x)}' for k,x in v.items() if x is not None)+' }' if v else '{}'
    return '{ '+', '.join(lu(x) for x in v)+' }' if v else '{}'
o='--!strict\n-- สร้างอัตโนมัติจาก V8 dna8.py ด้วย tools/export_characters.py  ห้ามแก้มือ\nreturn {\n'
for i,d in DNA.items():
    c,w,e,*g=A[i].split();look={k:d[k] for k in('build','face','hair','horns','top','legs','shoes','hands','acc','cape','gait') if d.get(k) is not None}
    o+=f'\t{i} = {{ name = {lu(d["name"])}, role = {lu(d["role"])}, group = "{d["group"]}", lock = "{lock(i)}", class = "CL_{c}", weapon = "{w}", element = "EL_{e}", outfit = "OF_{i}_A", gear = {lu(g)}, voice = {lu(d["voice"])}, pose = {lu(d["sig"])}, dna = {lu(look)} }},\n'
open(H+'/../src/shared/Data/Characters.luau','w').write(o+'}\n');print(len(DNA),'characters')
