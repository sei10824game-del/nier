"""Parametric humanoid: skeleton with elbows/knees/chest, faces, hair, clothes, weapons."""
from mats import *
from kit import _isl

class Body:
    """Proportions (px, absolute). Female adult by default; crown -8, ground 24."""
    def __init__(s, male=False, child=False, broad=1.0, h=1.0):
        s.male, s.child = male, child; m = male
        s.chin, s.hipy, s.hipx = -3.05, 8.2, 1.3 if not m else 1.35
        s.shy, s.shx = -.6, (2.75 if not m else 3.35 * broad); s.elb, s.wri = 4.3, 8.3; s.knee, s.ank = 15.4, 21.9; s.waist = 4.0
        s.tor = [(-1.5, .95, .85, .9), (-.95, 2.35, .95, 1.05), (-.1, 2.65, 1.3, 1.25), (1.1, 2.25, 1.45, 1.2), (2.5, 1.88, 1.22, 1.08), (4.0, 1.58, 1.02, .98), (5.5, 1.95, 1.15, 1.25), (6.9, 2.4, 1.3, 1.6), (8.1, 2.5, 1.3, 1.65), (9.1, 1.7, 1.0, 1.2)] if not m else \
                [(-1.6, 1.1, 1.0, 1.05), (-1.05, 2.85 * broad, 1.15, 1.2), (-.2, 3.3 * broad, 1.55, 1.5), (1.2, 2.95 * broad, 1.7, 1.45), (2.8, 2.5 * broad, 1.5, 1.3), (4.4, 2.15, 1.3, 1.2), (5.9, 2.2, 1.3, 1.35), (7.2, 2.35, 1.35, 1.55), (8.3, 2.35, 1.3, 1.5), (9.2, 1.7, 1.0, 1.1)]
        s.arm = (.78, .62, .58, .4) if not m else (1.0 * broad, .8 * broad, .74 * broad, .52)
        s.leg = (1.32, .8, .9, .48) if not m else (1.32, .9, .96, .58)
        if child: s.leg = (1.1, .72, .74, .46); s.arm = (.66, .54, .5, .38)

    def at(s, y):
        """Body radii (x, front, back) at height y."""
        T = np.array(s.tor); return tuple(np.interp(y, T[:, 0], T[:, i]) for i in (1, 2, 3))

