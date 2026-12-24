"""Stubbies, bipeds and exploders in all their skins."""
from mkit import *

def stubby(sk='', name=None):
    q = pal(sk); m = Model(name or 'machine_stubby' + (f'_{sk}' if sk else ''), 1024); A = m.add; sp = sk in ('bronze', 'grave', 'samurai', 'tier', 'beepy')
    m.bone('body', None, (0, 18, 0)); hy = {'tier': 2.6}.get(sk, 8.2); r = 4.8
    if sk == 'tier':
        for i in range(4): y = 4.2 + 3.55 * i; A('body', lathe([(3.9, y - .05), (4.45, y + .1), (4.7, y + .5), (4.7, y + 3.1), (4.45, y + 3.5), (3.9, y + 3.6)], 28, (0, 0, .5)), q.P(rivet=2.2) if i % 2 == 0 else q.P(0xa8573c))
        A('body', lathe([(0, 1.6), (2.4, 1.8), (3.9, 2.9), (4.4, 4.2), (3, 4.3)], 28, (0, 0, .5)), q.p); A('body', lathe([(4.2, 18.3), (3.6, 18.9), (0, 18.9)], 28, (0, 0, .5)), q.p)
    else: drum(m, 'body', q, 6.6, 18.9, r)
    if sk == 'bronze': A('body', lathe([(3.4, 10.6), (5.9, 10.9), (6.2, 11.7), (5.7, 12.4), (3.6, 12.2)], 40, (0, 0, .2), hard=60).map(lambda V: V + np.c_[0 * V[:, 0], .45 * np.sin(np.arctan2(V[:, 0], V[:, 2]) * 14) * sst(4, 5.6, np.hypot(V[:, 0], V[:, 2])), 0 * V[:, 0]]), cloth(0xd8c8a0, .5)); [A('body', ball((0, y, -4.35), (.5,) * 3, 9, 6), metal(0xffd880)) for y in (13.6, 15.4)]
    m.bone('head', 'body', (0, hy + .6, -1.4)); hc = (0, hy, -1.8); hr = 3.8 if sk != 'beepy' else 3.5
    if sk == 'beepy':                                                                   # P-33: boxy blue head, round lamp eyes, antenna
        A('head', loft([(0, hy - 3.2, -1.2, 3.0, 2.6), (0, hy - 2.6, -1.2, 3.9, 3.3), (0, hy + 1.6, -1.2, 4.0, 3.4), (0, hy + 2.4, -1.2, 3.3, 2.8)], 24, 2, (.2, .2), e=3.2), q.P(bands=(1.5, 5.6), rivet=1.6)); [eye(m, 'head', (s * 1.75, hy - .7, -4.55), 1.25, q.e, (0, 0, -1), 0x9aa6ae, 0xfffbe0) for s in (-1, 1)]; A('head', box((0, hy + 1.3, -4.4), (3.4, .7, .5), .12), q.D); [A('head', box((x, hy + 1.3, -4.7), (.2, .6, .2), .05), q.S) for x in (-1.1, -.55, 0, .55, 1.1)]; [A('head', cyl((s * 4.2, hy - .4, -1.2), 1.3, .9, 14, .2, 'x'), q.S) for s in (-1, 1)]; A('head', rod((2.4, hy - 3, -.6), (3.0, hy - 6.4, -.2), .16, 6), q.D); A('head', ball((3.0, hy - 6.6, -.2), (.42,) * 3, 8, 6), glow(0xffe25a)); A('body', box((0, 13.0, -4.6), (3.6, 2.8, .8), .2), q.D); [A('body', cyl((x, 12.6, -5.05), .4, .4, 8, .08, 'z'), glow(c)) for x, c in ((-1, 0xff6040), (0, 0xffe25a), (1, 0x60e0ff))]
    else: ballhead(m, 'head', hc, hr, q)
    if sk == '': m.bone('hat', 'head', hc); rhat(m, 'hat', hy - 2.5, 3.0, z=-1.6)
    if sk == 'bronze':
        for s in (-1, 1): A('head', E_(loft([(-1.7, hy - 2.8, -1.4, .7, .4), (-2.3, hy - 6.0, -1.0, 1.25, .5), (-2.5, hy - 9.4, -.8, 1.1, .42), (-2.2, hy - 12.2, -1.2, .3, .2)], 12, 3, (.2, .2)), s), q.p); A('head', E_(loft([(-1.75, hy - 3.8, -1.75, .35, .15), (-2.3, hy - 6.2, -1.5, .75, .18), (-2.45, hy - 9.4, -1.25, .6, .15), (-2.25, hy - 11, -1.4, .1, .1)], 8, 2), s), paintm(0xc47a5a, .3))
        A('head', ball((0, hy + .9, -5.5), (.5, .4, .4), 9, 6), paintm(0x5a3020)); [A('head', box((x, hy + 2.0, -5.2), (.7, 1.0, .35), .08), q.P(0xe8e0c8)) for x in (-.4, .4)]
    if sk == 'grave':                                                                   # gravekeeper: moss, antler branches, tattered cloak, lantern-lit barrel on its back
        an = deco(metal(0x6a5a44, .4), lambda c, r: mix(r, rgb(0x5a6a38), .7 * sst(.5, .65, c.n(.8, 3))))
        for s in (-1, 1):
            for P, w in (([(-1.6, hy - 2.8, -1), (-3.6, hy - 6.4, -.4), (-3.4, hy - 10.2, -1.2), (-4.4, hy - 13.4, -1.6)], .55), ([(-3.5, hy - 6.2, -.4), (-6.4, hy - 7.6, -1.4), (-7.6, hy - 10.4, -2.0)], .4), ([(-3.4, hy - 9.6, -1.1), (-5.6, hy - 11.4, -2.4), (-6, hy - 13.6, -2.6)], .32), ([(-5.6, hy - 7.2, -1.1), (-7.8, hy - 7.0, -2.4)], .28)): A('head', E_(tube(P, [w, w * .85, w * .6, w * .15][:len(P)] if len(P) > 2 else [w, .06], 7, 3), s), an)
        A('body', loft([(0, 8.0, .7, 4.9, 4.2, 5.0), (0, 11.5, .6, 6.2, 5.6, 6.2), (0, 16, .5, 6.9, 6.3, 7.0), (0, 21.0, .5, 7.4, 6.8, 7.6)], 34, 4, arc=(38, 322), wave=lambda a, v: 1 + .07 * np.sin(np.radians(a) * 9) * v), deco(cloth(0x4c5638, .8, ff=(1.0, .1)), hem(0x8a7a4a, .3, .8, .4), spl(0x2c3420, .6, .5))); A('body', cyl((0, 11.6, 7.6), 3.4, 8.4, 20, .4, 'x'), OCHM); [A('body', cyl((x, 11.6, 7.6), 3.6, .7, 20, .14, 'x'), q.D) for x in (-2.8, 0, 2.8)]
    if sk == 'samurai':                                                                  # Masamune: kabuto with a glowing crescent, plated apron
        ls = lambda c: deco(leather(c, .7), lambda p, r: mix(r, rgb(0xd8a840), .8 * line(((p.v * 1.0) % 1) - .5, .10)), lambda p, r: mix(r, (0, 0, 0), .5 * line(((p.u * 1.2) % 1) - .5, .1)))
        A('head', lathe([(0, hy - 4.6), (1.4, hy - 4.5), (3.6, hy - 3.0), (4.2, hy - 1.3), (4.6, hy - 1.0), (4.5, hy - .8), (4, hy - 1.0)], 28, (0, 0, -1.6)), deco(metal(0x2a2624, .4), seams([i / 14 for i in range(14)], a=.8, col=(.6, .45, .2), w=.1))); A('head', plate([(-2.6, 0), (0, -.7), (2.6, 0), (3.4, 1.2), (-3.4, 1.2)], .4, .12).rot(-24, 0, 0).mv(0, hy - 1.9, -5.6), metal(0xc89a3c))
        cr = [(0, hy - 4.6 + 1.6, -5.7)]; [A('head', E_(tube([(-.4, hy - 2.6, -5.7), (-3.4, hy - 4.4, -5.7), (-5.2, hy - 7.6, -5.4), (-4.4, hy - 11.4, -5.0)], [.55, .7, .5, .06], 8, 4), s), glow(0xffc050, 0xfff4c8)) for s in (-1, 1)]
        for i, (r0, y) in enumerate(((4.7, hy - .6), (5.3, hy + .7), (5.8, hy + 2.0))): A('head', loft([(0, y, -1.4, r0 - .3, r0 - .3), (0, y + 1.5, -1.3, r0 + .5, r0 + .4)], 26, 1, arc=(62, 298), thick=.25), ls(0x6a1c1c))
        for a in range(-150, 181, 30): g = math.radians(a); d = np.array((math.sin(g), 0, -math.cos(g))); [A('body', along(box((0, 0, 0), (2.5, .35, 1.9), .1), d * (5.2 + .45 * j) + (0, 16.4 + 1.7 * j, .5), d * (6.2 + .45 * j) + (0, 16.2 + 1.7 * j, .5), (0, 1, 0)), ls(0x6a1c1c if j % 2 else 0x7a2a24)) for j in range(3)]
        [A('body', E_(along(box((0, 0, 0), (4.4, .5, 5.0), .16), (-5.4, 9.6 + 1.5 * j, .5), (-6.6, 9.0 + 1.5 * j, .5), (0, 1, 0)), s), ls(0x6a1c1c)) for s in (-1, 1) for j in range(2)]
    if sk == 'burn': pass
    y = 0 if sk != 'tier' else -2.4
    for sd in ('right', 'left'): thinarm(m, sd, q, (-5.4 - (.6 if sk == 'samurai' else 0), 10.4 + y, .3), (-6.9, 14.6 + y, .2), (-8.1, 18.8 + y, -.5))
    for s, sd in ((-1, 'right'), (1, 'left')):
        L = sd + 'Leg'; m.bone(L, None, (s * 2.4, 18, .4)); A(L, E_(box((-2.4, 20.4, .5), (1.1, 4.2, 1.6), .16), s), q.D); A(L, E_(box((-1.8, 19.6, 1.6), (.5, 3, .7), .1), s), q.S); shoe(m, L, q, (-2.95, 22.9, .2), .98, s, 4.7, 6.6)
    kinds = {'': ('axe', 'spear', 'hammer', 'staff', 'gun'), 'gold': ('axe', 'spear', 'hammer', 'staff', 'gun'), 'grave': ('staff',), 'blood': ('axe',)}.get(sk, ())
    if name: kinds = ()
    if sk in ('', 'gold', 'hacked', 'rampage', 'blood', 'burn') and not name: kinds = ('axe', 'spear', 'hammer', 'staff', 'gun'); 
    if kinds: weapons(m, 'rightForearm', (-8.4, 20.0, -.6), q, kinds)
    if sk == 'samurai':
        at = (-8.4, 20.0, -.6); m.bone('weapon', 'rightForearm', at); m.bone('katana', 'weapon', at, dyn=TR((0, 0, -4), (0, -1.8, -28))); W = lambda g, mt: A('katana', g.mv(*at), mt); W(tube([(0, .3, 6), (0, 0, 1.4), (0, 0, -2.2)], .55, 9, 2), deco(leather(0x2a2624), lambda c, r: mix(r, rgb(0xb89858), .8 * line(((c.v * .9 + c.u * .5) % 1) - .5, .12)))); W(cyl((0, 0, -2.6), 1.7, .5, 18, .12, 'z'), metal(0xc89a3c)); bl = loft([(0, 0, -2.8, .3, 1.0), (0, .05, -10, .28, 1.0), (0, -.4, -18, .26, .95), (0, -1.3, -25, .24, .85), (0, -2.3, -29.4, .05, .1)], 8, 4, ref=(0, 1, 0), e=1.3); W(bl, hot(0xff7a28, 0xffe8b0))
    if sk in ('', 'gold', 'hacked') and not name:
        m.bone('shield', 'leftForearm', (7.6, 17.8, -1.4)); studwall(m, 'shield', q, (4.6, -1.2), 5.6, 4.6, 22.6, 5, arc=78)
    if sk == '' and name: pass
    return m
