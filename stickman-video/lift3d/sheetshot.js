const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:2400,height:1800}});
p.on('pageerror',e=>console.log('ERR',e.message));
for(const w of process.argv.slice(3)){await p.goto(`http://localhost:8766/${process.argv[2]}?who=${w}`);await p.waitForFunction(()=>document.title==='done',{timeout:180000});
await p.locator('#out').screenshot({path:`/home/user/BTH-MUSiC-AI/stickman-video/output/model_sheets/${w}.png`});console.log('ok',w);}
await b.close();})();
