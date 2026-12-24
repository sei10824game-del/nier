"""Projectile and prop meshes."""
from mats import *
def missile():
    m = Model('shot_missile', 128); m.bone('b'); g = lambda z: lathe(z, 10, axis='z')
    m.add('b', g([(0, -4.6), (.55, -3.9), (.95, -2.8), (1.05, -1.6), (1.05, 2.6), (.8, 3.2), (0, 3.2)]), deco(paintm(0xb8b2a4, .5, chips=.4), band(0, .35, 0x9a2a1c, fr=True)))
    m.add('b', lathe([(0, 3.2), (.62, 3.21), (.7, 3.9), (.5, 3.9), (.3, 3.3)], 10, axis='z'), metal(0x3a3634))
    for i in range(4): m.add('b', plate([(.9, 1.0), (2.1, 2.6), (2.1, 3.4), (.9, 3.0)], .22, .05).rot(0, 90, 0).rot(0, 0, 0).map(lambda V: np.c_[V[:, 2] * 0 + V[:, 0], V[:, 1], V[:, 2]]).rot(0, 0, i * 90) if False else box((0, 1.5, 2.6), (.22, 1.4, 1.6), .06).rot(0, 0, i * 90), paintm(0x7a3a2c, .5))
    m.add('b', ball((0, 0, 3.7), .45, 8, 5), glow(0xff9a30)); return m
def shell():
    m = Model('shot_shell', 128); m.bone('b'); m.add('b', lathe([(0, -3.0), (.9, -2.2), (1.5, -.8), (1.6, .8), (1.3, 2.0), (0, 2.2)], 12, axis='z'), deco(paintm(0x5a5148, .6), band(.4, .52, 0xe07a20, fr=True)))
    m.add('b', loft([(1.62 * math.cos(a), 1.62 * math.sin(a), .2, .12, .22) for a in np.linspace(0, 2 * math.pi, 13)], 4, 1), glow(0xff8a20)); return m
def mine():
    m = Model('shot_mine', 128); m.bone('b'); m.add('b', lathe([(0, -2.6), (1.6, -2.5), (2.6, -1.6), (3.0, -.6), (3.0, 0), (0, 0)], 14), paintm(0x6a6258, .7, rivet=1.6)); m.add('b', ball((0, -2.6, 0), (.9, .7, .9), 10, 6), glow(0xff3020))
    for i in range(6): a = i * 1.047; m.add('b', tube([(2.4 * math.sin(a), -1.6, -2.4 * math.cos(a)), (3.6 * math.sin(a), -2.6, -3.6 * math.cos(a))], [.3, .08], 5, 1), metal(0x4a4540))
    return m
if __name__ == '__main__':
    for f in (missile, shell, mine): build(f)