class Human(Model):
    def __init__(s, name, body=None, style="ally", tex=1024, root=None):
        super().__init__(name, tex); b = s.b = body or Body(); s.style = style
        if style == 'ally': s.bone('body', None, (0, b.hipy, 0)); par = 'body'
        else: par = None
        s.par = par; s.bone('torso', par, (0, b.hipy, 0)); s.bone('chest', 'torso', (0, b.waist, 0)); s.bone('head', 'chest', (0, -2.2, .1))
        for sd, x in (('right', -1), ('left', 1)):
            s.bone(sd + 'Arm', 'chest', (x * b.shx, b.shy, 0)); s.bone(sd + 'Forearm', sd + 'Arm', (x * b.shx, b.elb, 0)); s.bone(sd + 'Leg', par, (x * b.hipx, b.hipy, 0)); s.bone(sd + 'Shin', sd + 'Leg', (x * b.hipx, b.knee, 0)); s.bone(sd + 'Foot', sd + 'Shin', (x * b.hipx, b.ank, .1))
    def pair(s, bone, g, mat):
        """Add right-side geometry to right<bone> and its mirror (shared texture) to left<bone>."""
        s.add('right' + bone, g, mat); s.add('left' + bone, g.mir(), mat)
    # ---- body
    def head(s, face=None, skinc=0xf2d8c6, ears=True, neck=True, dens=2.3, jaw=1.0, nose=1.0):
        S = [(-7.95, .25, .25, .3), (-7.6, 1.1, 1.15, 1.35), (-6.9, 1.68, 1.72, 2.0), (-6.0, 1.92, 1.95, 2.2), (-5.2, 1.93, 1.97, 2.1), (-4.5, 1.78 * jaw, 1.92, 1.75), (-3.85, 1.42 * jaw, 1.8, 1.15), (-3.35, .92 * jaw, 1.62, .55), (-3.02, .4 * jaw, 1.25, -.2)]
        if s.b.child: S = [(y, x * 1.03 if y > -5 else x, f, b) for y, x, f, b in S]
        g = loft([(0, y, 0, x, f, max(b, .05)) for y, x, f, b in S], 20, 2, (.05, .12), dens=dens)
        def dent(V):                                                    # eye sockets + cheek planes + nose bridge
            x, y, z = V.T; fr = z < -.6; V[:, 2] += fr * (.10 * np.exp(-((np.abs(x) - .85) / .5) ** 2 - ((y + 5.2) / .38) ** 2) - .06 * np.exp(-(x / .35) ** 2 - ((y + 3.95) / .3) ** 2)); return V
        s.add('head', g.map(dent), face or skin(skinc)); 
        if nose: s.add('head', loft([(0, -4.95, -1.86, .08, .05), (0, -4.62, -1.98, .13, .13), (0, -4.46, -1.97, .17, .17), (0, -4.36, -1.84, .12, .08)], 6, 1, (.02, .05)), skin(skinc, .3))
        if ears: s.pair_('head', ball((-1.93, -4.95, .35), (.16, .5, .32), 8, 6), skin(skinc))
        if neck: s.add('chest', loft([(0, -3.9, .25, .74, .72), (0, -2.6, .3, .72, .74), (0, -1.5, .25, .92, .85)] if not s.b.male else [(0, -3.9, .25, .95, .9), (0, -2.6, .3, .98, .98), (0, -1.4, .25, 1.3, 1.1)], 12, 3), skin(skinc))
    def pair_(s, bone, g, mat): s.add(bone, g, mat); s.add(bone, g.mir(), mat)
    def torso(s, mat, bust=None, lower=None, k=1.0, n=20):
        """Chest part above the waist (chest bone) and pelvis below (torso bone) with overlap."""
        T = s.b.tor; w = s.b.waist; up = [q for q in T if q[0] <= w + 1.6]; lo = [q for q in T if q[0] >= w - 1.3]; f = lambda L: [(0, y, .05, x * k, a * k, b * k) for y, x, a, b in L]
        s.add('chest', loft(f(up), n, 2, (.15, 0)), mat); s.add('torso', loft([(q[0], q[1], q[2], q[3] * 1.0, q[4], q[5]) for q in f(lo)], n, 2, (0, .5)).scl(.985, 1, .985), lower or mat)
        if bust: s.pair_('chest', ball((-.98, .95, -.92), (1.0 * bust, .98 * bust, .95 * bust), 12, 7), mat)
    def arm(s, up, fore, hand, k=1.0, handk=1.0, n=10, both=True, sides=('right', 'left')):
        b = s.b; x = -b.shx; a0, a1, a2, a3 = (q * k for q in b.arm); e, w = b.elb, b.wri
        U = loft([(x + .1, b.shy - .3, 0, a0 * .9, a0 * .95), (x, b.shy + .5, 0, a0 * 1.03, a0 * 1.08), (x, b.shy + 2.2, 0, a0 * .93, a0 * .98), (x, e - .8, 0, a1, a1), (x, e, 0, a1, a1)], n, 2, (a0 * .6, a1 * .8))
        F = loft([(x, e, 0, a1 * .97, a1 * .97), (x, e + 1.2, 0, a2 * 1.12, a2 * 1.1), (x, w - 1.0, 0, a3 * 1.15, a3 * 1.1), (x, w, 0, a3, a3 * .95)], n, 2, (a1 * .8, .1)); Hn = s.hand(x, w, handk * (1.12 if b.male else 1))
        for sd in sides:
            f = lambda g, m: g if sd == 'right' else g.mir().own() if isinstance(m, dict) else g.mir(); pick = lambda m: m[sd] if isinstance(m, dict) else m
            s.add(sd + 'Arm', f(U, up), pick(up)); s.add(sd + 'Forearm', f(F, fore), pick(fore)); s.add(sd + 'Forearm', f(Hn, hand), pick(hand))
    @staticmethod
    def hand(x, w, k=1.0):
        """Loosely closed fist with a thumb; the grip axis is front-back."""
        P = loft([(x, w - .1, 0, .34 * k, .42 * k), (x, w + .55 * k, -.03, .38 * k, .62 * k), (x, w + 1.1 * k, -.05, .36 * k, .64 * k)], 9, 2, (.05, .2)); g = P
        for i, z in enumerate((-.46, -.16, .14, .42)):
            z *= k; L = (1.0, 1.1, 1.05, .85)[i]; g = g + tube([(x + .02, w + 1.05 * k, z), (x - .02 * k, w + (1.05 + .5 * L) * k, z * .95), (x + .28 * k, w + (1.05 + .82 * L) * k, z * .9), (x + .5 * k, w + (1.0 + .62 * L) * k, z * .88)], [.17 * k, .165 * k, .15 * k, .12 * k], 5, 1)
        return g + tube([(x + .1, w + .35 * k, -.5 * k), (x + .2 * k, w + .85 * k, -.78 * k), (x + .33 * k, w + 1.3 * k, -.68 * k)], [.19 * k, .18 * k, .13 * k], 5, 2)
    def leg(s, thigh, shin, foot, heel=0.0, k=1.0, n=12, sides=('right', 'left'), bare=False):
        b = s.b; x = -b.hipx; t0, t1, t2, t3 = (q * k for q in b.leg); kn, an = b.knee, b.ank; h = heel; an2 = an - h * .35
        T = loft([(x - .1, b.hipy - .6, .05, t0 * .9, t0 * .92, t0 * 1.1), (x - .05, b.hipy + 1.0, 0, t0 * 1.02, t0 * 1.02, t0 * 1.1), (x, b.hipy + 3.4, 0, t0 * .9, t0 * .95), (x, kn - 1.2, 0, t1 * 1.05, t1 * 1.05), (x, kn, 0, t1, t1 * 1.04)], n, 2, (.5, t1 * .8))
        S = loft([(x, kn, 0, t1 * .97, t1 * 1.02), (x, kn + 1.9, .15, t2 * .98, t2 * .88, t2 * 1.05), (x, kn + 3.6, .1, t2 * .78, t2 * .74, t2 * .85), (x, an - .9, 0, t3 * 1.02, t3 * 1.04), (x, an, 0, t3, t3 * 1.05)], n, 2, (t1 * .8, .2))
        F = s.foot(x, an, h, bare)
        for sd in sides:
            f = lambda g, m: g if sd == 'right' else g.mir().own() if isinstance(m, dict) else g.mir(); pick = lambda m: m[sd] if isinstance(m, dict) else m
            s.add(sd + 'Leg', f(T, thigh), pick(thigh)); s.add(sd + 'Shin', f(S, shin), pick(shin)); s.add(sd + 'Foot', f(F, foot), pick(foot))
    @staticmethod
    def foot(x, an, h=0.0, bare=False, w=1.0, L=1.0):
        """Shoe along -z; h = heel height."""
        g0 = 24; sole = .22; y1 = g0 - sole
        up = loft([(x, an - .3, .1, .52 * w, .55), (x, an + .5, -.05, .56 * w, .68, .62), (x, y1 - .55 - h * .62, -.5, .6 * w, .75)], 10, 2, (.1, .1))
        top = loft([(x, y1 - h - .05, .62, .38 * w, .42), (x, y1 - .3 - h * .75, .1, .52 * w, .5), (x, y1 - .28 - h * .3, -.9 * L, .62 * w, .42), (x, y1 - .22, -1.75 * L, .68 * w, .3), (x, y1 - .12, -2.55 * L, .45 * w, .2)], 9, 2, (.35, .25), ref=(0, 1, 0))
        so = loft([(x, 23.86, -.75 * L, .5 * w, .13), (x, 23.87, -1.8 * L, .68 * w, .13), (x, 23.88, -2.65 * L, .4 * w, .11)], 8, 2, (.3, .2), ref=(0, 1, 0)); g = up + top + so
        if h > .3: g = g + loft([(x, y1 - h + .1, .55, .36, .4), (x, y1 - h * .5, .72, .2, .2), (x, 23.98, .78, .16, .18)], 7, 2, (.1, 0))
        elif not bare: g = g + box((x, 23.8, .35), (1.05 * w, .4, 1.1), .1)
        return g
    # ---- clothing that follows the body: off = distance outside the skin
    def shell(s, bone, rows, mat, n=20, arc=None, sub=2, cap=(0, 0), wave=None, lining=None, z=.05):
        """Torso garment from rows (y, off) or (y, off_x, off_front, off_back)."""
        S = []
        for y, *o in rows: x, f, b = s.b.at(y); o = o * 3 if len(o) == 1 else o; S.append((0, y, z, x + o[0], f + o[1], b + o[2]))
        g = loft(S, n, sub, cap, arc=arc, wave=wave); s.add(bone, g, mat)
        if lining: s.add(bone, flip(loft([(q[0], q[1], q[2], q[3] - .1, q[4] - .1, q[5] - .1) for q in S], n, sub, arc=arc, wave=wave)), lining)
        return S
    def belt(s, bone, y, h, off, mat, buckle=None, tilt=0, n=20):
        g = loft([(0, *[(y + dy, .05)][0], *(q + o for q in s.b.at(y))) for dy, o in ((-h / 2, off - .1), (-h / 2, off), (h / 2, off), (h / 2, off - .1))], n, 1); g = g.rot(0, 0, tilt, about=(0, y, 0)); s.add(bone, g, mat)
        if buckle: f = s.b.at(y)[1]; s.add(bone, box((0, y, -f - off + .02), (h * 1.5, h * 1.35, .28), .08).rot(0, 0, tilt, about=(0, y, 0)), buckle)
    def sl(s, part, rows, mat, n=12, sub=2, cap=(0, 0), wave=None, dx=0, sides=('right', 'left'), dz=0):
        """Sleeve/glove ring stack around the arm: rows (y, r) or (y, rx, rz)."""
        g = loft([(-s.b.shx + dx * (1 if i < 1 else .3), r[0], dz, r[1], r[-1]) for i, r in enumerate(rows)], n, sub, cap, wave=wave); mat = mat if isinstance(mat, dict) else {'right': mat, 'left': mat}
        if 'right' in sides: s.add('right' + part, g, mat['right'])
        if 'left' in sides: s.add('left' + part, g.mir() if mat['left'] is mat['right'] else g.mir().own(), mat['left'])
    def lg(s, part, rows, mat, n=14, sub=2, cap=(0, 0), wave=None, sides=('right', 'left'), dx=0, dz=0):
        """Trouser/boot ring stack around the leg: rows (y, r) or (y, rx, rfront[, rback])."""
        g = loft([(-s.b.hipx + dx, r[0], dz, *(r[1:] if len(r) > 2 else (r[1], r[1]))) for r in rows], n, sub, cap, wave=wave); mat = mat if isinstance(mat, dict) else {'right': mat, 'left': mat}
        if 'right' in sides: s.add('right' + part, g, mat['right'])
        if 'left' in sides: s.add('left' + part, g.mir() if mat['left'] is mat['right'] else g.mir().own(), mat['left'])
    def trousers(s, mat, k=1.18, end=21.0, flare=1.0, n=14, boot=None, wave=None):
        """Loose trousers: thigh + shin tubes with overlap at the knee."""
        t0, t1, t2, t3 = s.b.leg; kn = s.b.knee; h = s.b.hipy
        s.lg('Leg', [(h - .5, t0 * 1.02 * k, t0 * k, t0 * 1.15 * k), (h + 1.3, t0 * 1.08 * k, t0 * 1.08 * k, t0 * 1.12 * k), (h + 4, t0 * .95 * k), (kn - .8, t1 * 1.14 * k), (kn + .35, t1 * 1.1 * k)], mat, n, 2, (.4, .4), wave)
        e = min(end, 23.2); s.lg('Shin', [(kn - .35, t1 * 1.05 * k), (kn + 1.6, t2 * 1.05 * k), (e - 1.5, t2 * .92 * k * flare), (e, t2 * .9 * k * flare)], mat, n, 2, (.5, 0), wave)
    def sleeves(s, mat, k=1.15, puff=1.0, cuff=1.0, end=None, n=12, cap=.6, sides=('right', 'left')):
        """Loose jacket sleeves over both arm parts."""
        a0, a1, a2, a3 = s.b.arm; e, w = s.b.elb, end or s.b.wri - .1; y = s.b.shy
        s.sl('Arm', [(y - .45, a0 * .8 * k), (y + .3, a0 * 1.12 * k * puff), (y + 1.7, a0 * 1.08 * k * puff), (e - .8, a1 * 1.14 * k), (e + .35, a1 * 1.08 * k)], mat, n, 2, (cap, .3), dx=.12, sides=sides)
        s.sl('Forearm', [(e - .3, a1 * 1.05 * k), (e + 1.2, a2 * 1.18 * k), (w - .8, a3 * 1.32 * k * cuff), (w, a3 * 1.35 * k * cuff)], mat, n, 2, (.4, 0), sides=sides)
    def boots(s, mat, top=17.5, k=1.12, fold=0, sole=None, straps=None, strapm=None, sides=('right', 'left')):
        """Boot shafts + feet; fold = turned-down cuff height."""
        t2, t3 = s.b.leg[2], s.b.leg[3]; an = s.b.ank; q = lambda y: np.interp(y, (s.b.knee, 17.3, 19.4, 21.4), (s.b.leg[1], t2, t2 * .8, t3 * 1.1)); ys = [y for y in (top, 17.6, 19.4, 21.2, 22.2) if y >= top]
        s.lg('Shin', [(y, q(y) * k + .06, q(y) * k + .06, q(y) * k * 1.06 + .06) for y in ys], mat, 13, 2, (0, .1), sides=sides)
        if fold: s.lg('Shin', [(top + .12, q(top) * k), (top - .05, q(top) * k + .22), (top + fold * .5, q(top) * k + .32), (top + fold, q(top + fold) * k + .3), (top + fold, q(top + fold) * k + .1)], mat, 13, 1, sides=sides)
        g = s.foot(-s.b.hipx, an, 0, w=1.16 * k, L=1.04)
        for sd in sides: s.add(sd + 'Foot', g if sd == 'right' else g.mir(), mat)
        for y in straps or (): s.lg('Shin', [(y - .22, q(y) * k + .1), (y - .2, q(y) * k + .2), (y + .2, q(y) * k + .2), (y + .22, q(y) * k + .1)], strapm or mat, 13, 1, sides=sides)
        if straps:
            for y in straps:
                for sd in sides: g = box((-s.b.hipx - q(y) * k - .16, y, -.25), (.2, .62, .62), .07); s.add(sd + 'Shin', g if sd == 'right' else g.mir(), metal(0xb8b0a0))
    def collar(s, mat, rows, arc=None, n=16, bone='chest', lining=None):
        """Standing/open collar around the neck: rows (y, rx, rfront, rback)."""
        S = [(0, r[0], .2, *r[1:]) for r in rows]; s.add(bone, loft(S, n, 2, arc=arc), mat)
        if lining: s.add(bone, flip(loft([(q[0], q[1], q[2], *(r - .09 for r in q[3:])) for q in S], n, 2, arc=arc)), lining)
    # ---- weapons (built along -z from the grip; sword_y turns them to hang along +y)
    @staticmethod
    def grip(L=2.6, r=.17): return tube([(0, 0, -L * .45), (0, 0, L * .55)], r, 7, 1)

