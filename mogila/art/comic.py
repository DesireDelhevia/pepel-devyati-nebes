# Комикс: вступление и заставки глав. Крупные пиксельные кадры из тех же моделей
from tome import *
from tome import _
import land0, lands, boss, mobs
from mobs import LK
BK = boss.BK
def fig(rec, H_, look, clip, t, ppm, size, foot=10, wk=None, wind=(-1.6, 0, 0), warm=50, line=.05, el=.03, cx=0., vel=0., wl=None, amb=.13, key=(.42, -.62, .66), post=None, ws=1.):
    c = Char(rec, H_, dict(look, rk=dict(line=line, amb=amb, key=key))); cl = clip if not isinstance(clip, dict) else [(0, clip), (1.2, clip)]; f, m = c.clip(cl, [t], sc=dict(w=size[0], h=size[1], ppm=ppm, foot=foot, el=el, cx=cx), wind=wind, warm=warm, vel=vel); im, q = f[0], m[0]
    for k, g, a, l in ((wl, 'g2', 'a2', 'l2'), (wk, 'g', 'a', 'l')):
        if k is None: continue
        S_ = int(ppm * ws * 4.6); c_ = S_ // 2; s = rel(k).draw(S_, S_, ppm * ws * max(.35, q[l]), (c_, c_), math.radians(q[a]), 4); hh = max(2, int(ppm * .045)); s[c_ - hh:c_ + hh + 1, c_ - hh:c_ + hh + 1] = 0; over(im, s, int(q[g][0] - c_), int(q[g][1] - c_))
    return im
def rim(im, col, d=(1, -1), n=2, k=(.85, .4)):
    m = im[..., 3] > 0; o = im.copy(); C = np.array(hexc(col), float); c = m.copy()
    for i in range(n):
        s = np.zeros_like(m); H, W = m.shape; dx, dy = d[0] * (i + 1), d[1] * (i + 1); s[max(0, -dy):H - max(0, dy), max(0, -dx):W - max(0, dx)] = m[max(0, dy):H - max(0, -dy), max(0, dx):W - max(0, -dx)]; e = c & ~s; c &= s; o[e, :3] = (o[e, :3] * (1 - k[i]) + C * k[i]).astype(np.uint8)
    return o
def tint(im, col, k=.6, lo=0): o = im.copy(); C = np.array(hexc(col), float) / 255; o[..., :3] = np.clip(im[..., :3] * (1 - k) + im[..., :3] * C * k + lo, 0, 255).astype(np.uint8); return o
def silh(im, cols): P = np.array([hexc(c) for c in cols.split()], np.uint8); l = im[..., :3].astype(float).mean(-1) / 255; o = im.copy(); k = len(P) - 1; h, w = l.shape; q = np.clip((l * 1.5 * k + bay(h, w) * .8).astype(int), 0, k); o[..., :3] = P[q]; return o
def glowb(bg, x, y, r, col, a=.8, lv=8, pw=1.6, sy=1.):
    h, w = bg.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; d = np.hypot(xx - x, (yy - y) / sy) / r; v = np.clip(1 - d, 0, 1) ** pw * a; v = np.floor(v * lv + bay(h, w)) / lv; C = np.array(hexc(col), float); bg[..., :3] = np.clip(bg[..., :3] + C * np.clip(v, 0, 1)[..., None], 0, 255).astype(np.uint8); return bg
def rays(w, h, cx, cy, P, n=90, r0=60, seed=1, ds=.55):
    rg = np.random.RandomState(seed); yy, xx = np.mgrid[0:h, 0:w]; a = np.arctan2(yy - cy, xx - cx); d = np.hypot(xx - cx, yy - cy); q = ((a / (2 * np.pi) + .5) * n * 3).astype(int) % (n * 3); L = rg.uniform(0, 1, n * 3); W_ = rg.rand(n * 3) < ds; r = r0 * (.7 + 1.5 * L[q]); v = np.where(W_[q], np.clip((d - r) / 60, 0, 1), 0) * (.5 + .5 * L[q]); return rampd(v, pal(P), .7)