OCHM = paintm(0x7a5a34, .4, 0x3a2818, chips=.4, bands=(), stain=.8)

def child_(kind):
    """Pascal's / forest gold trio: courageous brother, hateful sister, vengeful child - gold stubbies with their own dress."""
    def f():
        m = stubby('gold', f'machine_{kind}'); q = pal('gold'); A = m.add
        if kind == 'courageous_brother': A('body', loft([(0, 9.4, .6, 5.0, 4.8, 4.8), (0, 14, .9, 5.9, 5.6, 6.2), (0, 20.4, 1.2, 6.8, 6.4, 7.6)], 28, 4, arc=(75, 285), wave=lambda a, v: 1 + .06 * np.sin(np.radians(a) * 8) * v), deco(cloth(0x9c2820, .8, ff=(.9, .12)), hem(0xf0d070, .3))); A('body', loft([(0, 9.0, .3, 4.6, 4.7), (0, 10.0, .3, 5.3, 5.4), (0, 10.9, .3, 4.9, 5.0)], 26, 2), cloth(0x9c2820, .6)); A('head', lathe([(3.4, 5.0), (3.7, 5.2), (3.8, 6.3), (3.5, 6.4)], 24, (0, 0, -1.6)), metal(0xfff0a0)); [A('head', loft([(math.sin(a) * 3.65, 5.4, -1.6 - math.cos(a) * 3.65, .8, .22), (math.sin(a) * 3.8, 3.1, -1.6 - math.cos(a) * 3.8, .05, .05)], 6, 1, ref=(math.sin(a), 0, -math.cos(a))), metal(0xfff0a0)) for a in np.linspace(0, 2 * math.pi, 8, endpoint=False)]
        if kind == 'hateful_sister': A('head', lathe([(0, 4.4), (2.2, 4.6), (3.9, 6.4), (4.2, 8.6), (4.4, 11), (4.0, 11)], 28, (0, 0, -1.3)).map(lambda V: np.where((V[:, 2:3] < -2.6) & (V[:, 1:2] > 6.2), V * (1.02, 1, .2) + (0, 0, -1), V)), cloth(0x4a2a6a, .6)); [A('head', E_(ball((-1.7, 4.2, -1.2), (1.7, 1.2, .9), 12, 8), s), cloth(0xe05a90, .5)) for s in (-1, 1)]; A('head', ball((0, 4.4, -1.4), (.7,) * 3, 9, 6), metal(0xfff0a0)); A('body', loft([(0, 13.4, .5, 5.0, 5.0), (0, 16.2, .5, 6.6, 6.6), (0, 19.6, .5, 8.2, 8.2)], 40, 3, wave=lambda a, v: 1 + .07 * np.sin(np.radians(a) * 12) * v), deco(cloth(0x7a3a8a, .7, ff=(1.1, .1)), hem(0xf0d070, .35)))
        if kind == 'vengeful_child': A('body', loft([(0, 9.6, .2, 4.8, 5.0), (0, 11.4, .2, 5.6, 5.8), (0, 12.6, .2, 4.9, 5.0)], 26, 2, wave=lambda a, v: 1 + .03 * np.sin(np.radians(a) * 13)), cloth(0x2c3a6a, .7)); A('body', lock([(2.0, 11.6, 5.4), (3.0, 15, 6.6), (3.6, 19, 7.4)], 2.4, .3, 8, 3, ref=(0, 0, 1)), cloth(0x2c3a6a, .7)); A('head', lathe([(0, 3.7), (1.8, 4.0), (3.4, 5.2), (3.95, 6.9), (3.7, 7.0)], 24, (0, 0, -1.6)), cloth(0x8a2a28, .5)); A('head', ball((0, 3.4, -1.6), (.8,) * 3, 10, 7), cloth(0xf0e8d0, .4))
        return m
    return f