def face(skinc=0xf2d8c6, eye=0x6a86a8, brow=0xb8b0a8, lash=0x2a2026, lip=0xc98a84, mole=False, blush=.35, ey=-5.18, ew=.52, eh=.34, mood=0.0, closed=False, liner=0, extra=None, ex=.84):
    """Anime face painted by rest position. mood: + stern / - soft brows."""
    sk = skin(skinc, .1); I, B, L, M = rgb(eye), rgb(brow), rgb(lash), rgb(lip); S = rgb(skinc)
    def f(c):
        r = sk(c); x, y = c.P[:, 0], c.P[:, 1]; fr = c.N[:, 2] < -.05; X = (np.abs(x) - ex) / ew; Y = (y - ey) / eh; q = np.maximum(1 - X * X, 0)
        r = mix(r, S * (1.02, .78, .74), blush * fr * np.exp(-((np.abs(x) - 1.1) / .45) ** 2 - ((y + 4.55) / .28) ** 2)); r = mix(r, S * (.8, .62, .6), .5 * fr * np.exp(-(X / 1.15) ** 2 - ((Y + 1.1) / .55) ** 2))
        up = -1.0 * q ** .55 + .12 * X; lo = .72 * q ** .75 + .10 * X; inn = fr * (np.abs(X) < 1)
        if not closed:
            m = inn * (Y > up) * (Y < lo); r = mix(r, (.96, .95, .96), m); r = mix(r, (.62, .60, .68), m * .6 * sst(.55, -.05, Y - up))
            d = np.hypot((X + .04) * ew, (Y + .10) * eh) / (eh * .86); im = m * sst(1.03, .93, d); r = mix(r, I * .32, im); r = mix(r, mix(I * .62, mix(I, (1, 1, 1), .35), sst(-.6, .75, Y)), im * sst(.93, .8, d)); r = mix(r, (.04, .03, .05), im * sst(.42, .34, d))
            r = mix(r, (1, 1, 1), im * sst(.27, .2, np.hypot((X + .28 * np.sign(x)) * ew, (Y + .48) * eh) / eh)); r = mix(r, (1, 1, 1), im * .5 * sst(.16, .1, np.hypot((X - .3 * np.sign(x)) * ew, (Y - .4) * eh) / eh))
            wing = fr * (X > .86) * (X < 1.3) * sst(.24 - .1 * X, .1 - .04 * X, np.abs(Y - (-.33 - .55 * (X - .88)))); r = mix(r, L, wing * .9); r = mix(r, L, fr * (X > -1.0) * (X < .93) * sst(.30, .2, np.abs(Y - (up - .08)))); r = mix(r, L * .8 + S * .2, .55 * fr * (np.abs(X) < .92) * line(Y - lo - .04, .13))
        else: r = mix(r, L, fr * (np.abs(X) < 1.05) * line(Y - .3 * q ** .6 - .05, .2))
        by = -2.15 + .35 * X * X - mood * .55 * X; r = mix(r, B * .75, .9 * fr * (X > -1.1) * (X < 1.25) * sst(.24, .13, np.abs(Y - by) * (1 + .35 * np.maximum(X, 0))))
        r = mix(r, S * (.72, .52, .5), .55 * fr * np.exp(-(x / .17) ** 2 - ((y + 4.33) / .07) ** 2)); w = .42; mx = np.clip(1 - (x / w) ** 2, 0, 1); my = -3.92 - .05 * mood * (x / w) ** 2
        r = mix(r, M, .55 * fr * (np.abs(x) < w * .8) * sst(.17, .05, np.abs(y - my - .06) / (.35 + mx))); r = mix(r, M * (.5, .4, .42), .85 * fr * (np.abs(x) < w) * line(y - my, .055)); r = mix(r, (1, .93, .92), .35 * fr * np.exp(-(x / .14) ** 2 - ((y - my - .13) / .04) ** 2))
        if mole: r = mix(r, (.25, .16, .15), fr * sst(.075, .05, np.hypot(x - mole[0], y - mole[1])))
        return extra(c, r) if extra else r
    f.ao = .72; f.up = .7; return f

