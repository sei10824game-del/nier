"""Procedural mesh kit: smooth primitives -> bones -> UV atlas -> baked texture -> <id>.nmsh + png (+ _glow.png).
Coordinates are Minecraft model space in pixels (16 = 1 block): x- = the unit's right, y+ = DOWN (24 = ground), z- = forward.
Angles in loft arcs: 0 = front, 90 = the unit's left (+x), 180 = back, 270 = right.
"""
import ctypes, itertools, math, os, struct, subprocess, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, '..', '..', 'src/main/resources/assets/nierautomata')
_so = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'nmcore_%d.so' % int(os.path.getmtime(HERE + '/core.c')))
if not os.path.exists(_so):
    subprocess.check_call(['gcc', '-O3', '-ffast-math', '-shared', '-fPIC', '-o', _so + str(os.getpid()), HERE + '/core.c', '-lm']); os.replace(_so + str(os.getpid()), _so)
_C = ctypes.CDLL(_so)
_f = lambda a: np.ascontiguousarray(a, np.float32).ctypes.data_as(ctypes.c_void_p)
_i = lambda a: np.ascontiguousarray(a, np.int32).ctypes.data_as(ctypes.c_void_p)
LOD = [1.0]                                                            # resolution factor; build() runs the same code twice (1.0 and ~0.5)
def _q(n, lo): return n if LOD[0] == 1 else max(lo, int(round(n * LOD[0])))
class res:
    """with res(.6): lower tessellation for props."""
    def __init__(s, f): s.f = f
    def __enter__(s): s.o = LOD[0]; LOD[0] *= s.f
    def __exit__(s, *a): LOD[0] = s.o
_uid = itertools.count(); ISL = {}                                   # island id -> (w, h, density multiplier)
def _isl(w, h, d=1.0):
    k = next(_uid); ISL[k] = (max(w, 1e-3), max(h, 1e-3), d); return k
def nrmz(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)

def rotm(x, y, z):
    """MC part rotation (radians): Rz * Ry * Rx."""
    cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
    return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])

class Geo:
    """V,N: verts/normals; Q: quads (tri = repeated last index); C: per-corner island uv in px; I: island id per quad."""
    def __init__(s, V, Q, C, I, N=None):
        s.V = np.asarray(V, float).reshape(-1, 3); s.Q = np.asarray(Q, int).reshape(-1, 4); s.C = np.asarray(C, float).reshape(-1, 4, 2); s.I = np.asarray(I, int)
        s.N = N if N is not None else s._normals()
    def _normals(s):
        a, b, c, d = (s.V[s.Q[:, k]] for k in range(4)); n = np.cross(c - a, d - b); t = s.Q[:, 2] == s.Q[:, 3]
        n[t] = np.cross(b[t] - a[t], c[t] - a[t]); N = np.zeros_like(s.V)
        for k in range(4): np.add.at(N, s.Q[:, k], n * (0 if False else 1) if k < 3 else n * (~t)[:, None])
        return nrmz(N)
    def copy(s): return Geo(s.V.copy(), s.Q, s.C, s.I, s.N.copy())
    def __add__(s, o):
        if o == 0: return s
        return Geo(np.vstack([s.V, o.V]), np.vstack([s.Q, o.Q + len(s.V)]), np.concatenate([s.C, o.C]), np.concatenate([s.I, o.I]), np.vstack([s.N, o.N]))
    __radd__ = __add__
    def mv(s, x=0, y=0, z=0): g = s.copy(); g.V += (x, y, z); return g
    def rot(s, x=0, y=0, z=0, about=(0, 0, 0)):
        """Degrees, MC order, about a point."""
        R = rotm(*np.radians((x, y, z))); g = s.copy(); g.V = (g.V - about) @ R.T + about; g.N = g.N @ R.T; return g
    def scl(s, x=1, y=None, z=None, about=(0, 0, 0)):
        k = np.array((x, x if y is None else y, x if z is None else z), float); g = s.copy(); g.V = (g.V - about) * k + about; g.N = nrmz(g.N / k); return g
    def mir(s):
        """Mirror left/right, sharing the texture islands."""
        g = s.copy(); g.V[:, 0] *= -1; g.N[:, 0] *= -1; g.Q = g.Q[:, ::-1][:, [0, 1, 2, 3]]; g.C = g.C[:, ::-1]
        t = g.Q[:, 0] == g.Q[:, 1]                                      # keep the repeated index last
        g.Q[t] = np.roll(g.Q[t], -1, axis=1); g.C[t] = np.roll(g.C[t], -1, axis=1); return g
    def own(s):
        """Give this geometry its own texture islands (for mirrored parts painted differently)."""
        g = s.copy(); m = {int(k): _isl(*ISL[int(k)]) for k in np.unique(g.I)}; g.I = np.array([m[int(k)] for k in g.I]); return g
    def both(s): return s + s.mir()
    def map(s, f):
        """Deform vertices with f(V)->V and recompute normals (hard edges stay hard because their vertices are split)."""
        flip = s.N.copy(); g = Geo(f(s.V.copy()), s.Q, s.C, s.I); sg = np.sign((g.N * flip).sum(1)); 
        if np.mean(sg) < 0: g.N = -g.N
        return g
    def dens(s, d):
        for k in np.unique(s.I): w, h, _ = ISL[k]; ISL[k] = (w, h, d)
        return s

