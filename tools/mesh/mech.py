"""Machine building blocks: girders, treads, gears, pipes, eyes."""
from human import *
from kit import _isl
def along(g, p0, p1, ref=(0, 0, 1)):
    """Place geometry modelled on the +y axis (0..L) between two points."""
    p0, p1 = np.array(p0, float), np.array(p1, float); d = nrmz(p1 - p0); f = np.array(ref, float); f = f - d * (d @ f)
    if np.linalg.norm(f) < .1: f = np.array((1., 0, 0)); f = f - d * (d @ f)
    f = nrmz(f); x = np.cross(d, f); R = np.stack([x, d, f], 1); g = g.copy(); g.V = g.V @ R.T + p0; g.N = g.N @ R.T; return g
def dist(a, b): return float(np.linalg.norm(np.array(a, float) - np.array(b, float)))
def bar(p0, p1, w, h=None, b=.15, ref=(0, 0, 1)): L = dist(p0, p1); return along(box((0, L / 2, 0), (w, L, h or w), b), p0, p1, ref)
def rod(p0, p1, r, n=10, b=.08, r2=None): L = dist(p0, p1); return along(cyl((0, L / 2, 0), r, L, n, b, r2=r2), p0, p1)
def truss(p0, p1, w0, w1=None, ref=(0, 0, 1), h=1.0):
    """Hollow square girder; use with lattice() which cuts the holes out of the texture."""
    L = dist(p0, p1); w1 = w1 or w0; k = _isl(w0, L); V, N, Q, C = [], [], [], []
    for i, (cx, cz) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
        tx, tz = -cz, cx; b = len(V)
        for y, w in ((0, w0), (L, w1)):
            for s in (-1, 1): V.append(((cx + tx * s) * w / 2, y, (cz + tz * s) * w / 2 * h)); N.append((cx, 0, cz))
        Q.append((b, b + 1, b + 3, b + 2)); C.append(((0, 0), (w0, 0), (w0, L), (0, L)))
    return along(Geo(V, Q, C, [k] * 4, np.array(N, float)), p0, p1, ref)
def lattice(mat, cell=1.0, chord=.13, diag=.07, rung=.07):
    """Cut a truss pattern into the material: chords along the edges, rungs and X-braces between."""
    def f(c):
        r = mat(c); r, g = (r if isinstance(r, tuple) else (r, None))[:2]; s = c.u / c.w; t = (c.v / (c.w * cell)) % 1; d = np.minimum(np.abs(s - t), np.abs(s - 1 + t)); e = np.minimum(s, 1 - s); a = (e < chord) | (np.minimum(t, 1 - t) < rung) | (d < diag); r = r * (1 - .45 * (sst(chord + .02, chord - .02, e) < .5) * .5)[:, None]; return r, g, a * 1.0
    f.ao = getattr(mat, 'ao', .5); return f
def gear(c, r, w, teeth=16, th=.9, axis='x', hub=.35, n=32):
    """Toothed wheel centred at c, axis along x."""
    g = cyl((0, 0, 0), r, w, n, min(.2, w * .2), 'x')
    for i in range(teeth): a = i * 2 * math.pi / teeth; g = g + box((0, 0, 0), (w * .92, th * 1.1, 2 * math.pi * r / teeth * .5), .1).mv(0, -r - th * .4, 0).rot(math.degrees(a), 0, 0)
    return g.mv(*c)
def tread(cx, y0, z0, z1, w, h, seg=22):
    """Tank track loop around a stadium shape in the yz plane; bottom at y0."""
    r = h / 2; P = []
    L = (z1 - z0) - h; per = 2 * L + 2 * math.pi * r
    for i in range(seg + 1):
        s = i / seg * per
        if s < L: P.append((cx, y0, z0 + r + s))
        elif s < L + math.pi * r: a = (s - L) / r; P.append((cx, y0 - r + r * math.cos(a), z1 - r + r * math.sin(a)))
        elif s < 2 * L + math.pi * r: P.append((cx, y0 - h, z1 - r - (s - L - math.pi * r)))
        else: a = (s - 2 * L - math.pi * r) / r; P.append((cx, y0 - r - r * math.cos(a), z0 + r - r * math.sin(a)))
    return P
def treads(m, bone, cx, y0, z0, z1, w, h, mat=None, wheel=None, wheels=5, seg=26):
    P = tread(cx, y0 - .3, z0, z1, w, h - .6, seg); mt = mat or deco(metal(0x4a4640, .6, edgec=0xa8a298), lambda c, r: mix(r, (0, 0, 0), .5 * line(((c.v * .8) % 1) - .5, .1)))
    for i in range(seg):
        a, b = np.array(P[i]), np.array(P[i + 1]); m.add(bone, along(box((0, dist(a, b) / 2, 0), (w, dist(a, b) * .86, .62), .1), a, b, (0, 1, 0) if abs(b[1] - a[1]) < 1e-3 else (0, 0, 1)), mt)
    wm = wheel or metal(0x6a645c, .6)
    for i in range(wheels):
        z = z0 + h * .5 + (z1 - z0 - h) * i / max(1, wheels - 1); m.add(bone, cyl((cx, y0 - h / 2, z), h * .40, w * 1.02, 14, .15, 'x'), wm); m.add(bone, cyl((cx, y0 - h / 2, z), h * .16, w * 1.12, 8, .1, 'x'), metal(0x3a3632, .6))
def bolts(m, bone, pts, r=.18, mat=None):
    for p in pts: m.add(bone, ball(p, (r, r, r), 6, 4), mat or metal(0x8a857c, .6))
def eye(m, bone, c, r, col, d=(0, 0, -1), rim=0x2a2826, core=0xffffff, depth=.5):
    """Machine eye: metal bezel with a glowing lens dome facing d."""
    c, d = np.array(c, float), nrmz(np.array(d, float)); m.add(bone, along(lathe([(r * 1.32, -depth), (r * 1.36, 0), (r * 1.12, .16 * r), (r * 1.0, 0)], 16), c, c + d), metal(rim, .5)); g = along(lathe([(r * 1.02, 0), (r * .8, .20 * r), (r * .4, .32 * r), (0, .36 * r)], 14), c, c + d); m.add(bone, g, _lens(c, r, col, core))
def _lens(c, r, col, core):
    b, k = rgb(col), rgb(core)
    def f(q): d = np.linalg.norm(q.P - c, axis=1) / r; x = mix(np.tile(b * .55, (len(d), 1)), b, sst(1.0, .7, d)); x = mix(x, mix(b, k, .85), sst(.55, .15, d)); return x, x * (.45 + .55 * sst(1.05, .4, d))[:, None]
    f.ao = 1; return f
def pipe(pts, r, n=8, sub=3): return tube(pts, r, n, sub)
def ringbolts(c, r, n, y, size=.2, axis='y'): return [(c[0] + r * math.cos(a), y, c[2] + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
