import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/v9');import film9,film7,film,perf,bpy,json
s=film7.setup(720,8,2);film7.SID='eat';film.SH={};film7.wetness(0);film.NOW=0
f=film9.FN['eat']();D=film9.DUR['eat']
def setn(q):film7.NOWT=q;film.NOW=q
perf.perform(f,1.5,D,setn);bpy.context.view_layer.update()
from collections import Counter
T=Counter()
for m in bpy.data.materials:
    if m.node_tree:
        for n in m.node_tree.nodes:T[n.type]+=1
print('NODES',T.most_common(14));print('IMG',[(i.name,tuple(i.size)) for i in bpy.data.images][:30])
c=s.camera;print('CAM',[list(r) for r in c.matrix_world],c.data.lens,c.data.sensor_height)
L=[dict(t=o.data.type,e=o.data.energy,c=list(o.data.color),m=[list(r) for r in o.matrix_world],s=getattr(o.data,'size',0)) for o in bpy.data.objects if o.type=='LIGHT' and not o.hide_render];json.dump(L,open('/tmp/claude-0/s/924393148190/scratchpad/v12/three/lights.json','w'));print('LIGHTS',len(L))
bpy.ops.export_scene.gltf(filepath='/tmp/claude-0/s/924393148190/scratchpad/v12/three/eat.glb',export_apply=True,export_cameras=True,export_lights=False,use_renderable=True,export_animations=False,export_yup=True)
import os,shutil
O='/tmp/claude-0/s/924393148190/scratchpad/v12/three/';os.makedirs(O+'tex',exist_ok=True);M={}
for m in bpy.data.materials:
    if not m.node_tree:continue
    d={}
    for n in m.node_tree.nodes:
        if n.type=='BSDF_PRINCIPLED':
            for k in('Base Color','Roughness','Metallic','Emission Color','Emission Strength','Coat Weight'):
                v=n.inputs[k].default_value;d[k]=[round(x,4) for x in v] if hasattr(v,'__len__') else v
        if n.type=='TEX_IMAGE' and n.image:
            i=n.image.name
            for t in('_diff','_nor_gl','_rough'):
                if t in i:
                    p=bpy.path.abspath(n.image.filepath);d[t]=i
                    if os.path.exists(p) and not os.path.exists(O+'tex/'+i):shutil.copy(p,O+'tex/'+i)
            if not any(t in i for t in('_diff','_nor','_rough')):
                d['img']=i.split('.')[0]+'.png';q=O+'tex/'+d['img']
                if not os.path.exists(q) and 'exr' not in i:
                    try:n.image.save(filepath=q)
                    except Exception as e:print('imgfail',i)
        if n.type=='MAPPING':d['scale']=list(n.inputs['Scale'].default_value)
        if n.type=='MIX' and n.data_type=='RGBA' and 'mixA' not in d:d['mixA']=list(n.inputs[6].default_value);d['mixB']=list(n.inputs[7].default_value)
    M[m.name]=d
json.dump(M,open(O+'mats.json','w'),indent=0)
for w in bpy.data.worlds:
    if w.node_tree:
        for n in w.node_tree.nodes:
            if n.type=='TEX_ENVIRONMENT':print('ENV',n.image.filepath);shutil.copy(bpy.path.abspath(n.image.filepath),O+'env.exr')
            if n.type=='BACKGROUND':print('BG',n.inputs[1].default_value)
print('EXPOSURE',s.view_settings.view_transform,s.view_settings.look,s.view_settings.exposure)