def _grid(P, mu, mv, wrap, uid=None, dens=1.0):
    """P: (R, S, 3) points; mu/mv: uv px coordinates (R,S). wrap merges the first/last column for normals."""
    R, S = P.shape[:2]; idx = np.arange(R * S).reshape(R, S)
    Q = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4)
    uv = np.stack([mu, mv], -1).reshape(-1, 2); C = uv[Q]
    k = uid if uid is not None else _isl(mu.max(), mv.max(), dens)
    g = Geo(P.reshape(-1, 3), Q, C, np.full(len(Q), k))
    n = g.N.reshape(R, S, 3)
    if wrap: m = nrmz(n[:, 0] + n[:, -1]); n[:, 0] = m; n[:, -1] = m
    for r in (0, R - 1):                                                # poles: identical points share one normal
        if np.ptp(P[r], axis=0).max() < 1e-4: n[r] = nrmz(n[r].mean(0))
    g.N = n.reshape(-1, 3); return g

def _cr(A, sub):
    """Catmull-Rom resample rows of A (control rows kept)."""
    if sub <= 1 or len(A) < 3: 
        if sub <= 1: return A
        t = np.linspace(0, len(A) - 1, (len(A) - 1) * sub + 1); return np.stack([np.interp(t, range(len(A)), A[:, k]) for k in range(A.shape[1])], 1)
    out = []; B = np.vstack([2 * A[0] - A[1], A, 2 * A[-1] - A[-2]])
    for i in range(1, len(A)):
        p0, p1, p2, p3 = B[i - 1], B[i], B[i + 1], B[i + 2]
        for k in range(sub): t = k / sub; out.append(.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    out.append(A[-1]); return np.array(out)

def loft(secs, n=14, sub=3, cap=(0, 0), e=2.0, arc=None, thick=0, ref=(0, 0, 1), dens=1.0, wave=None, tw=0):
    """Tube through cross-sections (x,y,z, rx, rz_front[, rz_back]). cap = rounded end lengths (start, end); arc=(a0,a1) opens it
    (degrees, 0 front / 90 left / 180 back); thick>0 adds an inner layer; wave(a_deg, v01) -> radius multiplier; tw = twist deg."""
    n = _q(n, 3); sub = _q(sub, 1); wave = wave if LOD[0] > .55 else None
    A = np.array([list(s) + [s[4]] * (6 - len(s)) if len(s) < 6 else list(s) for s in ([*(q[:3]), q[3], q[4] if len(q) > 4 else q[3], *(q[5:6])] for q in secs)], float)
    A = _cr(A, sub); A[:, 3:] = np.maximum(A[:, 3:], 1e-3); P, rad = A[:, :3], A[:, 3:]
    T = nrmz(np.gradient(P, axis=0)); ref = np.array(ref, float)
    F = ref - T * (T @ ref)[:, None]; bad = np.linalg.norm(F, axis=1) < .15
    if bad.any(): alt = np.array((0, 1., 0)); F[bad] = (alt - T * (T @ alt)[:, None])[bad]
    F = nrmz(F); X = nrmz(np.cross(T, F)); X *= np.where((X @ np.array((1., 0, 0)))[:, None] < -1e-6, -1, 1)
    rows = [(P[i], X[i], F[i], *rad[i]) for i in range(len(P))]
    def capr(i, L, sgn):
        r = []
        for q in np.linspace(0, 1, (1 if LOD[0] < .5 or n < 6 else 3 if n > 9 and LOD[0] == 1 else 2) + 1)[1:]:
            a = q * math.pi / 2; k = max(math.cos(a), 1e-4); r.append((P[i] + sgn * T[i] * L * math.sin(a), X[i], F[i], *(rad[i] * k)))
        return r
    if cap[0]: rows = capr(0, cap[0], -1)[::-1] + rows
    if cap[1]: rows = rows + capr(-1, cap[1], 1)
    full = arc is None; a0, a1 = (180, 540) if full else arc
    ang = np.linspace(a0, a1, n + 1); R = len(rows); G = np.zeros((R, n + 1, 3)); vv = np.linspace(0, 1, R)
    for i, (c, x, f, rx, rf, rb) in enumerate(rows):
        a = np.radians(ang + tw * vv[i]); s, co = np.sin(a), np.cos(a); p = 2 / e
        sx = np.sign(s) * np.abs(s) ** p; cz = np.sign(co) * np.abs(co) ** p; m = wave(ang, vv[i]) if wave else 1
        G[i] = c + x * (sx * rx * m)[:, None] - f * (np.where(co > 0, rf, rb) * cz * m)[:, None]
    seg = np.linalg.norm(np.diff(G, axis=1), axis=2); u = np.concatenate([np.zeros((R, 1)), np.cumsum(seg, 1)], 1); W = u[:, -1].max()
    un = np.linspace(0, 1, n + 1)[None] * W if full or True else u
    un = (u[np.argmax(u[:, -1])] / W * W)[None].repeat(R, 0)
    v = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).max(1))])[:, None].repeat(n + 1, 1)
    g = _grid(G, un, v, full, dens=dens)
    cen = np.array([r[0] for r in rows]).repeat(n + 1, 0)
    if ((g.V - cen) * g.N).sum() < 0: g.N = -g.N
    if thick:
        b = g.copy(); b.V = b.V - b.N * thick; b.N = -b.N; g = g + b
    return g

