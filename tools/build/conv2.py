"""대본 텍스트(s??.txt)를 게임 데이터 S로 바꾸고, 인물 대사마다 표정을 붙입니다.

문법
  @장면키 [~효과]        장면 전환 (효과: rain snow petal leaf motes firefly star confetti none)
  @장면키 -              장소 이름을 띄우지 않고 전환 (같은 그림을 다른 때, 다른 일로 다시 쓸 때)
  @=표정                 같은 장면의 표정 바뀐 그림으로 (images/anim/bg_장면키_표정.jpg), @= 는 원래 그림
  @+컷                   같은 장면의 다른 컷으로 (images/anim/bg_장면키_컷.jpg, 새 카메라), @+ 는 원래 그림
  #ch 0 제목             장 시작 (번호는 자동)
  N: 내레이션            !sfx 를 끝에 붙이면 효과음
  인물: 대사             인물[표정]: 대사 로 표정을 직접 지정
  !! 지시 [값]           장면 지시. 다음 장면까지 이어지는 것: dark(암전) memory(회상) light(되돌림) quiet(음악 멎음)
                         focus N(세로 화면 초점을 가로 N%에 고정, 0이면 풂) music 곡 · push(천천히 다가감) pull(물러남). 한 번: hold 밀리초(그림만 보며 숨 고르기)
                         montage 장면[/컷],장면…(지난 장면이 흘러감). 선택지 응답과 ?if 안에서는 쓰지 않음
  ?  /  > 선택지 | 점수  /  (두 칸 들여쓴) 응답 줄
  ?? 높은 자존감 줄  /  ?: 낮은 자존감 줄
  #side A 제목 … #end -   엔딩 A를 본 뒤 갤러리에서 열리는 뒷이야기 (저장·점수·장 기록을 건드리지 않음)
  #end
표정 키: n 보통, s 미소, l 활짝, sad 슬픔, cry 눈물, sur 놀람, ang 화남, emb 부끄러움,
         wor 걱정, tsm 눈물 고인 미소, ser 진지, tir 지침, pout 삐침, smk 장난, thk 머뭇, pan 당황
         (모든 대사에 [표정]을 직접 적어 두었습니다. 새 대사에 표정이 없으면 자동으로 붙습니다.)
"""
import json, re, glob, collections

FACES = {'정우', '서윤', '지수', '어머니', '아버지', '박민호', '정민', '혜린'}
EXPR = ['n', 's', 'l', 'sad', 'cry', 'sur', 'ang', 'emb', 'wor', 'tsm', 'ser', 'tir', 'pout', 'smk', 'thk', 'pan']

def parse_line(t):
    t = t.strip(); sfx = ''
    m = re.search(r'\s!(\w+)$', t)
    if m: sfx = m.group(1); t = t[:m.start()]
    if t.startswith('N: '):
        return ['', t[3:], sfx, '']
    m = re.match(r'^([^:\[]{1,9})(?:\[(\w+)\])?: (.*)$', t)
    assert m, t
    who, ex, txt = m.group(1), m.group(2) or '', m.group(3)
    assert not ex or ex in EXPR, (ex, t)
    return [who, txt, sfx, ex]

S = []; stats = dict(lines=0, choices=0)
def parse_flags(s):
    out = []
    for tok in s.split():
        m = re.match(r'^(\w+)([+=-])(\d+)$', tok); assert m, tok
        out.append([m.group(1), m.group(2), int(m.group(3))])
    return out
def parse_cond(s):
    terms = s.split(); assert terms, s
    for t in terms: assert re.match(r'^!?\w+((>=|<=|==|>|<)\d+)?$', t), t
    return terms
def parse_bg(raw):
    parts = raw.strip()[1:].split(); node = {'bg': parts[0]}
    for x in parts[1:]:
        if x == '-': node['nl'] = 1
        else: assert x[0] == '~', raw; node['fx'] = x[1:]
    return node
