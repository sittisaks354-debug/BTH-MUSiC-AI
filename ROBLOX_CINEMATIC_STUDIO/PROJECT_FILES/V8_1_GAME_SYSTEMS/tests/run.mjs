// รันไฟล์ Luau ของเกมจริงด้วย luau-web (ฟรี)  ใช้: node tests/run.mjs [ชื่อเทสต์]
import fs from 'node:fs';import path from 'node:path';import {createRequire} from 'node:module';import {pathToFileURL} from 'node:url'
const H=path.dirname(new URL(import.meta.url).pathname),R=path.join(H,'..')
const base=process.env.LUAU_WEB||path.join(H,'node_modules/luau-web')
const {LuauState}=await import(pathToFileURL(path.join(base,'src/index.js')))
export async function boot(){
  const st=await LuauState.createAsync({print:(...a)=>console.log(...a)});const src={}
  const walk=d=>{for(const f of fs.readdirSync(path.join(R,d)).sort()){const p=d+'/'+f;if(fs.statSync(path.join(R,p)).isDirectory())walk(p);else if(f.endsWith('.luau'))src[p]=fs.readFileSync(path.join(R,p),'utf8')}}
  walk('src');walk('tests');if(process.env.DUMP)src['tests/dump.spec.luau']=fs.readFileSync(path.join(R,'tools/dump.spec.luau'),'utf8');const fns={}
  for(const [p,s] of Object.entries(src)){const f=st.loadstring('return function(script, require, game, workspace, task, Instance, Enum, Vector3, CFrame, Color3, UDim2, UDim, Vector2, TweenInfo, os, warn, NumberSequence, ColorSequence, NumberRange, RaycastParams, OverlapParams)\n'+s.replace(/^--!strict\n/,'')+'\nend',p);if(typeof f==='string')throw new Error('คอมไพล์ไม่ผ่าน '+p+': '+f);fns[p]=(await f())[0]??await f()}
  return {st,fns,src}
}
const {st,fns}=await boot()
const loader=st.loadstring(fs.readFileSync(path.join(H,'loader.lua'),'utf8'),'loader',true)
const T0=Date.now();const which=process.argv.slice(2)
const r=await loader(fns,Object.keys(fns).join('\n'),which.join(','))
const out=Array.isArray(r)?r[0]:r
if(process.env.DUMP)fs.writeFileSync(process.env.DUMP,out)
console.log('เวลา',((Date.now()-T0)/1000).toFixed(1),'วินาที')
process.exit(/FAIL [1-9]/.test(String(out))?1:0)