def biped(sk='', med=False, name=None):
    q = pal(sk); m = Model(name or 'machine_biped' + ('_m' if med else '') + (f'_{sk}' if sk else ''), 1024); A = m.add; kn = sk in ('silver', 'silverb')
    m.bone('body', None, (0, 12, 0)); m.bone('head', 'body', (0, -.6, -1.4)); r = 5.0 if med else 4.7
    if kn: return knight(m, sk)
    drum(m, 'body', q, -3.2, 12.0, r, .3, .30); ballhead(m, 'head', (0, -2.4, -1.8), 4.1, q); 
    m.bone('hat', 'head', (0, -2.4, -1.8)); rhat(m, 'hat', -5.0, 3.2, z=-1.6)
    if sk == 'clown':
        cl = lambda a, b: deco(cloth(a, .5), lambda c, r: mix(r, rgb(b), (np.floor(c.u / 2.2) + np.floor(c.v / 2.2)) % 2 * .95)); m.B['hat']['solo'] = True; m.parts = [p for p in m.parts if p[0] != 'hat']; del m.B['hat']
        A('head', lathe([(3.9, -4.9), (4.3, -4.6), (4.35, -3.8), (4.0, -3.6)], 26, (0, 0, -1.7)), metal(0xf0d070)); [A('head', loft([(-.9 * 1, -4.8, -1.4, 2.3, 2.9), (-2.9, -8.0, -1.3, 1.9, 2.0), (-6.0, -9.6, -1.4, 1.1, 1.1), (-8.0, -7.6, -1.5, .3, .3)], 14, 4).mir() if s > 0 else loft([(-.9, -4.8, -1.4, 2.3, 2.9), (-2.9, -8.0, -1.3, 1.9, 2.0), (-6.0, -9.6, -1.4, 1.1, 1.1), (-8.0, -7.6, -1.5, .3, .3)], 14, 4).own(), cl(0x6a2a7a, 0x9a4aa8) if s < 0 else cl(0xe8d8c0, 0xc03a4a)) for s in (-1, 1)]; [A('head', ball((s * 8.1, -7.2, -1.5), (.75,) * 3, 10, 7), metal(0xffe080)) for s in (-1, 1)]
        for y0, r0 in ((.4, 6.6), (1.4, 5.9)): A('body', lathe([(3.4, y0), (r0, y0 + .5), (3.6, y0 + 1.1)], 44, (0, 0, .2), hard=60).map(lambda V: V + np.c_[0 * V[:, 0], .6 * np.sin(np.arctan2(V[:, 0], V[:, 2]) * 13) * sst(3.8, 5.6, np.hypot(V[:, 0], V[:, 2])), 0 * V[:, 0]]), cloth(0xf0e4d8, .6)); 
        [A('body', ball((0, y, -4.6), (.75,) * 3, 10, 7), cloth(0xc03a4a, .3)) for y in (4.6, 7.4, 10)]; A('head', ball((0, -1.4, -5.9), (.85,) * 3, 12, 8), paintm(0xd83a40, .2)); A('head', tube([(-2.4, -.6, -5.1), (-1.2, .5, -5.5), (0, .8, -5.6), (1.2, .5, -5.5), (2.4, -.6, -5.1)], [.12, .26, .3, .26, .12], 6, 3), paintm(0xd83a40, .2))
    for s, sd in ((-1, 'right'), (1, 'left')):
        L, K, F = sd + 'Leg', sd + 'Shin', sd + 'Foot'; B = lambda b, g, mt: A(b, E_(g, s), mt)
        if not med:
            thinarm(m, sd, q, (-5.6, .6, .2), (-7.0, 6.6, .1), (-7.6, 12.6, -.5), 1.12); m.bone(L, None, (s * 2.7, 12, .2)); m.bone(K, L, (s * 2.7, 17, 0)); m.bone(F, K, (s * 2.7, 22.6, .2))
            B(L, loft([(-2.6, 11.4, .2, 1.35, 1.5), (-2.7, 14.4, .1, 1.35, 1.45), (-2.7, 16.0, 0, 1.15, 1.25)], 14, 2, (.2, .2), e=3), q.p); B(L, cyl((-2.7, 16.2, 0), 1.3, .7, 14, .16), q.p); B(K, cyl((-2.7, 17, 0), .8, 2.4, 12, .14, 'x'), q.D); B(K, rod((-2.7, 17, 0), (-2.7, 22, .2), .62, 10), q.S); B(K, loft([(-2.7, 18.4, -.1, .95, 1.0), (-2.7, 20.6, 0, .75, .8)], 10, 1, (.1, .1)), q.p); B(K, box((-2.7, 21.6, .2), (1.6, 1.2, 1.7), .2), q.p)
            B(F, cyl((-2.7, 22.6, .2), .7, 1.9, 10, .1, 'x'), q.D); B(F, box((-2.7, 23.3, -.6), (2.6, 1.3, 3.8), .3), q.p); [B(F, box((-2.7 + x, 23.6, -2.9), (.9, .8, 1.4), .18), q.D) for x in (-.75, .75)]
        else: medlimbs(m, sd, q)
    if not med and sk != 'clown': m.bone('club', 'rightForearm', (-7.8, 14.2, -.6)); m.bone('shield', 'leftForearm', (7.6, 11.6, -1.4))
    if med: 
        at = (-9.4, 14.6, -.8); m.bone('club', 'rightForearm', at, dyn=TR((0, -1, -14), (0, -3, -27))); mcl(m, 'club', at, q)
        m.bone('shield', 'leftForearm', (9.0, 11.4, -2)); studwall(m, 'shield', q, (5.2, -2.6), 6.4, -5, 21.6, 6, arc=84)
        at = (-9.4, 14.6, -.8); m.bone('gun', 'rightForearm', at); gunbig(m, 'gun', at, q)
    return m
