"""YoRHa soldiers, deserters, bunker staff."""
from c_yorha import *
BONE_RIFLE = rifle(0x44453f, 0x3a322a)
def std_weapons(m, sword=None, sp=None, gun=None, s=1.0):
    ally_weapon(m, 'sword', sword or katana(14), s, ((0, 3, 0), (0, 15, 0))); ally_weapon(m, 'spear', sp or spear(), s, ((0, 13, 0), (0, 21, 0))); ally_weapon(m, 'gun', gun or rifle(), s)

def soldier(name='ally_yorha_soldier', hairc=0xcdb27e, dark=0x7a5f38):
    m = Human(name, Body()); b = m.b; bk = cloth(BK, .4, .6, tint=0x8c857e); lth = leather(BK, .75, .15); sk = skin()
    m.head(face(extra=BL())); blindfold(m, 1); hm = hair(hairc, dark, 0xfff2cc)
    hairdo(m, hm, ((-44, 2.2, .6, .3, -10), (-24, 1.5, .58, .25, 5), (-4, 1.25, .56, .25, 15), (16, 1.35, .58, .3, 25), (38, 2.2, .6, .3, 30)), ((66, 2.8, .72, .4), (88, 2.6, .8, .6), (112, 2.2, .8, .8)), ((140, 1.9, .9, .8), (165, 1.8, .9, .8), (190, 1.8, .9, .8), (215, 1.9, .9, .8)), dyn=False)
    m.torso(bk, 1.0, bk); m.shell('chest', [(-1.1, .06), (0, .12), (1.2, .16), (2.8, .15), (4.4, .15)], deco(bk, buttons((-.35, .35), (.4, 1.5, 2.6, 3.7), .16, GD), seams((.3, .7), (), (.6, .58, .55), .4), hem(GD, .12, .7)), 20)
    m.collar(deco(bk, hem(GD, .1, .8)), [(-.7, 1.6, 1.35, 1.35), (-1.7, 1.05, 1.0, 1.05), (-2.7, 1.0, .98, 1.0)]); m.belt('torso', 4.5, .55, .22, lth, metal(GD))
    S = [(0, 4.6, .05, 1.85, 1.25, 1.3), (0, 6.4, .05, 2.7, 1.8, 2.1), (0, 8.8, .1, 3.4, 2.5, 2.9), (0, 10.4, .15, 3.9, 3.0, 3.4)]
    add_panels(m, 'torso', S, ((-80, -8), (8, 80), (80, 140), (140, 220), (220, 280)), deco(bk, hem(GD, .14, .85, .12), hem(0x8c857e, .08, .5, .35)), cloth(0x8a1f26, .3), hems=(0, 0, .4, .8, .4)); m.shell('torso', [(6.9, .1), (9.1, .12)], bk, 18, cap=(0, .4))
    m.arm(bk, bk, lth); m.sleeves(bk, 1.12, 1.12); m.sl('Forearm', [(7.1, .66), (7.05, .78), (7.7, .74)], deco(bk, hem(GD, .12)), 12, 1); stk = lambda c: mix(sk(c), rgb(0x1c191c), sst(10.6, 10.7, c.P[:, 1]) * .96)
    m.leg(stk, lth, lth, .7); m.boots(lth, 16.4, 1.1); m.pair('Shin', box((-b.hipx - 1.0, 17.0, 0), (.15, .5, .5), .05), metal(GD)); std_weapons(m, katana(14, blade_c=0xe2e4ea, hilt=0x1a1a1e, wrap=0x8a8478), spear(), BONE_RIFLE)
    with res(.55): pod(m, 'body', (-8.5, -3, 3.5), .7)
    return m

