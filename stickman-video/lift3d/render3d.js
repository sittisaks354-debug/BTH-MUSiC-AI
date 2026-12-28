// node lift3d/render3d.js <name>              -> lift/out/<name>_9x16.mp4 (มีเสียง)
// node lift3d/render3d.js <name> stills t1,t2 -> ภาพนิ่งตรวจงาน lift/out/<name>_t.jpg
// ต้องเปิด: cd stickman-video && python3 -m http.server 8766 --bind 127.0.0.1
const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');const path=require('path');
const name=process.argv[2], mode=process.argv[3], arg=process.argv[4];
const OUT=path.join(__dirname,'..','lift','out');const tl=JSON.parse(fs.readFileSync(path.join(OUT,name+'.json')));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CON',m.text())});
await p.goto('http://localhost:8766/lift3d/'+(process.env.PAGE||'movie')+'.html');await p.waitForFunction(()=>document.title==='ready',{timeout:120000});
await p.evaluate(t=>window.load(t),tl);if(process.env.NOSUB)await p.evaluate(()=>{window.NOSUB=true});
if(mode==='stills'){for(const t of arg.split(',').map(Number)){const st=Date.now();const d=await p.evaluate(t=>window.grab(t,0.88),t);
  const f=path.join(OUT,`${name}_${t}.jpg`);fs.writeFileSync(f,Buffer.from(d.split(',')[1],'base64'));console.log('still',f,Date.now()-st,'ms');}await b.close();return;}
const fps=+(process.env.FPS||30);const t0=+(process.env.T0||0),t1=+(process.env.T1||tl.total);const part=process.env.PART||'';
const out=path.join(OUT,name+part+'_9x16.mp4');const withA=!part;
const args=['-y','-f','image2pipe','-framerate',String(fps),'-i','-'];if(withA)args.push('-i',path.join(OUT,name+'_mix.wav'));
args.push('-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r','30');if(withA)args.push('-c:a','aac','-b:a','192k','-shortest');args.push('-movflags','+faststart',out);
const ff=spawn('ffmpeg',args,{stdio:['pipe','ignore','inherit']});const N=Math.round((t1-t0)*fps);const st=Date.now();
for(let f=0;f<N;f++){const d=await p.evaluate(t=>window.grab(t,0.9),t0+f/fps);const buf=Buffer.from(d.split(',')[1],'base64');
  if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(f%150===0)console.log(`frame ${f}/${N} ${((Date.now()-st)/1000).toFixed(0)}s`);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',out);})();