# ---------------------------------------------------------------- hair
SC, SR = np.array((0, -5.55, .12)), np.array((2.02, 2.52, 2.32))
def scalp(az, el, k=1.0):
    """Point on the skull ellipsoid; az 0 = front, 90 = left; el 90 = crown."""
    a, e = math.radians(az), math.radians(el); return SC + SR * k * np.array((math.sin(a) * math.cos(e), -math.sin(e), -math.cos(a) * math.cos(e)))
def strand(az, L, w=.6, el0=62, el1=0, flare=.1, curl=0.0, k=1.06, t=None, side=0.0, wavy=0.0, daz=0.0, n=5, sub=2, az0=None, back=0.0, ph=0.0, tipk=1.0):
    """Hair lock that follows the skull from el0 to el1 and then hangs L px (flare = outward per px, curl = outward kick at the tip)."""
    a0 = az if az0 is None else az0; pts = [scalp(a0 + (az - a0) * q, el0 + (el1 - el0) * q, k * (1 + .015 * i)) for i, q in enumerate((0, .4, .75, 1))]; p = pts[-1]; a = math.radians(az + daz); o = np.array((math.sin(a), 0, -math.cos(a))); sd = np.array((math.cos(a), 0, math.sin(a)))
    m = max(2, int(L / 1.6)); 
    for i in range(1, m + 1):
        q = i / m; s = L * q; pts.append(p + np.array((0, s, 0)) + o * (flare * s + curl * q ** 3) + sd * (side * s + wavy * math.sin(q * 6.3 * max(1, L / 7) + ph)) + np.array((0, 0, back * s)))
    return lock(pts, w, t, n, sub, ref=-o if abs(o[2]) > .3 else (-o[0], 0, .2), prof=(lambda s_: np.where(s_ < .2, .35 + .65 * s_ / .2, np.maximum(1 - np.maximum((s_ - .5) / .5, 0) ** (2 * tipk), .04))))