def heavy():
    m = Human('ally_yorha_heavy', Body(male=True, broad=1.18)); b = m.b; bk = cloth(0x1f1e22, .35, .5); ar = metal(0x34343c, .6, .06, .2, .6, edgec=0xb4b4bc); ac = metal(0xb49a62, .5)
    m.head(face(0xe8ccb8, extra=BL(), eye=0x6a86a8), 0xe8ccb8); blindfold(m, 0); hm = hair(0xb8b4b0, 0x6a6660); m.add('head', cap(1.04, -4.6), hm)
    for az in range(-50, 60, 20): m.add('head', strand(az, .9, .55, 60, 22, .1, .35, 1.09, az0=az * .5, t=.2), hm)
    m.torso(bk); m.arm(bk, bk, ar); m.leg(bk, bk, ar); m.shell('chest', [(-1.35, .1), (-.6, .55, .6, .6), (1.2, .55, .7, .6), (3.0, .4, .45, .4), (4.4, .35)], deco(ar, seams((.3, .7, 0), (2.2,), a=.7), band(.86, .93, 0xb49a62, fr=True), emblem(0, .7, .9, 0xe8e2d0)), 18, sub=1)
    m.collar(ar, [(-.9, 2.1, 1.7, 1.7), (-2.2, 1.9, 1.6, 1.8), (-3.2, 2.0, 1.75, 2.0)], (40, 320)); m.belt('torso', 5.0, 1.0, .3, leather(0x3a3026), ac)
    x = -b.shx
    for i, (y, k) in enumerate(((-1.5, 1.0), (-.2, 1.12), (1.1, 1.05))): m.pair('Arm', loft([(x - .3, y, 0, 1.0 * k, 1.3 * k), (x - .65, y + .5, 0, 1.55 * k, 1.75 * k), (x - .7, y + 1.5, 0, 1.6 * k, 1.75 * k)], 12, 1, (.3, 0) if i == 0 else (0, 0), e=3), deco(ar, hem(0xb49a62, .16, .9)))
    m.sl('Forearm', [(4.4, .9), (4.5, 1.2), (6.2, 1.25), (7.7, 1.0), (7.8, .7)], deco(ar, band(.5, .57, 0xb49a62, fr=True)), 12, 1); add_panels(m, 'torso', [(0, 5.3, 0, 2.7, 1.75, 1.75), (0, 7.4, 0, 3.0, 2.1, 2.2), (0, 9.8, .1, 3.4, 2.6, 2.7)], ((-55, 55), (60, 120), (120, 240), (240, 300)), deco(ar, hem(0xb49a62, .16, .9), seams((.5,), (2,))), bk, hems=(.4, 0, .6, 0))
    m.lg('Leg', [(8.5, 1.6), (12.0, 1.5), (14.6, 1.25)], ar, 13, 1); m.lg('Shin', [(15.2, 1.1), (15.3, 1.45), (17.6, 1.5), (20.8, 1.1), (21.8, 1.2)], deco(ar, band(.8, .88, 0xb49a62, fr=True)), 13, 1); m.pair('Shin', box((-b.hipx, 15.6, -1.4), (1.7, 1.9, .7), .25), ac); m.pair('Foot', m.foot(-b.hipx, b.ank, 0, w=1.55, L=1.1), ar)
    std_weapons(m, greatsword(17), spear(28, 6.5), cannon()); 
    with res(.55): pod(m, 'body', (-9.5, -4, 3.5), .75)
    return m

