import json
B='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/'
N2=B+'o/N2.png'
MAT=" Photorealistic cinematic render of real physical materials: woven canvas and cotton, worn leather, brushed steel, tiny scratches, visible fabric fibres and stitches, ray-traced global illumination, natural skin colour. No text, no letters, no numbers, no watermark."
SH="Turn the blocky 3D character in image 1 into a high-end film puppet made of the same real materials, with the same lighting and level of detail as the character in image 2. Keep exactly the same pose, camera, body proportions, big square head with flat cube face, square eyes, hair shape, clothes and colours as image 1. The hands are plain solid blocks without any fingers. Full body, plain light grey studio background, soft neutral white studio light. "
W=dict(aunt="A cheerful old auntie: grey hair in thick glossy strands tied in a bun, big smiling square eyes, small thin line smile, pink cotton blouse with pale pink cuffs, mint green apron with stitched pocket, blue trousers, blue block shoes.",
cust="A grumpy young man: dark brown side-parted hair in thick glossy strands, angry thick eyebrows, white cotton shirt with pale green collar and cuffs, olive green trousers, brown block shoes.",
gran="A kind old grandfather: white side-parted hair in thick strands, smiling, light blue cotton shirt with cream collar and buttons, brown trousers, block shoes.",
girl="A cheerful student girl: dark hair in a bun, smiling, yellow cotton shirt with cream collar, blue trousers, block shoes.",
mom="A warm gentle mother: hair in a bun, soft smile, pale yellow blouse, coral linen apron, violet trousers.",
kan="A handsome friendly young man: brown side-parted glossy hair, white shirt with buttons and light blue collar, blue jeans.",
kil="A tall sinister hooded figure: heavy dark indigo wool robe with torn hanging strips, leather belts with steel buckles, completely black empty hood with only two glowing violet slit eyes, silver ring with a small dragon head on one hand, violet rim light.")
J=[dict(id='K_'+k,ref=[B+f'b3d/sh/sh_{k}_006.jpg',N2],w=512,h=912,seed=2,prompt=SH+v+MAT) for k,v in W.items()]
json.dump(J,open('j3.json','w'))
a=json.load(open('j2.json'))
for x in a:x['ref']=[B+'ref/opn0.jpg',N2] if x['id']=='E1' else [B+'ref/turn30.jpg',N2,B+'ref/kiA.png']
json.dump(a+J,open('jall.json','w'));print([(x['id'],len(x['ref'])) for x in a+J])