def mcl(m, bn, at, q):
    """Medium biped's girder axe: pipe shaft, clamps, a slab blade glowing along the edge."""
    I = paintm(0x6c6258, .7, 0x5c3a24, chips=.6); D = metal(0x4c443c, .7, edgec=0xa89c8c); W = lambda g, mt: m.add(bn, g.mv(*at), mt); W(tube([(0, 0, 9), (0, 0, 0), (0, 0, -20)], .62, 10, 2), I); [W(cyl((0, 0, z), .95, 1.3, 12, .16, 'z'), D) for z in (8.6, 4.2, -5.4, -12)]; W(box((0, -.4, -17.4), (2.0, 2.6, 6.4), .35), I); [W(cyl((0, -.6, z), .55, 2.6, 10, .1, 'x'), D) for z in (-15.4, -19.4)]
    W(yz([(12.6, -1.2), (13.4, -6.0), (24.8, -7.4), (26.4, -2.4), (23.8, -.6), (20, -.8)], .7, .28), deco(metal(0x8a8478, .7, edgec=0xf4f0e4), lambda c, r: (mix(r, rgb(0xffe2b0), h := .95 * sst(.0, 1.2, (at[1] - 5.6) - c.P[:, 1])), h[:, None] * rgb(0xffb468)))); W(yz([(14.4, .8), (16, 3.4), (18.6, 3.8), (19.2, .8)], .8, .2), I)
