const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('http://127.0.0.1:8766/output/covers/');await p.setContent(`<style>body{margin:0;width:1080px;height:1920px;background:url(http://127.0.0.1:8766/output/covers/bg_mv03v3.jpg);font-family:"Noto Sans Thai","DejaVu Sans";font-weight:900;text-align:center;position:relative;color:#fff}
.g{position:absolute;inset:0;background:linear-gradient(#fff 58%,#a8523a 78%,#4a1a2a 100%);mix-blend-mode:multiply}div{position:absolute;left:0;width:1080px}.t span{background:#7a2be0;border-radius:24px;padding:14px 34px;font-size:56px}
.o{paint-order:stroke;-webkit-text-stroke:26px #000}.c{width:190px;height:190px;border-radius:50%;border:12px solid #111;font-size:130px;line-height:190px;box-sizing:content-box}</style>
<div class=g></div><div class=t style="top:110px;text-align:right;width:1030px"><span>MV เพลงใหม่</span></div>
<div class=o style="top:1330px;font-size:138px;color:#ffd34a;line-height:1.3">เธอมาแค่วันเดียว</div><div class=o style="top:1570px;font-size:84px">แล้วเธอ... คือใคร?</div>`);
await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'output/covers/cover_mv03v3.png'});await b.close()})()
