#!/usr/bin/env bash
# 대본·번역·장면 목록으로 index.html 과 i18n/*.js 를 다시 만듭니다.
# 실행: bash tools/build.sh   (결과는 저장소 맨 위에 씁니다. 다른 곳에 쓰려면 VN_OUT=/경로 를 앞에 붙이세요)
set -euo pipefail
cd "$(dirname "$0")/build"

python3 i18n_snapshot.py        # 1. 지금 번역을 원문과 묶어 저장 (줄 번호가 바뀌어도 다시 연결하려고)
python3 conv2.py                # 2. script/s??.txt → S.gen.js, 대본 문법 검사
python3 i18n_ui.py              # 3. 화면 문구·장면 이름 번역 표 → i18n/ui.json
cp i18n/src.json i18n/.src.bak
python3 i18n_extract.py         # 4. 번역할 줄 목록 → i18n/src.json
python3 i18n_remap.py --write || { mv i18n/.src.bak i18n/src.json; exit 1; }   # 5. 기존 번역을 새 줄 번호에 다시 연결 (빠진 줄이 있으면 여기서 멈추고, 줄 번호 파일을 되돌려 다음 실행이 어긋나지 않게 합니다)
rm -f i18n/.src.bak
python3 i18n_check.py           # 6. 언어마다 장·줄 수·빈 번역 검사
python3 i18n_lint.py            # 7. 속마음 괄호, 문자 표시, 장 제목 형식 검사
python3 build2.py               # 8. tpl2.html + 데이터 → index.html, i18n/en.js, i18n/ja.js
node --check "$(python3 -c 'import tempfile, os; print(os.path.join(tempfile.gettempdir(), "vn_check.js"))')"   # 9. 문법 검사
echo "build ok"
