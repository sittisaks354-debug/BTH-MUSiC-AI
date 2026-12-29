"""EP.2 master shot list 'the city without the number ONE'. P = picture prompt, M = motion prompt."""
R='/tmp/claude-0/s/924393148190/scratchpad/ep60/p1/ref/';O='/tmp/claude-0/s/924393148190/scratchpad/ep60/e2/o/';O1='/tmp/claude-0/s/924393148190/scratchpad/ep60/e1/o/'
STY=" Premium stylised 3D animated feature film still, blocky toy-like characters with square heads, bevelled block-built world, soft global illumination, rich colour, crisp details, shallow depth of field, vertical frame filled edge to edge. No text, no letters, no numbers, no watermark, no border."
RE="the blocky young man from image 1 with the same square face, spiky black hair, brown eyes and blue patched tunic"
MI="the blocky girl from image {} with the same square face, red hair in a bun, green eyes and green shirt"
PU="the blocky guild clerk woman from image {} with the same square face, tall teal beehive hairdo, red cat-eye glasses and purple waistcoat"
OM="the small blocky girl from image {} with the same square face, two fluffy pink pigtails, blue eyes and yellow dress"
AL="the blocky young hero from image {} with the same square face, swept golden blond hair, blue eyes, white and gold plate armour, white cape and white gloves"
S=[]
U=lambda x:x[0].upper()+x[1:]
def s(id,ref,p,m,seed=11,**k):S.append(dict(id=id,ref=[r if '/' in r else (O+r[1:] if r[0]=='@' else O1+r[1:] if r[0]=='#' else R+r+'.jpg') for r in ref],p=p+STY,m=m,seed=seed,**k))
KEEP=" Head keeps facing the same direction, mouth closed."
HALL="a grand sunny adventurers' guild hall: tall crystal-blue windows with light beams, warm honey-coloured timber beams, wooden counters, plain empty parchment boards, hanging blue crystal lamps"
# A. hook: the word that stops the hall
s('T01',['pump'],f"Medium close-up over a carved wooden counter inside {HALL}. {U(PU.format(1))} leans on one elbow, chin in her hand, extremely bored with half-closed eyes, a huge wooden rubber stamp in the other hand, a stack of blank papers and an ink pad in front of her. Her whole face is clear in soft window light.",
 "She sighs, her eyelids are heavy, she taps the big stamp on the counter once, dust sparkles in the light beam."+KEEP)
s('T02',['ren','@T01.png'],f"Medium close-up from the clerk's side of the counter in the same guild hall as image 2. {U(RE)} stands behind the counter edge with both hands politely folded on the wood, an innocent friendly smile, a wide straw hat hanging on his back. Behind him a long queue of blurred blocky adventurers with colourful capes. His whole face is clear in soft blue window light.",
 "He bows his head a little and smiles politely, people in the queue shift behind him, dust floats in the light."+KEEP)
s('T03',['@T01.png'],"Extreme close-up near the floor of the same guild hall as image 1: a clear drinking glass full of bright red berry juice has just slipped out of a blocky hand and hangs upside down in the air, juice flying out in a big frozen arc of drops, a polished wooden floor below with a reflection, blue window light, blurred boots of adventurers behind.",
 "The glass falls down, hits the wooden floor and bursts into many pieces, red juice splashes in all directions in slow motion.")
s('T04',['ren','@T02.png'],f"Epic symmetrical wide shot in the same guild hall as image 2, from behind and slightly above. In the centre, small, stands {RE}, seen from behind, alone in an empty circle. Around him thirty blocky adventurers of all kinds, knights, wizards, bakers, all turned toward him, frozen, staring with round shocked eyes and open mouths. Long light beams from the crystal-blue windows, total stillness.",
 "Everybody stands frozen and stares, only dust drifts slowly through the light beams, one hat falls down. The camera slowly pushes in.")