def gunbig(m, bn, at, q):
    I = paintm(0x6c6258, .6, 0x5c3a24, chips=.5); D = metal(0x3c3834, .7, edgec=0xa89c8c); W = lambda g, mt: m.add(bn, g.mv(*at), mt); W(box((0, 1.4, 0), (2.6, 6.4, 3.0), .4), I); [W(cyl((math.cos(a) * .75, 8.6, math.sin(a) * .75), .42, 9, 9, .08), D) for a in np.linspace(0, 2 * math.pi, 6, endpoint=False)]; W(cyl((0, 5.4, 0), 1.5, .9, 16, .16), I); W(cyl((0, 11.6, 0), 1.4, .7, 16, .14), I); W(cyl((0, 1.6, 2.4), 1.8, 2.6, 16, .3, 'x'), D)
def medlimbs(m, sd, q, legs=True, arms=True, k=1.0):
    """Blocky segmented limbs of medium machines."""
    s = -1 if sd == 'right' else 1; B = lambda b, g, mt: m.add(b, E_(g, s), mt); a, f = sd + 'Arm', sd + 'Forearm'; pn = q.P(panel=(.5,)); 
    if arms:
        m.bone(a, 'body', (s * 6.2, .4, .2)); m.bone(f, a, (s * 8.2, 7.0, .3)); B(a, cyl((-6.0, .4, .2), 1.5, 2.6, 16, .24, 'x'), q.D); B(a, loft([(-7.4, -1.4, .2, 1.2, 1.7), (-7.8, .4, .2, 1.9, 2.3), (-8.0, 2.6, .2, 1.6, 2.0)], 16, 2, (.4, .2), e=3.2), pn); B(a, bar((-8.0, 2.2, .2), (-8.2, 6.4, .3), 1.8, 2.0, .25), q.D); B(a, bar((-8.5, 3.0, .2), (-8.7, 5.6, .3), 1.6, 2.6, .25), q.p)
        B(f, cyl((-8.2, 7.0, .3), 1.35, 2.6, 16, .2, 'x'), q.p); B(f, cyl((-8.2, 7.0, .3), .7, 3.0, 10, .14, 'x'), q.D); B(f, loft([(-8.3, 7.8, .2, 1.4, 1.5), (-8.8, 9.6, 0, 1.9, 2.1), (-9.2, 12.2, -.4, 1.5, 1.7)], 14, 2, (.2, .2), e=3.4), pn); B(f, rod((-9.2, 12, -.4), (-9.3, 13.4, -.6), .8, 10), q.D); B(f, box((-9.4, 14.0, -.7), (2.5, 1.8, 2.8), .4), q.p)
        for i in range(4): z = -1.75 + .72 * i; B(f, tube([(-10.2, 14.6, z), (-10.6, 15.9, z), (-9.7, 16.6, z), (-8.8, 16.0, z)], [.42, .42, .38, .26], 7, 2), q.p if i % 2 else q.S)
        B(f, tube([(-8.3, 14.2, -1.7), (-7.9, 15.4, -2.0), (-8.6, 16.1, -2.0)], [.42, .38, .24], 7, 2), q.p)
    if legs:
        L, K, F = sd + 'Leg', sd + 'Shin', sd + 'Foot'; m.bone(L, None, (s * 2.8, 12, .2)); m.bone(K, L, (s * 3.3, 17.0, -.6)); m.bone(F, K, (s * 3.6, 22.0, .8)); B(L, cyl((-2.8, 11.9, .2), 1.4, 2.8, 14, .2, 'x'), q.D); B(L, bar((-2.9, 11.8, .2), (-3.3, 16.6, -.6), 2.5, 2.9, .45), pn); B(L, bar((-3.0, 12.6, -1.5), (-3.3, 15.4, -2.1), 1.7, .7, .2), q.p)
        B(K, cyl((-3.3, 17.0, -.6), 1.35, 3.0, 16, .2, 'x'), q.p); B(K, cyl((-3.3, 17.0, -.6), .65, 3.4, 10, .12, 'x'), q.D); B(K, loft([(-3.35, 17.8, -.4, 1.2, 1.3), (-3.5, 19.2, .3, 1.6, 1.4, 2.0), (-3.6, 21.4, .7, 1.1, 1.1)], 12, 2, (.2, .2), e=3.4), pn); B(F, cyl((-3.6, 22.0, .8), 1.0, 2.6, 14, .16, 'x'), q.D); B(F, box((-3.6, 23.1, -.7), (3.7, 1.8, 6.4), .45), q.p); B(F, box((-3.6, 22.3, .6), (2.8, .9, 3.2), .22), q.p); [B(F, box((-3.6 + x, 23.3, -4.2), (1.4, 1.2, 1.2), .25), q.D) for x in (-.95, .95)]

