# 번역 구조 검사: 속마음 괄호, 문자/답장 표시, 장 제목 형식
import json, re, glob
src = json.load(open('i18n/src.json'))
TAG = {'en': ('(text) ', '(reply) '), 'ja': ('(メッセージ) ', '(返信) ')}
for L in ('en', 'ja'):
    T = {}
    for f in sorted(glob.glob('i18n/%s/ch*.txt' % L)):
        for ln in open(f, encoding='utf-8'):
            ln = ln.rstrip('\n')
            if ln: i, t = ln.split('|', 1); T[int(i)] = t
    bad = []
    for e in src:
        k, t, w = e['t'], T[e['id']], e['who']
        if e['k'] == 'line':
            th_k = w == '정우' and re.match(r'^\(.*\)$', k) is not None
            th_t = w == '정우' and re.match(r'^\(.*\)$', t) is not None
            if th_k != th_t: bad.append((e['id'], 'thought', k[:30], t[:40]))
            for kt, tt in (('(문자) ', TAG[L][0]), ('(답장) ', TAG[L][1])):
                if k.startswith(kt) != t.startswith(tt): bad.append((e['id'], 'tag', k[:30], t[:40]))
        if e['k'] == 'chapter':
            ok = re.match(r'^Chapter \d+  \S' if L == 'en' else r'^第\d+章  \S', t)
            if not ok: bad.append((e['id'], 'chapter', t))
        if not t.strip(): bad.append((e['id'], 'empty'))
    print(L, len(T), 'problems', len(bad))
    for b in bad[:40]: print('  ', b)