def y2e():
    m = y2b('ally_yorha_2e', hairc=0xd8d4d2, style='ally', gold=0xa02832, wp=False); b = m.b; bk = cloth(0x19171b, .5, .6, ff=(1.2, .2), tint=0x8a7f7a); red = cloth(0x8a1a24, .35)
    m.bone('hood', 'chest', (0, -1.6, .6)); H = [(0, -8.6, .8, .5, .5, .7), (0, -8.0, .75, 1.7, 1.6, 2.1), (0, -6.6, .6, 2.45, 2.25, 2.85), (0, -4.8, .6, 2.6, 2.1, 2.9), (0, -3.2, .7, 2.5, 1.7, 2.6), (0, -1.8, .7, 2.5, 1.5, 2.2)]
    o = loft(H, 20, 2, (.1, 0), arc=(38, 322)); m.add('head', o, deco(bk, lambda c, r: mix(r, rgb(0xa02832), .9 * (np.minimum(c.u, c.w - c.u) < .22)))); m.add('head', flip(loft([(q[0], q[1] + .05, q[2], *(r - .12 for r in q[3:])) for q in H], 20, 2, arc=(38, 322))), red)
    S = [(0, -1.6, .2, 1.9, 1.5, 1.6), (0, -.6, .2, 3.6, 2.0, 2.0), (0, 1.2, .3, 4.4, 2.5, 2.7), (0, 3.4, .6, 4.7, 2.8, 3.4)]; add_panels(m, 'chest', S, ((100, 180), (180, 260)), deco(bk, hem(0xa02832, .16, .9, .1)), red, 'cp', wave=lambda a, v: 1 + .05 * v * np.cos(np.radians(a) * 9))
    add_panels(m, 'cp0', [(0, 3.2, .6, 4.6, 2.8, 3.3), (0, 8, 1.2, 4.6, 3, 3.9), (0, 14, 2.2, 4.4, 3, 4.6), (0, 18.5, 3.0, 4.2, 3, 4.8)], ((118, 180), (180, 242)), deco(bk, hem(0xa02832, .2, .9, .15)), red, 'cq', wave=lambda a, v: 1 + .09 * v * np.cos(np.radians(a) * 8), hems=(.5, 0))
    lt, hv = katana(13.5, blade_c=0x3a3a44, edge=0xd8d8e4, hilt=0x1a1a1e, wrap=0xa02832, guard=0x8a8478), greatsword(19, 0x4a4a54, 0x8a1a24, trim=0xb8a888); ally_weapon(m, 'light', lt, trail=((0, 3, 0), (0, 14.5, 0))); ally_weapon(m, 'heavy', hv, trail=((0, 5, 0), (0, 19, 0)))
    m.bone('backSword', 'chest', (0, 2, 3.6), (0, 0, 35), solo=True); put(m, 'backSword', hv, (90, 0, 0), (0, -8, 0)); m.add('backSword', ring(1.9, .07).mv(0, 0, .3), glow(0xff5a50, base=0x8a4440), local=True)
    with res(.55): pod(m, 'body', (-8.5, -3, 3.5), .7, stone=0x2c312c, lamp=0x9a1f1c)
    return m

def deserter(name, hairc, hairfn, acc=0xb07a30, visor=False, back=()):
    m = Human(name, Body()); b = m.b; su = deco(leather(0x1c1c22, .9, .1), seams((.25, .5, .75), (), (.72, .5, .2), .6, .07)); lth = leather(0x18181c, .8, .1); ar = metal(0x2a2a31, .55, .06, .15, .7, edgec=0x9a9aa4); ac = metal(acc, .6)
    m.head(face(extra=BL())); blindfold(m, 0, 0x18181c); hairfn(m, hairc)
    if visor: m.add('head', loft([(0, -6.05, .1, 2.06, 2.16, 2.3), (0, -5.0, .1, 2.08, 2.2, 2.2)], 20, 1), metal(0x2a2a30, .4)); m.add('head', loft([(0, -5.62, .1, 2.09, 2.2, 2.2), (0, -5.42, .1, 2.09, 2.21, 2.2)], 20, 1, arc=(-60, 60)), glow(0x50e0d8, base=0x50e0d8))
    m.torso(su, 1.05); m.arm(su, su, lth); m.leg(lambda c: mix(skin()(c), rgb(0x1a1a1e), sst(11.35, 11.25, c.P[:, 1]) + sst(9.95, 10.05, c.P[:, 1])) if False else su(c), su, lth, 1.0)
    m.lg('Leg', [(10.2, 1.32), (10.4, 1.4), (11.6, 1.32), (11.7, 1.2)], leather(0x6a4a44, .4), 14, 1); plate_armor(m, 0x26262c, acc)
    m.shell('chest', [(-1.0, .1), (-.4, .22, .3, .28), (1.4, .24, .42, .3), (2.4, .16, .2, .2)], deco(ar, seams((0, .32, .68), (1.4,), a=.7)), 18, sub=1); m.collar(ar, [(-.8, 1.8, 1.5, 1.5), (-1.9, 1.5, 1.4, 1.6), (-3.0, 1.75, 1.7, 1.9)], (48, 312)); m.belt('torso', 6.0, .8, .22, leather(0x2a2420), ac); m.shell('torso', [(5.0, .1), (7.4, .16), (9.0, .18)], su, 18, cap=(0, .4))
    for q in (1, -1): m.add('chest', box((q * 1.2, 1.0, 1.9), (.9, 2.4, 1.1), .25), ar); m.add('chest', cyl((q * 1.2, 2.4, 2.0), .3, .8, 9), glow(0x40d8c8, base=0x208878)); m.add('torso', box((q * 2.55, 7.4, 0), (.5, 1.9, 1.5), .16).rot(0, 0, q * -8, about=(q * 2.55, 7.4, 0)), ar)
    for i, (parts, rx, dx, dy) in enumerate(back): put(m, 'chest', parts, (90, 0, 0), (0, 0, 0), .72) if False else [m.add('chest', g.scl(.78).rot(90, 0, 0).mv(0, -6, 0).rot(0, 0, rx).mv(dx, 1.5 + dy, 3.4 + .35 * i), mt) for g, mt in parts]
    ds = dict(blade_c=0x4a4a54, edge=0xc0c4cc, hilt=0x1a1a1e, wrap=0x5a5650, guard=0x2a2a30); std_weapons(m, katana(15, **ds), [(g, mt) for g, mt in spear(27, 7, blade_c=0x5a5a66, trim=acc)], cannon(15, lamp=0x40e0d0))
    with res(.5): pod(m, 'body', (-8.5, -3, 3.5), .7, stone=0x33363a, lamp=0x4a4a50)
    return m
