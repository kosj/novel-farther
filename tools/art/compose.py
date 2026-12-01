"""AI로 고친 그림에서 바뀐 부분만 원본에 합성합니다.

편집 모델은 고치라고 한 곳 말고도 얼굴·소품을 미세하게 바꿉니다. 고친 영역만 경계를 부드럽게 해서 원본에 덮으면
나머지는 원본 그대로 남습니다.

  python3 compose.py 원본.jpg 수정본.png 결과.jpg --box 440,300,1110,565
  python3 compose.py 원본.jpg 수정본.png 결과.jpg --diff 18          (차이가 큰 곳을 자동으로 찾음)

--box 는 1280x720 기준 x0,y0,x1,y1 입니다. 먼저 상자 바깥의 평균 차이를 출력합니다.
6~8 정도면 두 그림이 잘 맞는 것이고, 훨씬 크면 수정본 전체가 밀린 것이니 합성하지 말고 다시 생성하세요.
"""
import argparse
import numpy as np
import cv2
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('original')
ap.add_argument('edited')
ap.add_argument('out')
ap.add_argument('--box', help='x0,y0,x1,y1 (1280x720 기준)')
ap.add_argument('--diff', type=float, help='이 값보다 차이가 큰 곳을 합성 (예: 18)')
ap.add_argument('--feather', type=float, default=12, help='경계를 흐리는 정도 (px)')
ap.add_argument('--size', default='1280x720')
ap.add_argument('--quality', type=int, default=86)
a = ap.parse_args()

W, H = map(int, a.size.split('x'))
A = np.asarray(Image.open(a.original).convert('RGB').resize((W, H), Image.LANCZOS), np.float32)
B = np.asarray(Image.open(a.edited).convert('RGB').resize((W, H), Image.LANCZOS), np.float32)
d = cv2.GaussianBlur(np.abs(A - B).mean(axis=2), (0, 0), 3)

if a.box:
    x0, y0, x1, y1 = map(int, a.box.split(','))
    m = np.zeros((H, W), np.float32)
    m[y0:y1, x0:x1] = 1
    print('상자 바깥 평균 차이 %.1f (6~8이면 정렬 양호)' % d[m == 0].mean())
elif a.diff is not None:
    m = (d > a.diff).astype(np.float32)
    m = cv2.dilate(m, np.ones((31, 31), np.uint8))
    print('바뀐 영역 %.1f%%' % (m.mean() * 100))
else:
    ap.error('--box 또는 --diff 중 하나가 필요합니다')

mf = cv2.GaussianBlur(m, (0, 0), a.feather)[..., None]
C = A * (1 - mf) + B * mf
out = Image.fromarray(np.clip(C, 0, 255).astype(np.uint8))
if a.out.lower().endswith(('.jpg', '.jpeg')):
    out.save(a.out, quality=a.quality, optimize=True, progressive=True)
else:
    out.save(a.out)
print('saved', a.out)
