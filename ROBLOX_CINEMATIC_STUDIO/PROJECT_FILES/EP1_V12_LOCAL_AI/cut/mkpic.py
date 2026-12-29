import json,sys;from shots import S
ids=sys.argv[2:];J=[dict(id=x['id'],ref=x['ref'],prompt=x['p'],seed=x['seed']) for x in S if not ids or x['id'] in ids]
json.dump(J,open(sys.argv[1],'w'));print(len(J))
