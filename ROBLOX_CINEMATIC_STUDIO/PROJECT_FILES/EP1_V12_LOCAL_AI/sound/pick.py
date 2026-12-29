import json,csv,re,sys
I={}
for s in ('dev','eval'):
    d=json.load(open(f'{s}_clips_info_FSD50K.json'));lab={r['fname']:r['labels'] for r in csv.DictReader(open(f'{s}.csv'))}
    for k,v in d.items():v['s']=s;v['lab']=lab.get(k,'');I[k]=v
C={k:v for k,v in I.items() if 'publicdomain/zero' in v['license']}
if __name__=='__main__':
    print(len(I),'clips, CC0:',len(C))
    Q=dict(rain_heavy=(r'rain','Rain|Raindrop',r'heavy|roof|storm|window|downpour'),thunder=(r'thunder','Thunder',r'thunder'),scooter=(r'scooter|moped|vespa','Motorcycle|Vehicle|Car',r'scooter|moped|vespa|motorbike'),cat=(r'cat|meow','Meow|Cat',r'meow|cat'),purr=(r'purr','Purr',r'purr'),stomach=(r'stomach','.',r'stomach|rumbl|growl'),doorc=(r'door','Door|Creak',r'creak|metal|squeak'),steps=(r'step|stair','Walk_and_footsteps|Run',r'stair|concrete|wet|step'),market=(r'market|crowd','Crowd|Chatter|Human_group_actions',r'market|bazaar'),birds=(r'bird|morning','Bird|Chirp_and_tweet',r'morning|forest|meadow|spring'),waterfall=(r'waterfall|stream','Waterfall|Stream',r'waterfall|stream'),bubble=(r'boil|simmer|soup|cook','Boiling|Frying_(food)|Cooking|Water',r'boil|simmer|soup|pot'),vib=(r'vibrat','Telephone|Ringtone|Buzz',r'phone|vibrat|mobile'),busy=(r'busy|dial','Telephone',r'busy|tone|dial'),neon=(r'neon|fluorescent|hum','Buzz|Mains_hum|Electricity',r'neon|fluorescent|light|flicker'),wind=(r'wind','Wind',r'wind|howl'),roar=(r'dragon|roar|growl','Roar|Growling|Monster|Animal',r'dragon|roar|monster'),splash=(r'splash|drop','Splash_and_splatter|Drip|Water',r'splash|drop|puddle'),paper=(r'stamp|paper','Tearing|Writing|Thump_and_thud|Crumpling_and_crinkling',r'stamp|paper'),box=(r'cardboard|box','Thump_and_thud|Tap|Knock',r'cardboard|box'),conveyor=(r'conveyor|factory|machine','Mechanisms|Engine|Hum',r'conveyor|factory|machine'),chime=(r'chime|bell|ding','Chime|Bell|Ding|Wind_chime',r'chime|magic|ding|glass'),wing=(r'wing|flap','Bird_flight_and_flapping_wings|Wind',r'wing|flap'),whoosh=(r'whoosh|swoosh','Whoosh_and_swoosh_and_swish|Wind',r'whoosh|swoosh|swish'),impact=(r'impact|boom|hit|slam','Boom|Thump_and_thud|Slam|Explosion',r'cinematic|deep|boom|impact|slam'),bag=(r'plastic|bag','Crumpling_and_crinkling|Rattle',r'plastic|bag'),bread=(r'eat|chew|bite','Chewing_and_mastication|Bite',r'eat|chew|bite|bread'),grass=(r'grass|rustl','Rustle|Rustling_leaves',r'grass|leaves|rustl'))
    for k,(a,l,b) in Q.items():
        if len(sys.argv)>1 and k not in sys.argv[1:]:continue
        R=[]
        for i,v in C.items():
            t=(v['title']+' '+' '.join(v['tags'])).lower();x=t+' '+v['description'].lower()
            if re.search(a,t) and re.search(l,v['lab']) and re.search(b,x):R.append((len(re.findall(b,x))+2*len(re.findall(a,v['title'].lower())),i,v))
        R.sort(key=lambda r:-r[0]);print('==',k,len(R));[print('  ',i,v['s'],v['title'][:60],'|',v['lab'][:60],'|',v['description'][:70].replace('\n',' ').replace('\r','')) for _,i,v in R[:7]]