def knight(m, sk):
    """Hansel / Gretel: squat ornate silver knights, gold trim, long spike horns, coloured cape, great shield and crescent halberd."""
    q = pal(sk); A = m.add; tc = 0x24408c if sk == 'silverb' else 0x9c1c24; G = metal(0xd0a048, .5, edgec=0xfff0b8); orn = lambda y0=0, y1=99: filigree(0xd0a048, y0, y1, .8, 1.2, .11); si = deco(metal(0xb4b8c4, .6, .08, .3, .85, edgec=0xffffff), orn()); ss = metal(0x9a9eaa, .6, edgec=0xffffff); dk = metal(0x30323c, .5, edgec=0x9a9eb0)
    A('body', lathe([(0, -1.4), (2.6, -1.2), (5.0, .2), (6.4, 3.0), (6.6, 6.0), (5.8, 9.4), (4.6, 11.6), (0, 11.8)], 32, (0, 0, .2)), si); [A('body', lathe([(r - .2, y - .35), (r + .3, y), (r - .2, y + .35)], 32, (0, 0, .2)), G) for y, r in ((-.2, 4.7), (3.0, 6.45), (9.4, 5.85))]
    A('body', plate([(-2.2, -3), (2.2, -3), (3.0, .5), (0, 4.2), (-3.0, .5)], .7, .2).mv(0, 5.6, -6.4), deco(ss, hem(0xd0a048, .35))); A('body', ball((0, 5.0, -6.9), (1.1, 1.3, .5), 12, 8), glow(q.e, 0xffffff)); 
    for a in range(0, 360, 30): g = math.radians(a); d = np.array((math.sin(g), 0, -math.cos(g))); A('body', along(plate([(-1.7, 0), (1.7, 0), (1.5, 3.6), (0, 4.8), (-1.5, 3.6)], .4, .14), d * 5.6 + (0, 10.6, .2), d * 6.9 + (0, 14.2, .2), tuple(-d)), deco(si, hem(0xd0a048, .3)))
    for i, az in enumerate((132, 164, 196, 228)): a = math.radians(az); d = np.array((math.sin(a), 0, -math.cos(a))); p = d * 5.4 + (0, .8, .4); nm = f'cape{i}'; m.bone(nm, 'body', tuple(p), dyn=(.10, .82, 1.0, .8, 0, az)); A(nm, lock([p, p + d * 1.8 + (0, 5, 0), p + d * 2.8 + (0, 11, 0), p + d * 3.6 + (0, 17, 0), p + d * 3.8 + (0, 20, 0)], 5.4, .3, 10, 3, ref=tuple(-d), prof=lambda s: .75 + .4 * s - .25 * (s > .92)), deco(cloth(tc, .8, .5, ff=(.8, .1)), hem(0xd0a048, .35, 1, .4)))
    H = 'head'; A(H, loft([(0, -7.8, -1.0, 1.4, 1.4), (0, -6.8, -1.0, 3.0, 3.0), (0, -4.2, -1.0, 3.9, 3.9), (0, -1.6, -1.0, 3.8, 4.0), (0, .4, -.8, 3.0, 3.3)], 26, 3, (.4, .2)), si); A(H, loft([(0, -4.4, -1.0, 3.98, 4.0), (0, -3.6, -1.0, 4.1, 4.15), (0, -2.8, -1.0, 4.0, 4.1)], 24, 1, arc=(-70, 70)), flat(0x0a0a0e)); [eye(m, H, (s * 1.6, -3.6, -4.95), .55, q.e, (s * .35, 0, -1), 0x1a1a20, 0xffffff) for s in (-1, 1)]
    A(H, plate([(-.6, -4.6), (.6, -4.6), (.45, 3.4), (0, 4.2), (-.45, 3.4)], .7, .2).mv(0, -3.0, -5.1), G); [A(H, box((x, -.6, -4.75), (.3, 1.8, .3), .08), dk) for x in (-1.6, -.9, .9, 1.6)]; A(H, lathe([(3.2, -5.6), (4.2, -5.2), (4.25, -4.7), (3.8, -4.5)], 26, (0, 0, -1.0)), G)
    A(H, loft([(0, -7.4, -1, .7, .7), (0, -13, -.6, .42, .42), (0, -21, .2, .06, .06)], 9, 3), G); [A(H, E_(tube([(-3.2, -5.6, -1), (-6.0, -8.4, -1.2), (-6.4, -13.0, -1.8), (-5.2, -18.4, -2.6)], [.85, .7, .45, .06], 9, 4), s), deco(ss, lambda c, r: mix(r, rgb(0xd0a048), .8 * line(((c.v * .5) % 1) - .5, .12)))) for s in (-1, 1)]
    for i, x in enumerate((-.9, 0, .9)): nm = f'plume{i}'; p = np.array((x, -8.2, 1.2)); m.bone(nm, H, tuple(p), dyn=HR(180, .1, .8)); A(nm, lock([p, p + (x * .5, -1.4, 2.6), p + (x, 1.6, 6.0), p + (x * 1.4, 7.0, 8.0)], 2.0, .8, 7, 4, ref=(0, 0, 1)), hair(tc, tip=0x101018))
    for s, sd in ((-1, 'right'), (1, 'left')):
        medlimbs(m, sd, q); B = lambda b, g, mt: A(b, E_(g, s), mt); a, f = sd + 'Arm', sd + 'Forearm'; B(a, loft([(-6.6, -2.6, .2, 1.4, 2.4), (-8.0, -1.4, .2, 2.9, 3.6), (-8.8, 1.2, .2, 2.7, 3.4), (-9.0, 3.2, .2, 2.0, 2.8)], 18, 3, (.7, .2)), deco(si, hem(0xd0a048, .4))); [B(a, tube([(-8.6, -1.0 + 1.6 * i, z), (-12.4 + i, -3.4 + 1.8 * i, z * 1.4)], [.6, .05], 8, 1), G) for i, z in ((0, 0), (1, -1.6), (1, 1.6))]; B(f, loft([(-8.5, 7.4, .1, 1.9, 2.1), (-9.3, 11.0, -.3, 2.4, 2.6), (-9.4, 12.8, -.5, 2.0, 2.2)], 16, 2, (.2, .2)), si); B(f, cyl((-9.3, 12.6, -.5), 2.35, .7, 18, .16), G)
        B(sd + 'Shin', loft([(-3.35, 16.4, -1.4, 1.7, 1.5), (-3.5, 19.0, -.6, 1.9, 1.9), (-3.6, 21.8, .2, 1.6, 1.8)], 14, 2, (.3, .2)), si); B(sd + 'Shin', cyl((-3.6, 21.6, .3), 1.95, .6, 16, .14), G); B(sd + 'Leg', loft([(-2.9, 11.6, -.2, 2.0, 2.2), (-3.2, 15.6, -.7, 1.8, 2.0)], 14, 2, (.3, .3)), si)
    at = (-9.4, 14.8, -.8); m.bone('club', 'rightForearm', at, dyn=TR((0, 0, -14), (0, -2, -30))); W = lambda g, mt: A('club', g.mv(*at), mt)
    W(tube([(0, 0, 14), (0, 0, 0), (0, 0, -22)], .55, 10, 2), deco(leather(0x2c2830), lambda c, r: mix(r, rgb(0xd0a048), .85 * line(((c.v * .35) % 1) - .5, .1)))); W(loft([(0, 0, 14, .7, .7), (0, 0, 17, .5, .5), (0, 0, 20, .05, .05)], 8, 2, ref=(0, 1, 0)), G); W(cyl((0, 0, -20.6), 1.3, 2.6, 14, .3, 'z'), G)
    cres = [(18.6 - 0, -1.4)] + [(23.6 + 9.0 * math.cos(a), -1.0 + 9.8 * math.sin(a)) for a in np.linspace(math.radians(-168), math.radians(-24), 14)] + [(25.0 + 6.4 * math.cos(a), -2.6 + 5.4 * math.sin(a)) for a in np.linspace(math.radians(-34), math.radians(-160), 11)]
    W(yz([(20.6, -1.0), (15.4, -4.0), (15.0, -8.0), (17.0, -11.6), (21.0, -13.6), (26.0, -13.0), (29.8, -9.4), (30.6, -4.4), (28.4, -7.6), (24.8, -9.0), (22.0, -7.2), (21.4, -3.8), (23.0, -1.0)], .6, .24), deco(ss, hem(0xd0a048, .45, 1, .5))); W(yz([(20.6, 1.0), (19.4, 4.8), (22.0, 8.0), (22.6, 4.0), (23.0, 1.0)], .6, .2), ss); W(along(blade([(0, 1.0, .5), (3, 1.4, .5), (8.6, .06, .1)]), (0, 0, -21.4), (0, 0, -30), (0, 1, 0)), ss)
    for z in (-15.2, -24.8): W(loft([(0, -12.6, z, .3, .3), (0, -16.4, z - .6, .05, .05)], 6, 1), G)
    S = 'shield'; m.bone(S, 'leftForearm', (9.6, 11.4, -2.4)); poly = [(-6, -13), (0, -15.4), (6, -13), (7.4, -4), (6.2, 6), (0, 13.4), (-6.2, 6), (-7.4, -4)]; dish = lambda g: g.map(lambda V: V + np.c_[0 * V[:, 0], 0 * V[:, 0], .035 * (V[:, 0]) ** 2]); sm = lambda g: dish(g).mv(6.4, 10.0, -6.0)
    A(S, sm(plate([(x * 1.09, y * 1.07) for x, y in poly], .9, .3)), G); A(S, sm(plate(poly, 1.5, .35)), deco(si, seams((.5,), a=.4))); A(S, sm(plate([(x * .62, y * .62) for x, y in poly], 2.1, .3)), deco(paintm(tc, .1, 0x303038, chips=.25), hem(0xd0a048, .5))); A(S, ball((6.4, 9.4, -7.2), (1.8, 2.2, .9), 14, 9), glow(q.e, 0xffffff)); [A(S, sm(tube([(x, y, -.6), (x * 1.32, y * 1.24, -1.6)], [.7, .05], 7, 1)), G) for x, y in ((-6.6, -12.4), (6.6, -12.4), (-7.0, 5.6), (7.0, 5.6), (0, -15))]
    return m

