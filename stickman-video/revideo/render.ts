// เรนเดอร์ภาพจาก Revideo (ไม่มีเสียง) -> out/office_visual.mp4
import {renderVideo} from '@revideo/renderer';
const range = process.argv[2] ? (process.argv[2].split(',').map(Number) as [number, number]) : undefined;
await renderVideo({
  projectFile: './src/project.ts',
  settings: {
    outFile: (process.argv[3] ?? 'office_visual.mp4') as `${string}.mp4`, outDir: './out', logProgress: true, workers: Number(process.env.WORKERS ?? 1),
    projectSettings: range ? {range} : undefined,
    puppeteer: {executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox']} as any,
  },
});
process.exit(0);