def tube(pts, r, n=8, sub=4, cap=True, **k):
    r = r if hasattr(r, '__len__') else [r] * len(pts); c = (r[0] * .9, r[-1] * .9) if cap else (0, 0)
    return loft([(*p, q, q) for p, q in zip(pts, r)], n, sub, c, **k)

def ball(c, r, n=14, m=8, dens=1.0):
    n = _q(n, 4); m = _q(m, 3)
    r = np.array(r if hasattr(r, '__len__') else (r, r, r), float); a = np.radians(np.linspace(180, 540, n + 1)); b = np.linspace(0, math.pi, m + 1)
    P = np.stack([np.sin(b)[:, None] * np.sin(a)[None], -np.cos(b)[:, None].repeat(n + 1, 1), -np.sin(b)[:, None] * np.cos(a)[None]], -1)
    g = _grid(P * r + c, np.linspace(0, 1, n + 1)[None].repeat(m + 1, 0) * 2 * math.pi * max(r[0], r[2]), np.linspace(0, 1, m + 1)[:, None].repeat(n + 1, 1) * math.pi * r.mean(), True, dens=dens)
    g.N = nrmz(np.nan_to_num(P / r).reshape(-1, 3)); return g

def lathe(prof, n=20, c=(0, 0, 0), hard=35, dens=1.0, axis='y'):
    """Surface of revolution of (radius, y) points; corners sharper than `hard` degrees become hard edges; flat ends get planar disc islands."""
    n = _q(n, 5); prof = [tuple(map(float, p)) for p in prof]; runs = [[0, 1]]
    d = [nrmz(np.array((prof[i + 1][0] - prof[i][0], prof[i + 1][1] - prof[i][1]))) for i in range(len(prof) - 1)]
    for i in range(1, len(prof) - 1):
        if np.degrees(np.arccos(np.clip(d[i - 1] @ d[i], -1, 1))) > hard: runs.append([i, i + 1])
        else: runs[-1].append(i + 1)
    a = np.radians(np.linspace(180, 540, n + 1)); out = 0; mid = np.mean([p[1] for p in prof])
    for r in runs:
        p = np.array([prof[i] for i in r]); G = np.stack([p[:, :1] * np.sin(a)[None], p[:, 1:].repeat(n + 1, 1), -p[:, :1] * np.cos(a)[None]], -1); R = p[:, 0].max()
        if np.ptp(p[:, 1]) < 1e-6: g = _grid(G, G[..., 0] + R, (G[..., 2] + R) * 1.0, True, dens=dens); g.N[:] = (0, 1 if p[0, 1] >= mid else -1, 0)
        else:
            v = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); g = _grid(G, (np.linspace(0, 1, n + 1) * 2 * math.pi * R)[None].repeat(len(p), 0), v[:, None].repeat(n + 1, 1), True, dens=dens)
            rad = G.reshape(-1, 3) * (1, 0, 1); s = (g.N * rad).sum()
            if s < 0: g.N = -g.N
            if abs(s) < 1e-6 or np.ptp(p[:, 0]) > np.ptp(p[:, 1]) * 4: pass
        out = g + out
    if axis == 'z': out = out.rot(90)                                   # +y -> +z (profile grows toward the back)
    if axis == 'x': out = out.rot(0, 0, -90)                            # +y -> +x
    return out.mv(*c)

def cyl(c, r, h, n=20, b=.25, axis='y', r2=None, dens=1.0):
    """Bevelled cylinder centred on c."""
    r2 = r if r2 is None else r2; b = min(b, r * .45, r2 * .45, h * .45); y0, y1 = -h / 2, h / 2
    return lathe([(0, y0), (r - b, y0), (r, y0 + b), (r2, y1 - b), (r2 - b, y1), (0, y1)], n, c, 30, dens, axis)

