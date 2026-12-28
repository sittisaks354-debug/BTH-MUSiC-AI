"""ฉากหลังสนามสู้จากฉาก V8 จริง ไม่มีตัวละคร"""
from sets8 import *;from st8 import *;import film8,sys
os.makedirs('spr',exist_ok=True)
k=sys.argv[1];s=scene(1200,1100,24,4)
if k=='town':town();film8.townlight();cam((0,-5.2,2.5),(0,20,3.6),21,8)
else:
    film8.hall();area((-4,-4,5),(0,1,1.5),700,(1,.86,.64),3.2);area((4,-3,5),(0,1,1.5),420,(.62,.55,1),3.);cam((0,-9.5,2.6),(0,4,3.1),24,8)
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=88;s.render.filepath=f'spr/bg_{k}.jpg';bpy.ops.render.render(write_still=True)
