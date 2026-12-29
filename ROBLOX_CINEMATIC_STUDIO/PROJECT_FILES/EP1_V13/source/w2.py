"""V13 motion prompts. f = frames at 24 fps (4k+1)"""
import json,sys
B='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/o/';X=" Photorealistic cinematic 3D film, sharp details, smooth natural motion."
M={
'S01':(41,"The frightened boy steps back and hugs the glowing box, his eyes widen and his mouth trembles. Behind him the tall hooded figure slowly raises its gloved fist, its torn robe strips flutter in the strong wind, violet and gold ribbons of light swirl around them. Heavy rain falls and splashes on the wet floor, clouds drift past the moon. The camera slowly pushes in."),
'S02':(37,"Heavy rain drops hit the cardboard and the paper label and splash, water runs down over the tape, the cyan light under the lid pulses and grows brighter, both block hands tremble and grip the box tighter. The camera slowly moves closer to the label."),
'S03':(33,"He quickly lifts his head and looks up, his eyes open wide in shock, his mouth opens and he gasps, wet hair shakes, water drops run down his cheeks, bright violet lightning flashes behind him."),
'S04':(41,"The violet clouds swirl around the giant moon, ribbons of violet and golden light spin fast between the two figures, the long robe waves in the strong wind, the boy steps back, lightning flickers far away, rain falls. The camera slowly pushes in."),
'S05':(49,"The angry young man above leans over the railing, shakes his pointing arm and shouts down, his mouth opens and closes while he talks. Below him the courier looks up and nods twice while he holds his box. Golden dust floats in the sunbeams."),
'S06':(33,"He nods happily, says one short word and smiles, his shoulders bounce, golden dust floats in the sunbeam."),
'S07':(33,"The laughing grandfather puts the big potted plant down on the boxes, the boxes sink under the weight, the courier bends his knees and raises his eyebrows, the green leaves shake."),
'S08':(33,"The laughing girl jumps up and pushes the teddy bear onto the stack, the tall stack of boxes wobbles, the courier staggers and squeezes his eyes."),
'S10':(49,"The cheerful old auntie talks and pushes the two big shiny black trash bags toward the courier, the bags swing. The courier leans back with the wobbling boxes and blinks in surprise."),
'S11':(45,"The absurdly tall tower of boxes sways left and right, he staggers to keep the balance, the teddy bear and the plant shake, the black trash bags swing on his elbows, a sweat drop runs down, he says one word with a forced smile."),
'S12':(45,"He stares at the glowing phone, his eyebrows jump up and his mouth falls open, then his head and shoulders slowly sink down in disappointment. Golden dust floats in the sunbeams."),
'S13':(53,"The red scooter races toward the camera and leans into the turn, the wheels spin and splash water, his jacket flutters in the wind, the city lights streak past as long light trails, rain falls."),
'S14':(49,"He rides through the rain, the city lights stream past behind him, his jacket collar flutters, he blinks slowly and looks down sadly, then he lifts his eyes and looks forward again."),
}
J=[dict(id=i,image=B+i+'.png',w=int(sys.argv[2]) if len(sys.argv)>2 else 576,h=int(sys.argv[3]) if len(sys.argv)>3 else 1024,f=f,seed=3,prompt=p+X) for i,(f,p) in M.items()]
json.dump(J,open(sys.argv[1],'w'));print(len(J),'clips',sum((j['f']-1)//4+1 for j in J),'latent steps')