def box(c, s, b=.3, dens=1.0):
    """Bevelled box centred on c with size s."""
    h = np.array(s, float) / 2; b = min(b, h.min() * .8); V, Q, C, I = [], [], [], []; idx = {}
    for ax in range(3):
        for sg in (-1, 1):
            o = [k for k in range(3) if k != ax]; w, l = 2 * h[o[0]], 2 * h[o[1]]; k = _isl(w, l, dens); q = []
            for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                p = np.zeros(3); p[ax] = sg * h[ax]; p[o[0]] = su * (h[o[0]] - b); p[o[1]] = sv * (h[o[1]] - b); idx[(ax, sg, su, sv)] = len(V); q.append(len(V)); V.append(p)
            Q.append(q); C.append([(b, b), (w - b, b), (w - b, l - b), (b, l - b)]); I.append(k)
    fk = lambda ax, sg, d: idx[(ax, sg, *[d[k] for k in range(3) if k != ax])]
    isl = {(ax, sg): I[ax * 2 + (sg > 0)] for ax in range(3) for sg in (-1, 1)}
    def fuv(ax, d, off):                                                # uv on face ax for corner d; off = bevel distance outward on axis `off`
        o = [k for k in range(3) if k != ax]; return tuple((h[k] + d[k] * (h[k] - (0 if k == off else b))) for k in o)
    for ax in range(3):                                                 # 12 edge bevels between face a and face b
        a, bb = [k for k in range(3) if k != ax]
        for sa in (-1, 1):
            for sb in (-1, 1):
                d0 = {ax: -1, a: sa, bb: sb}; d1 = {ax: 1, a: sa, bb: sb}
                Q.append([fk(a, sa, d0), fk(a, sa, d1), fk(bb, sb, d1), fk(bb, sb, d0)]); C.append([fuv(a, d0, -1), fuv(a, d1, -1), fuv(a, d1, bb), fuv(a, d0, bb)]); I.append(isl[(a, sa)])
    for d in itertools.product((-1, 1), repeat=3):
        d = dict(enumerate(d)); t = [fk(k, d[k], d) for k in range(3)]; u = fuv(0, d, -1); Q.append([*t, t[2]]); C.append([u] * 4); I.append(isl[(0, d[0])])
    g = Geo(np.array(V) + c, Q, C, I, np.zeros((24, 3)))
    # orient faces consistently, then area-weighted normals
    Vc = g.V - np.array(c); m = g.V[g.Q].mean(1) - c; a, bq, cc, dd = (g.V[g.Q[:, k]] for k in range(4)); nn = np.cross(cc - a, dd - bq); tr = g.Q[:, 2] == g.Q[:, 3]; nn[tr] = np.cross(bq[tr] - a[tr], cc[tr] - a[tr])
    fl = (nn * m).sum(1) < 0; g.Q[fl & ~tr] = g.Q[fl & ~tr][:, ::-1]; g.C[fl & ~tr] = g.C[fl & ~tr][:, ::-1]; g.Q[fl & tr] = g.Q[fl & tr][:, [1, 0, 2, 2]]
    g.N = g._normals(); return g

def _ear(p):
    p = np.asarray(p, float); n = len(p); idx = list(range(n)); area = np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]); 
    if area < 0: idx.reverse()
    cr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]); out = []; g = 0
    while len(idx) > 3 and g < 9999:
        g += 1
        for i in range(len(idx)):
            a, b, c = idx[i - 1], idx[i], idx[(i + 1) % len(idx)]
            if cr(p[a], p[b], p[c]) <= 1e-9: continue
            if any(cr(p[a], p[b], p[k]) >= 0 and cr(p[b], p[c], p[k]) >= 0 and cr(p[c], p[a], p[k]) >= 0 for k in idx if k not in (a, b, c)): continue
            out.append((a, b, c)); idx.pop(i); break
        else: break
    out.append(tuple(idx[:3])); return out

def plate(poly, t, b=.12, dens=1.0, split=False):
    """Extruded polygon in the xy plane, thickness t along z, bevelled rim. Front and back share one island unless split."""
    p = np.array(poly, float); n = len(p); lo = p.min(0); e1 = nrmz(p - np.roll(p, 1, 0)); e2 = nrmz(np.roll(p, -1, 0) - p); s = np.sign(np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]))
    nb = nrmz(np.stack([-(e1 + e2)[:, 1], (e1 + e2)[:, 0]], 1)) * s; q = p + nb * b; k = _isl(*(p.max(0) - lo), dens); tri = _ear(q); per = np.concatenate([[0], np.cumsum(np.linalg.norm(np.roll(p, -1, 0) - p, axis=1))]); k2 = _isl(per[-1], t, dens)
    out = 0; rim = {}
    for sg in (-1, 1):
        if split and sg == 1: k = _isl(*(p.max(0) - lo), dens)
        V = np.concatenate([np.c_[q, np.full(n, sg * t / 2)], np.c_[p, np.full(n, sg * (t / 2 - b))]]); U = np.concatenate([q, p]) - lo
        Q = [[a, bb, c, c] for a, bb, c in tri] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
        Q = np.array(Q); g = Geo(V, Q, U[Q], np.full(len(Q), k), np.zeros_like(V)); g.N[:n] = (0, 0, sg); g.N[n:] = nrmz(np.c_[-nb, np.full(n, sg * .8)]); out = g + out
    V = np.concatenate([np.c_[p, np.full(n, -(t / 2 - b))], np.c_[p, np.full(n, t / 2 - b)]]); Q = np.array([[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])
    C = np.array([[(per[i], 0), (per[i + 1], 0), (per[i + 1], t), (per[i], t)] for i in range(n)]); return out + Geo(V, Q, C, np.full(n, k2), np.tile(np.c_[-nb, np.zeros(n)], (2, 1)))

def blade(st, dens=1.0):
    """Sword blade along -z in the yz plane. st = [(z, y_top, y_bottom, half_thickness[, ridge_y])]; diamond section, hard ridge; both sides share one island."""
    S = np.array([list(s) + [(s[1] + s[2]) / 2] * (5 - len(s)) for s in st], float); y0 = S[:, 1].min(); z0 = S[:, 0].min(); k = _isl(np.ptp(S[:, 0]), S[:, 2].max() - y0, dens); out = 0
    for sg in (-1, 1):
        for (ya, yb) in ((1, 4), (4, 2)):
            V = []; U = []
            for s in S:
                for q in (ya, yb): V.append((sg * (s[3] if q == 4 else .02), s[q], s[0])); U.append((s[0] - z0, s[q] - y0))
            m = len(S); Q = np.array([[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(m - 1)]); g = Geo(V, Q, np.array(U)[Q], np.full(m - 1, k))
            g.N *= np.sign((g.N * (sg, 0, 0)).sum() or 1); out = g + out
    return out

def sheet(f, nu=6, nv=8, w=4, h=6, thick=.12, dens=1.0):
    """Cloth panel: f(u01, v01) arrays -> points (…,3)."""
    u, v = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)); P = np.stack(np.broadcast_arrays(*f(u, v)), -1).astype(float); g = _grid(P, u * w, v * h, False, dens=dens)
    b = g.copy(); b.V = b.V - b.N * thick; b.N = -b.N; return g + b

