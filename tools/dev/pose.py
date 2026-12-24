"""pose.py out.png calm|fight|run id[,id...] [views=-25,150] : offline look at the stances in assets/stances.json, legs solved like NierModel.joints."""
import json, math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); import icons
from PIL import Image, ImageDraw
def solve(i, V, p):
    p = {k: ([*v] + [0] * 6)[:6] for k, v in p.items()}; m, _, _ = icons.resolve(i, V); M = icons.mesh(icons.R + f'meshes/{m}.nmsh')
    if 'chest' in M and 'torso' in p: t, c = p['torso'], p.setdefault('chest', [0] * 6); d = [max(-.45, min(.45, t[0] * .5)), t[1] * .45, t[2] * .5]; p['torso'] = [t[k] - d[k] for k in range(3)] + t[3:]; p['chest'] = [c[k] + d[k] for k in range(3)] + c[3:]
    for s in ('right', 'left'):
        f = p.setdefault(s + 'Forearm', [0] * 6); f[0] -= .18
        if s + 'Shin' not in M: continue
        a, b = (M[s + x]['m'][1][1] for x in ('Leg', 'Shin')); c = M[s + 'Foot']['m'][1][1]; L = c - a; l, sh, ft = (p.setdefault(s + x, [0] * 6) for x in ('Leg', 'Shin', 'Foot')); drop = p.get('body', [0] * 6)[4]
        need = max(.45, min(1, (L - drop) / (L * max(.35, math.cos(l[0]) * math.cos(l[2]))))); phi = 2 * math.acos(need); l[0] -= phi / 2; sh[0] += phi; ft[0] += max(-.7, min(.7, -(l[0] + sh[0]) * .75))
    return p
if __name__ == '__main__':
    out, kind, ids = sys.argv[1:4]; vs = [float(v) for v in (sys.argv[4] if len(sys.argv) > 4 else '-25,150').split(',')]; S = json.load(open(icons.R + 'stances.json')); V = icons.variants(); ims = []
    for i in ids.split(','):
        for v in vs: im = icons.shoot(i, V, 330, solve(i, V, S.get(i, {}).get(kind, {})), (v, 8), True)[0]; bg = Image.new('RGB', im.size, (120, 126, 136)); bg.paste(im, (0, 0), im); ImageDraw.Draw(bg).text((4, 4), i + ' ' + kind); ims.append(bg)
    C = min(6, len(ims)); O = Image.new('RGB', (330 * C, 330 * ((len(ims) + C - 1) // C)));[O.paste(m, (330 * (k % C), 330 * (k // C))) for k, m in enumerate(ims)]; O.save(out); print(O.size)
