"""w3.py out.json [ids]: motion of the rest of EP.1 (scenes C to H). one clear action per shot, then the camera, always the same ending.
frames are 24 per second; the edit plays them at .60 to .80 source frames per film frame"""
import json,sys
B='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/o/'
E=" The eyes stay open and keep their flat square shape. Photorealistic cinematic 3D film, sharp details, smooth natural motion."
R=" Rain keeps falling and splashes on the ground."
M=dict(
S21=(49,"The boy lifts the bread to his mouth, then his phone lights up and buzzes in his hand, he turns his head to the phone and his face brightens. The orange cat stretches its neck toward the bread. The light bulbs sway a little in the wind."+R),
S22=(33,"The smartphone vibrates in the hand and shakes, rain drops fall on the glass and slide down, warm light flickers on the sleeve, the hand lifts the phone closer to the camera."),
S23=(49,"The mother stirs the pot in slow circles with the ladle, hot steam rises, she smiles, nods and talks on the phone, she turns her head a little to the side."),
S24=(49,"The boy swallows hard, his shoulders jump, he talks quickly on the phone with a nervous smile, shakes his head, his eyes look away to the side and back."+R),
S25=(37,"The orange cat jumps back a little in surprise, its ears go up, it turns its head from the belly to the camera with huge round eyes, the tail whips."),
S26=(33,"She smiles and slowly shakes her head, talks softly on the phone, steam drifts past her face, golden light flickers."),
S27=(45,"The bandaged hand slowly moves away and hides behind the wooden ladle, the other hand gently pushes the little cake to the middle of the table, steam rises from the bowls. The camera slowly moves closer to the bandaged hand."),
S28=(45,"His lips tremble, he nods bravely and talks on the phone, one tear rolls down his cheek, he wipes it away with the back of his block hand and smiles."+R),
S31=(53,"The young man in white leans into the camera, talks fast and excited, waves one hand and laughs, his eyebrows jump, the hand-held camera shakes a little."),
S32=(57,"He jerks back in surprise, his mouth falls open, he grabs the phone with both hands and shouts with joy, his eyes grow huge, hair bounces."+R),
S33=(49,"He rubs the back of his neck, looks away to the side, sighs, talks quietly, then he looks at the camera for a moment and his smile fades."),
S34=(69,"He jumps up high beside the red scooter and pumps his fist, lands with a big water splash, laughs and spins around once, the orange cat runs away."+R),
S35=(41,"He comes even closer to the camera, whispers, his eyes dart to the side, he shakes his head slowly, the ceiling light behind him flickers and goes dark."),
S36=(49,"He laughs and bumps his big block fist against the camera three times, his shoulders bounce, hair shakes."+R),
S37=(49,"He bumps his fist weakly toward the camera, then the fist sinks down, his smile disappears, he slowly lowers his head, the lights behind him go out one after another."),
S41=(49,"The pink neon frame above the entrance flickers and lights up, the boy on the scooter turns his head up to the building, his jacket flutters in the wind, fog moves over the wet street, lightning flashes in the violet clouds."+R),
S42=(45,"He climbs the stairs toward the camera step by step with the heavy box, his body sways from side to side, he breathes hard, dust falls from the ceiling, the shadow on the wall moves in another direction."),
S43=(41,"The block hand slowly wipes the water from the white label, drops run over the cardboard, the beam of light moves across the paper."),
S44=(49,"He listens to the phone, talks, then he freezes, slowly takes the phone from his ear and stares at it with wide eyes, the violet light on his cheek grows brighter."),
S51=(45,"He walks slowly toward the camera hugging the box and looks around, behind him the dark figure in the door gap moves away and disappears, the door slams."+R),
S52=(45,"The tall hooded figure slowly raises its arm and opens its hand toward the camera, the violet eyes flare up, the robe and the ribbons of light wave in the storm wind."+R),
S53=(49,"The boy looks up at the tall figure, talks shyly, then looks down at the box and up again, water runs down his hair, the hooded shoulder in the foreground moves slowly."+R),
S54=(41,"The hood tilts slowly toward the camera, the violet slit eyes narrow and glow brighter, smoke flows out of the darkness, rain drops fall from the rim, the chain swings."),
S55=(41,"His lips open to say a word, he stops, presses them together and swallows, his eyes fill with tears, he looks up slowly, water drops run down his cheeks."),
S56=(45,"The boy bows and pushes the box forward with both hands, the tall figure bends down and takes the box with both gloves, the robe waves in the wind."+R),
S57=(45,"A strong stream of golden light flows out of the boy's chest into the open box, his body jerks and shakes, golden cubes whirl through the air, the figure pulls the box back, bright pulses of light."+R),
S58=(45,"The phone falls into the puddle and bounces, water splashes up, the screen flashes and vibrates in the water, behind it the boy sinks down on his knees."),
S59=(49,"He leans forward on his knees and stretches his trembling hand toward the camera, his mouth opens and closes while he begs, golden light streams out of his chest, the hooded figure behind him turns away."+R),
S60=(53,"His body breaks apart into hundreds of glowing golden cubes that fly up into the sky against the rain, he slowly disappears, waves of golden light run over the wet floor."),
S61=(41,"The hooded figure walks away into the violet mist with the golden box, the robe swings with every step, the last golden cubes rise to the moon, the phone in the foreground vibrates and lights up."+R),
S71=(61,"The glowing conveyor belt carries the sleeping boy and the boxes toward the camera, hundreds of boxes glide past on other belts, tiny golden lights float, the camera slowly flies down to him."),
S72=(45,"He lifts his head from the belt and looks around confused, his eyebrows go up, cyan light moves across his face, the belt under him slides by."),
S73=(53,"The boy sits up on the moving belt and leans back in surprise, the floating glass screen glides closer to him and lights up, boxes slide past on the belts behind."),
S74=(45,"His eyes grow huge, his mouth falls open, he looks down at his hands and presses one hand on his chest, he shakes his head, boxes glide past behind him."),
S75=(49,"The belt tips over and he falls down into the bright golden portal, his arms and legs kick wildly, he spins around and screams, the boxes tumble past him, light rays burst out of the portal."),
S81=(57,"The red-haired girl bends down closer to the camera and shouts, her mouth opens and closes, she shakes her fist and then smiles with relief, her hair and pink petals move in the wind, clouds drift."),
S82=(37,"He lifts his head from the grass and looks around confused, his hair moves, the grass and flowers sway, a petal slides off his cheek."),
S83=(61,"The camera rises over the two people and flies toward the giant stair city, the waterfalls pour down, the green dragon beats its wings and flies through the water, clouds drift, cherry petals fly past."),
S84=(49,"He leans over the bucket and touches his own cheek, his mouth falls open, he pulls back in shock, the water ripples and the light dances on his face, petals fall into the water."),
S85=(61,"She runs toward the camera, talks over her shoulder and laughs, pulls the stumbling boy by the wrist, their hair and clothes bounce with every step, stalls and lanterns pass by, petals fly."),
S86=(45,"The old man smiles, slowly waves his hand and nods his head, his hat brim moves in the wind, petals fall, people walk far behind him."),
S87=(41,"He jumps back in shock and points with a shaking arm past the camera, shouts, looks at the girl and back again, she turns her head to him."),
S88=(53,"She tilts her head, shrugs her shoulders and talks, smiles crookedly, behind her the boy slowly shakes his head and stares at the camera, petals fall."),
S89=(41,"The block hands slowly turn the old straw hat toward the camera, the little white cloth tag inside moves, thin warm steam rises, one pink petal falls into the hat. The hands tremble."),
)
if __name__=='__main__':
    ids=sys.argv[2:] or list(M);J=[dict(id=i,image=B+i+'.png',w=576,h=1024,f=M[i][0],seed=3,prompt=M[i][1]+(E if i not in('S22','S25','S27','S43','S58','S61','S89') else E[E.index(' Photo'):])) for i in ids];json.dump(J,open(sys.argv[1] if len(sys.argv)>1 else 'w3.json','w'));bad=[i for i in ids if (M[i][0]-1)%4];print(len(J),'clips',sum((j['f']-1)//4+1 for j in J),'latent steps','bad length' if bad else '',bad)
