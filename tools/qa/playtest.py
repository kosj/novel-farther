"""헤드리스 브라우저로 게임을 처음부터 엔딩까지 자동으로 플레이합니다.

  pip install playwright && playwright install chromium
  python3 playtest.py                       # 저장소의 index.html, 모든 전략
  python3 playtest.py --url https://kosj.github.io/novel-farther/ first high

선택 전략: first(늘 첫 번째) second(늘 두 번째) last high(점수 최고) low(점수 최저)
           B, C(엔딩 노림수: 플래그 h·r·cf 로 점수를 매김. 새 작품에서는 엔딩 조건에 맞게 고치세요)
결과: 전략마다 도착한 엔딩, 거친 단계·선택 수, 최종 플래그, 나온 얼굴 세트, 지나간 장면 수,
      페이지 오류, 불러오지 못한 파일, 불러오지 못한 장면 그림을 JSON으로 출력합니다.

엔진은 테스트용으로 cur(), advance(), st.f, heart(), curBg, faceSrc, BG, $ 를 전역에 내놓아야 합니다.
"""
import argparse
import json
import os
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PICK = {
    'first': "0",
    'second': "Math.min(1, c.length-1)",
    'last': "c.length-1",
    'high': "c.map(o=>o.d).indexOf(Math.max(...c.map(o=>o.d)))",
    'low': "c.map(o=>o.d).indexOf(Math.min(...c.map(o=>o.d)))",
    'B': "(()=>{const sc=o=>{const f=o.f||[];return -100*f.filter(x=>x[0]==='h').length+10*f.filter(x=>x[0]==='r'||x[0]==='cf').length+o.d};let b=0;c.forEach((o,i)=>{if(sc(o)>sc(c[b]))b=i});return b})()",
    'C': "(()=>{const sc=o=>{const f=o.f||[];return 100*f.filter(x=>x[0]==='h').length-10*f.filter(x=>x[0]==='r'||x[0]==='cf').length-Math.abs(o.d)};let b=0;c.forEach((o,i)=>{if(sc(o)>sc(c[b]))b=i});return b})()",
}

ap = argparse.ArgumentParser()
ap.add_argument('modes', nargs='*', default=['first', 'second', 'low', 'high', 'B', 'C'])
ap.add_argument('--url', default='file://' + os.path.join(ROOT, 'index.html'))
ap.add_argument('--max-steps', type=int, default=8000)
ap.add_argument('--width', type=int, default=390)
ap.add_argument('--height', type=int, default=844)
a = ap.parse_args()


def play(pg, mode):
    n = ch = 0
    faces, bgs = set(), set()
    while n < a.max_steps:
        if pg.is_visible('#ending'):
            break
        if pg.is_visible('#choices') and pg.query_selector_all('#choices button'):
            i = pg.evaluate("(()=>{const c=cur().c; return " + PICK[mode] + "})()")
            # 찾기와 누르기를 한 번에 해야 버튼이 다시 그려지는 사이에 놓치지 않습니다
            pg.evaluate("i=>document.querySelectorAll('#choices button')[i].click()", i)
            ch += 1
            pg.wait_for_timeout(15)
        else:
            if pg.is_visible('#face'):
                faces.add(pg.evaluate("faceSrc").split('/')[-1].rsplit('_', 1)[0])
            bgs.add(pg.evaluate("curBg"))
            pg.evaluate("advance()")
        n += 1
    return dict(steps=n, choices=ch, end=pg.evaluate("$('eTag').textContent"), flags=pg.evaluate("st.f"),
                heart=pg.evaluate("heart()"), faces=sorted(faces), scenes=len(bgs), ending=pg.is_visible('#ending'))


with sync_playwright() as p:
    browser = p.chromium.launch()
    res = {}
    for k, mode in enumerate(a.modes):
        ctx = browser.new_context(viewport={'width': a.width, 'height': a.height}, reduced_motion='reduce')
        pg = ctx.new_page()
        errs, bad = [], []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('response', lambda r: bad.append(r.url.split('/')[-1]) if r.status >= 400 else None)
        # 빠르게 넘기면 미리 받던 그림 요청이 취소(ERR_ABORTED)되는데, 이건 빠진 파일이 아니므로 뺍니다
        pg.on('requestfailed', lambda r: bad.append(r.url.split('/')[-1]) if 'fonts' not in r.url and 'ABORTED' not in (r.failure or '') else None)
        pg.goto(a.url)
        pg.click('#mNew')
        pg.wait_for_timeout(200)
        r = play(pg, mode)
        r['errors'] = errs[:3]
        r['missing_files'] = sorted(set(bad))[:8]
        if k == 0:   # 장면 그림이 모두 열리는지 한 번만 확인
            r['broken_scene_images'] = pg.evaluate("""Promise.all(Object.values(BG).map(b=>b.img).map(s=>new Promise(r=>{const i=new Image();i.onload=()=>r(i.naturalWidth>0||s);i.onerror=()=>r(s);i.src=s}))).then(a=>a.filter(x=>x!==true))""")
        res[mode] = r
        ctx.close()
    print(json.dumps(res, ensure_ascii=False, indent=1))
    browser.close()