SDS = {'focus', 'dark', 'memory', 'light', 'quiet', 'music', 'push', 'pull', 'hold', 'montage'}
cur = None; opt = None; iff = None; blk = None; chn = 0; labels = {}; gotos = []
for f in sorted(glob.glob('script/s[0-9][0-9].txt')):
    for ln, raw in enumerate(open(f), 1):
        raw = raw.rstrip('\n')
        if not raw.strip(): continue
        if raw.startswith('  ') and opt is not None:
            assert not raw.strip().startswith(('@=', '@+')), (f, ln, '@= @+ 는 선택지 밖에서만')
            if raw.strip().startswith('@'): opt['r'].append(parse_bg(raw)); continue
            opt['r'].append(parse_line(raw)); stats['lines'] += 1; continue
        if raw.startswith('!!'):   # 장면 지시
            parts = raw[2:].split(); assert parts and parts[0] in SDS and blk is None, (f, ln, raw)
            assert (len(parts) == 2) == (parts[0] in ('hold', 'music', 'montage', 'focus')), (f, ln, raw)
            cur = None; opt = None; n = {'sd': parts[0]}
            if len(parts) == 2: n['a'] = parts[1]
            S.append(n); continue
        if raw.startswith('> '):
            parts = [p.strip() for p in raw[2:].split(' | ')]
            o = {'t': parts[0], 'd': int(parts[1]), 'r': []}
            if len(parts) > 2: o['f'] = parse_flags(parts[2])
            opt = o; cur['c'].append(o); continue
        cur = None; opt = None
        if blk is not None:   # ?if … ?else … ?end 블록 안
            if raw == '?else': blk['_side'] = 'b'; continue
            if raw == '?end': blk.pop('_side'); S.append(blk); blk = None; continue
            assert not raw.startswith(('?', '#', ':', '->', '$', '>')), (f, ln, raw)
            assert not raw.startswith(('@=', '@+')), (f, ln, '@= @+ 는 ?if 밖에서만')
            if raw.startswith('@'): blk[blk['_side']].append(parse_bg(raw)); continue
            blk[blk['_side']].append(parse_line(raw)); stats['lines'] += 1; continue
        if raw.startswith('@='):   # 같은 장면의 표정 바뀐 그림 (@=cry → bg_장면_cry.jpg, @= → 원래 그림). 카메라 움직임을 이어받음
            assert re.match(r'^@=\w*$', raw.strip()), (f, ln, raw); S.append({'v': raw.strip()[2:]}); continue
        if raw.startswith('@+'):   # 같은 장면의 다른 컷 (@+hug → bg_장면_hug.jpg, @+ → 원래 그림). 새 카메라로 바뀌고, 일러스트 모드에서도 3D 컷이 나옴
            assert re.match(r'^@\+\w*$', raw.strip()), (f, ln, raw); S.append({'v': raw.strip()[2:], 'cut': 1}); continue
        if raw.startswith('@'): S.append(parse_bg(raw)); continue
        if raw.startswith('#side '):   # 엔딩마다 열리는 뒷이야기 (#side A 제목 … #end -)
            _, x, title = raw.split(' ', 2); assert x in 'ABCD', (f, ln, raw)
            S.append({'sx': x, 't': title.strip()}); continue
        if raw.startswith('#ch '):
            _, n, title = raw.split(' ', 2); chn += 1
            S.append({'ch': chn, 't': '제%d장  %s' % (chn, title.strip())}); continue
        if raw == '#end' or raw.startswith('#end '):
            S.append({'end': raw[5:].strip() or 'A'}); continue
        if raw.startswith(':'):
            k = raw[1:].strip(); assert k not in labels, k; labels[k] = len(S); S.append({'lb': k}); continue
        if raw.startswith('->'):
            k = raw[2:].strip(); gotos.append(k); S.append({'go': k}); continue
        if raw.startswith('?go '):
            c, k = raw[4:].split('->'); k = k.strip(); gotos.append(k); S.append({'go': k, 'if': parse_cond(c)}); continue
        if raw.startswith('?if '):
            blk = {'cnd': parse_cond(raw[4:]), 'a': [], 'b': [], '_side': 'a'}; continue
        if raw.startswith('$ '):
            S.append({'set': parse_flags(raw[2:])}); continue
        if raw == '?' or raw.startswith('? '):
            cur = {'c': []}
            if raw.startswith('? '): cur['q'] = raw[2:].strip()
            S.append(cur); stats['choices'] += 1; continue
        if raw.startswith('?? '): iff = {'iff': [parse_line('N: ' + raw[3:])]}; S.append(iff); continue
        if raw.startswith('?: '): iff['iff'].append(parse_line('N: ' + raw[3:])); continue
        S.append(parse_line(raw)); stats['lines'] += 1
assert blk is None, 'unclosed ?if'
for k in gotos: assert k in labels, ('missing label', k)