s('T05',['@T04.png'],"Funny close-up of three small round blocky blue birds sitting side by side on a honey-coloured timber beam high in the same hall as image 1, all three stare down at the camera with round shocked eyes and open beaks, frozen. Crystal-blue window light behind.",
 "The three birds blink and slowly tilt their heads to the same side at the same time.")
s('T06',['pump','@T01.png'],f"Close-up in the same guild hall as image 2. {U(PU.format(1))} leans far forward over the counter toward the camera, one eyebrow up, squinting suspiciously over the rim of her glasses, one hand cupped behind her ear. Her whole face is clear.",
 "She leans closer and tilts her head, squinting, her beehive hair wobbles."+KEEP)
# B. behind the pillar
s('T07',['mila','ren','@T04.png'],f"Dynamic medium shot in the same guild hall as image 3. {U(MI.format(1))} jumps in from the side in panic and presses her blocky hand over the mouth of the blocky young man from image 2 with spiky black hair and blue tunic, dragging him away backwards, his eyes wide open. Speed lines, flying papers, blurred staring crowd behind.",
 "She grabs him, covers his mouth with her hand and drags him backwards out of the frame, papers fly around.")
s('T08',['mila','@T04.png'],f"Close-up in the shadow behind a huge carved wooden pillar in the same guild hall as image 2. {U(MI.format(1))} whispers angrily, leaning toward the camera, one finger raised in front of her face, eyebrows down, her whole face clear in soft side light, golden hall blurred behind the pillar.",
 "She leans in and shakes her raised finger, looks quickly to the side and back."+KEEP)
s('T09',['ren','@T08.png'],f"Close-up behind the same wooden pillar as image 2. {U(RE)} crouches with his back at the pillar, whispers with a confused worried face, one hand beside his mouth, his whole face clear in soft side light.",
 "He looks left and right nervously and leans closer."+KEEP)
s('T10',['mila','@T08.png'],f"Close-up behind the same wooden pillar as image 2, a little lower angle. {U(MI.format(1))} suddenly very serious, no smile, looks straight at the camera, half of her face in cool blue shadow, one warm light line on her cheek.",
 "She breathes in slowly, the light on her face dims a little, dust sinks."+KEEP)
s('T11',['ren'],"Close-up insert: two blocky hands in blue sleeves from image 1 hold an old wide straw hat in front of a blue patched tunic in soft shadow, the fingers press the brim, a tiny golden light particle rises from the hat. Blurred wooden hall behind.",
 "The hands turn the straw hat slowly, one golden light particle rises from it and goes out.")
s('T12',['ren','@T09.png'],f"Medium close-up behind the same pillar as image 2. {U(RE)} counts on his blocky fingers, both hands raised in front of his chest, eyes on his fingers, tongue between his lips in concentration, comic expression, his whole face clear.",
 "He bends one finger after the other while counting, his head nods with each finger."+KEEP)
s('T13',['mila','@T08.png'],f"Medium close-up behind the same pillar as image 2. {U(MI.format(1))} with crossed arms, chin up, eyes closed, very proud smile, sunlight on her face, comic know-it-all pose.",
 "She nods proudly twice with crossed arms, her hair bun bounces."+KEEP)
s('T14',['omy','@T08.png'],f"Low-angle comic medium shot between two wooden pillars in the same guild hall as image 2. {U(OM.format(1))} peeks out between the pillars with a giant round swirl lollipop bigger than her head, waving, sparkling eyes, sunbeam on her whole face.",
 "She pops out from behind the pillar, waves one hand, the giant lollipop swings."+KEEP)
s('T15',['ren','@T09.png'],f"Close-up behind the same pillar as image 2, front view. {U(RE)} stares into the camera completely blank and stunned, a stiff polite smile, one drop of sweat on his temple, his whole face clear.",
 "He blinks slowly, his stiff smile twitches, the sweat drop slides down."+KEEP)