def cap(k=1.045, y1=-4.2, front=-6.75):
    """Skull-hugging hair shell: full above the hairline, open around the face below it."""
    top = loft([(0, y, .1, x * k, f * k, b * k) for y, x, f, b in ((-8.02, .3, .3, .35), (-7.65, 1.15, 1.2, 1.4), (-6.95, 1.72, 1.78, 2.05), (front, 1.8, 1.84, 2.1))], 16, 1, (.05, 0))
    bk = loft([(0, y, .1, x * k, f * k, b * k) for y, x, f, b in ((front, 1.8, 1.84, 2.1), (-6.0, 1.95, 1.98, 2.24), (-5.2, 1.95, 2.0, 2.15), (y1, 1.72, 1.9, 1.75))], 12, 2, arc=(72, 288)); return top + bk

# ---------------------------------------------------------------- shared props / clothes
SK = lambda az, leg=1.0, lim=1.0: (.16, .74, 1.0, lim, leg, az)       # skirt panel physics: stiffness, damping, inertia, limit, leg push, azimuth
HR = lambda az=180, k=.12, lim=.9: (k, .80, 1.0, lim, 0.0, az)          # hair / ribbon physics
def flip(g): g = g.copy(); g.N = -g.N; return g
def panel(secs, a0, a1, n=5, sub=2, wave=None, th=.1):
    """Skirt/coat panel between azimuths a0..a1 -> (outer, inner) layers."""
    o = loft(secs, n, sub, arc=(a0, a1), wave=wave); i = loft([(q[0], q[1], q[2], *(r - th for r in q[3:])) for q in secs], n, sub, arc=(a0, a1), wave=wave); return o, flip(i)
def add_panels(m, parent, secs, cuts, mat, lining, prefix='sk', wave=None, over=8, pivot_y=None, dyn=SK, names=None, n=5, hems=None):
    """Split a flared skirt into independently swinging panels at the azimuth cuts."""
    y0 = secs[0][1] if pivot_y is None else pivot_y; rx, rz = secs[0][3], secs[0][4]
    for i, (a0, a1) in enumerate(cuts):
        az = (a0 + a1) / 2; a = math.radians(az); nm = names[i] if names else f'{prefix}{i}'; par = parent[i] if isinstance(parent, (list, tuple)) else parent
        m.bone(nm, par, (math.sin(a) * rx, y0, -math.cos(a) * rz), dyn=dyn(az) if dyn else None); k = 1 + .02 * (i % 2)
        sc = [(q[0], q[1] + (hems[i] * j / (len(secs) - 1) if hems else 0), q[2], *(r * k for r in q[3:])) for j, q in enumerate(secs)]
        o, inn = panel(sc, a0 - over / 2, a1 + over / 2, n, wave=wave); m.add(nm, o, mat); m.add(nm, inn, lining or mat)

def katana(L=15, w=.52, t=.13, blade_c=0xe6e8ee, edge=0xffffff, hilt=0x22222a, guard=0xc8a860, wrap=0xe8e2d4, gl=3.4, curve=.0, back=None):
    """Slim single-edged sword; returns [(geo, mat)] along -z from the grip."""
    st = [(-.9, -w * .7, w * .7, t * 1.1), (-1.2, -w * .8, w * .8, t)] + [(-1.2 - L * q, -w * .8 + curve * L * q * q, w * .85 + curve * L * q * q, t * (1 - .25 * q)) for q in (.3, .6, .85)] + [(-1.2 - L * .95, -w * .5 + curve * L * .9, w * .8 + curve * L * .9, t * .6), (-1.2 - L, w * .55 + curve * L, w * .75 + curve * L, .02)]
    bm = deco(metal(blade_c, .4, .06, .08, .8, edge=.12), lambda c, r: mix(mix(r, rgb(edge), sst(.62, .72, c.v / c.h)), rgb(back if back is not None else blade_c) * .55, line(c.v / c.h - .46, .035)))
    gr = deco(leather(hilt, .4), lambda c, r: mix(r, rgb(wrap), sst(.12, .06, np.abs(((c.v * 1.6 + c.u * .9) % 1) - .5)) * .9))
    return [(blade(st, 1.5), bm), (box((0, 0, -.85), (.34, 1.7, .34), .1), metal(guard)), (loft([(0, 0, -.7, .2, .26), (0, 0, gl - .9, .19, .24)], 8, 1, (.05, .1), ref=(0, 1, 0)), gr), (box((0, 0, gl - .8), (.42, .62, .4), .12), metal(guard))]
