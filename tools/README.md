# 제작 도구

'우리 아빠'를 만들 때 쓴 빌드·그림·테스트 도구입니다. 이 게임을 고칠 때 그대로 쓰고, 새 비주얼 노벨을 만들 때는 폴더째 복사해 시작점으로 씁니다.

자세한 제작 방법은 [비주얼 노벨 제작 지침서](https://claude.ai/artifact/EjTS87AGwu93V5AzCsaG2Z)에 있습니다. Claude에서는 `web-visual-novel` 스킬이 같은 절차를 따릅니다.

## 폴더

| 경로 | 내용 |
| --- | --- |
| `build.sh` | 전체 빌드. 대본·번역·장면 목록으로 `index.html`, `i18n/en.js`, `i18n/ja.js` 를 다시 만듭니다 |
| `build/script/s??.txt` | 장별 대본 (원본). `s80.txt`는 엔딩 뒤에 열리는 뒷이야기 네 편(`#side`)이고, 번역은 `ch19.txt`에 모입니다 |
| `build/conv2.py` | 대본 → 게임 데이터, 문법 검사. 맨 위 주석에 대본 문법이 있습니다 |
| `build/tpl2.html` | 엔진 템플릿 (화면, 연출, 저장, 메뉴) |
| `build/build2.py` | 템플릿 + 데이터 → `index.html`. 장면 목록, 장면별 배경음, 갤러리 순서가 여기 있습니다 |
| `build/focus.py` | 휴대폰 세로 화면에서 볼 곳: 장면마다 누가 가로 몇 %에 있는지. 새 장면 그림을 넣으면 한 줄 적습니다 |
| `build/cur_consts.json` 등 `cur_*` | 처음 버전에서 가져온 장면·음원·엔딩 데이터와 문서 화면 조각 |
| `build/new_scenes.json` | 대사에 맞춰 추가한 장면 (키, 이름, 효과, 프롬프트, 원본 장면) |
| `build/i18n/` | 번역 원본. `src.json`(번역할 줄), `en/chNN.txt`·`ja/chNN.txt`(`id\|번역`), `ui.json`, 번역 규칙 `GUIDE.md` |
| `build/i18n_*.py` | 번역 줄 추출, 줄 번호 다시 연결, 검사 |
| `art/compose.py` | AI로 고친 그림에서 고친 부분만 원본에 합성 (`--box`, `--diff`, 한 인물만 고쳤을 때 `--focus`) |
| `art/varco_status.py`, `art/varco_fetch.py` | VARCO 플로의 결과 주소 뽑기, 내려받아 1280×720 JPG로 저장 |
| `art/itch_art.py` | itch.io 배너(960×320)와 플레이 버튼 뒤 배경(1280×720) 만들기 |
| `qa/playtest.py` | 헤드리스 브라우저로 처음부터 엔딩까지 자동 플레이 |
| `qa/playtest.js` | 같은 자동 플레이의 Node 판. `--lang=en`, 무작위 전략 `rand` |
| `qa/ending_sim.js` | 브라우저 없이 전략마다 닿는 엔딩, 무작위 엔딩 분포, 쓰이지 않는 기록을 셈 |
| `qa/SCORECARD.md` | 작품을 고칠 때 쓰는 점수표 (아홉 항목, 비중, 채점 방법) |
| `qa/scene_sheet.py` | 장면 그림을 이야기 순서대로 모은 대조표. 인물 나이·옷·소품이 장면마다 이어지는지 확인 |

## 필요한 것

- Python 3, `pip install pillow numpy opencv-python playwright`, `playwright install chromium`
- Node.js (문법 검사용 `node --check`)
- 글꼴(배너용): Google Fonts 의 Caveat, Nanum Pen Script, Gowun Dodum 을 `~/.fonts` 에

## 자주 하는 일

**대본을 고친 뒤**

```
bash tools/build.sh
```

장면 지시(`!!` 줄)를 비롯한 대본 문법은 `build/conv2.py` 맨 위 주석에 있습니다. 선택지나 갈래 조건을 고쳤으면 `node tools/qa/ending_sim.js` 로 네 엔딩에 고루 닿는지 봅니다.

번역이 없는 새 줄이 생기면 5단계에서 멈추고 `build/i18n/.miss.json` 에 목록을 남깁니다. 번역을 `build/i18n/new_tr.json` 에 `{"종류\t화자\t원문": {"en": "…", "ja": "…"}}` 로 넣고 다시 실행하세요.

**그림 한 장을 고친 뒤**: `images/anim/` 의 파일만 바꾸면 됩니다. 빌드는 필요 없습니다.

```
python3 tools/art/compose.py 원본.jpg 수정본.png images/anim/bg_장면_컷.jpg --box x0,y0,x1,y1
```

**인물이 장면마다 같은지 확인** — 빌드 뒤 장 범위를 정해 대조표를 만들고, 그 장의 캐릭터 시트와 나란히 봅니다.

```
python3 tools/qa/scene_sheet.py --from 5 --to 9 --out /tmp/sheets
```

어긋난 장면은 그 나이의 캐릭터 시트를 레퍼런스로 넣어 인물만 고친 뒤, 바뀐 곳만 합성합니다.

```
python3 tools/art/compose.py 편집에넣은원본.png 수정본.png images/anim/bg_장면.jpg --focus --base images/anim/bg_장면.jpg
```

**출시 전 확인**

```
python3 tools/qa/playtest.py            # 여섯 가지 선택 전략으로 엔딩까지
```

통과 기준은 전략마다 의도한 엔딩에 도착하고 `errors`, `missing_files`, `broken_scene_images` 가 모두 비어 있는 것입니다.

**itch.io zip**: 저장소 맨 위에서 `zip -r uri-appa-web.zip index.html i18n images audio` 로 만듭니다(`tools/` 는 넣지 않습니다).

## 새 작품에 쓸 때 바꿀 곳

1. `build/script/` 에 새 대본을 넣습니다.
2. `conv2.py` 의 `FACES`(얼굴 창이 있는 인물)를 바꿉니다.
3. `build2.py` 의 장면 목록(`NEW`, `order_after`), 장면별 배경음(`SA`), 빠진 장면(`RETIRED`)과 `cur_consts.json` 의 `BG`·`SCENE_AUDIO`·엔딩을 새 작품에 맞춥니다.
4. `i18n_ui.py` 의 화면 문구·인물 이름·장면 이름 번역을 바꿉니다.
5. `tpl2.html` 의 타이틀, 크레딧, 색을 바꿉니다.
6. `qa/playtest.py` 의 엔딩 노림 전략 `B`, `C` 를 새 엔딩 조건에 맞춥니다.