def dots(im, pts, col):
    for x, y, s in pts:
        x, y, s = int(x), int(y), int(s)
        if x < 0 or y < 0 or x >= im.shape[1] or y >= im.shape[0]: continue
        im[max(0, y):y + s, max(0, x):x + s, :3] = hexc(col)
def embers(im, n, cols, seed=1, box=None, tr=0):
    rg = np.random.RandomState(seed); h, w = im.shape[:2]; x0, y0, x1, y1 = box or (0, 0, w, h)
    for _ in range(n): x, y = rg.uniform(x0, x1), rg.uniform(y0, y1); s = rg.choice([1, 1, 1, 2, 2, 3]); dots(im, [(x, y, s)], cols[rg.randint(len(cols))])
def sw(k, ppm, ang, P=None, ss=4):
    r = rel(k); w = h = int(ppm * 3.4) + 8; return (r.draw(w, h, ppm, (w / 2, h / 2), math.radians(ang), ss) if P is None else mono(r, w, h, ppm, (w / 2, h / 2), math.radians(ang), pal(P), ss)), w, h
def stick(im, k, ppm, x, y, ang, P=None, dep=.62, rc=None, cut=True):
    """клинок, воткнутый в землю в точке x,y"""
    s, w, h = sw(k, ppm, ang + 180, P); a = math.radians(ang); 
    if rc: s = rim(s, rc)
    yy = int(y); o = np.zeros_like(im[..., :3]) if False else None; X, Y = int(x - math.cos(a + math.pi) * ppm * dep - w / 2), int(y + math.sin(a + math.pi) * ppm * dep - h / 2)
    if cut: s[max(0, yy - Y):] = 0
    over(im, s, X, Y)
def soil(im, top, P, seed=3, k=.6): h, w = im.shape[:2]; yy = np.arange(h)[:, None]; g = yy >= top[None]; tx = fbm(w, h, 40, 20, seed, 4); C = rampd(np.clip(.22 + (tx - .5) * 1.1 + k * np.exp(-(yy - top[None]) / 4), 0, 1), pal(P), .6); im[g, :3] = C[g]; return im
def frame(im, b=2, col=(5, 4, 8)): im = im.copy(); im[:b] = im[-b:] = 0; im[:, :b] = im[:, -b:] = 0; im[:b, :, :3] = im[-b:, :, :3] = col; im[:, :b, :3] = im[:, -b:, :3] = col; return im
def poly(im, P):
    """обрезать панель многоугольником (доли), прозрачное снаружи"""
    h, w = im.shape[:2]; m = np.zeros((h, w), np.uint8); q = np.array([(x * w, y * h) for x, y in P], np.int32); cv2.fillPoly(m, [q], 1); o = np.zeros((h, w, 4), np.uint8); o[..., :3] = im[..., :3]; o[..., 3] = m * 255; e = cv2.erode(m, np.ones((3, 3), np.uint8), borderValue=0); z = (m > 0) & (e == 0); o[z, :3] = (6, 4, 10); return o
_L = {}
def lay(k):
    if k not in _L: _L[k] = land0.layers() if k == 'tomb' else lands.ALL[k]()[0]
    return _L[k]
def back(k, w, h, cam=300, dy=-24, skip=(), moonx=None, moony=2, cl=20):
    L = lay(k); im = np.zeros((h, w, 3), np.uint8)
    for n, p in dict(sky=0, moon=.01, cloud=.03, far=.07, mid=.14, hill=.3, near=.55).items():
        if n in skip: continue
        a = L[n]
        if n == 'sky': over(im, np.tile(a, (1, 14, 1))[:, :w], 0, dy)
        elif n == 'moon': over(im, a, int(w * .6) if moonx is None else moonx, moony)
        else: q = np.roll(np.tile(a, (1, 2, 1)), -int(cam * p), 1); over(im, q[:, :w], 0, dy + (cl if n == 'cloud' else 0))
    return im
def grad(st, w=None, h=None): return sky(w or 8, h or 360, st)
ext('hairdk', '#05060e #0a0d1a #131a2e #202a48 #34446c #5c74a4')
HUM = dict(HERO, eye='ink')  # gradx
PN = {}
def P(n):
    def d(f): PN[n] = f; return f
    return d
