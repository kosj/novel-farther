# 대본을 고치기 전의 번역을 원문과 묶어 i18n/.old.json 에 저장합니다.
# i18n_extract.py 가 src.json 을 새로 만들면 줄 번호가 바뀌므로, i18n_remap.py 가 이 파일로 번역을 다시 연결합니다.
import json, glob, os

src = json.load(open('i18n/src.json'))
tr = {}
for lang in ('en', 'ja'):
    tr[lang] = {}
    for f in sorted(glob.glob('i18n/%s/ch*.txt' % lang)):
        for ln in open(f, encoding='utf-8'):
            ln = ln.rstrip('\n')
            if ln.strip():
                i, t = ln.split('|', 1)
                tr[lang][int(i)] = t

old = []
for o in src:
    if o['id'] in tr['en'] and o['id'] in tr['ja']:
        old.append(dict(o, en=tr['en'][o['id']], ja=tr['ja'][o['id']]))
json.dump(old, open('i18n/.old.json', 'w'), ensure_ascii=False, indent=0)
print('snapshot', len(old), '/', len(src))