DK = dict(blade_c=0x4a4a54, edge=0xb8bcc4, hilt=0x1a1a1e, wrap=0x5a5650, guard=0x2a2a30)
def h8(m, c): hairdo(m, hair(c, 0x9a9aa6), ((-42, 2.0, .62, .2, -10), (-20, 1.35, .6, .15, 4), (0, 1.2, .58, .1, 14), (20, 1.4, .6, .15, 22), (42, 2.2, .62, .2, 28)), ((62, 3.6, .8, .0), (84, 3.7, .85, .1), (108, 3.6, .9, .2)), ((136, 3.3, .95, .3), (162, 3.1, .95, .3), (188, 3.1, .95, .3), (214, 3.3, .95, .3)), dyn=False, flare=.02)
def h22(m, c): hairdo(m, hair(c, 0x5a0e10, 0xff8a78), ((-46, 3.2, .66, .1, 0), (-22, 2.2, .66, .1, 12), (2, 1.9, .62, .15, 24), (26, 2.6, .66, .1, 32), (46, 3.3, .66, .1, 40)), ((64, 4.0, .82, .1), (86, 4.0, .9, .2), (110, 3.8, .95, .3)), ((138, 3.5, 1.0, .3), (164, 3.4, 1.0, .3), (190, 3.4, 1.0, .3), (216, 3.5, 1.0, .3)), dyn=False, flare=.02)
def h64(m, c):
    hm = hair(c, 0x5a4a3c, 0xd8c8b0); m.add('head', cap(1.05, -5.0, -6.6), hm)
    for az in range(-170, 180, 24): m.add('head', strand(az + 6, .55, .6, 62, 22 if abs(az) < 70 else 8, .1, .3, 1.08, az0=az * .8, t=.22), hm)
d8 = lambda: deserter('ally_yorha_8b', 0xf0eff2, h8, back=((katana(16, **DK), 28, .3, 0), (spear(24, 6, blade_c=0x50505a), 42, -.2, 0), (greatsword(17, 0x5a5a64, 0x2a2a30, trim=0x4a4a50), 145, 0, 1)))
d22 = lambda: deserter('ally_yorha_22b', 0xb0282a, h22, back=((greatsword(19, 0x6a6a74, 0x2a2a30, trim=0x4a4a50), -40, 0, 0), (katana(17, curve=.004, **DK), 70, 0, 2.5), (katana(17, curve=.004, **DK), 82, 0, 3.0)))
d64 = lambda: deserter('ally_yorha_64b', 0x8a7058, h64, visor=True, back=((cannon(17, 0x3a3a42), -38, 0, -1), (katana(17, curve=.004, **DK), 72, 0, 3.0)))