def lock(pts, w, t=None, n=6, sub=4, prof=None, ref=(0, 0, 1), dens=1.0, root=.75):
    """Hair lock: flattened tapering strand along pts (w = half width, t = half thickness)."""
    P = _cr(np.array(pts, float), sub); s = np.linspace(0, 1, len(P)); t = w * .45 if t is None else t
    k = prof(s) if prof else np.where(s < .35, root + (1 - root) * np.sin(s / .35 * math.pi / 2), np.maximum(1 - np.maximum((s - .35) / .65, 0) ** 1.7, 0.03))
    return loft([(*p, w * q, t * q) for p, q in zip(P, k)], n, 1, ref=ref, dens=dens, e=1.7)

# ---------------------------------------------------------------- noise / shading helpers
def _hash(ix, iy, iz, s):
    h = (ix * 374761393 + iy * 668265263 + iz * 2147483647 + s * 1274126177) & 0xffffffff; h = ((h ^ (h >> 13)) * 1274126177) & 0xffffffff; return ((h ^ (h >> 16)) & 0xffff) / 65535.0
def noise(p, s=0):
    p = np.asarray(p, float); i = np.floor(p).astype(np.int64); f = p - i; f = f * f * (3 - 2 * f); r = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                w = (f[:, 0] if dx else 1 - f[:, 0]) * (f[:, 1] if dy else 1 - f[:, 1]) * (f[:, 2] if dz else 1 - f[:, 2]); r = r + w * _hash(i[:, 0] + dx, i[:, 1] + dy, i[:, 2] + dz, s)
    return r
def fbm(p, s=0, o=3):
    r, a = 0, .5
    for k in range(o): r = r + a * noise(np.asarray(p) * 2 ** k, s + k); a *= .5
    return r / (1 - .5 ** o)
def sst(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, t): t = np.asarray(t)[..., None] if np.ndim(t) else t; return np.asarray(a) * (1 - t) + np.asarray(b) * t
def rgb(*c):
    if len(c) == 1 and isinstance(c[0], np.ndarray): return c[0]
    c = c[0] if len(c) == 1 else c; return np.array(((c >> 16) & 255, (c >> 8) & 255, c & 255) if isinstance(c, (int, np.integer)) else c, float) / (255 if isinstance(c, int) or max(c) > 1 else 1)

class Ctx:
    """Per-texel shading context: P (rest position), N, u, v (island px), w, h (island size), ao, uid."""
    def col(s, c): return np.tile(rgb(c), (len(s.u), 1))
    @property
    def edge(s): return np.minimum(np.minimum(s.u, s.w - s.u), np.minimum(s.v, s.h - s.v))
    def uvn(s, su, sv, seed=0, o=2): return fbm(np.c_[s.u * su, s.v * sv, s.uid * 7.13], seed, o)
    def n(s, f, seed=0, o=3): return fbm(s.P * f, seed, o)

