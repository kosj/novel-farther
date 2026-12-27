# S.gen.js의 번역할 문자열을 엔진과 같은 순서로 뽑습니다.
import json
src=open('S.gen.js').read(); S=json.loads(src[src.index('['):src.rindex(']')+1])
out=[]; ch=0
def walk(seq):
    global ch
    for n in seq:
        if isinstance(n,list):
            out.append({'ch':ch,'who':n[0],'k':'line','t':n[1]})
        elif isinstance(n,dict):
            if 'ch' in n and 't' in n:
                ch=n['ch']; out.append({'ch':ch,'who':'','k':'chapter','t':n['t']})
            if 'sx' in n:   # 뒷이야기는 18장 파일에 모읍니다
                ch=18; out.append({'ch':ch,'who':'','k':'side','t':n['t']})
            if 'c' in n:
                if 'q' in n: out.append({'ch':ch,'who':'정우','k':'prompt','t':n['q']})
                for o in n['c']:
                    out.append({'ch':ch,'who':'정우','k':'option','t':o['t']}); walk(o['r'])
            if 'cnd' in n: walk(n['a']); walk(n['b'])
            if 'iff' in n: walk(n['iff'])
walk(S)
for i,o in enumerate(out): o['id']=i
json.dump(out,open('i18n/src.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
c=Counter(o['ch'] for o in out); print(len(out), dict(sorted(c.items())))
print(sum(len(o['t']) for o in out),'chars')
print(Counter(o['who'] for o in out).most_common(40))
