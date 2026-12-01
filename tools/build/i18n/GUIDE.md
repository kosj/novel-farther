# 번역 작업 메모 (영어 en / 일본어 ja)

파일: i18n/en/chNN.txt, i18n/ja/chNN.txt — 한 줄에 `id|번역문`. id는 i18n/src.json 순서(엔진 순회 순서와 같음). 장마다 src.json의 모든 id가 빠짐없이 있어야 함.
원문 보기: `python3 i18n_dump.py N` (id|화자|원문).

규칙
- 장 제목 줄(k=chapter): "Chapter N  제목" / "第N章  題名" — 숫자와 제목 사이 공백 두 칸 유지.
- 문자 메시지: 원문 "(문자) …" → en "(text) …", ja "(メッセージ) …". "(답장) …" → en "(reply) …", ja "(返信) …".
- 정우의 속마음 줄(원문 전체가 괄호): 번역도 전체를 반각 괄호 ( ) 로 감싼다.
- 책 인용(화자 '책'), 따옴표 대사는 원문 구조 유지. ja는 「」 사용, 책 제목은 『うちのパパ』, en은 <My Dad>.
- 원문 줄 끝의 효과음 표시는 이미 분리되어 있으니 신경 쓰지 않는다.

용어
- 정우 Jeongwoo / ジョンウ (한정우 Han Jeongwoo / ハン・ジョンウ), 서윤 Seoyun / ソユン, 지수 Jisoo / ジス (윤지수 Yoon Jisoo / ユン・ジス), 지수 씨 → en "Jisoo", ja "ジスさん"
- 박민호 Minho / ミンホ, 은정 Eunjeong / ウンジョン, 민경 Minkyung / ミンギョン, 지호 Jiho / ジホ, 지훈 Jihun / ジフン
- 어머니/아버지(정우의 부모): en Mother / Father (서윤이 부를 때 Grandma / Grandpa), ja 母 / 父 (서윤: おばあちゃん / おじいちゃん)
- 아빠: en Dad, ja パパ (교토 면접의 오토상은 ja 「お父さん」, en "otōsan")
- 책 제목 <우리 아빠>: en <My Dad>, ja 『うちのパパ』 / 게임 제목도 같음
- 김밥 kimbap / キンパ, 옆구리 터진 김밥: kimbap with burst sides / 脇が破れたキンパ, "터져도 맛은 똑같다": "Burst or not, it tastes the same." / 「破れても味は同じ」
- 보리차 barley tea / 麦茶, 책방 쉼표 Comma Books / 本屋「コンマ」, 스튜디오 달빛 Studio Moonlight / スタジオ月あかり
- 손목 보호대 wrist brace / 手首のサポーター, 노란 머리핀 yellow hairpin / 黄色いヘアピン
- 이인분 / 2인분: "for two", "a double serving" / 二人前
- 가모가와 the Kamo River / 鴨川, 간사이 공항 Kansai Airport / 関西空港, 추석 Chuseok / チュソク, 송편 songpyeon / ソンピョン, 김장 kimjang / キムジャン
- 대여용 일 호 Rental No. 1 / 貸出用1号, 팀장님(민호가 부름) Boss / チーム長, 대표 the CEO / 代表, 작가님 the author / 作家さん
- 자존감 self-worth / 自己肯定感, 아빠 밥 먹었어? "Dad, did you eat?" / 「パパ、ごはん食べた？」
- 착한 아저씨 "a nice guy" / いい人のおじさん, 설레다 flutter / ときめく
- 말투: en 담백한 현대 영어, 서윤은 어릴 때 짧고 귀엽게. ja 地の文はだ・である調のやわらかい一人称「俺」ではなく「僕」。ジョンウの台詞は丁寧語(ジスへ)/くだけた口調(ソユンへ)。
