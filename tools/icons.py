#!/usr/bin/env python3
"""Portrait icons from the finished meshes: spawn eggs (bust or whole body, outlined) and boss sigils (medallion).
Usage: icons.py [id ...]   Reads meshes/*.nmsh + textures/entity, writes textures/item/<id>_spawn_egg.png, sigil_<id>.png and the item models."""
import ctypes, json, math, os, re, struct, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/mesh'); import kit
R = H + '/../src/main/resources/assets/nierautomata/'; J = H + '/../src/main/java/com/nier/automata/'; N = 64; SS = 6

def mesh(f, pose=None):
    b = open(f, 'rb').read(); p = 4; out = {}
    def rd(fmt): nonlocal p; r = struct.unpack_from('>' + fmt, b, p); p += struct.calcsize('>' + fmt); return r
    names = []
    for _ in range(rd('H')[0]):
        nm = b[p + 2:p + 2 + struct.unpack_from('>H', b, p)[0]].decode(); p += 2 + len(nm); par = rd('h')[0]; tr = rd('6f'); d = rd('B')[0]; rd(f'{d}f'); lod = []
        for _ in range(2):
            nv, nq, _g = rd('HHH'); g = lambda t, k, w: np.frombuffer(b, t, k * w, p).reshape(k, w).astype(float)
            P = g('>i2', nv, 3) / 256; p += nv * 6; Nn = g('i1', nv, 3) / 127; p += nv * 3; U = g('>u2', nv, 2) / 65535; p += nv * 4; Q = g('>u2', nq, 4).astype(int); p += nq * 8; lod.append((P, Nn, U, Q))
        o = [*(pose or {}).get(nm, ()), 0, 0, 0, 0, 0, 0][:6]; R1 = kit.rotm(*(np.array(tr[3:]) + o[:3])); t = np.array(tr[:3]) + o[3:]
        if par >= 0: R0, t0 = out[names[par]]['m']; R1, t = R0 @ R1, R0 @ t + t0
        out[nm] = {'m': (R1, t), 'par': names[par] if par >= 0 else None, 'lod': lod[0]}; names.append(nm)
    return out
def variants():
    v = {}
    for m in re.finditer(r'm\("(machine_\w+)", "[^"]*", (?:MachineVariant\.Arch\.)?(\w+), (\w+), (\w+), (?:MachineVariant\.Skin\.)?(\w+),', open(J + 'unit/machine/MachineModules.java').read()): v[m[1]] = m.groups()[1:]
    return v
SUF = dict(re.findall(r'([A-Z_]+)\("(\w*)"\)', open(J + 'unit/machine/MachineVariant.java').read()))
def resolve(i, V):
    if i == 'yorha_2b_copy': return 'yorha_2b', i, set()
    if i not in V: return i, i, set()
    a, size, w, skin = V[i]; ex = lambda s: os.path.exists(R + f'meshes/{s}.nmsh'); base = 'machine_' + a.lower(); s = next(s for s in (i, base + ('' if size == 'SMALL' else '_m') + SUF[skin], base + SUF[skin]) if ex(s))
    hide = {'hat': 'GUN', 'gun': 'GUN', 'axe': 'AXE', 'spear': 'SPEAR', 'hammer': 'HAMMER', 'staff': 'STAFF', 'shield': 'SHIELD', 'club': 'CLUB SHIELD'} if a in ('STUBBY', 'BIPED', 'FLYER') else {}
    h = {k for k, u in hide.items() if w not in u.split()}
    return s, s, h | ({'axe'} if skin == 'SAMURAI' else {'katana'})
