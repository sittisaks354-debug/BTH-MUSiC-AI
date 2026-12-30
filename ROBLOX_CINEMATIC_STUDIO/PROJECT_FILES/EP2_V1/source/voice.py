"""voice.py: makes the 23 lines. A hard cap stops it before more than 520 characters have ever been sent."""
import sys,os,json,re,difflib,subprocess
os.chdir('/tmp/claude-0/s/924393148190/scratchpad/ep02')
sys.path.insert(0,'../v8');from el import say;from lines import L
CAP=520;U='el/used.json';used=json.load(open(U)) if os.path.exists(U) else {}
for k in [int(x) for x in sys.argv[1:]] or sorted(L):
    who,v,tag,t,st=L[k];s=(tag+' '+t).strip();f=f'el/{k}.mp3'
    if os.path.exists(f):continue
    if sum(used.values())+len(s)>CAP:print('CAP reached, stopped before line',k);break
    used[f'{k}:{s}']=len(s);json.dump(used,open(U,'w'),ensure_ascii=False)
    print(k,who,'ok' if say(v,s,f,'eleven_v4',st) else 'FAILED',flush=True)
print('sent characters',sum(used.values()))