class Model:
    def __init__(s, name, tex=512, ao=6.0): s.name, s.tex, s.aod = name, tex, ao; s.B = {}; s.parts = []; s.dyn = {}
    def bone(s, name, parent=None, pivot=(0, 0, 0), rot=(0, 0, 0), solo=False, dyn=None):
        """pivot in absolute rest coordinates (parent chain resolved); rot in degrees. dyn = physics tuple, see NierModel."""
        s.B[name] = dict(parent=parent, pivot=np.array(pivot, float), rot=np.radians(np.array(rot, float)), solo=solo or (parent and s.B[parent]['solo']) or None, dyn=dyn); return name
    def world(s, name, pose=None):
        b = s.B[name]; R = rotm(*(b['rot'] + np.array((pose or {}).get(name, (0, 0, 0))[:3])))
        if b['parent'] is None: return R, b['pivot'] + ((pose or {}).get(name, (0,) * 6)[3:6] if len((pose or {}).get(name, ())) > 3 else 0)
        R0, _ = s.world(b['parent']); Rp, tp = s.world(b['parent'], pose); loc = R0.T @ (b['pivot'] - s.B[b['parent']]['pivot'])
        return Rp @ R, tp + Rp @ loc
    def add(s, bone, g, mat, local=False, up=0.0):
        """local=True: geometry given in the bone's own rotated space around its pivot. up = tilt shading normals upward (brighter faces)."""
        if local: R, t = s.world(bone); g = g.copy(); g.V = g.V @ R.T + t; g.N = g.N @ R.T
        up = up or getattr(mat, 'up', 0); g.up = up; s.parts.append((bone, g, mat)); return g
    # ---- baking
    def shrink(s, k, about=(0, 24, 0)):
        """Uniformly scale the finished model (children, giants)."""
        a = np.array(about, float)
        def f(g): u = getattr(g, 'up', 0); g = g.copy(); g.V = (g.V - a) * k + a; g.up = u; return g
        s.parts = [(b, f(g), m) for b, g, m in s.parts]
        for b in s.B.values():
            b['pivot'] = (b['pivot'] - a) * k + a
            if b['dyn'] and len(b['dyn']) == 7: b['dyn'] = tuple(v * k for v in b['dyn'][:6]) + (b['dyn'][6],)
        s.org, s.unit = a, getattr(s, 'unit', 1) * k; return s
    def pack(s):
        ids = list(dict.fromkeys(int(k) for _, g, _ in s.parts for k in np.unique(g.I))); T = s.tex
        def tryd(D):
            it = sorted(ids, key=lambda k: -min(ISL[k][1] * D * ISL[k][2], T - 2)); x = y = row = 0; out = {}
            for k in it:
                w, h, d = ISL[k]; pw, ph = math.ceil(min(w * D * d, T - 2)) + 2, math.ceil(min(h * D * d, T - 2)) + 2
                if x + pw > T: x, y, row = 0, y + row, 0
                if y + ph > T: return None
                out[k] = (x + 1, y + 1, (pw - 2) / w, (ph - 2) / h); x += pw; row = max(row, ph)
            return out
        lo, hi = .05, 60.0; best = tryd(lo); assert best, s.name + ': atlas overflow'
        for _ in range(18):
            m = (lo + hi) / 2; r = tryd(m)
            if r: lo, best = m, r
            else: hi = m
        s.D = lo; return best
    def bake(s, rays=40):
        uvs = s.pack(); s.uv = uvs; V, N, T, tg, vg, UV, A = [], [], [], [], [], [], []; off = 0; solo = {}
        s.tri = []; Sid = lambda b: 0 if not s.B[b]['solo'] else solo.setdefault(s.B[b]['solo'] if isinstance(s.B[b]['solo'], str) else b, len(solo) + 1)
        for pi, (b, g, m) in enumerate(s.parts):
            V.append(g.V); N.append(g.N); q = g.Q; t = np.concatenate([q[:, [0, 1, 2]], q[:, [0, 2, 3]]]); k = np.concatenate([np.ones(len(q), bool), q[:, 2] != q[:, 3]])
            s.tri.append((q, k)); T.append((t + off)[k]); tg.append(np.full(k.sum(), Sid(b))); vg.append(np.full(len(g.V), Sid(b)))
            o = np.array([uvs[int(i)] for i in g.I]); C = g.C * o[:, None, 2:] + o[:, None, :2]; UV.append(np.concatenate([C[:, [0, 1, 2]], C[:, [0, 2, 3]]])[k])
            wh = np.array([ISL[int(i)][:2] for i in g.I]); wh = np.concatenate([wh, wh])[k]; ii = np.concatenate([g.I, g.I])[k]; c2 = np.concatenate([g.C[:, [0, 1, 2]], g.C[:, [0, 2, 3]]])[k]
            tt = t[k]; A.append(np.concatenate([g.V[tt], g.N[tt], c2, np.repeat(wh[:, None], 3, 1), np.repeat(ii[:, None, None], 3, 1), np.full((len(tt), 3, 1), pi)], -1)); off += len(g.V)
        V, N, T, tg, vg = np.vstack(V), np.vstack(N), np.vstack(T), np.concatenate(tg), np.concatenate(vg); ao = np.zeros(len(V), np.float32)
        _C.bake_ao(len(V), _f(V), _f(N), _i(vg), len(V), _f(V), len(T), _i(T), _i(tg), rays, ctypes.c_float(s.aod), ao.ctypes.data_as(ctypes.c_void_p))
        A = np.concatenate(A); A = np.concatenate([A, ao[T][..., None]], -1); nc = A.shape[-1]; W = s.tex
        buf = np.zeros((W * W, nc), np.float32); ids = np.zeros(W * W, np.int32); UV = np.concatenate(UV)
        _C.raster_uv(len(T), _f(UV), _f(A), nc, W, W, buf.ctypes.data_as(ctypes.c_void_p), ids.ctypes.data_as(ctypes.c_void_p))
        s.buf, s.ids, s.T, s.UVt, s.V, s.ao = buf, ids, T, UV, V, ao; return s
    def paint(s, seed=1):
        """Evaluate materials -> (rgba uint8, glow uint8)."""
        W = s.tex; col = np.zeros((W * W, 4)); glo = np.zeros((W * W, 4)); on = s.ids != 0; pid = np.round(s.buf[:, 11]).astype(int)
        for pi, (b, g, m) in enumerate(s.parts):
            k = np.nonzero(on & (pid == pi))[0]
            if not len(k): continue
            c = Ctx(); B = s.buf[k]; c.P, c.N, c.u, c.v, c.w, c.h, c.uid, c.ao, c.D = B[:, :3].astype(float), nrmz(B[:, 3:6]).astype(float), B[:, 6], B[:, 7], B[:, 8], B[:, 9], B[:, 10], np.clip(B[:, 12], 0, 1), s.D
            if hasattr(s, 'unit'): c.P = (c.P - s.org) / s.unit + s.org
            c.rng = np.random.default_rng(seed * 7919 + pi); r = m(c); r = r if isinstance(r, tuple) else (r, None); a = np.ones(len(k)) if len(r) < 3 else r[2]
            lo = getattr(m, 'ao', .42); sh = (lo + (1 - lo) * sst(.15, .92, c.ao)) * (.97 - .07 * c.N[:, 1]); gl = r[1]; q = np.clip(r[0], 0, 1.6) * sh[:, None]
            col[k, :3] = q; col[k, 3] = a
            if gl is not None: glo[k, :3] = np.clip(gl, 0, 1); glo[k, 3] = (glo[k, :3].max(1) > .02)
        for arr in (col,):                                              # bleed colour into the gutters
            im = arr.reshape(W, W, 4); m = on.reshape(W, W).copy()
            for _ in range(2):
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    n = np.roll(m, (dy, dx), (0, 1)) & ~m; im[n] = np.roll(im, (dy, dx), (0, 1))[n]; m |= n
        s.col = (np.clip(col, 0, 1) * 255).astype(np.uint8).reshape(W, W, 4); s.glo = (np.clip(glo, 0, 1) * 255).astype(np.uint8).reshape(W, W, 4); return s.col, s.glo
    @staticmethod
    def lit(g): u = getattr(g, 'up', 0); return nrmz(g.N + (0, -u, 0)) if u else g.N
    # ---- output
    def save_tex(s, name=None):
        for im, sf in ((s.col, ''), (s.glo, '_glow')):
            I = Image.fromarray(im, 'RGBA'); p = os.path.join(RES, 'textures/entity', (name or s.name) + sf + '.png')
            I.quantize(256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(p, optimize=True)
    def _quads(s, uv, names, gimg):
        per = {n: [] for n in names}
        for (b, g, m) in s.parts:
            o = np.array([uv[int(i)] for i in g.I]); C = (g.C * o[:, None, 2:] + o[:, None, :2]) / s.tex; lo = np.floor(C.min(1) * s.tex).astype(int); hi = np.ceil(C.max(1) * s.tex).astype(int) + 1
            gl = np.array([gimg[max(l[1], 0):h[1], max(l[0], 0):h[0]].any() for l, h in zip(lo, hi)]) if gimg.any() else np.zeros(len(g.Q), bool); per[b].append((g, C, gl))
        return per
    def save_mesh(s, low=None):
        """low = the same model built at reduced LOD (identical island order) for distant rendering."""
        names = list(s.B); gimg = s.glo[..., 3] > 0; os.makedirs(RES + '/meshes', exist_ok=True); sets = [(s, s._quads(s.uv, names, gimg))]; s.quads = []
        if low:
            i0, i1 = ([int(k) for k in dict.fromkeys(int(k) for _, g, _ in m.parts for k in np.unique(g.I))] for m in (s, low)); i0.sort(); i1.sort(); assert len(i0) == len(i1), (s.name, len(i0), len(i1))
            uv = {k1: (*s.uv[k0][:2], s.uv[k0][2] * ISL[k0][0] / ISL[k1][0], s.uv[k0][3] * ISL[k0][1] / ISL[k1][1]) for k0, k1 in zip(i0, i1)}; sets.append((low, low._quads(uv, names, gimg)))
        else: sets.append(sets[0])
        out = [b'NMS1', struct.pack('>H', len(names))]; cnt = [0, 0]
        for n in names:
            b = s.B[n]; par = b['parent']; R, _ = s.world(n); piv = b['pivot'] if par is None else s.world(par)[0].T @ (b['pivot'] - s.B[par]['pivot'])
            nm = n.encode(); out.append(struct.pack('>H', len(nm)) + nm + struct.pack('>h', names.index(par) if par else -1) + struct.pack('>6f', *piv, *b['rot'])); d = b['dyn'] or (); out.append(struct.pack('>B', len(d)) + struct.pack('>%df' % len(d), *d))
            for li, (mm, per) in enumerate(sets):
                vt, qs, gq = {}, [], []
                for g, C, gl in per[n]:
                    P = np.round(((g.V - b['pivot']) @ R) * 256).astype(int); Nn = np.round((s.lit(g) @ R) * 127).astype(int); U = np.round(np.clip(C, 0, 1) * 65535).astype(int); assert np.abs(P).max() < 32768, n
                    for qi in range(len(g.Q)): (gq if gl[qi] else qs).append([vt.setdefault((*P[i], *Nn[i], *U[qi, k]), len(vt)) for k, i in enumerate(g.Q[qi])])
                v = np.array(list(vt), int).reshape(-1, 8); out.append(struct.pack('>HHH', len(v), len(qs) + len(gq), len(qs))); assert len(v) < 32768; cnt[li] += len(qs) + len(gq)
                if len(v): out += [v[:, :3].astype('>i2').tobytes(), v[:, 3:6].astype('i1').tobytes(), v[:, 6:].astype('>u2').tobytes(), np.array(qs + gq, int).astype('>u2').tobytes()]
        open(os.path.join(RES, 'meshes', s.name + '.nmsh'), 'wb').write(b''.join(out)); s.quads = cnt; return cnt
    def shot(s, views=(30, 150), pose=None, hide=(), W=420, H=620, zoom=1.0, focus=None, col=None, glo=None, pitch=8):
        """Offline render (list of yaw angles) -> PIL image. focus = (x,y,z) centre."""
        col = s.col if col is None else col; glo = s.glo if glo is None else glo; ims = []; P, Nn, U = [], [], []; hid = set(hide)
        for n in s.B:
            if s.B[n]['parent'] in hid: hid.add(n)
        ti = 0; mats = {n: (s.world(n), s.world(n, pose)) for n in s.B}
        for (b, g, m), (q, k) in zip(s.parts, s.tri):
            c = k.sum(); t = np.concatenate([q[:, [0, 1, 2]], q[:, [0, 2, 3]]])[k]; uv = s.UVt[ti:ti + c]; ti += c
            if b in hid: continue
            (R0, t0), (R1, t1) = mats[b]; X = (g.V - t0) @ R0 @ R1.T + t1; P.append(X[t]); Nn.append((s.lit(g) @ R0 @ R1.T)[t]); U.append(uv / s.tex)
        P, Nn, U = np.concatenate(P), np.concatenate(Nn), np.concatenate(U); lo, hi = P.reshape(-1, 3).min(0), P.reshape(-1, 3).max(0); cen = (lo + hi) / 2 if focus is None else np.array(focus)
        span = max(hi[1] - lo[1], np.hypot(hi[0] - lo[0], hi[2] - lo[2]) * H / W * .92) if zoom else 1; ss = 2; k = H * ss / (span * 1.08) * zoom
        for yaw in views:
            a = math.radians(yaw); R = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); e = math.radians(pitch); R = np.array([[1, 0, 0], [0, math.cos(e), math.sin(e)], [0, -math.sin(e), math.cos(e)]]) @ R
            Q = (P - cen) @ R.T; nw = Nn * (1, -1, -1); c = np.zeros((len(P), 3, 8), np.float32); c[..., 0] = Q[..., 0] * k + W * ss / 2; c[..., 1] = Q[..., 1] * k + H * ss / 2; c[..., 2] = Q[..., 2]; c[..., 3:5] = U; c[..., 5:] = nw @ np.eye(3)
            img = np.zeros((H * ss, W * ss, 3), np.uint8); img[:] = (112, 118, 128); z = np.full(W * H * ss * ss, 1e9, np.float32)
            _C.render(len(P), _f(c), s.tex, s.tex, col.ctypes.data_as(ctypes.c_void_p), glo.ctypes.data_as(ctypes.c_void_p), W * ss, H * ss, z.ctypes.data_as(ctypes.c_void_p), img.ctypes.data_as(ctypes.c_void_p))
            ims.append(Image.fromarray(img).resize((W, H), Image.LANCZOS))
        S = Image.new('RGB', (W * len(ims), H)); [S.paste(i, (j * W, 0)) for j, i in enumerate(ims)]; return S

