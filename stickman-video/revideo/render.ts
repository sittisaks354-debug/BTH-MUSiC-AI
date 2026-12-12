// เรนเดอร์ภาพจาก Revideo (ไม่มีเสียง):  npx tsx render.ts <ชื่อตอน> [ช่วงวินาที เช่น 0,3]
import {renderVideo} from '@revideo/renderer';
const name = process.argv[2] ?? 'office';
const range = process.argv[3] ? (process.argv[3].split(',').map(Number) as [number, number]) : undefined;
await renderVideo({
  projectFile: `./src/projects/${name}.ts`,
  settings: {
    outFile: `${name}${range ? '_clip' : ''}.mp4` as `${string}.mp4`, outDir: './out', logProgress: true, workers: Number(process.env.WORKERS ?? 1),
    projectSettings: range ? {range} : undefined,
    puppeteer: {executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox']} as any,
  },
});
process.exit(0);