# ---------- 표정 자동 지정 ----------
NAME_IN_NARR = {'서윤': '서윤', '지수': '지수', '어머니': '어머니', '아버지': '아버지', '민호': '박민호'}
DEFAULT = {'정민': 'n', '혜린': 'n', '지수': 'n', '박민호': 'n', '어머니': 'n', '아버지': 'n', '서윤': 'n', '정우': 'n'}
OVR = [  # (대사 일부, 표정) 핵심 장면은 직접 지정
 ('아빠가 오면 더 이상하잖아', 'ang'),
 ('울어라. 여기서', 'sad'), ('무서운 꿈 꿨어', 's'), ('처음부터 봐. v001', 's'), ('파일 이름이 왜 이렇게 촌스러워', 'cry'),
 ('문 앞을 지키는 게 부모 일', 'n'), ('왜. 나도 네 방문 앞에', 's'), ('귀 빨개. 들었네', 's'),
 ('아빠, 엄마는 이제 안 와?', 'sad'), ('이건 아빠 손이야', 'l'), ('아빠 손은 원래 커', 's'),
 ('꼴찌여도 돼! 넘어지지만 마', 'l'), ('아빠 제일 오래 뛰었어', 'l'), ('컴퓨터 나쁘다', 'ang'),
 ('…나 때문에 혼나는 거 싫어', 'sad'), ('아빠 밥 먹었어…?', 'sad'), ('아빠가 왜 와. 창피하게', 'ang'),
 ('나 재능 없나 봐', 'cry'), ('나도 숨긴 거 있어', 'emb'), ('아빠 등 백 장', 'cry'),
 ('아빠, 나… 붙었어', 'l'), ('붙었어? 진짜?', 'sur'), ('…서윤이?', 'sur'),
 ('내가 매일 골랐어', 'cry'), ('나는 모자란 적이 없어', 'cry'), ('좋아합니다', 'emb'),
 ('저랑 결혼해 주세요', 'emb'), ('제일 화려한 청혼', 'l'), ('버리지 마세요', 'cry'),
 ('아빠, 울어?', 's'), ('왜 울어', 'l'), ('나 울어도 돼', 'cry'), ('안 울어', 'cry'),
 ('우산 아저씨!', 'sur'), ('…책 아가씨', 'emb'), ('…정우 씨?', 'sur'), ('…지수 씨?', 'sur'),
 ('나 탔어! 혼자 탔어', 'l'), ('아빠! 늦을 뻔했어', 'l'), ('아빠!', 'l'),
 ('바보야?', 's'), ('바보.', 's'), ('대형은 너무 커', 'emb'), ('먹음. 어제는 미안', 'sad'),
 ('그 말 한 번만 더 하면 강에 밀어요', 'ang'), ('저 좀 화났어요', 'ang'), ('정우 씨, 저 좀 화났어요', 'ang'),
 ('합격이에요', 'l'), ('아빠는 아무것도 몰라', 'ang'), ('찾아봐서 아는 거 말고', 'cry'),
]
R = lambda *w: re.compile('|'.join(w))
RX = dict(
 cry=R('눈물', '훌쩍', '울면서', '울고', '울었', '목이 메', '흑'),
 sad=R('미안', '죄송', '아파', '무서', '슬퍼', '서운', '외로', '모자라', '선택받지', '버려', '내 탓', '탓이지', '못 해', '못하', '…응'),
 laugh=R('하하', 'ㅋ', '합격', '축하', '짱', '최고', '만세', '드디어', '대박', '오!', '진짜야\\?!'),
 sur=R('^어\\?', '^네\\?', '^뭐\\?', '^설마', '^진짜\\?', '^정말\\?', '\\?!', '^어…', '^…어', '언제부터', '어떻게 알았', '여긴 어떻게', '^잠깐'),
 ang=R('바보', '싫어', '창피', '화났', '그만해', '짜증', '탈락', '하지 마'),
 emb=R('부끄', '민망', '^어, 그게', '^저는… ', '^그건… ', '^…네\\.'),
 warm=R('고마', '고맙', '좋아', '다행', '사랑', '예쁘', '맛있', '잘했', '괜찮', '됐다', '그래\\.', '가자', '해 보자'),
)
NARR_RX = dict(
 cry=R('울었', '울기 시작', '울면서', '눈물', '목이 메', '울음', '훌쩍'),
 laugh=R('웃음이 터', '활짝', '박수', '깔깔', '크게 웃'),
 smile=R('웃었', '웃으며', '웃는', '웃고', '미소', '웃음'),
 sur=R('굳었', '얼어붙', '놀라', '눈이 커', '멈췄', '숨이 멎', '철렁'),
 emb=R('귀가 (빨|뜨거|타)', '귀가 화면', '얼굴이 빨', '귀까지', '고개를 돌'),
 sad=R('한숨', '어깨가 작', '고개를 숙', '떨렸', '내려앉'),
)

SUBJ = dict(NAME_IN_NARR, **{'나는': '정우', '나도': '정우', '내가': '정우', '내 ': '정우', '귀가': '정우'})
def subject_at(narr, pos):
    """반응 단어 바로 앞에서 가장 가까운 주어를 찾습니다. 없으면 None."""
    best = None; bi = -1
    for k, v in SUBJ.items():
        i = narr.rfind(k, 0, pos + len(k))
        if i > bi: bi, best = i, v
    return best