@P('title')
def p_title():
    w, h = 800, 360; L = lay('tomb'); im = back('tomb', w, h, 260, 0, skip=('moon', 'hill', 'near')); M = moon(118, pal('#8e2c34 #b83c3a #e06a4a #f49a62 #ffc890 #ffeec8'), 9, hexc('#e8784e')); glowb(im, 500, 158, 330, '#a03420', .55); over(im, M, 500 - M.shape[1] // 2, 150 - M.shape[0] // 2); C = clouds(w, 200, pal('#2a1230 #4a1c3a #7a2c42 #b84c48 #f08a5c'), 23, 4, 9, .54, .2, (1, -1), 1., (.62, .26)); over(im, C, 0, 120); X = np.arange(w); q = L['hill']; over(im, np.roll(q, -640, 1)[:, :w], 0, 18)
    top = 318 - 40 * np.exp(-((X - 500) / 150) ** 4) + 5 * np.sin(X * .021) + 3 * np.sin(X * .07 + 1); D = '#0a0510 #150a18 #281020 #5a2028 #b84a38'
    for k, x, p, a in (('hv_moon', 690, 128, 74), ('sw_dawn', 296, 126, 104), ('hv_tiger', 776, 120, 98), ('sw_ash', 392, 92, 78), ('sw_crane', 612, 100, 98), ('hv_scythe', 196, 120, 96), ('hv_abyss', 70, 150, 82), ('sp_moon', 744, 120, 84)): stick(im, k, p, x, top[int(x)] + 6, a, '#0a0510 #150a18 #281020 #6a2830 #e07048', .74, '#ff9a60')
    for i in range(26): r = np.random.RandomState(i + 40); x = r.randint(0, w); stick(im, ['sw_iron', 'sw_reed', 'sw_ash', 'sp_ash', 'sw_rust', 'hv_cleaver'][r.randint(6)], r.uniform(36, 66), x, top[x] + 6, 90 + r.uniform(-24, 24), '#0a0510 #150a18 #281020 #5a2028 #c85a40', .7)
    q = P_(idle(0), yaw=64, lean=2, head=(4, -10), hr=(.20, -.44, -.30), wa=-46, hl=(-.12, -.48, .28), fr=(-.20, 0, 0, 0, -.12), fl=(.20, 0, 0, 0, .10)); f = fig(REC, 1.84, HERO, q, .9, 118, (420, 330), 8, 'sw_none', (-10, .5, 1.6), key=(.60, -.50, .62)); f = tint(f, '#a8809a', .55); f = rim(f, '#ffc080', (1, -1), 2); f = rim(f, '#ff8a50', (-1, -1), 1, (.7,)); over(im, f, 500 - 210, int(top[500]) - 311); glowb(im, 526, int(top[500]) - 311 + 86, 15, '#ff2a18', .9); soil(im, top + np.where(np.abs(X - 500) < 60, 3, 4), D, 5)
    for i in range(120): r = np.random.RandomState(i + 900); x = r.randint(0, w); g = r.randint(2, 7); s = r.choice([-1, 0, 1]); [dots(im, [(x + s * j // 3, top[x] + 4 - j, 1)], '#7a2c30' if j < g - 1 else '#d86a48') for j in range(g)]
    embers(im, 90, ['#ff8a4a', '#ffc070', '#ff5030', '#ffe0a0'], 3, (0, 30, w, 330)); return im
@P('i1')
def p_i1():
    w, h = 720, 300; im = back('tomb', w, h, 520, -46, moonx=90, moony=-10, skip=('near',)); X = np.arange(w); top = 252 - 26 * np.exp(-((X - 470) / 170) ** 2) + 4 * np.sin(X * .03) ; D = '#0c0612 #180c1c #2e1426 #6a2830 #c85a40'; r = Rel()
    stick(im, 'hv_abyss', 190, 560, top[560] + 8, 82, None, .66, '#ff9a60'); stick(im, 'sw_dawn', 118, 652, top[652] + 6, 100, None, .72, '#ff9a60'); stick(im, 'sp_moon', 128, 330, top[330] + 6, 94, None, .8, '#ff9a60'); stick(im, 'sw_crane', 96, 238, top[238] + 6, 76, None, .72, '#ff9a60'); stick(im, 'hv_scythe', 116, 130, top[130] + 6, 98, None, .74, '#ff9a60'); stick(im, 'sw_ash', 90, 40, top[40] + 6, 84, None, .72, '#ff9a60')
    q = P_(nidle_(0), yaw=60, lean=14, head=(-8, -6), hr=(.40, -.06, -.12), wa=None, cr=.3, hl=(.30, -.30, .14), el=(-.6, -.6, .5), fr=(-.16, 0, 0, 0, -.12), fl=(.20, 0, 0, 0, .10)); f = rim(fig(REC, 1.84, HUM, q, .9, 74, (260, 200), 6, None, (-3.4, .2, .3)), '#ffb070'); over(im, f, 488 - 130, int(top[490]) - 191); soil(im, top + 3, D, 5); embers(im, 30, ['#ff8a4a', '#ffc070'], 3); return im
def nidle_(p): return mobs.nidle(p)
@P('i2')
def p_i2():
    w, h = 560, 230; im = grad([(0, '#0a0610'), (.35, '#2a0c14'), (.65, '#7a1e18'), (.85, '#d85a24'), (1, '#ffb050')], w, h); X = np.arange(w)
    rec, H_, lk, wk, cl = LK['soldier']; run_ = (mobs.walkf(pidle(0)), .8)
    A = [fig(rec, H_, lk, run_, .1 + i * .17, 62, (250, 210), 6, wk, (-1.5, 0, 0)) for i in range(4)]
    for i, x in enumerate((10, 78, 146, 372, 440, 508)): f = rim(silh(A[i % 4], '#0a0610 #160a12 #301016 #5a1c1a'), '#ff9040', (-1 if x > 250 else 1, -1)); over(im, f, x - 100, 24 - (i % 2) * 5)
    for x, y, fl in ((65, 80, 1), (200, 77, -1), (425, 70, 1), (494, 78, -1)):
        glowb(im, x, y - 14, 84, '#ff7020', .8); L_ = Rel(); T = lambda *P: [(q[0] * fl,) + tuple(q[1:]) for q in P]; L_.add(bez(*T((0, -.16, 1), (-.17, .02), (-.15, .20), (-.22, .42, 1), (-.08, .30), (-.06, .74, 1), (.06, .36), (.17, .54, 1), (.17, .16), (.12, -.04)), n=8), 'flame', .16, 'round', None, 0); L_.add(bez(*T((0, -.10, 1), (-.10, .04), (-.05, .20), (-.02, .46, 1), (.05, .20), (.09, .04)), n=8), 'ggold', .10, 'round', None, .08); over(im, L_.draw(64, 84, 60, (32, 64), 0, 4), x - 32, y - 64)
    rec, H_, lk, wk, cl = BK['ba']; f = fig(rec, H_, lk, P_(idle(0), yaw=52, lean=4, head=(0, -24), hr=(.10, -.10, -.36), wa=128, er=(-.3, -.9, -.6), hl=(.02, -.62, .40), el=(-.8, -.5, .6), fr=(-.26, 0, 0, 0, -.2), fl=(.26, 0, 0, 0, .18)), .8, 70, (360, 330), 8, wk, (-1.5, 0, 0)); f = rim(f, '#ffa050', (-1, -1)); f = rim(f, '#ffa050', (1, -1), 1, (.6,)); over(im, f, 280 - 180, h - 318); embers(im, 60, ['#ff8a2a', '#ffc050', '#fff0a0'], 5); return im
@P('i3')
def p_i3():
    w, h = 340, 210; im = rays(w, h, 104, 100, '#2a0a0c #5a1410 #a83018 #e86a24 #ffb050', 60, 40, 4); glowb(im, 60, 190, 170, '#ff6a20', .7); f = bust(*BK['ba'][:3], ppm=205, w=w, h=h, yaw=44, hy=-14, lift=-.05); f = rim(f, '#ffd080', (-1, -1)); over(im, f, -52, 0); embers(im, 40, ['#ffb040', '#fff0a0'], 7); return im
@P('i4')
def p_i4():
    w, h = 340, 210; im = back('tomb', w, h, 700, -110, skip=('moon', 'near')); im = tint(im, '#5060a0', .6); f = bust(REC, 1.84, HUM, ppm=300, w=w, h=h, yaw=-40, hy=12, lift=-.02); over(im, rim(f, '#ff9a60', (1, -1)), -44, 0); return im
@P('i5')
def p_i5():
    w, h = 720, 290; im = rays(w, h, 360, 140, '#050307 #1a0308 #5a060e #c81a1c #ff5a3a #fff0e0', 110, 74, 8, .7); q = P_(G0, yaw=64, z=.02, x=0, lean=-26, tw=-10, head=(30, 6), hr=(-.10, -.28, -.42), wa=None, cr=.2, hl=(.10, -.24, .44), el=(-.6, -.4, .8), cl=.1, fr=(-.22, .04, 34, 0, -.12), fl=(.18, .10, 20, 0, .10)); f = fig(REC, 1.84, HUM, q, .5, 128, (430, 340), 20, None, (6, 0, 1.)); f = silh(f, '#050307 #180408 #48060c #9a1014 #e84030'); f = rim(f, '#fff0e0', (1, -1), 2); s, sw_, sh_ = sw('sw_none', 190, 8); s = silh(s, '#050307 #1a0610 #48060c #c01a1c #ff7050'); s = rim(s, '#fff0e0', (0, -1), 1); X, Y = 330 - sw_ // 2, 118 - sh_ // 2
    fr_ = s.copy(); fr_[:, sw_ // 2 + 60:] = 0; bk_ = s.copy(); bk_[:, :sw_ // 2 + 60] = 0; over(im, bk_, X, Y); over(im, f, 360 - 215 - 6, h - 330); over(im, fr_, X, Y); rg = np.random.RandomState(4)
    for i in range(150): a = rg.normal(.0, .5); d = rg.uniform(10, 260); dots(im, [(392 + math.cos(a) * d, 112 - math.sin(a) * d + d * d / 900, rg.choice([1, 2, 2, 3, 4]))], ['#c81a1c', '#ff5a3a', '#8a0c12'][rg.randint(3)])
    return im
@P('i6')
def p_i6():
    w, h = 560, 200; im = grad([(0, '#050308'), (.6, '#14060e'), (1, '#2a0a12')], w, h); glowb(im, 250, 100, 260, '#a01418', .7, sy=.6); s, sw_, sh_ = sw('sw_none', 330, 9); over(im, rim(s, '#ff7050', (0, -1), 1), 170 - sw_ // 2, 122 - sh_ // 2); embers(im, 50, ['#ff3a28', '#ff8060', '#a01418'], 9); return im
@P('i7')
def p_i7():
    w, h = 720, 150; r = Rel(); K = w / 7.2; r.add(rect(-3.8, -1, 3.8, 1), 'skin', .0, 'flat')
    im = np.zeros((h, w, 4), np.uint8); yy, xx = np.mgrid[0:h, 0:w]; u, v = (xx - w / 2) / 100, (h / 2 - yy) / 100; sh = .56 + .16 * v - .20 * np.exp(-((np.abs(u) - 1.55) / .8) ** 2 - ((v - .10) / .30) ** 2) - .15 * np.clip(np.abs(u) - 2.2, 0, 2) + .22 * np.exp(-((u - .06) / .18) ** 2) * (v < .5) - .25 * np.exp(-((u + .30) / .16) ** 2) * (v < .25) + (fbm(w, h, 30, 8, 3, 3) - .5) * .08; im[..., :3] = rampd(np.clip(sh, 0, 1), pal('#3f2231 #7c4a4e #a86a64 #cc927e #e8bca0 #f8dcc4'), .8); im[..., 3] = 255; im = tint(im, '#8a70b0', .45); glowb(im, 205, 78, 120, '#c01810', .6); glowb(im, 515, 78, 120, '#c01810', .6); e = Rel()
    for s in (1, -1):
        T = lambda L: [((s * p[0] * .92, p[1]) + tuple(p[2:])) for p in L]
        e.add(bez(*T([(.84, -.17, 1), (1.16, .06), (1.60, .20), (2.18, .14, 1), (1.84, -.12), (1.30, -.21)]), n=10), 'bone', .03, 'smooth', .1); e.add(circ((s * 1.42, -.01), .205), 'blood', .02, 'flat', None, .02); e.add(circ((s * 1.42, -.01), .165), 'gred', .02, 'flat', None, .025); e.add(circ((s * 1.42, -.01), (.038, .15)), 'ink', .02, 'flat', None, .04); e.add(circ((s * 1.42 + .07, .07), .032), 'white', .02, 'flat', None, .05)
        e.add(bez(*T([(.72, -.22, 1), (1.10, .05), (1.60, .20), (2.24, .13, 1), (2.42, .26, 1), (1.70, .40), (1.04, .20)]), n=10), 'ink', .03, 'smooth', .1, .06); e.add(strip(bez(*T([(.92, -.24), (1.30, -.31), (1.80, -.24), (2.1, -.04)])), (.01, .035, .03, .01)), 'leather', .02, 'round', None, .05); e.add(strip(bez(*T([(.50, .10), (1.10, .38), (1.95, .64), (2.75, .62)])), (.10, .22, .17, .02)), 'hairdk', .04, 'smooth', None, .05)
    for x0, x1, wd, z in ((-3.5, -2.55, .62, 1), (-2.9, -2.2, .34, 1), (-2.0, -1.86, .20, .7), (-1.15, -.62, .36, .55), (-.55, .10, .34, .35), (.35, .62, .22, .55), (.95, .92, .16, .3), (2.55, 2.32, .30, 1), (3.0, 2.62, .36, 1), (3.6, 3.05, .62, 1)): e.add(strip(bez((x0, .95), (x0 * .6 + x1 * .4, .3), (x1, -.75 * z)), (wd, wd * .8, .02)), 'hairdk', .05, 'smooth', None, .12)
    o = e.draw(w, h, 100, (w / 2, h / 2), 0, 4); over(im, o, 0, 0); im = im[..., :3]; glowb(im, 229, 76, 52, '#e01808', .42); glowb(im, 491, 76, 52, '#e01808', .42)
    for sx, d in ((229, -1), (491, 1)):
        for i in range(90): dots(im, [(sx + d * (22 + i), 76 - i * .16 + math.sin(i * .2) * 1.4, 2 if i < 40 else 1)], '#ff5a38' if i < 50 else '#c02818')
    return im
@P('i8')
def p_i8():
    w, h = 720, 324; im = grad([(0, '#050308'), (.5, '#160810'), (1, '#2c0c14')], w, h); n = fbm(w, h, 14, 8, 5, 5, .6, True); im = np.clip(im.astype(float) * (.55 + n[..., None] * .9), 0, 255).astype(np.uint8); glowb(im, 360, 170, 330, '#8a1014', .9, sy=.8); glowb(im, 360, 150, 130, '#ff4020', .5); C = rays(w, h, 360, 150, '#000000 #000000 #1a0408 #48080c #a01414', 70, 120, 6, .45); im = np.clip(im.astype(int) + C, 0, 255).astype(np.uint8)
    q = P_(idle(0), yaw=60, z=-.02, lean=-2, head=(-6, -18), hr=(.34, -.26, -.28), wa=-34, er=(-.6, -.8, -.4), hl=(-.24, -.40, .34), el=(-.8, -.4, .6), cl=.4, fr=(-.26, 0, 0, 0, -.13), fl=(.24, 0, 0, 0, .10)); f = fig(REC, 1.84, HERO, q, .9, 150, (520, 420), 8, 'sw_none', (-2.5, .4, 7.5), key=(.2, -.7, .5)); f = rim(f, '#ff6a40', (-1, 0), 2); f = rim(f, '#ff6a40', (1, 0), 2); over(im, f, 360 - 260, h - 396); embers(im, 170, ['#ff3a28', '#ff8060', '#ffc090', '#c01a1c'], 11); return im
@P('call')
def p_call():
    w, h = 460, 340; im = back('tomb', w, h, 420, -10, skip=('moon', 'near')); M = moon(96, pal('#5a1420 #8e2430 #c0403a #e2704a #f49a62 #ffc488'), 9, hexc('#d8503c')); glowb(im, 200, 140, 260, '#a01c18', .7); over(im, M, 200 - M.shape[1] // 2, 132 - M.shape[0] // 2); X = np.arange(w); top = 292 - 22 * np.exp(-((X - 200) / 130) ** 4) + 3 * np.sin(X * .04)
    for k, p, x, a in (('hv_abyss', 118, 60, 98), ('sw_dawn', 104, 118, 80), ('sp_moon', 116, 290, 97), ('hv_dragon', 116, 352, 82), ('sw_night', 92, 330, 104), ('hv_scythe', 100, 20, 84), ('sw_crane', 84, 262, 76), ('sw_ash', 78, 146, 101)): stick(im, k, p, x, top[min(x, w - 1)] + 6, a, None if k in ('hv_abyss', 'hv_dragon', 'sw_dawn') else '#0a0510 #150a18 #281020 #6a2830 #e07048', .74, '#ff9a60')
    from props import PR as PP; f, pw, ph, pp, kw = PP['stone']; r = Rel(); f(r); K_ = 1.62; W2, H2 = int(pw * K_), int(ph * K_); s = r.draw(W2, H2, pp * K_, (W2 / 2, H2 - 14 * K_), 0, 4, rim=(.75, -.4, .1)); s = glow(s, RAMP['gred'][2], 9, .7, [ID['gred']], r.oi, 4) if (r.oi == ID['gred']).any() else s; s = rim(s, '#ff9a60', (1, -1), 2); over(im, s, 200 - W2 // 2, int(top[200]) - H2 + int(14 * K_) + 6); glowb(im, 200, 190, 90, '#ff2a18', .45); soil(im, top + 3, '#0a0510 #150a18 #281020 #5a2028 #b84a38', 5); embers(im, 90, ['#ff3a28', '#ff8060', '#ffc090'], 12, (0, 40, w, 300)); return im
def card(name, reg, cam, dy, tn, k, rc, rc2, em, ppm, x, q, wk=None, wl=None, wind=(-3, 0, .6), ground=None, foot=0, key=(.55, -.50, .66), extra=None, gl=None, moonx=None, moony=2, size=(520, 400), seed=3, t=.9, dark=.3, cl=20):
    def d():
        w, h = 720, 324; im = back(reg, w, h, cam, dy, moonx=moonx, moony=moony, cl=cl, skip=('near',)); im = tint(im, tn, k); rec, H_, look, w0, cls = BK[name]
        if gl: glowb(im, *gl)
        f = fig(rec, H_, look, q, t, ppm, size, 8, wk or w0, wind, wl=wl or (w0 if cls == 'du' else None), key=key, ws=H_ / 1.84 * .92); f = tint(f, tn, dark); f = rim(f, rc, (1, -1), 2); f = rim(f, rc2, (-1, -1), 1, (.6,)); X = np.arange(w); top = 296 + 5 * np.sin(X * .02 + seed) + 2 * np.sin(X * .083)
        if extra: extra(im, 0, top)
        over(im, f, x - size[0] // 2, h - size[1] + 8 + foot); soil(im, top, ground, seed)
        if extra: extra(im, 1, top)
        embers(im, 70, em, seed); return im
    return d
def rainfx(im, st, top):
    if not st: return
    rg = np.random.RandomState(2)
    for _ in range(420): x, y, l = rg.randint(0, 720), rg.randint(0, 324), rg.randint(5, 16); c = ['#5a9ab8', '#8ac8d8', '#3a6a8a'][rg.randint(3)]; [dots(im, [(x + j // 4, y + j, 1)], c) for j in range(l)]
def petals(im, st, top):
    if not st: return
    rg = np.random.RandomState(4)
    for _ in range(70): x, y = rg.randint(0, 720), rg.randint(0, 300); c = ['#e84a3a', '#ff8a4a', '#a81c24'][rg.randint(3)]; dots(im, [(x, y, 3), (x + 2, y + 2, 2)], c)
def snowfx(im, st, top):
    if not st: return
    rg = np.random.RandomState(6); dots(im, [(rg.randint(0, 720), rg.randint(0, 324), rg.choice([1, 1, 2, 2, 3])) for _ in range(300)], '#e8f4ff')
PN['c2'] = card('rain', 'bamboo', 500, -40, '#70a0a8', .55, '#a8f0f0', '#5ab0c0', ['#a8f0f0', '#5ab0c0'], 124, 470, P_(mobs.ID0[BK['rain'][4]](0), yaw=52, head=(4, -14)), ground='#04100e #0a1e1a #123028 #28584a #6ab090', extra=rainfx, gl=(470, 130, 210, '#2a6a70', .7), wind=(-4, 0, .4))
PN['c3'] = card('abbot', 'snow', 420, -40, '#8aa0d8', .45, '#fff0d0', '#90c0ff', ['#ffffff', '#c0e0ff'], 94, 460, P_(mobs.ID0[BK['abbot'][4]](0), yaw=50, head=(0, -20), hr=(.36, -.34, -.24), wa=-82, er=(-.6, -.8, -.4), hl=(.20, -.42, .20)), ground='#1a2c58 #3a5a94 #7aa4d4 #c0dcf4 #ffffff', extra=snowfx, gl=(460, 130, 220, '#3a5aa0', .7), size=(560, 420))
PN['c4'] = card('actor', 'city', 640, -50, '#c080b0', .4, '#ffb070', '#c060e0', ['#ffb050', '#ff7040', '#c070ff'], 118, 470, P_(mobs.ID0[BK['actor'][4]](0), yaw=46, head=(8, -10)), ground='#0e0818 #1c1028 #301a3a #5a2c4a #c86a50', gl=(470, 120, 210, '#6a2a80', .7))
PN['c5'] = card('general', 'canyon', 260, -40, '#d08070', .4, '#ffc070', '#ff6040', ['#ffb050', '#ff6030'], 96, 460, P_(mobs.ID0[BK['general'][4]](0), yaw=50, head=(0, -22)), ground='#1a0810 #30101a #541e1e #a04a28 #ffb060', extra=petals, gl=(460, 130, 230, '#a03418', .6), size=(600, 420))
PN['c6'] = card('yin', 'gate', 520, -30, '#b0a8e0', .35, '#fff6d8', '#a0c8ff', ['#fff0c0', '#ffffff', '#c0d8ff'], 120, 470, P_(mobs.ID0[BK['yin'][4]](0), yaw=50, head=(0, -16)), ground='#3a3868 #5a5890 #8a88bc #c0bce0 #fff8e8', gl=(470, 120, 220, '#6a60a0', .5))
PN['c7'] = card('demon', 'abyss', 520, -40, '#a070d0', .4, '#ff6a40', '#c03060', ['#c070ff', '#ff5a40', '#8040c0'], 136, 460, P_(mobs.ID0[BK['demon'][4]](0), yaw=50, head=(0, -16)), ground='#08040e #140a20 #24123a #4a2070 #a050e0', gl=(460, 130, 230, '#6a1050', .8))
if __name__ == '__main__':
    import sys; sel = sys.argv[1].split(',') if len(sys.argv) > 1 else list(PN); O = []
    for k in sel:
        im = PN[k](); 
        if im.shape[2] == 3: im = rgba(im)
        os.makedirs(OUT + '/../c', exist_ok=True); n = savep(f'{OUT}/../c/{k}.png', im); O.append(im); print(k, im.shape, 'цветов', n, os.path.getsize(f'{OUT}/../c/{k}.png') // 1024, 'КБ')
    W_ = max(i.shape[1] for i in O); H_ = sum(i.shape[0] + 6 for i in O); S = np.zeros((H_, W_, 3), np.uint8); S[:] = 30; y = 0
    for i in O: over(S, i, 0, y); y += i.shape[0] + 6
    cv2.imwrite('/tmp/sheet.png', cv2.resize(S, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST)[..., ::-1])
