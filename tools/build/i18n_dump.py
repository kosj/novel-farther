import json,sys
src=json.load(open('i18n/src.json')); ch=int(sys.argv[1])
for o in src:
    if o['ch']==ch: print(f"{o['id']}|{o['who']}|{o['t']}")