# C. the measuring stone
s('T16',['merch','@T04.png'],"Wide low shot in the same guild hall as image 2. A giant upright blue crystal stone taller than three people stands on a round stone platform in the centre, carved silver ring around it. The very round rich merchant from image 1 in the green velvet coat presses one hand on the crystal, which shines blinding cyan and gold, light rays through the whole hall, the crowd around cheers with raised arms.",
 "The crystal flares up brighter and brighter, light rays turn through the hall, the crowd jumps and claps, the merchant raises his chin proudly.")
s('T17',['@T16.png'],"Warm medium shot beside the same giant blue crystal as image 1: a small blocky boy with brown hair and suspenders is hugged from both sides by his blocky mother and father, all three laugh with happy tears, soft green and blue light from the crystal, confetti.",
 "The parents hug the boy tightly and lift him up a little, confetti falls, they laugh.")
s('T18',['ren','@T16.png'],f"Medium shot from the side in front of the same giant blue crystal as image 2. {U(RE)} reaches out carefully and lays his blocky hand flat on the glowing crystal, blue light on his hopeful face, the crowd blurred behind.",
 "He lays his hand on the crystal and holds his breath, the blue light trembles.")
s('T19',['ren','@T18.png'],f"The same place and pose as image 2, but all light is gone: the crystal is black and dead, the whole hall is dark, only faint moonlike blue rim light on the edges. {U(RE)} stands with his hand on the black stone, his eyes wide, looking up. Behind him in the darkness only many pairs of round white eyes of the crowd.",
 "Complete stillness in the dark, only the white eyes in the background blink one after another.")
s('T20',['pump','@T01.png'],f"Dramatic comic low-angle shot in the same guild hall as image 2. {U(PU.format(1))} swings the huge wooden rubber stamp down with both hands onto a paper on the counter toward the camera, hair flying, ink splashing, papers lift into the air.",
 "She slams the big stamp down on the paper, ink splashes, papers jump up, the counter shakes.")
s('T21',['@T04.png'],"Low-angle medium shot in the same guild hall as image 1: a group of blocky adventurers, a knight with a red plume, a wizard with a blue pointed hat, a baker with a white cap, laugh out loud, hold their bellies and point toward the camera, warm light.",
 "They laugh loudly, shoulders shaking, pointing, the wizard's hat falls over his eyes.")
s('T22',['mila','@T21.png'],f"Heroic low-angle medium shot in the same guild hall as image 2. {U(MI.format(1))} stands with spread arms in front of the camera like a shield, chin up, angry brave eyes, hands on her hips, strong light from behind, the crowd blurred. Empty space above her head.",
 "She steps forward firmly with her hands on her hips and lifts her chin, her hair bun bounces."+KEEP)
# D. the porters' warehouse
s('T23',['ren'],"Cosy establishing wide shot of a narrow stair alley in the late afternoon, second terrace of the stone stair city: orange paper lanterns, laundry lines with colourful clothes, a pink cherry tree, stacked wooden crates and baskets, a big open wooden warehouse gate with warm light, blocky porters carry sacks. Small in the middle the blocky young man from image 1 in the blue tunic holds a straw hat.",
 "Cherry petals fall, lanterns and laundry sway in the wind, porters walk up and down the stairs, the young man walks toward the gate.")
s('T24',['ren','@T23.png'],f"Medium shot inside the warm wooden porters' warehouse from image 2, lanterns, crates, ropes. {U(RE)} holds an old wide straw hat in both hands and shows it to two broad blocky porters in linen shirts who shake their heads and shrug.",
 "He lifts the hat a little and asks, the two porters look at each other, shake their heads and shrug.")
s('T25',['@T24.png'],"Top-down insert on a long rough wooden dining table in the same warehouse as image 1: nine simple clay bowls with steaming rice porridge stand in two rows, eight of them with a wooden spoon and a blocky hand beside, one bowl stands alone in front of an empty stool, warm lantern light, one pink petal lies on the table.",
 "Steam rises from the bowls, hands take the spoons, only the bowl in front of the empty stool stays untouched, the lantern light flickers.")
