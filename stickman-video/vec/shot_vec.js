const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:1800}});
p.on('pageerror',e=>console.log('ERR',e.message));
for(const w of process.argv.slice(2)){await p.goto(`file://${__dirname}/sheet_vec.html?who=${w}`);await p.waitForFunction(()=>document.title==='done');
await p.locator('#out').screenshot({path:`${__dirname}/out_${w}.png`});console.log('ok',w);}await b.close();})();
