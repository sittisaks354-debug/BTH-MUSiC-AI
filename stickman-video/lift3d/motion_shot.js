// node lift3d/motion_shot.js [job...]  job = "mode:cat:rig:who:page" -> output/motion/*.jpg (ต้องเปิด http.server 8766 ที่ stickman-video)
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const OUT = path.join(__dirname, '..', 'output', 'motion'); fs.mkdirSync(OUT, {recursive: true});
(async () => {
  const b = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
  for (const job of process.argv.slice(2)) {
    const [mode, cat = 'body', rig = 'R15', who = 'WORK', page = '0'] = job.split(':'), st = Date.now();
    const p = await b.newPage(); p.on('pageerror', e => console.log('ERR', job, e.message));
    await p.goto(`http://localhost:8766/lift3d/motion_sheet.html?mode=${mode}&cat=${cat}&rig=${rig}&who=${who}&page=${page}`);
    await p.waitForFunction('window.DONE', null, {timeout: 600000});
    if (mode === 'meta') { const m = await p.evaluate(() => window.META); fs.writeFileSync(path.join(OUT, 'motion_meta.json'), JSON.stringify(m)); console.log('meta', m.length); await p.close(); continue; }
    const d = await p.evaluate(() => document.getElementById('out').toDataURL('image/jpeg', .86));
    const f = path.join(OUT, mode === 'rig' ? `rig_${who}.jpg` : `${mode}_${cat}_${rig}${mode === 'strip' ? '_p' + (+page + 1) : ''}.jpg`);
    fs.writeFileSync(f, Buffer.from(d.split(',')[1], 'base64')); console.log(f, Date.now() - st, 'ms'); await p.close();
  }
  await b.close();
})();
