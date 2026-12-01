"""VARCO 결과 그림을 내려받아 게임용 크기(1280x720 JPG)로 저장합니다.

  python3 varco_fetch.py urls.json 내려받을폴더 [--prefix bg_] [--raw 원본폴더]

urls.json 은 varco_status.py 결과입니다({"이름": "/api/objects/<hash>.png"}).
16:9가 아니면 가운데를 잘라 맞춥니다. 저장 이름은 <prefix><이름>.jpg 입니다.
"""
import argparse
import json
import os
import subprocess
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('urls')
ap.add_argument('outdir')
ap.add_argument('--prefix', default='bg_')
ap.add_argument('--raw', default='raw', help='원본 PNG를 둘 폴더')
ap.add_argument('--size', default='1280x720')
ap.add_argument('--quality', type=int, default=86)
a = ap.parse_args()

W, H = map(int, a.size.split('x'))
os.makedirs(a.outdir, exist_ok=True)
os.makedirs(a.raw, exist_ok=True)
for name, url in json.load(open(a.urls)).items():
    raw = os.path.join(a.raw, name + '.png')
    if not (os.path.exists(raw) and os.path.getsize(raw) > 10000):
        full = url if url.startswith('http') else 'https://3d.varco.ai' + url
        r = subprocess.run(['curl', '-s', '-m', '180', '-o', raw, '-w', '%{http_code}', full], capture_output=True, text=True)
        print(name, 'download', r.stdout)
    im = Image.open(raw).convert('RGB')
    w, h = im.size
    if abs(w / h - W / H) > 0.01:
        if w / h > W / H:
            tw = h * W // H
            x = (w - tw) // 2
            im = im.crop((x, 0, x + tw, h))
        else:
            th = w * H // W
            y = (h - th) // 2
            im = im.crop((0, y, w, y + th))
    out = os.path.join(a.outdir, a.prefix + name + '.jpg')
    im.resize((W, H), Image.LANCZOS).save(out, quality=a.quality, optimize=True, progressive=True)
    print('saved', out, os.path.getsize(out))