def greatsword(L=21, blade_c=0xe4e6ec, dark=0x2a2a32, hilt=0x1c1c22, trim=0xc8a860):
    """Virtuous-Treaty-like slab: broad pale blade with a dark fuller and stepped spine."""
    st = [(-1.6, -1.2, 1.2, .24), (-2.4, -1.75, 1.75, .3), (-8, -1.55, 1.7, .28), (-14, -1.5, 1.75, .26), (-L * .84, -1.55, 1.85, .22), (-L * .94, -.9, 1.85, .16), (-L, .9, 1.7, .03)]
    def fl(c, r):
        y = c.v / c.h; z = c.u / c.w; r = mix(r, rgb(dark), sst(.05, .02, np.abs(y - .34) - .06) * (z > .12) * (z < .93)); r = mix(r, rgb(trim), .9 * line(np.abs(y - .34) - .1, .018) * (z > .12) * (z < .93)); r = mix(r, (1, 1, 1), sst(.86, .95, y) * .9)
        q = np.abs(((z * 9) % 1) - .5); return mix(r, rgb(dark), .55 * line(y - .62 - .05 * np.sin(z * 40), .015) * (z > .4))
    gr = deco(leather(hilt, .4), lambda c, r: mix(r, rgb(0x55524e), .6 * sst(.1, .05, np.abs(((c.v * 1.3) % 1) - .5))))
    return [(blade(st, 1.2), deco(metal(blade_c, .5, .08, .1, .7, edge=.2), fl)), (box((0, 0, -1.4), (.6, 3.4, .9), .22), metal(dark, .8, edgec=0xb0b0b8)), (box((0, -1.55, -1.7), (.5, .7, 1.5), .15), metal(trim)), (box((0, 1.55, -1.7), (.5, .7, 1.5), .15), metal(trim)), (cyl((0, 0, 1.4), .24, 5, 8, .06, 'z'), gr), (cyl((0, 0, 4.1), .36, .6, 8, .12, 'z'), metal(trim))]
def spear(L=26, head=5.5, shaft=0x2a2a30, blade_c=0xdfe2e8, trim=0xc8a860):
    st = [(-L * .62, -.45, .45, .2), (-L * .62 - head * .25, -1.0, 1.0, .22), (-L * .62 - head * .6, -.6, .6, .16), (-L * .62 - head, 0, .02, .02)]
    return [(blade(st, 1.4), metal(blade_c, .5, .06, .1, .8)), (cyl((0, 0, L * .5 - L * .62), .2, L, 8, .06, 'z'), deco(metal(shaft, .4), band(.3, .33, trim, fr=True), band(.6, .63, trim, fr=True))), (cyl((0, 0, -L * .62 + .2), .42, 1.0, 8, .15, 'z'), metal(trim)), (cyl((0, 0, L * .38), .34, .8, 8, .15, 'z'), metal(trim))]
TR = lambda b, t: (*b, *t, 1.0)                                       # weapon trail marker: blade base / tip in bone space
def put(m, bone, parts, rot=(0, 0, 0), mv=(0, 0, 0), s=1.0):
    for g, mt in parts: m.add(bone, g.scl(s).rot(*rot).mv(*mv), mt, local=True)
def ring(r, w=.09, n=28, seg=5, gap=0): return loft([(r * math.cos(a), r * math.sin(a), 0, w, w) for a in np.linspace(gap, 2 * math.pi - gap, n + 1)], seg, 1, ref=(0, 0, 1))

def pod(m, parent, at, s=1.0, stone=0xb9b4a8, lamp=0xd9782c, dark=0x3a3630, names=('pod', 'podGun'), limbs=True):
    """Tactical support pod: chamfered stone case, lamp head on a stalk, clawed arms and legs folded underneath."""
    b, g = names; m.bone(b, parent, at); m.bone(g, b, (at[0], at[1] + 3.2 * s, at[2] - 1.4 * s)); A = lambda geo, mt, bn=b: m.add(bn, geo.scl(s).mv(*at), mt)
    case = deco(paintm(stone, .15, 0x8a7a66, chips=.25, grime=.5), lambda c, r: mix(r, rgb(stone) * .45, .7 * line(fbm(c.P * .8 + 31, 5, 3) - .5, .012)), seams((), (1.2, -1.2), a=.35)); mt = metal(dark, .7, edgec=0x9a8f80); br = metal(0x8a5a34, .6); lp = deco(paintm(lamp, .3, 0x5a2a10, chips=.35), lambda c, r: (r, .35 * r))
    A(box((0, -1.6, 0), (4.6, 6.4, 3.7), .75), case); A(cyl((0, -5.3, .2), .22, 1.4, 8), mt); A(cyl((0, -4.95, .2), .5, .35, 10), mt); A(cyl((0, -6.9, .2), .95, 2.0, 14, .15), lp); A(cyl((0, -7.95, .2), 1.02, .22, 14, .06), mt); A(cyl((0, -5.85, .2), 1.02, .22, 14, .06), mt)
    for x in (-.36, .36): A(ball((x, -7.0, -.72), (.15, .24, .1), 6, 4), glow(0xffe0a0) if False else flat(0x1a0c06))
    A(cyl((0, 2.1, 0), .95, 5.0, 14, .2, 'x'), deco(mt, seams((), (.7, 1.4, 3.6, 4.3), a=.8))); A(cyl((0, 2.1, 0), 1.15, 1.2, 14, .2, 'x'), br); A(ball((0, 2.5, -.75), (.75, .65, .6), 12, 8), paintm(stone, .2)); 
    if limbs:
        for sx in (-1, 1):
            q = lambda geo: geo if sx < 0 else geo.mir()
            A(q(tube([(-2.3, 2.2, -.5), (-2.9, 3.4, -.9), (-2.7, 4.6, -1.5)], [.24, .2, .18], 7, 2)), mt); A(q(ball((-2.9, 3.35, -.9), .36, 8, 6)), br)
            for k in (-1, 0, 1): A(q(tube([(-2.7 + .2 * k, 4.6, -1.5), (-2.7 + .5 * k, 5.2, -1.75), (-2.7 + .25 * k, 5.8, -1.7)], [.12, .11, .05], 5, 2)), mt)
            A(q(ball((-2.6, 2.4, .6), .62, 10, 7)), br); A(q(loft([(-2.6, 2.7, .7, .5, .5), (-2.5, 4.6, 1.7, .55, .55), (-2.4, 5.2, 2.0, .42, .42)], 10, 1, (.15, .1))), paintm(stone, .2)); A(q(tube([(-2.4, 5.1, 2.0), (-2.4, 6.6, 2.2)], .26, 7, 1)), mt)
            for k in (-1, 0, 1): A(q(tube([(-2.4 + .2 * k, 6.4, 2.2), (-2.4 + .7 * k, 7.0, 1.9 - .2 * abs(k)), (-2.4 + .6 * k, 7.9, 2.0)], [.16, .15, .06], 5, 2)), mt)
    A(cyl((0, 3.2, -2.3), .42, 1.9, 12, .1, 'z'), mt, g)
    for i in range(3): a = i * 2.094; A(cyl((.2 * math.cos(a), 3.2 + .2 * math.sin(a), -3.5), .11, 1.4, 6, .03, 'z'), metal(0x777068), g)
    A(cyl((0, 3.2, -3.3), .4, .22, 12, .05, 'z'), br, g)