s('T26',['ren','@T24.png'],f"Close-up at the long table in the same warehouse as image 2. {U(RE)} looks down at the lonely bowl, quiet and sad, warm lantern light on his whole face, an empty bed with a folded blanket blurred behind him.",
 "He raises his eyes slowly from the bowl, steam drifts past, the lantern flickers."+KEEP)
s('T27',['mila','@T24.png'],f"Medium close-up in the same warehouse as image 2. {U(MI.format(1))} scratches the back of her head with one hand, a puzzled crooked smile, shrugging, warm lantern light on her whole face.",
 "She scratches her head, shrugs, looks to the side and back."+KEEP)
s('T28',['mila','@T27.png'],f"Emotional close-up in the same warehouse as image 2. {U(MI.format(1))} holds a small clay bowl in both hands in front of her chest and looks down at it, one single tear runs down her cheek although her face is only confused, steam, warm lantern light.",
 "She stops moving, one tear rolls down her cheek, she blinks in surprise, steam rises."+KEEP)
s('T29',['mila','@T28.png'],f"Close-up in the same warehouse as image 2. {U(MI.format(1))} wipes her cheek with the back of her hand, embarrassed small smile, wet shining eyes, warm light.",
 "She wipes her cheek quickly, sniffs, and gives a small smile."+KEEP)
s('T30',['ren','@T26.png'],f"Close-up in the same warehouse as image 2. {U(RE)} smiles too politely with closed eyes and waves one hand in refusal, warm lantern light on his whole face.",
 "He waves his hand quickly and smiles with closed eyes."+KEEP)
s('T31',['@T24.png'],"Comic wide shot of the same warehouse as image 1: everything shakes from a loud rumble, bowls jump on the long table, lanterns swing, dust falls from the beams, eight blocky porters look up in shock and hold the table, a small cat jumps into the air.",
 "Everything shakes, the bowls jump, lanterns swing strongly, dust falls from the ceiling, the cat jumps.")
s('T32',['mila','ren'],"Close-up insert: the blocky hand of the girl in the green sleeve from image 1 pushes half a loaf of bread firmly into the blocky hands with blue sleeves from image 2, tiny golden sparks rise from the bread where the hands touch, warm lantern light, wooden table blurred behind.",
 "The hand pushes the bread into the other hands, small golden sparks rise and float away.")
s('T33',['mila','@T27.png'],f"Close-up in the same warehouse as image 2. {U(MI.format(1))} shakes her head with a soft fond smile, one eyebrow up, warm golden light on her whole face, lanterns behind.",
 "She slowly shakes her head and smiles, her hair moves."+KEEP)
# E. the great stairs in the evening
s('T34',['omy'],"Golden hour wide shot on the colossal white stone stairs in the middle of the stair city, long shadows, golden sun, white doves, colourful flags without any writing. Six blocky children, in front the small girl from image 1 with pink pigtails and yellow dress, hop up the stairs hand in hand and sing.",
 "The children hop from step to step hand in hand, pigtails bounce, doves fly up, golden light flickers.")
s('T35',['omy','@T34.png'],f"Joyful low close-up on the same golden stairs as image 2. {U(OM.format(1))} jumps toward the camera with spread arms and an open smile, sun flare behind her, petals, her whole face clear.",
 "She jumps onto the next step, her pigtails fly, sun flares behind her."+KEEP)
s('T36',['@T34.png'],"Low close-up of the edge of the same white stone stairs as image 1: small children's red and blue shoes land on the steps one after another, each step glows softly in gold where a shoe lands, petals whirl up, sunset light.",
 "The small shoes hop from step to step, each step lights up in gold, petals whirl.")
s('T37',['ren','@T34.png'],f"Medium close-up on the same golden stairs as image 2. {U(RE)} sits on a step with half a loaf of bread in his hand and has stopped eating, listening, thoughtful eyes to the side, sunset light on his whole face, blurred children behind.",
 "He stops chewing, tilts his head and listens, the wind moves his hair."+KEEP)