def commander():
    m = Human('ally_commander', Body()); b = m.b; sk = skin(); wh = cloth(0xf0ebe6, .28, .3, tint=0xffffff); cu = metal(0xc07a48, .4); lw = leather(0xf2eee8, .5, .05); br = 0xc07a48
    m.head(face(eye=0x5f8fae, brow=0xb89058, mood=1.0, lip=0xb8685c, lash=0x3a2a20)); hm = hair(0xe8c47c, 0xa87a3a, 0xfff4d0)
    hairdo(m, hm, ((-60, 4.2, .55, .5, -30), (-40, 2.6, .5, .4, -30), (30, 1.9, .5, .4, -8), (46, 3.6, .55, .5, -10), (62, 4.6, .5, .6, -10)), ((86, 1.0, .8, -.2),), (), capy=-4.0); m.add('head', ball((0, -7.1, 1.9), (1.0, .85, .85), 12, 8), hm); m.add('head', loft([(math.cos(a) * 1.05, -7.1 + .2 * math.sin(a), 1.9 + math.sin(a) * .95, .26, .3) for a in np.linspace(0, 6.283, 17)], 6, 1), cu)
    tailhair(m, 'ptail', (0, -7.2, 2.7), 17, hm, 8, 1.05, 30, curl=2.4, wavy=.55)
    m.torso(wh, 1.12, wh); m.arm(wh, wh, lw, 1.04); m.shell('chest', [(-1.1, .04), (0, .08), (1.4, .1), (3, .07), (4.6, .07)], deco(wh, seams((.5,), (), (.75, .48, .3), .8, .08), filigree(0xd8b8a0, -.6, 1.4, .6, 1.8, .1), hem(br, .14, .8)), 20)
    m.pair_('chest', ball((-1.0, .95, -.98), (1.12, 1.08, 1.02), 12, 7), deco(wh, filigree(0xd8b8a0, -1, 3, .4, 1.8, .1))); m.collar(deco(wh, hem(br, .3)), [(-.9, 1.4, 1.2, 1.3), (-1.8, 1.1, 1.05, 1.1), (-3.0, 1.2, 1.15, 1.2)]); m.add('chest', loft([(0, -1.6, -1.05, .9, .25), (0, -.7, -1.45, 1.1, .3), (0, .2, -1.7, .5, .15)], 9, 2, (.1, .1)), wh)
    m.sleeves(wh, 1.15, 1.25, end=6.0); m.sl('Forearm', [(5.3, .72), (5.25, .92), (6.2, .95), (6.25, .8)], deco(wh, hem(br, .14, .9)), 12, 1); m.add('leftArm', loft([(b.shx, .6, 0, .98, 1.05), (b.shx, 1.9, 0, .96, 1.03)], 14, 1), deco(wh, filigree(br, .2, 2.1, .9, 1.8, .13)))
    m.belt('torso', 5.2, .28, .16, leather(0xc07a48, .4), cu, -6); m.belt('torso', 6.4, .28, .3, leather(0xc07a48, .4), None, 9)
    leg = lambda c: mix(sk(c), rgb(0xf2eee8), sst(12.0, 12.1, c.P[:, 1])); m.leg(leg, lw, lw, 1.5); tb = deco(lw, band(0, .22, 0x3a2a30), filigree(br, 12.0, 13.6, .8, 1.6, .12)); m.lg('Leg', [(12.0, 1.2, 1.24), (12.3, 1.18, 1.22), (14.2, .94, .98), (15.4, .88, .93)], tb, 14, 2, (0, .5)); m.lg('Shin', [(15.4, .88, .93), (17.3, .98, .93, 1.06), (19.4, .75, .74, .82), (21.6, .55)], deco(lw, seams((.25,), (), (.75, .5, .3), .5, .06)), 14, 2, (.5, .05)); m.lg('Shin', [(21.2, .6), (21.5, .68), (21.8, .6)], cu, 12, 1)
    # long gown: closed hip wrap, high slit on her left, sweeping train
    S = [(0, 4.6, .05, 1.8, 1.2, 1.25), (0, 6.6, .05, 2.62, 1.7, 2.1), (0, 10.5, .2, 3.0, 2.2, 3.0), (0, 16, 1.0, 3.7, 2.7, 4.3), (0, 21, 2.2, 4.6, 3.3, 5.6), (0, 23.2, 3.0, 5.4, 3.9, 6.6)]; wv = lambda a, v: 1 + .09 * v * np.cos(np.radians(a) * 7)
    gw = deco(wh, hem(br, .16, .8, .2), lambda c, r: mix(r, rgb(br), .8 * (np.minimum(c.u, c.w - c.u) < .13))); add_panels(m, 'torso', S, ((-86, -30), (-30, 14), (76, 128), (128, 180), (180, 232), (232, 274)), gw, cloth(0xc8c8d4, .4), wave=wv, hems=(-3, -5.5, -2.4, .3, .3, -1.2), n=6)
    m.shell('torso', [(6.6, .06), (8.0, .1), (9.2, .1)], wh, 18, cap=(0, .4)); sab = katana(13, .34, .1, 0xe8eaf0, hilt=0xc07a48, wrap=0xf0ebe6, guard=0xc07a48); ally_weapon(m, 'sabre', sab, trail=((0, 3, 0), (0, 14, 0)))
    for g, mt in (((tube([(0, 0, 2.2), (0, 1.1, 1.2), (0, 1.1, -.4), (0, .2, -1.0)], .12, 6, 3)), cu),): m.add('sabre', g.rot(90, 0, 0), mt, local=True)
    m.bone('pod', 'body', (0, 0, 0)); return m