def coat(m, secs, cuts, mat, lining, prefix='ct', parent='torso', **k): add_panels(m, parent, secs, cuts, mat, lining, prefix, **k)
def ally_weapon(m, name, parts, s=1.0, trail=None, rest=(-1.3, 0, 0), parent='rightForearm', side=-1, solo=True, mv=(0, 0, 0)):
    """Weapon bone chain weapon>name used by the ally clips (geometry hangs along +y from the grip)."""
    b = m.b
    if 'weapon' not in m.B: m.bone('weapon', 'rightForearm', (-b.shx, b.wri + .95, 0), tuple(math.degrees(r) for r in rest), solo=True)
    par = 'weapon' if parent == 'rightForearm' else parent
    m.bone(name, par, (side * b.shx, b.wri + .95, 0), (0, 0, 0) if par == 'weapon' else tuple(math.degrees(r) for r in rest), solo=True, dyn=TR(*trail) if trail else None); put(m, name, parts, (90, 0, 0), mv, s)
def lace(col, gold, y0, y1, fold=.3): return deco(cloth(col, fold, .5), filigree(gold, y0, y1, .7, 1.7, .11), hem(gold, .13, .85, .1))
def bandage(col=0xe8e0d0, f=2.2):
    b = rgb(col); base = cloth(col, .2, .3)
    return deco(base, lambda c, r: mix(r, b * .55, .7 * line(((c.v * f + .35 * np.sin(c.u * 1.3 + c.uid)) % 1) - .5, .14)))

def hairdo(m, hm, bangs=(), sides=(), back=(), tail=None, k=1.05, capy=-4.2, wavy=0.0, bone='hb', dyn=True, flare=.05, tipk=1.0, front=-6.75):
    """Whole hairstyle. bangs: (az, length, width, curl, root az); sides: (az, length, width, curl) mirrored; back: (az, length, width, curl) each on its own spring if longer than 4."""
    m.add('head', cap(k, capy, front), hm)
    for az, L, w, cu, a0 in bangs: m.add('head', strand(az, L, w, 60, 13, flare, cu, k + .045, az0=a0, t=.2, tipk=tipk), hm)
    for az, L, w, cu in sides:
        for sd in (1, -1): m.add('head', strand(az * sd, L, w, 66, 2, flare * .6, cu, k + .035, t=.26, wavy=wavy, ph=az, tipk=tipk), hm)
    for i, (az, L, w, cu) in enumerate(back):
        b = 'head'
        if dyn and L > 4: b = f'{bone}{i}'; m.bone(b, 'head', tuple(scalp(az, 4, k)), dyn=HR(az, .1, 1.0))
        m.add(b, strand(az, L, w, 66, 2, flare, cu, k + .02, t=.38, wavy=wavy, ph=i * 1.7, tipk=tipk), hm)
def braid(m, name, parent, pts, r, hm, tie=None, n=9, dyn=(.12, .8, 1.0, .9, 0, 180)):
    """Plaited rope along pts."""
    P = _path(pts, n * 2 + 1); m.bone(name, parent, tuple(P[0]), dyn=dyn)
    for i in range(n * 2 - 1):
        a, b = P[i], P[min(i + 2, len(P) - 1)]; k = r * (1 - .35 * i / (2 * n)); s = (-1) ** i; d = np.array((s * k * .55, 0, 0)); m.add(name, lock([a + d * 1.3 - (0, k * .3, 0), (a + b) / 2 + d * .9, b - d * .8 + (0, k * .2, 0)], k * 1.0, k * .75, 5, 1, prof=lambda s_: .45 + .55 * np.sin(np.pi * np.clip(s_ * .9 + .05, 0, 1))), hm)
    if tie is not None: m.add(name, ball(tuple(P[-1]), (r * .55, r * .5, r * .55), 7, 5), tie)
