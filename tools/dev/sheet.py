"""Contact sheet: sheet.py '<glob in run/preview>' <outPrefix> [cols=4] [rows=3] [tile=360]"""
import glob, os, sys
from PIL import Image, ImageDraw
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'run', 'preview')
pat, out = sys.argv[1], sys.argv[2]; C, R, W = [int(sys.argv[i]) if len(sys.argv) > i else v for i, v in ((3, 4), (4, 3), (5, 360))]
fs = sorted(f for p in pat.split('|') for f in glob.glob(os.path.join(D, p)))
for k in range(0, len(fs), C * R):
    ch = fs[k:k + C * R]; S = Image.new('RGB', (W * C, W * ((len(ch) + C - 1) // C)), (30, 30, 30)); d = ImageDraw.Draw(S)
    for i, f in enumerate(ch):
        im = Image.open(f).convert('RGB').resize((W - 2, W - 2), Image.LANCZOS)
        x, y = (i % C) * W, (i // C) * W; S.paste(im, (x + 1, y + 1)); d.text((x + 5, y + 4), os.path.basename(f)[:-4], fill=(255, 255, 0))
    S.save(f'{out}{k // (C * R)}.png'); print(f'{out}{k // (C * R)}.png', len(ch))
