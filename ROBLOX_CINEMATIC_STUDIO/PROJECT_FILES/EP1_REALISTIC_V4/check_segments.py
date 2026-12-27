"""หยุดงานถ้าช็อตไหนยาวไม่ตรง EDL ป้องกันภาพเลื่อนจากเสียง"""
import subprocess,sys
from edl import *
bad=0
for e in E:
    f=f'/tmp/claude-0/s/924393148190/scratchpad/sr/v4seg{e[0]}.mp4'
    d=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip() or 0
    if abs(float(d)-e[3])>.02:print('ช็อต',e[0],'ยาว',d,'ต้องเป็น',e[3]);bad=1
print('ความยาวช็อต','ไม่ผ่าน' if bad else 'ผ่านครบ');sys.exit(bad)