def oper(name, six):
    m = Human(name, Body()); b = m.b; sk = skin(); L = 0x17151d; bk = cloth(L, .25, .5, tint=0x6a6890); lth = leather(0x17161b, .85, .1)
    def lacef(c):                                                       # sheer lace: skin shows between dark lattice
        g = np.minimum(np.abs(((c.u * 1.5 + c.v * 1.5) % 1) - .5), np.abs(((c.u * 1.5 - c.v * 1.5) % 1) - .5)); r = mix(skin()(c) * .42, rgb(0x2a2740), .5); r = mix(r, rgb(L), sst(.1, .03, g) * .9); return mix(r, rgb(0x8a88b0), .3 * spec(c))
    lacef.ao = .5; em = filigree(0xb08a5a, -1.4, 1.2, .7, 1.7, .12); eye = 0x4fa39a if six else 0x7aa0a8
    m.head(face(eye=eye, brow=0xc8a868, lash=0x3a2a28, mood=-.6 if six else .5))
    # mouth veil hanging from a filigree frame
    vl = cloth(0x1a181c, .5, .4, ff=(2, .2)); bead = (lambda c, r: mix(r, rgb(0xe0b84a), sst(.16, .1, np.hypot(((c.u * 1.1) % 1 - .5) * 1.0, ((c.v * .62 + .5 * np.floor(c.u * 1.1)) % 1 - .5) * 1.3)))) if six else filigree(0x9a8050, -4, 0, .6, 2.2, .12)
    m.add('head', loft([(0, -4.7, .05, 1.94, 2.12, 1.6), (0, -4.35, .05, 1.9, 2.14, 1.6)], 18, 1, arc=(-92, 92)), metal(0x2a2826, .5)); m.add('head', loft([(0, -4.4, 0, 1.86, 2.1, 1), (0, -3.4, .05, 1.6, 1.95, 1), (0, -2.4, .15, 1.45, 1.75, 1), (0, -1.5 if six else -2.3, .2, 1.6, 1.8, 1)], 16, 2, arc=(-88, 88), wave=lambda a, v: 1 + .05 * v * np.cos(np.radians(a) * 11)), deco(vl, bead))
    if six:
        hm = hair(0xf0dc98, 0xb89850, 0xfffbe0); hairdo(m, hm, ((-46, 1.9, .6, .2, -26), (-26, 1.2, .55, .2, -12), (-8, 1.05, .55, .15, 2), (10, 1.05, .55, .2, 14), (28, 1.25, .55, .2, 26), (48, 2.0, .6, .2, 38)), ((70, 1.8, .8, .1), (95, 1.2, .9, -.1)), ((135, .6, 1.0, 0), (180, .5, 1.0, 0), (225, .6, 1.0, 0)))
        for q in (-1, 1): braid(m, 'braidL' if q > 0 else 'braidR', 'head', [(q * 1.95, -4.6, .7), (q * 2.3, -2.6, .6), (q * 2.15, .4, -.6), (q * 1.9, 4.2, -1.1)], .72, hm, cloth(0x1a181c), 8, dyn=(.12, .8, 1.0, .9, 0, 90 * q))
        m.add('head', loft([(2.2 * math.sin(a), -5.6 - 2.7 * math.cos(a), -.25 - .5 * math.cos(a), .14, .36) for a in np.linspace(-1.3, 1.3, 15)], 8, 1, (.1, .1)), cloth(0x26242a, .2, .6))
    else:
        hm = hair(0xe2c88e, 0x9a7a44, 0xfff4d0); hairdo(m, hm, ((-54, 2.6, .55, .1, -20), (-34, 1.4, .55, .15, -16), (-14, .8, .5, .2, -12), (16, 1.0, .6, .3, -10), (34, 1.8, .6, .25, -8), (54, 3.0, .55, .1, -4)), ((76, 2.0, .7, -.1),), ((120, 1.4, .9, -.2), (150, 1.2, 1.0, -.2), (180, 1.1, 1.0, -.2), (210, 1.2, 1.0, -.2), (240, 1.4, .9, -.2)), dyn=False)
        m.add('head', loft([(2.14 * math.sin(a), -5.7 - 2.6 * math.cos(a), -.5 - .3 * math.cos(a), .12, .24) for a in np.linspace(-1.35, 1.35, 15)], 8, 1, (.1, .1)), metal(0x222026))
    m.torso(deco(bk, em, seams((.3, .7), (), (.7, .6, .4), .5)), 1.02, lower=deco(lacef, lambda c, r: mix(r, rgb(L), sst(7.2, 7.4, c.P[:, 1])))); m.add('chest', loft([(0, -3.0, .24, .84, .84), (0, -2.2, .28, .86, .88), (0, -1.4, .22, 1.15, 1.02)], 14, 2), deco(bk, hem(0x9a8050, .12, .7)))
    m.arm(lacef, lacef, lth); m.sl('Arm', [(-1.15, .5), (-.8, .95), (.2, .98), (.9, .84), (1.0, .7)], deco(bk, hem(0x9a8050, .12, .7)), 12, 2, (.3, 0)); m.sl('Forearm', [(6.2, .62), (6.15, .85), (7.6, .72), (7.7, .56)], deco(bk, hem(0x9a8050, .1, .6)), 12, 1)
    m.leg(lacef, lth, lth, 1.5); m.lg('Leg', [(11.3, 1.2, 1.22), (11.6, 1.18, 1.22), (14.2, .92, .97), (15.4, .87, .92)], deco(bk, band(0, .25, 0x3a3444), hem(0x9a8050, .1, .6)), 14, 2, (0, .4)); m.lg('Shin', [(15.4, .87, .92), (17.3, .97, .92, 1.05), (19.4, .74, .73, .81), (21.5, .55)], deco(lth, seams((.25,), (), (.6, .5, .35), .5, .06)), 14, 2, (.4, .05))
    for q in (1, -1): m.pair_('torso', loft([(q * 1.3, 8.2, -1.35, .12, .05), (q * 1.35, 11.4, -1.25, .12, .05)], 5, 1), metal(0xb08a5a)) if q > 0 else None
    # short capelet skirt + side drape
    S = [(0, 4.4, .05, 1.72, 1.15, 1.15), (0, 6.2, .05, 2.5, 1.65, 1.95), (0, 8.4, .1, 3.1, 2.3, 2.7)]; add_panels(m, 'torso', S if six else [S[0], S[1], (0, 7.4, .1, 2.8, 2.0, 2.4)], ((-84, 0), (0, 84), (84, 180), (180, 276)), deco(bk, filigree(0x9a8050, 6.5, 8.6, .7, 1.7, .11), hem(0x9a8050, .12, .8)), cloth(0x3a3648), hems=(0, 0, 1.2, 1.2))
    m.bone('weapon', 'rightForearm', (-b.shx, b.wri + .95, 0), solo=True); tb = ((box((0, 0, 0), (.3, 2.4, 3.4), .12), metal(0x26262c)), (box((-.17, 0, 0), (.06, 2.0, 3.0), .02), glow(0x70d8e8, base=0x58b8cc)))
    for g, mt in tb: m.add('leftForearm', g.rot(0, 90, 0).rot(-60, 0, 0).mv(b.shx - .3, b.wri + .9, -1.3), mt)
    m.add('head', loft([(-2.05, -5.1, -.1, .12, .3), (-2.1, -4.2, -.7, .1, .12), (-1.5, -3.8, -1.9, .08, .1)], 6, 2), metal(0x2a2a30))
    with res(.55): pod(m, 'body', (-7.5, -1, -2), .62)
    return m
ALL = {'soldier': soldier, 'heavy': heavy, 'y2e': y2e, 'd8': d8, 'd22': d22, 'd64': d64, 'commander': commander, 'o21': lambda: oper('ally_operator_21o', False), 'o6': lambda: oper('ally_operator_6o', True)}
o21, o6 = ALL['o21'], ALL['o6']
if __name__ == '__main__':
    for k in sys.argv[1:] or ALL: build(ALL[k])