def _path(pts, n): 
    p = np.array(pts, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; t = np.linspace(0, s[-1], n); return np.stack([np.interp(t, s, p[:, i]) for i in range(3)], 1)
def tailhair(m, name, at, L, hm, n=7, w=.9, spread=26, az=180, drop=1.0, curl=1.2, parent='head', wavy=.3):
    """Ponytail: bundle of locks from a tie point."""
    m.bone(name, parent, at, dyn=HR(az, .08, 1.1)); a0 = math.radians(az); r = np.random.default_rng(len(name))
    for i in range(n):
        a = a0 + math.radians((i / max(1, n - 1) - .5) * 2 * spread); o = np.array((math.sin(a), 0, -math.cos(a))); l = L * (.8 + .25 * r.random()); p = np.array(at, float); q = [p, p + o * 1.1 + (0, -.35 * drop, 0), p + o * 2.0 + (0, l * .22, 0), p + o * (2.0 + .02 * l) + (0, l * .6, 0), p + o * (2.0 + curl * .8) + (0, l * .88, 0), p + o * (2.0 + curl * 1.6) + (0, l, 0)]
        q = [v + np.array((math.cos(a), 0, math.sin(a))) * wavy * math.sin(j * 1.9 + i) for j, v in enumerate(q)]; m.add(name, lock(q, w, w * .4, 6, 2, ref=(math.cos(a), 0, math.sin(a)) if False else (-o[0], 0, -o[2]), prof=lambda s_: np.where(s_ < .15, .4 + 4 * s_, np.maximum(1 - np.maximum((s_ - .5) / .5, 0) ** 1.6, .04))), hm)

def rifle(body=0x4a4a42, grip=0x5a4030, L=13, mag=True):
    mt = metal(body, .7, edgec=0xb0aca0); gr = leather(grip, .3, .5)
    p = [(box((0, -.25, -2.2), (.62, 1.0, 5.2), .14), mt), (cyl((0, -.35, -4.8 - (L - 6) / 2), .2, L - 5, 8, .05, 'z'), mt), (cyl((0, -.35, -L + .6), .32, 1.4, 8, .08, 'z'), metal(0x2a2a28)), (box((0, .15, 2.4), (.5, 1.3, 3.4), .2).rot(-8, 0, 0), gr), (box((0, .75, .1), (.42, 1.5, .7), .12).rot(18, 0, 0), gr), (box((0, -.1, -5.4), (.6, .8, 2.6), .18), gr), (cyl((0, -1.15, -1.7), .26, 2.8, 8, .06, 'z'), metal(0x2a2a2c)), (ball((0, -1.15, -3.15), (.2, .2, .06), 7, 4), glow(0x60c8ff)), (box((0, -.75, -1.7), (.2, .5, 1.6), .05), mt)]
    if mag: p.append((box((0, 1.1, -2.6), (.4, 1.7, .9), .1).rot(-14, 0, 0), metal(0x33332f)))
    return p
def cannon(L=17, body=0x33343a, acc=0xc89a4a, lamp=0x40e0d0):
    mt = metal(body, .6, edgec=0xa8a8b0); return [(cyl((0, -1.4, -2.5), 1.25, 9, 16, .3, 'z'), deco(mt, band(.2, .26, acc, fr=True), band(.74, .8, acc, fr=True))), (cyl((0, -1.4, -L * .58), .72, L * .6, 12, .1, 'z'), mt), (cyl((0, -1.4, -L * .86), 1.0, 1.6, 14, .2, 'z'), mt), (ball((0, -1.4, -L * .905), (.62, .62, .2), 10, 5), glow(lamp)), (cyl((0, -1.4, -.4), 1.33, .5, 16, .1, 'z'), glow(lamp, base=lamp)), (box((0, .1, 0), (.5, 1.5, .8), .14), mt), (box((0, .1, -5), (.5, 1.4, .8), .14), mt), (box((0, -2.9, -3), (.9, .7, 4), .2), mt)]
def plate_armor(m, c=0x26262c, acc=0xb07a30, k=1.0):
    """Armoured combat suit bits shared by the YoRHa deserters: pauldrons, vambraces, greaves, knee caps, platform boots."""
    b = m.b; ar = metal(c, .55, .06, .15, .7, edgec=0x9a9aa4); ac = metal(acc, .6); x = -b.shx; h = -b.hipx
    m.pair('Arm', loft([(x - .1, -1.75, 0, .5, .7), (x - .35, -1.3, 0, 1.15 * k, 1.35), (x - .5, -.1, 0, 1.3 * k, 1.5), (x - .55, 1.0, 0, 1.15 * k, 1.25)], 12, 2, (.2, 0), e=2.6), ar); m.pair('Arm', loft([(x - .45, .7, 0, 1.2 * k, 1.35), (x - .55, 1.25, 0, 1.28 * k, 1.4), (x - .55, 2.1, 0, 1.0 * k, 1.1)], 12, 1, e=2.6), deco(ar, hem(acc, .14, .9)))
    m.sl('Forearm', [(4.6, .72), (4.7, .95), (6.0, 1.0), (7.6, .82), (7.8, .62)], deco(ar, band(.4, .47, acc, fr=True)), 12, 1); m.pair('Forearm', box((x - .85, 6.0, 0), (.35, 2.2, .8), .12), ac); m.pair('Forearm', loft([(x, 3.7, .75, .55, .3), (x, 4.4, .95, .62, .35), (x, 5.0, .8, .4, .25)], 8, 1, (.2, .2)), ar)
    m.lg('Shin', [(15.9, .98), (16.0, 1.2, 1.28, 1.18), (17.6, 1.22, 1.24, 1.3), (20.4, .84, .92, .9), (20.6, .7)], deco(ar, seams((.0, .3, .7), (), (0, 0, 0), .5), band(.75, .82, acc, fr=True)), 14, 2); m.pair('Shin', loft([(h, 14.5, -.95, .62, .3), (h, 15.3, -1.2, .8, .42), (h, 16.3, -1.05, .55, .3)], 9, 1, (.2, .2), e=2.6), ac)
    m.pair('Foot', m.foot(h, b.ank, 1.0, w=1.2), ar); m.pair('Foot', box((h, 23.1, -1.4), (1.5, .9, 1.9), .2), ar); m.pair('Foot', box((h, 22.6, .55), (1.0, 1.0, .5), .15), ac)
