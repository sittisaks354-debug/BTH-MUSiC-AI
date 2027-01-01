"""shotsrc.py ep : which file every shot really comes from, as the real render sees it. a shot of an older episode with the same name would be rendered silently"""
import sys,os
ep=sys.argv[1];sys.argv=['x'];d=f'/tmp/claude-0/s/924393148190/scratchpad/ep0{ep}';os.chdir(d);sys.path.insert(0,d)
exec(f'from s{ep}all import *');import importlib
E=importlib.import_module('edl4' if ep=='4' else f'edl0{ep}');import eng
b=[]
for s in E.DUR:
    f=eng.SHOTS.get(s);c=getattr(f,'__wrapped__',f);p=c.__code__.co_filename if f else 'NONE'
    if os.path.dirname(os.path.abspath(p if '/' in p else d+'/'+p))!=d or not os.path.basename(p).startswith('s'+ep):b.append((s,p))
    if abs(eng.DURS.get(s,0)-E.DUR[s])>.001:b.append((s,'DUR',eng.DURS.get(s),E.DUR[s]))
print('SHOTSRC ep',ep,len(E.DUR),'shots','WRONG' if b else 'all from its own episode',b)
