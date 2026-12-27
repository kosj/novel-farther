# 대본이 바뀐 뒤 기존 번역을 새 줄 번호에 다시 연결합니다.
# 같은 (종류, 화자, 원문) 을 앞에서부터 짝지어 옮기고, 못 찾은 줄은 i18n/.miss.json 에 적고 멈춥니다.
# 못 찾은 줄은 번역해서 i18n/new_tr.json 에 {"종류\t화자\t원문": {"en": "...", "ja": "..."}} 로 넣은 뒤 다시 실행하세요.
#   python3 i18n_remap.py          확인만
#   python3 i18n_remap.py --write  빠진 줄이 없으면 i18n/en, i18n/ja 를 새 번호로 다시 씁니다
import json, re, collections, os, sys

old = json.load(open('i18n/.old.json'))
new = json.load(open('i18n/src.json'))
extra = json.load(open('i18n/new_tr.json')) if os.path.exists('i18n/new_tr.json') else {}


def key(o):
    t = o['t']
    if o['k'] == 'chapter':
        t = re.sub(r'^제\d+장\s+', '', t)
    return (o['k'], o['who'], t)


pool = collections.defaultdict(list)
again = {}   # 같은 문장을 대본에 한 번 더 썼을 때 앞의 번역을 다시 씁니다
for o in old:
    pool[key(o)].append(o)
    again[key(o)] = o
out = {'en': {}, 'ja': {}}
miss = []
for o in new:
    k = key(o)
    if pool[k]:
        src = pool[k].pop(0)
        if o['k'] == 'chapter':   # 장 번호가 바뀌었을 수 있으므로 번호만 새로 붙입니다
            n = o['ch']
            out['en'][o['id']] = re.sub(r'^Chapter \d+', f'Chapter {n}', src['en'])
            out['ja'][o['id']] = re.sub(r'^第\d+章', f'第{n}章', src['ja'])
        else:
            out['en'][o['id']] = src['en']
            out['ja'][o['id']] = src['ja']
        continue
    ek = '\t'.join(k)
    if ek not in extra and k in again and o['k'] != 'chapter':
        out['en'][o['id']] = again[k]['en']
        out['ja'][o['id']] = again[k]['ja']
        continue
    if ek in extra:
        out['en'][o['id']] = extra[ek]['en']
        out['ja'][o['id']] = extra[ek]['ja']
        continue
    miss.append(o)

json.dump(miss, open('i18n/.miss.json', 'w'), ensure_ascii=False, indent=0)
print('new', len(new), 'matched', len(out['en']), 'missing', len(miss))
if miss:
    sys.exit('번역이 없는 줄 %d개: i18n/.miss.json 을 보고 i18n/new_tr.json 에 번역을 넣으세요.' % len(miss))
if '--write' in sys.argv:
    for lang in ('en', 'ja'):
        d = 'i18n/' + lang
        for f in os.listdir(d):
            os.remove(os.path.join(d, f))
        by = collections.defaultdict(list)
        for o in new:
            by[o['ch']].append(o)
        for ch, items in by.items():
            with open(f'{d}/ch{ch:02d}.txt', 'w', encoding='utf-8') as fh:
                for o in items:
                    fh.write(f"{o['id']}|{out[lang][o['id']]}\n")
    print('written')
