import sys,re,difflib,subprocess
sys.path.insert(0,'../v9')
from edl9 import *
from voice9 import O,c
from tr import m,pcm
a=pcm('../v9/out/EP1_realistic_v7.mp4')
N=lambda s:s.replace('400','สี่ร้อย').replace('5000','ห้าพัน').replace('8600','แปดพันหก').replace('10ปี','สิบปี').replace('0','ศูนย์')
for e in E:
    for k,t in [x for x in e[2] if x[0] in(17,18,19,20)]:
        d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'../v9/vf/{k}.wav']));q=a[int((ST[e[0]]+t-.1)*16000):int((ST[e[0]]+t+d+.15)*16000)]
        h=''.join(x.text for x in m.transcribe(q,language='th',beam_size=3)[0]);print(k,round(difflib.SequenceMatcher(None,c(O[k][2]),N(c(h))).ratio(),2),h,flush=True)