def build(fn, name=None, skins=None, low=.5, variants=()):
    """Run fn() at full and reduced resolution, bake once, write mesh + texture(s). skins = {suffix: callable(model)} recolours in place;
    variants = [(texture name, fn kwargs, heat)] = same geometry rebuilt with other colours (heat > 0 adds glowing overload cracks)."""
    LOD[0] = 1.0; m = fn(); LOD[0] = low; lo = fn(); LOD[0] = 1.0; m.bake(); g = 0
    if skins:
        for sf, f in skins.items(): f(m); m.paint(); m.save_tex(m.name + sf); g = np.maximum(g, m.glo)
    else: m.paint(); m.save_tex(); g = m.glo
    for tn, kw, *heat in variants:
        v = fn(**kw); v.bake(); v.paint()
        if heat and heat[0]: heatmap(v, heat[0])
        v.save_tex(tn); g = np.maximum(g, v.glo); m.vars = getattr(m, 'vars', []) + [v]
    keep = m.glo; m.glo = g; m.save_mesh(lo); m.glo = keep; print(f'{m.name:28s} quads {m.quads} dens {m.D:.1f} tex {m.tex} bones {len(m.B)}' + ''.join(' +' + v[0] for v in variants), flush=True); return m
def heatmap(m, k=1.0, hot=(1.0, .28, .06)):
    """Glowing cracks + charred skin for overloaded / burning units."""
    W = m.tex; on = m.ids != 0; P = m.buf[on][:, :3].astype(float); q = np.abs(fbm(P * (.45, .33, .45) + 3.3, 9, 3) - .5); c = (1 - sst(.012, .035, q)) * sst(.35, .6, fbm(P * .3, 5, 2)) * k; h = np.clip(sst(.09, 0, q) * .45 * k * sst(.35, .6, fbm(P * .3, 5, 2)), 0, 1)
    col = m.col.reshape(-1, 4); glo = m.glo.reshape(-1, 4); r = col[on, :3] / 255.; r = mix(r, np.array(hot), np.clip(c + h * .6, 0, 1)); col[on, :3] = np.clip(r, 0, 1) * 255
    g = np.maximum(glo[on, :3] / 255., np.array(hot) * np.clip(c + h * .5, 0, 1)[:, None]); glo[on, :3] = np.clip(g, 0, 1) * 255; glo[on, 3] = np.where(g.max(1) > .03, 255, 0)