def tag(line, nxt):
    who, txt = line[0], line[1]
    if line[3]: return line[3]
    for k, e in OVR:
        if k in txt: return e
    t = txt.replace('(문자) ', '')
    thought = t.startswith('(') and t.endswith(')')
    # 다음 내레이션 두 줄이 이 사람의 반응을 말해 주면 우선
    for n in nxt[:2]:
        if n[0] != '' : break
        for k in ('cry', 'emb', 'laugh', 'sur', 'smile', 'sad'):
            m = NARR_RX[k].search(n[1])
            if m and subject_at(n[1], m.start()) == who:
                return {'laugh': 'l', 'smile': 's'}.get(k, k)
    if '귀' in t and ('빨' in t or '색' in t):
        return 'emb' if who == '정우' else 's'
    if RX['cry'].search(t): return 'cry'
    if RX['laugh'].search(t): return 'l'
    if RX['sur'].search(t): return 'l' if (t.endswith('!') and '?!' not in t) else 'sur'
    if RX['ang'].search(t): return 'sad' if thought else 'ang'
    if RX['emb'].search(t): return 'emb'
    if RX['sad'].search(t) or (thought and re.search('아프|아픈|낯설|늙|안 돼|못', t)): return 'sad'
    if t.endswith('!'): return 'l' if t.count('!') > 1 else 's'
    if t.startswith('…') and (len(t) < 14 or RX['warm'].search(t)): return 'sad'
    if thought: return 'n'
    if RX['warm'].search(t): return 's'
    return DEFAULT.get(who, 'n')

def walk(seq):
    prev = None
    for i, n in enumerate(seq):
        if isinstance(n, list):
            if n[0] in FACES:
                nxt = [x for x in seq[i+1:i+3] if isinstance(x, list)]
                explicit = bool(n[3])
                n[3] = tag(n, nxt)
                if not explicit and n[3] in ('n', DEFAULT.get(n[0])) and prev and prev[0] == n[0] and prev[3] not in ('n', 's', 'l', 'sur'):
                    n[3] = prev[3]
                prev = n
            else:
                n[3] = ''; prev = None
        elif isinstance(n, dict) and 'c' in n:
            for o in n['c']:
                walk(o['r'])
        elif isinstance(n, dict) and 'cnd' in n:
            walk(n['a']); walk(n['b'])
walk(S)

for n in S:
    if isinstance(n, dict) and 'c' in n: assert len(n['c']) in (2, 3) and all(o['r'] for o in n['c']), n

def compact(n):
    if isinstance(n, list):
        while n and n[-1] == '': n = n[:-1]
        return n
    if isinstance(n, dict) and 'c' in n:
        out = {'c': [dict({'t': o['t'], 'd': o['d'], 'r': [compact(x) for x in o['r']]}, **({'f': o['f']} if o.get('f') else {})) for o in n['c']]}
        if n.get('q'): out['q'] = n['q']
        return out
    if isinstance(n, dict) and 'cnd' in n:
        return {'cnd': n['cnd'], 'a': [compact(x) for x in n['a']], 'b': [compact(x) for x in n['b']]}
    if isinstance(n, dict) and 'iff' in n:
        return {'iff': [compact(x) for x in n['iff']]}
    return n

cnt = collections.Counter(); samples = collections.defaultdict(list)
def count(seq):
    for n in seq:
        if isinstance(n, list) and len(n) > 3 and n[3]:
            cnt[n[3]] += 1
            if len(samples[n[3]]) < 6: samples[n[3]].append(n[0] + ': ' + n[1][:34])
        elif isinstance(n, dict) and 'c' in n:
            for o in n['c']: count(o['r'])
        elif isinstance(n, dict) and 'cnd' in n:
            count(n['a']); count(n['b'])
count(S)
print('chapters', chn, stats, 'expr', dict(cnt))
for k in EXPR: print(' ', k, '|', ' / '.join(samples[k][:6]))
open('S.gen.js', 'w').write('const S = [\n' + ',\n'.join('  ' + json.dumps(compact(n), ensure_ascii=False, separators=(',', ':')) for n in S) + '\n];\n')
allbg = set()
def bgs(seq):
    for n in seq:
        if isinstance(n, dict) and 'bg' in n: allbg.add(n['bg'])
        if isinstance(n, dict) and 'c' in n:
            for o in n['c']: bgs(o['r'])
        if isinstance(n, dict) and 'cnd' in n: bgs(n['a']); bgs(n['b'])
bgs(S)
print('bgs', len(allbg), sorted(allbg))
print('labels', len(labels), 'ends', [n['end'] for n in S if isinstance(n, dict) and 'end' in n])