def exploder(sk='', med=False):
    q = pal(sk); m = Model('machine_exploder' + ('_m' if med else ''), 1024); A = m.add; B_ = 'body'; m.bone(B_, None, (0, 12, 0)); hz = deco(q.P(0xb8302a), lambda c, r: mix(r, rgb(0x1c1816), sst(-.02, .02, np.abs(((c.u * .22 + c.v * .22) % 1) - .5) - .25)))
    r = 4.4 if not med else 4.6
    if med: A(B_, lathe([(4.0, 4.4), (5.4, 4.7), (5.7, 5.4), (5.7, 10.6), (5.0, 11.9), (0, 12.1)], 30), q.P(rivet=2)); A(B_, lathe([(4.4, -1.2), (r, -1.0), (r, 4.6), (4.0, 4.8)], 30), OCH_)
    else: A(B_, lathe([(4.3, -1.4), (r, -1.2), (r, 5.4), (r * 1.03, 5.7), (r * 1.03, 10.4), (3.8, 11.8), (0, 12)], 30), q.P(rivet=2, bands=(6.9,)))
    A(B_, lathe([(0, -5.6), (3.6, -5.5), (4.3, -5.0), (4.45, -4.4), (4.45, -1.3), (4.2, -1.1)], 30), hz); A(B_, lathe([(4.3, -1.5), (4.75, -1.3), (4.75, -.9), (4.3, -.7)], 30), q.D); A(B_, box((0, -3.0, -4.3), (3.0, 2.2, 1.4), .3), q.D); eye(m, B_, (0, -3.0, -5.05), .72, 0xff4030); [A(B_, box((x, -3.0, -4.9), (.4, 2.4, .6), .1), q.S) for x in (-1.5, 1.5)]
    A(B_, cyl((0, -5.8, 0), 1.6, .8, 14, .2), q.D); A(B_, ball((0, -6.4, 0), (1.0, .8, 1.0), 12, 7), glow(0xff5030)); m.bone('antenna', B_, (2.4, -5.4, 1.4)); A('antenna', tube([(2.4, -5.2, 1.4), (2.5, -8, 1.5), (2.4, -11.4, 1.4)], [.14, .1, .05], 5, 2), q.D); A('antenna', ball((2.4, -11.5, 1.4), (.32,) * 3, 7, 5), glow(0xff5030)); A(B_, cyl((0, 2.0, 5.0), 1.7, 6.4, 16, .4), q.D); A(B_, pipe([(1.4, -1, 5), (3.6, -2.4, 4.0), (3.0, -4.4, 2.8)], .35), q.S)
    for s, sd in ((-1, 'right'), (1, 'left')):
        if med: medlimbs(m, sd, q, arms=False); continue
        L, K, F = sd + 'Leg', sd + 'Shin', sd + 'Foot'; P = lambda b, g, mt: A(b, E_(g, s), mt); m.bone(L, None, (s * 2.4, 12, 0)); m.bone(K, L, (s * 2.6, 17, -.4)); m.bone(F, K, (s * 2.6, 22.6, .2)); P(L, cyl((-2.4, 11.9, 0), 1.0, 2, 12, .14, 'x'), q.D); P(L, bar((-2.4, 12, 0), (-2.6, 16.6, -.4), 1.5, 1.8, .3), q.p); P(K, cyl((-2.6, 17, -.4), .85, 2.2, 12, .14, 'x'), q.D); P(K, rod((-2.6, 17, -.4), (-2.6, 22, .2), .55, 10), q.S); P(K, box((-2.6, 19.4, -.2), (1.3, 2.2, 1.5), .22), q.p); P(F, cyl((-2.6, 22.6, .2), .7, 1.8, 10, .1, 'x'), q.D); P(F, box((-2.6, 23.4, -.6), (2.6, 1.2, 4.2), .28), q.p)
    return m
