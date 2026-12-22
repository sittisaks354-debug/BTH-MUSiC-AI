const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:2400,height:1350}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CON',m.text())});
const dir=process.env.OUT||'/home/user/BTH-MUSiC-AI/stickman-video/output/model_sheets_block';require('fs').mkdirSync(dir,{recursive:true});
for(const w of process.argv.slice(2)){await p.goto(`http://localhost:8766/lift3d/sheet2.html?who=${w}`);await p.waitForFunction(()=>document.title==='done',{timeout:300000});
await p.locator('#out').screenshot({path:`${dir}/${w}.png`});console.log('ok',w);}
await b.close();})();
