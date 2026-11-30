"""Writes <name>_glow.png next to every entity texture: only saturated bright pixels (eyes, cores, lasers). Run after the texture scripts."""
import glob
from PIL import Image
D = __file__.rsplit('/', 2)[0] + '/src/main/resources/assets/nierautomata/textures/entity/'
for f in glob.glob(D + '*.png'):
    if f.endswith('_glow.png'): continue
    im = Image.open(f).convert('RGBA'); px = im.load(); out = Image.new('RGBA', im.size, (0, 0, 0, 0)); op = out.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a and max(r, g, b) >= 225 and max(r, g, b) - min(r, g, b) >= 110: op[x, y] = (r, g, b, 255)
    out.save(f[:-4] + '_glow.png')
