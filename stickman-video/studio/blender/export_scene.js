const {chromium}=require('playwright');const fs=require('fs');const [,,t,out]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/story_mv.html',async r=>{const q=await r.fetch();let h=await q.text();h=h.replace('window.seek = T',"import('three/addons/exporters/GLTFExporter.js').then(m => window.GE = m.GLTFExporter).catch(e=>console.error(e)); window.SC=sc; window.CM=cam; window.THR=THREE; window.seek = T");r.fulfill({response:q,body:h})});
await p.goto('http://localhost:8766/lift3d/story_mv.html');await p.waitForFunction(()=>document.title==='ready'&&window.GE,{timeout:60000});
await p.evaluate(tl=>window.load(tl),JSON.parse(fs.readFileSync('lift/out/'+(process.argv[4]||'mv03v2')+'.json')));
const j=await p.evaluate(async t=>{window.NOSUB=true;const img=window.grab(t,.92);const sc=window.SC,cam=window.CM;const rm=[];sc.traverse(o=>{if(o.isInstancedMesh||o.isLight||(o.material&&o.material.isShaderMaterial))rm.push(o)});rm.forEach(o=>o.visible=false);sc.updateMatrixWorld(true);
const buf=await new window.GE().parseAsync(sc,{binary:true,onlyVisible:true});let s='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));
return{img,glb:btoa(s),cam:cam.matrixWorld.elements,fov:cam.fov}},+t);
fs.writeFileSync(out+'.glb',Buffer.from(j.glb,'base64'));fs.writeFileSync(out+'_three.jpg',Buffer.from(j.img.split(',')[1],'base64'));fs.writeFileSync(out+'.json',JSON.stringify({cam:j.cam,fov:j.fov}));await b.close()})()
