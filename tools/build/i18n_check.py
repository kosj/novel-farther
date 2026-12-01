# 번역 파일 점검: 장마다 id 누락·중복·빈 줄, 괄호/문자 표식 일치
import json,sys,os,re
src=json.load(open('i18n/src.json')); byid={o['id']:o for o in src}
for lang in sys.argv[1:] or ['en','ja']:
    have={}
    for f in sorted(os.listdir(f'i18n/{lang}')):
        for ln in open(f'i18n/{lang}/{f}',encoding='utf-8'):
            ln=ln.rstrip('\n')
            if not ln.strip(): continue
            i,t=ln.split('|',1); i=int(i)
            assert i not in have,(lang,'dup',i); have[i]=t
    done=sorted({byid[i]['ch'] for i in have})
    miss=[o['id'] for o in src if o['ch'] in done and o['id'] not in have]
    bad=[]
    for i,t in have.items():
        o=byid[i]; s=o['t']
        if not t.strip(): bad.append((i,'empty'))
        if o['k']=='line' and o['who']=='정우' and re.match(r'^\(.*\)$',s) and not re.match(r'^[\(（].*[\)）]$',t): bad.append((i,'thought'))
        if s.startswith('(문자) ') and not (t.startswith('(text) ') or t.startswith('(メッセージ) ')): bad.append((i,'sms'))
        if o['k']=='chapter' and '  ' not in t: bad.append((i,'chapter'))
    print(lang,'chapters',done,'lines',len(have),'/',len(src),'missing',miss[:20],len(miss),'bad',bad[:20])