def shoot(i, V, n=N, pose=None, view=(-28, 9), full=False):
    ms, tx, hide = resolve(i, V); M = mesh(R + f'meshes/{ms}.nmsh', pose); col = np.array(Image.open(R + f'textures/entity/{tx}.png').convert('RGBA')); g = R + f'textures/entity/{tx}_glow.png'; glo = np.array(Image.open(g).convert('RGBA')) if os.path.exists(g) else np.zeros_like(col); T = col.shape[0]
    P, Nn, U, B = [], [], [], []
    for k, b in M.items():
        if b['par'] in hide: hide.add(k)
        p, nn, u, q = b['lod']
        if k in hide or k.startswith('held') or not len(q): continue
        t = np.concatenate([q[:, [0, 1, 2]], q[:, [0, 2, 3]]]); Rm, tm = b['m']; X = p @ Rm.T + tm; ok = np.linalg.norm(np.cross(X[t[:, 1]] - X[t[:, 0]], X[t[:, 2]] - X[t[:, 0]]), axis=1) > 1e-7; t = t[ok]
        P.append(X[t]); Nn.append((nn @ Rm.T)[t]); U.append(u[t]); B += [k] * len(t)
    P, Nn, U = map(np.concatenate, (P, Nn, U)); B = np.array(B); yaw, pit = view
    a, e = math.radians(yaw), math.radians(pit); Rv = np.array([[1, 0, 0], [0, math.cos(e), math.sin(e)], [0, -math.sin(e), math.cos(e)]]) @ np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    Q = P @ Rv.T; bust = not full and i not in V and 'head' in M and 'torso' in M and i not in ('ally_emil_hacked', 'ally_pascal') and not i.startswith('boss_simone')
    if bust: h = Q[B == 'head'].reshape(-1, 3); lo, hi = np.percentile(h, 1, 0), np.percentile(h, 99, 0); s = max(hi[0] - lo[0], hi[1] - lo[1]) * 1.42; c = np.array([(lo[0] + hi[0]) / 2, lo[1] + s * .47])
    else: q = Q.reshape(-1, 3); lo, hi = np.percentile(q, .4, 0), np.percentile(q, 99.6, 0); s = max(hi[0] - lo[0], hi[1] - lo[1]) * 1.06; c = (lo + hi)[:2] / 2
    W = n * SS; k = W / s; v = np.zeros((len(P), 3, 8), np.float32); v[..., 0] = (Q[..., 0] - c[0]) * k + W / 2; v[..., 1] = (Q[..., 1] - c[1]) * k + W / 2; v[..., 2] = Q[..., 2]; v[..., 3:5] = U; v[..., 5:] = Nn * (1, -1, -1)
    img = np.zeros((W, W, 3), np.uint8); z = np.full(W * W, 1e9, np.float32); vp = ctypes.c_void_p; col, glo = np.ascontiguousarray(col), np.ascontiguousarray(glo)
    kit._C.render(len(P), kit._f(v), T, T, col.ctypes.data_as(vp), glo.ctypes.data_as(vp), W, W, z.ctypes.data_as(vp), img.ctypes.data_as(vp))
    im = np.dstack([np.clip(255 * (img / 255.) ** .78 * 1.06, 0, 255).astype(np.uint8), (z.reshape(W, W) < 1e8).astype(np.uint8) * 255]); I = Image.fromarray(im); 
    return Image.composite(I, Image.new('RGBA', I.size), I.getchannel('A')).resize((n, n), Image.BOX), bust
def outline(im, c=(24, 22, 19)):
    a = im.getchannel('A').point(lambda x: 255 if x > 90 else 0); o = Image.new('RGBA', im.size, c + (0,)); o.putalpha(a.filter(ImageFilter.MaxFilter(3))); o.alpha_composite(im); return o
def medal(im, i):
    r = {'boss': (176, 40, 34), 'ally': (86, 78, 150)}.get(i[:4], (196, 150, 52)); S = N * 4; b = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(b)
    for j in range(24): a = j * math.pi / 12; d.line([(S / 2 + math.cos(a) * S * .44, S / 2 + math.sin(a) * S * .44), (S / 2 + math.cos(a) * S * .497, S / 2 + math.sin(a) * S * .497)], fill=(218, 212, 187, 255), width=7)
    d.ellipse([S * .035, S * .035, S * .965, S * .965], fill=(38, 35, 30, 255)); d.ellipse([S * .06, S * .06, S * .94, S * .94], fill=(218, 212, 187, 255)); d.ellipse([S * .09, S * .09, S * .91, S * .91], fill=r + (255,)); d.ellipse([S * .115, S * .115, S * .885, S * .885], fill=tuple(int(x * .34) for x in r) + (255,)); b = b.resize((N, N), Image.LANCZOS)
    p = Image.new('RGBA', (N, N)); q = im.resize((int(N * .8),) * 2, Image.LANCZOS); p.alpha_composite(q, (int(N * .1), int(N * .1))); m = Image.new('L', (S, S)); ImageDraw.Draw(m).ellipse([S * .115, S * .115, S * .885, S * .885], fill=255); p = Image.composite(p, Image.new('RGBA', p.size), m.resize((N, N), Image.LANCZOS)); b.alpha_composite(p); return b
if __name__ == '__main__':
    V = variants(); D = R + 'models/item/'; ids = sys.argv[1:] or sorted(f[:-15] for f in os.listdir(D) if f.endswith('_spawn_egg.json'))
    for i in ids:
        im, _ = shoot(i, V); outline(im).save(R + f'textures/item/{i}_spawn_egg.png', optimize=True); json.dump({'parent': 'minecraft:item/generated', 'textures': {'layer0': f'nierautomata:item/{i}_spawn_egg'}}, open(D + i + '_spawn_egg.json', 'w'))
        if os.path.exists(D + i + '_sigil.json'): medal(im, i).save(R + f'textures/item/sigil_{i}.png', optimize=True)
    print(len(ids), 'icons')