OCH_ = paintm(0xb09a5c, .5, 0x5a3c20, chips=.45, rivet=2)
JOBS = {
 'stubby': lambda: build(stubby, variants=[(f'machine_stubby_{k}', dict(sk=k), 0) for k in ('gold', 'hacked', 'rampage', 'blood', 'burn')]) if False else [build(lambda k=k: stubby(k)) for k in ('', 'gold', 'hacked')] + [build(lambda: stubby('rampage')), build(lambda: stubby('blood')), build(lambda: stubby('burn'))],
 'spec': lambda: [build(lambda k=k: stubby(k)) for k in ('bronze', 'grave', 'samurai', 'tier', 'beepy')],
 'gold3': lambda: [build(child_(k)) for k in ('courageous_brother', 'hateful_sister', 'vengeful_child')],
 'biped': lambda: [build(lambda k=k: biped(k)) for k in ('', 'rampage', 'clown')], 'bipedm': lambda: [build(lambda k=k: biped(k, True)) for k in ('', 'hacked', 'rampage')], 'knights': lambda: [build(lambda k=k: biped(k)) for k in ('silver', 'silverb')],
 'exploder': lambda: [build(lambda k=k: exploder('', k)) for k in (False, True)]}
if __name__ == "__main__":
    for j in sys.argv[1:] or JOBS: JOBS[j]()