s('T38',['alden','@T34.png'],f"Majestic low-angle wide shot on the same colossal white stairs as image 2 in the golden evening. {U(AL.format(1))} walks down the centre of the stairs toward the camera, cape flowing, a golden cup in one hand, silver trumpets and white banners without any writing on both sides, on both sides crowds of blocky townspeople kneel. Empty space above his head.",
 "He walks down the stairs with a flowing cape, banners wave, the kneeling crowd bows, golden dust glitters.")
s('T39',['alden','@T38.png'],f"Close-up on the same stairs as image 2. {U(AL.format(1))} waves with one gloved hand and smiles charmingly at the crowd, sun behind his hair, his whole face clear. Empty space above his head.",
 "He waves and smiles, his cape and hair move in the wind."+KEEP)
s('T40',['alden','@T38.png'],f"Extreme close-up on the same stairs as image 2. {U(AL.format(1))}, the smile is frozen, eyes wide open, pupils small, pale face, the golden light suddenly cooler. His whole face fills the frame.",
 "His smile freezes, his eyes widen, he stops breathing, his hair moves slightly."+KEEP)
s('T41',['@T38.png'],"Ground-level close-up on the edge of the same white stone stairs as image 1: a golden cup bounces down the steps toward the camera, red wine splashes out in an arc, blurred white boots and a white cape far behind, sunset light.",
 "The golden cup falls from step to step toward the camera, spinning, wine splashes at every bounce.")
s('T42',['alden','ren','@T38.png'],"Two-shot from the side on the same white stairs as image 3 at golden hour. On the left, two steps higher, the blocky hero from image 1 in white and gold armour with golden blond hair has stopped and leans down a little. On the right, lower, the blocky young man from image 2 with spiky black hair and blue patched tunic holds the golden cup in both hands and offers it up to him with a bowed head. The kneeling crowd blurred, sun between them.",
 "The young man raises the cup with both hands and bows, the hero does not move and stares, the cape blows in the wind.")
s('T43',['alden','@T42.png'],f"Close-up, slightly from below, on the same stairs as image 2. {U(AL.format(1))} looks at somebody lower, lips slightly parted, hiding fear behind politeness, golden sidelight, his whole face clear.",
 "He swallows, his eyes search the face of the other one, the wind moves his hair."+KEEP)
s('T44',['ren','@T42.png'],f"Medium close-up slightly from above on the same stairs as image 2. {U(RE)} looks up and smiles politely, the golden cup in both hands in front of his chest, sunset light on his whole face.",
 "He bows his head once quickly and looks up again, smiling."+KEEP)
s('T45',['alden','@T43.png'],f"Medium close-up on the same stairs as image 2. {U(AL.format(1))} forces a bright smile and scratches his cheek with one gloved finger, eyes sad, golden light, his whole face clear. Empty space above his head.",
 "He forces a smile, scratches his cheek with one finger and looks away for a moment."+KEEP)
s('T46',['ren','@T44.png'],f"Dynamic close-up on the same stairs as image 2. {U(RE)} beams with sparkling eyes, leaning into the camera, both fists clenched in joy in front of his chest, petals burst around him.",
 "He leans forward quickly, fists shaking with joy, his hair bounces, petals fly."+KEEP)
s('T47',['alden','@T38.png'],f"Dramatic close-up from behind the crowd line on the same stairs as image 2. {U(AL.format(1))} has turned his back to the cheering crowd and faces the camera, his smile gone, cold serious eyes in the shadow, a bright golden rim light around his hair and shoulders, the cheering crowd blurred behind him.",
 "He walks toward the camera away from the crowd, his smile disappears, his face goes into shadow."+KEEP)
s('T48',['alden','@T47.png'],"Extreme close-up of the white leather glove of the hero from image 1, his blocky hand trembles and slowly closes to a fist in front of the white and gold armour, evening shadow, golden rim light, the crowd blurred far behind.",
 "The gloved hand trembles strongly, then closes into a fist, the leather creases.")
if __name__=='__main__':print(len(S),[x['id'] for x in S])
