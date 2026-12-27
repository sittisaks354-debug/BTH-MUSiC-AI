import subprocess,json,os
A=dict(rain=(12,'steady heavy night rain on city asphalt and metal roofs, wide stereo ambience, no thunder, no voices'),
thunder=(5,'single deep cinematic thunder crack with long rolling rumble'),bike=(5,'small delivery motorcycle riding past through rain on wet road, engine and tire spray'),
hall=(5,'dark abandoned building ambience, water dripping, low wind, eerie'),door=(3,'old heavy metal door creaking open slowly, echo in empty building'),
blade=(2,'sharp dagger drawn and slashed, metallic ring, cinematic'),void=(8,'deep underwater void drone, distant ethereal choir, weightless, cinematic'),
fall=(3,'body falling into deep dark water, big muffled splash and sinking bubbles'),roar=(5,'enormous dragon roar in a cavern, deep, terrifying, long echo'),
vib=(3,'mobile phone vibrating on a hard wet surface, close up'),ding=(2,'soft magical game interface notification chime, dark fantasy'),glitch=(2,'digital glitch error stutter sound, deep impact'),
kitchen=(5,'cosy small home kitchen, gentle simmering soup pot, night, quiet'),box=(2,'cardboard box being opened, tape ripping, close up'),fire=(5,'torches crackling in a stone dungeon, low wind'),hit=(3,'deep cinematic trailer impact hit with sub and long tail'),heart=(5,'slow heavy heartbeat, close, tense'),riser=(3,'tense cinematic reverse riser, whoosh ending abruptly'))
for k,(d,p) in A.items():
    f=f'sx/{k}.mp3'
    if os.path.exists(f):continue
    r=subprocess.run(['curl','-sS','-m','60','-o',f+'.t','-w','%{http_code}','-H','Content-Type: application/json','-d',json.dumps(dict(text=p,duration_seconds=d,prompt_influence=.45)),'https://api.elevenlabs.io/v1/sound-generation'],capture_output=True,text=True).stdout
    if r=='200':os.rename(f+'.t',f);print(k,'ok',flush=True)
    else:print(k,r,open(f+'.t').read()[:200],flush=True)
