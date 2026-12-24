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
# ── предательство девяти, тайна сторожа, утро ──
@P('n1')
def p_n1():
    w, h = 720, 300; im = back('tomb', w, h, 640, -20, skip=('moon', 'near', 'hill')); M = moon(112, pal('#5a1020 #8e2028 #b83430 #d85a3a #f08a50 #ffc080'), 4, hexc('#c83028')); glowb(im, 360, 130, 330, '#8a1014', .7); over(im, M, 360 - M.shape[1] // 2, 124 - M.shape[0] // 2); X = np.arange(w); top = 262 - 30 * np.exp(-((X - 360) / 190) ** 2) + 3 * np.sin(X * .04)
    N = [('ba', 74, 0), ('general', 142, 1), ('abbot', 206, 0), ('rain', 268, 1), (None, 0, 0), ('yin', 452, 1), ('actor', 514, 0), ('mask', 572, 1), ('monk', 624, 0), ('soldier', 680, 1)]
    for k, x, up in N:
        if not k: continue
        rec, H_, lk, wk, cl = (BK.get(k) or LK[k]); big = k in BK; q = P_(mobs.ID0.get(cl, idle)(0), yaw=60, head=(0, 10)); 
        if up: q = P_(q, hr=(.20, .34, -.30), wa=58, er=(-.4, -.6, -.6))
        f = fig(rec, min(H_, 2.2), lk, q, .7, 62, (260, 260), 8, wk, (-2, 0, .3), wl=wk if cl == 'du' else None, ws=(min(H_, 2.2) / 1.84 * .92 if big else 1.)); f = f if x < 360 else f[:, ::-1]; f = rim(silh(f, '#08040a #120610 #240a16 #3c0f1c'), '#ff7048', (1 if x < 360 else -1, -1), 2); over(im, f, x - 130, int(top[x]) - 250)
    q = P_(G0, yaw=70, z=-.36, lean=20, head=(24, 0), hr=(.26, -.30, -.26), wa=-78, hl=(.10, -.44, .30), fr=(-.34, .02, 60, 0, -.12), fl=(.16, 0, 0, 0, .12)); f = fig(*BK['demon'][:3], q, .8, 74, (260, 220), 8, 'sw_none', (-3, 0, .6)); f = rim(f, '#ffb080', (0, -1), 2); over(im, f, 360 - 130, int(top[360]) - 208); soil(im, top + 3, '#08040a #140810 #280e18 #6a2028 #c8503a', 5); embers(im, 90, ['#ff5030', '#ff9060', '#c01a1c'], 6); return im
@P('n2')
def p_n2():
    w, h = 340, 190; im = grad([(0, '#0a0408'), (.5, '#3a0a12'), (1, '#a02418')], w, h); glowb(im, 170, 210, 220, '#ff5020', .8, sy=.7); X = np.arange(w)
    for i, (k, x, a) in enumerate((('sw_dawn', 60, 70), ('sw_night', 100, 112), ('hv_moon', 150, 82), ('sw_iron', 196, 104), ('sp_ember', 236, 88), ('sw_crane', 286, 66))): stick(im, k, 86, x, 176, a, None, .62, '#ffb050')
    v = fbm(w, h, 9, 6, 3, 5); yy = np.arange(h)[:, None]; lav = np.clip((yy - 128) / 40 + (v - .5) * 1.6, 0, 1); C = rampd(lav * .9, pal('#3a0a12 #a01c10 #f05a18 #ffb040 #fff0a0'), .8); m = lav > .22; im[m, :3] = C[m]; embers(im, 60, ['#ffb040', '#fff0a0', '#ff6a20'], 8); return im
def maskR(cr=True):
    r = Rel(); r.add(bez((0, .62, 1), (-.40, .52), (-.46, .06), (-.30, -.42), (0, -.66), (.30, -.42), (.46, .06), (.40, .52), (0, .62, 1), n=10), 'silkw', .22, 'round', None, 0)
    for s in (1, -1): r.add(bez((s * .08, .06, 1), (s * .20, .18), (s * .38, .14, 1), (s * .22, .04), n=8), 'black', 0, 'flat', None, .23); r.add(strip([(s * .22, .02), (s * .20, -.34)], (.05, .02)), 'red', 0, 'flat', None, .235); r.add(strip(bez((s * .06, .30), (s * .22, .38), (s * .40, .28)), (.03, .06, .01)), 'black', 0, 'flat', None, .23)
    r.add(bez((-.16, -.34, 1), (0, -.28), (.16, -.34, 1), (0, -.44), n=8), 'red', .02, 'round', None, .23); r.add(circ((0, .42), .05), 'gold', .03, 'round', None, .22)
    if cr: r.add(strip([(.02, .62), (.10, .30), (-.02, .10), (.12, -.10), (.02, -.30), (.10, -.64)], (.035, .025, .03, .02, .02)), 'black', 0, 'flat', None, .25); r.add(strip([(-.02, .10), (-.24, -.06), (-.42, .0)], (.02, .015, .01)), 'black', 0, 'flat', None, .25)
    return r
@P('t1')
def p_t1():
    w, h = 560, 240; X = np.arange(w); yy = np.arange(h)[:, None]; fold = np.sin(X * .19 + np.sin(X * .031) * 3) * .5 + .5; v = .18 + .42 * fold[None] + .10 * np.sin(yy * .02); v = v * (.35 + .65 * np.exp(-((X[None] - 210) / 170) ** 2)); im = rampd(np.clip(np.broadcast_to(v, (h, w)), 0, 1), pal('#12040c #2c0814 #5a0e1c #921a24 #d03a30'), .7); glowb(im, 210, 30, 260, '#ffb060', .35, sy=1.5); fl = yy >= 208; im[208:] = rampd(np.clip(.3 + .5 * np.exp(-((X[None] - 210) / 130) ** 2) - ((yy[208:] - 208) % 11 < 1) * .3, 0, 1), pal('#1a0a10 #3a1a18 #6a3424 #a86038 #f0b070'), .6)
    q = P_(G0, yaw=60, z=-.36, lean=24, head=(30, 0), hr=(.16, -.10, -.18), wa=None, cr=.4, hl=(.18, -.16, .16), er=(-.6, -.8, -.4), el=(-.6, -.8, .4), fr=(-.34, .02, 60, 0, -.12), fl=(.16, 0, 0, 0, .12)); f = fig(*BK['actor'][:3], q, .8, 92, (320, 260), 8, None, (-1, 0, 0)); f = rim(f, '#ffd090', (0, -1), 2); over(im, f, 210 - 160, 214 - 250)
    M = maskR().draw(220, 220, 118, (110, 110), math.radians(-24), 4); M = rim(M, '#ffe0b0', (-1, -1), 2); over(im, M, 330, 26); rg = np.random.RandomState(3)
    for i in range(16): a = rg.uniform(0, 6.28); d = rg.uniform(90, 130); r = Rel(); s = rg.uniform(.05, .12); r.add(np.array([(-s, -s * .6), (s * .8, -s), (s * .3, s)]), 'silkw', .03, 'ridge'); over(im, r.draw(34, 34, 100, (17, 17), a, 4), int(440 + math.cos(a) * d) - 17, int(136 + math.sin(a) * d * .8) - 17)
    return im
@P('t2')
def p_t2():
    w, h = 340, 210; im = rays(w, h, 150, 95, '#120a1c #2a1240 #4a1e6a #7a3a9a #c08ae0', 50, 60, 4); L = dict(HUM, eye='gred', mat=dict(HERO.get('mat', {}), torso='violet', uarm='violet'), coat=None); L.pop('coat', None); f = bust(REC, 1.84, dict(HUM, lapel='white', inner='black', mat={**HERO.get('mat', {}), 'torso': 'violet', 'uarm': 'violet'}), ppm=300, w=w, h=h, yaw=40, hy=8, lift=-.02); f = tint(f, '#c8b8f0', .5); f = rim(f, '#e0b0ff', (-1, -1), 2); over(im, f, -30, 0); r = maskR().draw(120, 120, 74, (60, 60), math.radians(30), 4); over(im, r[:, :], 222, 96); return im
@P('t3')
def p_t3():
    w, h = 340, 210; im = rays(w, h, 180, 95, '#050308 #14060c #3a0a10 #7a1418 #c02a24', 60, 70, 9); f = bust(REC, 1.84, HERO, ppm=300, w=w, h=h, yaw=-36, hy=2, lift=-.02); f = rim(f, '#ff8060', (1, -1), 2); over(im, f, -10, 0); return im
@P('t4')
def p_t4():
    w, h = 720, 300; im = back('tomb', w, h, 200, -30, skip=('moon', 'near', 'hill')); M = moon(120, pal('#8e2c34 #b83c3a #e06a4a #f49a62 #ffc890 #ffeec8'), 9, hexc('#e8784e')); over(im, M, 560 - M.shape[1] // 2, 128 - M.shape[0] // 2); X = np.arange(w); top = 262 - 26 * np.exp(-((X - 560) / 170) ** 2) + 3 * np.sin(X * .03); G = [(60, 34, 'sw_reed'), (124, 40, 'sp_ash'), (190, 47, 'sw_rust'), (262, 55, 'sw_ash'), (342, 64, 'hv_cleaver'), (432, 76, 'sw_iron')]
    for i, (x, p, k) in enumerate(G):
        q = P_(mobs.nidle(0), yaw=60, lean=12, head=(-6, -6), hr=(.40, -.10, -.12), wa=None, cr=.3, hl=(.28, -.30, .14), el=(-.6, -.6, .5)); f = fig(REC, 1.84, HUM, q, .9, p, (int(p * 3), int(p * 2.7)), 4, None, (-2, 0, .2)); c = i / len(G); f = silh(f, '#2a1024 #3a1830 #54243c #743448'); f = rim(f, '#c86a50', (1, -1), 1, (.6,)); f[..., 3] = np.where(f[..., 3] > 0, (bay(*f.shape[:2]) < .34 + c * .7) * 255, 0); stick(im, k, p * 1.1, x + p * .55, top[min(w - 1, int(x + p * .55))] + 4, 96, '#1a0a18 #2a1024 #4a2034 #8a4048', .7, '#c86a50'); over(im, f, x - int(p * 1.5), int(top[x]) - int(p * 2.7) + 6)
    q = P_(idle(0), yaw=58, lean=2, head=(2, -10), hr=(.20, -.44, -.30), wa=-46, hl=(-.12, -.48, .28), fr=(-.20, 0, 0, 0, -.12), fl=(.20, 0, 0, 0, .10)); f = fig(REC, 1.84, HERO, q, .9, 98, (380, 290), 8, 'sw_none', (-6, .4, 1)); f = rim(tint(f, '#a8809a', .45), '#ffc080', (1, -1), 2); over(im, f, 566 - 190, int(top[566]) - 276); soil(im, top + 3, '#0a0510 #150a18 #281020 #5a2028 #b84a38', 5); embers(im, 60, ['#ff8a4a', '#ffc070'], 3); return im
DAWN = [(0, '#3a4a8c'), (.24, '#7a6ca8'), (.46, '#d88a98'), (.64, '#ffb888'), (.8, '#ffdca0'), (1, '#fff4c8')]
def dawn(w, h, sx=420, sy=170, cam=300, dy=-10):
    im = grad(DAWN, w, h); glowb(im, sx, sy, 300, '#ffb060', .5); M = lands.sun(46, '#fff2c8 #fff6d8 #fffae6 #fffdf4 #ffffff #ffffff', '#ffe8b8', 15); over(im, M, sx - M.shape[1] // 2, sy - M.shape[0] // 2); C = clouds(w, 200, pal('#c07a98 #e8a098 #ffc8a0 #ffe8b8 #fffbe8'), 31, 4, 9, .50, .2, (1, 1), 1., (.55, .3)); over(im, C, 0, 0); L = lay('tomb')
    for n, p, c, k in (('far', .07, '#ffc8a0', .62), ('mid', .14, '#e8a088', .60), ('hill', .3, '#c88080', .55)): a = np.roll(L[n], -int(cam * p), 1)[:, :w].copy(); C_ = np.array(hexc(c), float); a[..., :3] = (a[..., :3] * (1 - k) + C_ * k).astype(np.uint8); over(im, a, 0, dy)
    return im
def dew(im, pts, col='#ffffff'):
    for x, y, s in pts: dots(im, [(x - s, y, 1), (x + s, y, 1), (x, y - s, 1), (x, y + s, 1), (x, y, 2)], col); dots(im, [(x - i, y, 1) for i in range(1, s)] + [(x + i, y, 1) for i in range(1, s)], '#ffe8c0')
@P('e1')
def p_e1():
    w, h = 720, 300; im = dawn(w, h, 430, 176, 420, -14); X = np.arange(w); top = 256 - 24 * np.exp(-((X - 470) / 170) ** 2) + 3 * np.sin(X * .035); D = '#5a3040 #8a4a50 #b86a5a #e8a070 #ffe0a0'
    for k, p, x, a in (('hv_abyss', 170, 610, 96), ('sw_dawn', 118, 300, 80), ('sp_moon', 128, 216, 95), ('sw_crane', 96, 690, 78), ('hv_dragon', 130, 120, 84), ('sw_night', 100, 40, 102), ('sw_ash', 84, 370, 99)): stick(im, k, p, x, top[x] + 6, a, None, .72, '#fff0c0'); dew(im, [(x + 3, top[x] - p * .5, 5), (x - 2, top[x] - p * .28, 3)])
    q = P_(idle(0), yaw=60, lean=1, head=(2, -14), hr=(.12, -.10, -.34), wa=128, er=(-.3, -.9, -.6), hl=(-.02, -.56, .26), fr=(-.18, 0, 0, 0, -.12), fl=(.18, 0, 0, 0, .10)); f = fig(*BK['demon'][:3], q, .9, 92, (360, 290), 8, 'sw_none', (-4, .3, .6)); f = rim(f, '#fff0c0', (-1, -1), 2); over(im, f, 470 - 180, int(top[470]) - 276); soil(im, top + 3, D, 5); return im
@P('e2')
def p_e2():
    w, h = 560, 200; im = dawn(w, h, 120, 60, 900, 40); s, sw_, sh_ = sw('sw_none', 330, 6); over(im, rim(s, '#fff4d0', (0, -1), 2), 180 - sw_ // 2, 122 - sh_ // 2); rg = np.random.RandomState(5)
    for i in range(16): x = rg.randint(226, 416); y = 121 - (x - 210) * .12 + rg.randint(-11, 12); r = Rel(); r.add(circ((0, 0), .032), 'ice', .03, 'round'); over(im, r.draw(20, 20, 100, (10, 10), 0, 4), int(x) - 10, int(y) - 10)
    dew(im, [(262, 108, 8), (352, 96, 7), (410, 92, 5)]); return im
@P('e3')
def p_e3():
    w, h = 720, 324; im = dawn(w, h, 250, 190, 100, 0); X = np.arange(w); top = 286 - 20 * np.exp(-((X - 430) / 200) ** 2) + 3 * np.sin(X * .03); f = fig(*BK['demon'][:3], sample(CL['com']['sit'][0], .3, True), .3, 118, (460, 330), 8, None, (-2.5, .2, .3)); stick(im, 'sw_none', 150, 540, top[540] + 6, 84, None, .70, '#fff0c0'); stick(im, 'sw_crane', 120, 640, top[640] + 6, 100, None, .72, '#fff0c0'); stick(im, 'hv_tiger', 150, 700, top[700] + 6, 80, None, .72, '#fff0c0'); stick(im, 'sw_dawn', 120, 90, top[90] + 6, 96, None, .72, '#fff0c0'); stick(im, 'sp_guard', 130, 170, top[170] + 6, 86, None, .8, '#fff0c0'); f = rim(f, '#fff0c0', (-1, -1), 2); over(im, f, 410 - 230, int(top[410]) - 316); dew(im, [(546, 150, 8), (532, 196, 5), (640, 196, 6), (92, 190, 6)]); soil(im, top + 3, '#5a3040 #8a4a50 #b86a5a #e8a070 #ffe0a0', 5); return im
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
# ── ступени: своя картина на каждый прорыв ──
def smoke(w, h, st, seed=3, sx=120, sy=70, k=1.1): n = fbm(w, h, sx, sy, seed, 5, .56); n = (n - n.min()) / (n.max() - n.min()); return n
def paint(v, P, lv=.8): return rampd(np.clip(v, 0, 1), pal(P), lv)
def eyes(im, x, y, d, s, col='#ff3018', P='#4a0608 #a81410 #f04a1c #ffb040 #fff2b0', sl=.34):
    """пара горящих глаз с узким зрачком: x, y — середина, d — половина расстояния, s — полуширина глаза"""
    for q in (-1, 1): glowb(im, x + q * d, y, s * 2.6, col, .8, sy=.7)
    h, w = im.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]
    for q in (-1, 1):
        u = (xx - x - q * d) * q / s; v = (yy - y) / s + sl * u; up = .40 * np.clip(1 - np.abs(u + .1) ** 1.7, 0, 1) - .05; dn = .27 * np.clip(1 - np.abs(u - .1) ** 2.2, 0, 1); m = (np.abs(u) < 1) & (v > -up) & (v < dn); t = np.where(v < 0, -v / np.maximum(up, .02), v / np.maximum(dn, .02)); r = np.hypot(u * 1.15, v * 1.9); c = 1.02 - r * .62 - np.clip(t, 0, 1) ** 3 * .45 - (v < -up + .07) * .3; pu = np.abs(u) < .075 * np.clip(1 - (v / .30) ** 2, 0, 1) + .012; c = np.where(pu, .02, c); C = rampd(np.clip(c, 0, 1), pal(P), .7); im[m, :3] = C[m]; e = (np.abs(u) < 1.02) & (v > -up - 2.2 / s) & (v <= -up); im[e, :3] = hexc('#12030a')
def look(im, L, my, col='#ff3a20', core='#ffd0a0', dk='#1c0a12', lip='#6a3038'):
    """мелкое лицо: брови, горящие глаза, рот. L — [(x, y, ширина)] глаз, my — (x, y, ширина) рта"""
    for i, (x, y, k) in enumerate(L): glowb(im, x + k / 2, y, 7, col, .55); dots(im, [(x + j, y - 2 - (1 if (j < k - 1) == (i == 1) and k > 2 and j in (0, k - 1) else 0), 1) for j in range(-1, k + 1)], dk); dots(im, [(x + j, y - 1, 1) for j in range(k)], dk); dots(im, [(x + j, y, 1) for j in range(k)] + [(x + j, y + 1, 1) for j in range(k)], col); dots(im, [(x + k // 2, y, 1)], core)
    dots(im, [(my[0] + j, my[1], 1) for j in range(my[2])], lip)
def side(st='#ffb070', *a): return a
def heroF(q, ppm, size, wk='sw_none', wind=(-4, .3, 1), key=(.55, -.5, .66), t=.9, dem=0, foot=8): return fig(*((REC, 1.84, HERO) if not dem else BK['demon'][:3]), q, t, ppm, size, foot, wk, wind, key=key)
STAND = lambda **o: P_(idle(0), **{**dict(yaw=58, lean=1, head=(2, -10), hr=(.20, -.44, -.30), wa=-46, hl=(-.12, -.48, .28), fr=(-.20, 0, 0, 0, -.12), fl=(.20, 0, 0, 0, .10)), **o})
@P('r1')
def p_r1():   # Пробуждённый: в темноте открылись глаза больше неба
    w, h = 720, 324; n = smoke(w, h, 0, 11, 150, 60); yy, xx = np.mgrid[0:h, 0:w]; d = np.hypot((xx - 480) / 300, (yy - 120) / 170); im = paint(.62 - d * .52 + (n - .5) * .75, '#050308 #0c0610 #1a0a18 #34101e #5e1824 #8a2428'); eyes(im, 486, 106, 104, 74); X = np.arange(w); top = 288 - 18 * np.exp(-((X - 486) / 90) ** 2) + 2 * np.sin(X * .05)
    f = fig(REC, 1.84, HERO, sample(CL['com']['sit'][0], .3, True), .3, 78, (300, 220), 8, None, (-1.2, .2, .3), key=(.1, -.3, 1.)); f = rim(tint(f, '#7a5068', .5), '#ff5a38', (0, -1), 2); over(im, f, 486 - 150, int(top[486]) - 208); soil(im, top + 3, '#050308 #0e060e #1e0c16 #4a1620 #a83428', 5); embers(im, 60, ['#ff3a28', '#ff8060', '#a01418'], 11); return im
@P('r2')
def p_r2():   # Голос клинка: Безымянный гудит, остальные отвечают
    w, h = 720, 324; yy, xx = np.mgrid[0:h, 0:w]; d = np.hypot(xx - 480, (yy - 118) * 1.05); n = smoke(w, h, 0, 5, 110, 60); wv = np.clip(np.cos(d / 13.) * 2.2 - 1.1, 0, 1) * np.clip(1.15 - d / 330, 0, 1); im = paint(.30 - d / 900 + (n - .5) * .35 + wv * .52, '#06050c #0e0c1c #1c1a38 #343a68 #5a78a8 #a8d8f0'); glowb(im, 480, 118, 170, '#3a6ab0', .8); X = np.arange(w); top = 290 + 3 * np.sin(X * .03); rg = np.random.RandomState(4)
    for i, k in enumerate(('sw_dawn', 'sp_moon', 'hv_dragon', 'sw_night', 'hv_scythe', 'sw_crane', 'sp_ember', 'hv_tiger', 'sw_ash', 'sw_iron')): a = i / 10 * 6.283 + .32; R = 150 + (i % 3) * 22; x, y = 480 + math.cos(a) * R * 1.35, 122 - math.sin(a) * R * .78; s_, sw_, sh_ = sw(k, 62, math.degrees(a) + 180 if False else 90 + math.cos(a) * 34); s_ = rim(tint(s_, '#8ab0e8', .4), '#c0f0ff', (0, -1), 1); y < 280 and over(im, s_, int(x) - sw_ // 2, int(y) - sh_ // 2)
    stick(im, 'sw_none', 196, 480, 292, 90, None, .60, '#b0f0ff'); q = P_(G0, yaw=66, z=-.36, lean=14, head=(-14, 0), hr=(.42, .06, -.10), wa=None, cr=.2, er=(-.5, -.8, -.4), hl=(.10, -.40, .24), fr=(-.34, .02, 60, 0, -.12), fl=(.16, 0, 0, 0, .12)); f = fig(REC, 1.84, HERO, q, .8, 104, (300, 240), 8, None, (-2.4, .3, .5), key=(.8, -.2, .5)); f = rim(tint(f, '#90a8d8', .35), '#b0f0ff', (1, -1), 2); over(im, f, 424 - 150, 290 - 230); soil(im, top + 3, '#06050c #0e0c1c #1c1a38 #3a4478 #7ab0d8', 5); embers(im, 70, ['#a8f0ff', '#5aa0d8', '#e0ffff'], 8); return im
@P('r3')
def p_r3():   # Железная воля: сталь ломается о него
    w, h = 720, 324; im = rays(w, h, 486, 150, '#0a0c12 #161a24 #2a323e #4a5664 #8a98a4 #e0ecf0', 84, 92, 13, .5); im = tint(im, '#8090a8', .35, -14); glowb(im, 486, 150, 190, '#506078', .6); X = np.arange(w); top = 292 + 3 * np.sin(X * .04 + 1); rg = np.random.RandomState(8)
    f = heroF(STAND(yaw=44, lean=-2, head=(4, -20), hr=(.30, -.42, -.30), wa=-72, hl=(-.26, -.40, .30), el=(-.6, -.4, .8), fr=(-.26, 0, 0, 0, -.14), fl=(.26, 0, 0, 0, .12)), 134, (460, 360), wind=(-6, .3, 1.4)); f = rim(tint(f, '#a0b0c8', .22), '#f0fcff', (1, -1), 2); f = rim(f, '#90a8c0', (-1, -1), 1)
    for i, k in enumerate(('sp_guard', 'sw_iron', 'hv_cleaver', 'sp_ash', 'sw_reed', 'sw_rust', 'sw_ash')):
        a = -.62 + i * .74 if i < 4 else math.pi - .5 + (i - 4) * .5; R = 142; x, y = 486 + math.cos(a) * R, 150 - math.sin(a) * R * .86; s_, sw_, sh_ = sw(k, 104, math.degrees(a) + 180); m = s_.copy(); yy, xx = np.mgrid[0:sh_, 0:sw_]; ax = (xx - sw_ / 2) * math.cos(a) - (yy - sh_ / 2) * math.sin(a); m[ax < -30 - rg.randint(0, 9) + (np.sin(yy * .9 + xx * .4) * 3)] = 0; over(im, rim(m, '#ffffff', (0, -1), 1), int(x + math.cos(a) * 34) - sw_ // 2, int(y - math.sin(a) * 34) - sh_ // 2)
        for _ in range(16): b = a + rg.normal(0, .5); e = rg.uniform(50, 118); r = Rel(); z = rg.uniform(.05, .17); y_ = z * rg.uniform(.16, .34); r.add(np.array([(-z, 0), (-z * .3, y_), (z, y_ * .2), (z * .2, -y_)]), ['steel', 'steel', 'silver'][rg.randint(3)] if 'silver' in RAMP else 'steel', .02, 'ridge'); over(im, r.draw(38, 38, 100, (19, 19), b + rg.normal(0, .5), 4), int(486 + math.cos(b) * e) - 19, int(150 - math.sin(b) * e) - 19)
    over(im, f, 486 - 230, int(top[486]) - 346); soil(im, top + 3, '#0a0c12 #161a24 #2a323e #5a6878 #b8c8d4', 5); embers(im, 60, ['#ffffff', '#ffd890', '#a0b8c8'], 9); return im
@P('r4')
def p_r4():   # Тень демона: стена освещена снизу, тень не его
    w, h = 720, 324; X = np.arange(w); yy, xx = np.mgrid[0:h, 0:w]; n = fbm(w, h, 26, 20, 9, 4); br = ((yy // 26) % 2) * 34; jt = ((yy % 26) < 2) | (((xx + br) % 68) < 2); d = np.hypot((xx - 470) / 350, (yy - 230) / 290); im = paint(1.06 - d * .80 + (n - .5) * .35 - jt * .16, '#0c0508 #240c10 #4e1a14 #8e3a1c #d07a34 #f8c070')
    S = fig(*BK['demon'][:3], STAND(yaw=58, head=(6, -14), hr=(.34, -.10, -.34), wa=38), .9, 140, (640, 400), 8, 'sw_none', (-5, .4, 1.2)); S[..., :3] = 255; a = np.zeros((h, w, 3), np.uint8); over(a, S, 560 - 320, 306 - 392); a = a[..., 0] > 0; q = bay(h, w) < .93; im[a & q] = (im[a & q] * .16 + np.array([12, 3, 8]) * .84).astype(np.uint8); glowb(im, 575, 68, 16, '#ff2010', .9); dots(im, [(571, 67, 3), (580, 67, 3)], '#ff6040')
    glowb(im, 350, 300, 130, '#ff8a30', .8); top = 300 + 2 * np.sin(X * .05); f = heroF(STAND(yaw=112, lean=0, head=(0, -4), hr=(.16, -.46, -.24), wa=-70, hl=(-.10, -.50, .24)), 78, (300, 240), wind=(-2, .2, .6), key=(-.7, .2, .5)); f = rim(tint(f, '#c08060', .3), '#ffc070', (-1, -1), 2); over(im, f, 424 - 150, int(top[424]) - 230); soil(im, top + 3, '#0c0508 #240c10 #4e1a14 #a04a20 #f0a050', 5)
    for x in (330, 346, 360): r = Rel(); r.add(bez((0, -.12, 1), (-.10, .02), (-.05, .18), (0, .42, 1), (.05, .18), (.10, .02)), 'flame', .1, 'round'); r.add(bez((0, -.08, 1), (-.05, .02), (0, .20, 1), (.05, .02)), 'ggold', .08, 'round', None, .05); over(im, r.draw(30, 46, 60, (15, 34), 0, 4), x - 15, 268)
    embers(im, 50, ['#ffb040', '#fff0a0', '#ff6a20'], 8, (300, 60, 620, 300)); return im
def bolt(im, x, y, x1, y1, w=3, seed=1, dep=0, P=('#ffffff', '#a8e8ff', '#4a90e8')):
    rg = np.random.RandomState(seed); n = 12; p = [(x, y)]
    for i in range(1, n): t = i / n; p.append((x + (x1 - x) * t + rg.normal(0, 13) * (1 - dep * .4), y + (y1 - y) * t + rg.normal(0, 4)))
    p.append((x1, y1)); B = np.array(p, np.int32)
    for k, c in ((w + 4, P[2]), (w + 1, P[1]), (max(1, w - 1), P[0])): cv2.polylines(im, [B], False, tuple(int(v) for v in hexc(c)), k)
    if dep < 1:
        for i in (4, 7): a = rg.uniform(-1.2, 1.2); l = rg.uniform(40, 90); bolt(im, p[i][0], p[i][1], p[i][0] + math.sin(a) * l * 1.3, p[i][1] + l, max(1, w - 2), seed * 7 + i, dep + 1, P)
@P('r5')
def p_r5():   # Сердце бури
    w, h = 720, 324; im = grad([(0, '#050914'), (.5, '#0c1a38'), (1, '#1a3560')], w, h); glowb(im, 526, 60, 300, '#2a6ab0', .8, sy=.7)
    for sd, y, P, th in ((23, -30, '#0a1530 #13284e #1e4478 #3c78b4 #8cc8ec', .47), (61, 60, '#070f22 #0e1e40 #18365e #2c5c90 #68a8d8', .50)): over(im, clouds(w, 220, pal(P), sd, 4, 9, th, .2, (1, -1), 1., (.62, .26)), 0, y)
    for a in ((566, -6, 528, 64, 4, 3), (250, -6, 206, 258, 2, 5), (676, -6, 650, 236, 2, 9)): bolt(im, *a)
    glowb(im, 526, 64, 130, '#80d0ff', .8)
    q = P_(G0, yaw=60, z=0, lean=-6, head=(-20, -10), hr=(.26, .52, -.14), wa=72, er=(-.4, -.7, -.6), hl=(-.34, -.10, .40), el=(-.6, -.4, .7), cl=.3, fr=(-.10, .30, 40, 0, -.12), fl=(.16, .12, 24, 0, .12)); f = fig(REC, 1.84, HERO, q, .8, 112, (460, 400), 40, 'sw_none', (-7, 2.4, 1), key=(.1, -.3, 1.)); f = rim(tint(f, '#80a0d8', .3), '#f0ffff', (1, -1), 2); f = rim(f, '#80d8ff', (-1, -1), 1); over(im, f, 482 - 230, 296 - 366); X = np.arange(w); rg = np.random.RandomState(2)
    for _ in range(260): x, y, l = rg.randint(0, w), rg.randint(0, h), rg.randint(6, 18); c = ['#5a90c8', '#a0dcf4', '#2a4a80'][rg.randint(3)]; [dots(im, [(x - j // 3, y + j, 1)], c) for j in range(l)]
    top = 306 + 4 * np.sin(X * .03); soil(im, top, '#04060e #0a1024 #14224a #26447e #80c0e8', 5); return im
@P('r6')
def p_r6():   # Владыка могилы: холм поднялся
    w, h = 720, 324; im = back('tomb', w, h, 520, -20, skip=('moon', 'near', 'hill')); M = moon(128, pal('#6a1424 #a02a2c #d0503a #f08a50 #ffc080 #ffeac0'), 9, hexc('#d84a34')); glowb(im, 490, 130, 330, '#a01c18', .7); over(im, M, 490 - M.shape[1] // 2, 128 - M.shape[0] // 2); X = np.arange(w); top = 286 - 26 * np.exp(-((X - 490) / 130) ** 2) + 3 * np.sin(X * .035); rg = np.random.RandomState(12); K = ['sw_iron', 'sw_reed', 'sw_ash', 'sp_ash', 'sw_rust', 'hv_cleaver', 'sw_crane', 'sp_guard']; L = []
    for i in range(46): a = rg.uniform(.05, math.pi - .05); R = rg.uniform(120, 330); L.append((R, 490 + math.cos(a) * R * 1.15, 268 - math.sin(a) * R * .86, a))
    for R, x, y, a in sorted(L, reverse=True):
        if y < 8 or x < 150: continue
        s_, sw_, sh_ = sw(K[rg.randint(8)], 40 + (330 - R) * .12 + rg.uniform(0, 14), 90 + math.cos(a) * 26 + rg.uniform(-6, 6), '#0a0510 #1a0a1a #3a1424 #8a3030 #f08050'); over(im, rim(s_, '#ffa060', (1, -1), 1), int(x) - sw_ // 2, int(y) - sh_ // 2); [dots(im, [(x + rg.randint(-3, 4), y + 24 + j * 5 + rg.randint(0, 4), 1)], '#8a4038') for j in range(5)]
    for k, p, x, y, a in (('sw_dawn', 92, 372, 176, 99), ('hv_dragon', 104, 612, 172, 80), ('sp_moon', 104, 316, 118, 104), ('hv_abyss', 112, 668, 104, 74), ('sw_night', 84, 428, 88, 95), ('hv_moon', 92, 560, 82, 84)): s_, sw_, sh_ = sw(k, p, a); over(im, rim(s_, '#ffd0a0', (1, -1), 1), x - sw_ // 2, y - sh_ // 2)
    f = heroF(STAND(yaw=58, lean=-4, head=(-14, -10), hr=(.18, -.44, -.32), wa=-56, hl=(.44, .30, .16), el=(-.4, -.9, .3), cl=.1, fr=(-.10, 0, 0, 0, -.16), fl=(.10, 0, 0, 0, .16)), 106, (420, 300), wind=(-1.6, 1.2, 1.2), key=(.2, -.2, 1.)); f = rim(tint(f, '#a06a70', .35), '#ffc080', (0, -1), 2); over(im, f, 490 - 210, int(top[490]) - 288); look(im, [(496, 80, 4), (503, 79, 2)], (498, 87, 5)); soil(im, top + 3, '#0a0510 #150a18 #281020 #5a2028 #c8553a', 5); embers(im, 110, ['#ff8a4a', '#ffc070', '#ff5030'], 6); return im
@P('r7')
def p_r7():   # Чёрное солнце
    w, h = 720, 324; yy, xx = np.mgrid[0:h, 0:w]; cx, cy, R = 490, 118, 82; dx, dy = xx - cx, yy - cy; d = np.hypot(dx, dy); a = np.arctan2(dy, dx); rn = np.random.RandomState(6); fl = np.zeros_like(d)
    for k in range(1, 9): fl += np.cos(a * (k * 5 + 3) + rn.uniform(0, 6)) / k
    n = smoke(w, h, 0, 8, 120, 50); cor = np.exp(-np.clip(d - R, 0, None) / (34 + fl * 13)); im = paint(.05 + cor * .92 + (n - .5) * .20 * np.clip(1.2 - d / 420, 0, 1), '#050306 #180810 #40101a #8a2418 #e06a28 #ffc868 #fffbe8', .9); m = d < R; im[m] = paint(.02 + np.clip((d - R + 14) / 14, 0, 1) ** 2 * .22, '#020103 #0c0408 #2a0a10 #6a1a18 #ff9040')[m]; ring = (d >= R - 1) & (d < R + 2); im[ring] = hexc('#fffbe8')
    X = np.arange(w); top = 300 - 74 * np.exp(-(np.abs(X - 490) / 74) ** 1.5) + 4 * np.sin(X * .09) + 2 * np.sin(X * .31); f = heroF(STAND(yaw=60, lean=0, head=(-6, -10), hr=(.22, -.40, -.30), wa=-58, hl=(-.14, -.46, .28)), 84, (360, 260), wind=(-9, 1.6, 1.2)); f = silh(f, '#050306 #10060c #2a0c14 #5a1a1c #c85a30'); f = rim(f, '#fff0c0', (1, -1), 1); f = rim(f, '#ffb060', (-1, -1), 1); over(im, f, 490 - 180, int(top[490]) - 249); soil(im, top + 2, '#050306 #0e060a #240c12 #6a2418 #f09040', 5); embers(im, 90, ['#ffc868', '#fffbe8', '#ff7030'], 5); return im
@P('r8')
def p_r8():   # Небесный Демон: своё солнце и клинки венцом
    w, h = 720, 324; cx, cy, R = 490, 132, 100; n = smoke(w, h, 0, 31, 90, 60); im = rays(w, h, cx, cy, '#0a0206 #1e040a #4a0a12 #8e161a #d0401f #ff9040', 76, 150, 3, .5); yy, xx = np.mgrid[0:h, 0:w]; k = (.42 + n * .85) * (.35 + .65 * np.clip((xx - 60) / 380, 0, 1)); im = np.clip(im.astype(float) * k[..., None], 0, 255).astype(np.uint8); glowb(im, cx, cy, 250, '#e03018', .85)
    K = ['hv_cleaver', 'sw_dawn', 'sp_moon', 'hv_dragon', 'sw_night', 'sw_crane', 'hv_moon', 'sp_ember', 'hv_tiger', 'sw_ash', 'sp_guard', 'sw_iron', 'hv_scythe']
    for i, q in enumerate(K): a = math.pi * (-.17 + 1.34 * i / 12); r_ = R + 40; s_, sw_, sh_ = sw(q, 88, math.degrees(a)); over(im, rim(tint(s_, '#ffb080', .22), '#ffe0a0', (0, -1), 1), int(cx + math.cos(a) * r_) - sw_ // 2, int(cy - math.sin(a) * r_) - sh_ // 2)
    d = np.hypot(xx - cx, yy - cy); m = d < R; im[m] = paint(.98 - (d / R) ** 2.4 * .62 + (n - .5) * .22, '#8e161a #d0401f #ff7a30 #ffb050 #ffe088 #fffbe0', .9)[m]; ring = (d >= R - 1) & (d < R + 2); im[ring] = hexc('#fff0b0')
    X = np.arange(w); top = 296 - 10 * np.exp(-((X - cx) / 120) ** 2) + 3 * np.sin(X * .035); f = heroF(STAND(yaw=56, lean=-1, head=(0, -12), hr=(.26, -.38, -.36), wa=-60, hl=(-.12, -.40, .34), el=(-.7, -.5, .6), cl=.2, fr=(-.24, 0, 0, 0, -.14), fl=(.22, 0, 0, 0, .12)), 132, (520, 380), wind=(-5, 1.4, 1.4), dem=1, key=(.5, -.5, .75)); f = rim(f, '#fff0b0', (1, -1), 2); f = rim(f, '#ff9a50', (-1, -1), 2); over(im, f, cx - 260, int(top[cx]) - 368); look(im, [(504, 56, 4), (513, 56, 3)], (507, 64, 6), '#ff8a20', '#fff0a0'); soil(im, top + 3, '#0a0206 #1e060a #48101a #a02a1c #ffa050', 5); embers(im, 120, ['#ff5030', '#ffb060', '#ffe8b0'], 4); return im
# ── воспоминания: шесть прежних жизней ──
def PK(k):
    import past; return past.PK[k]
def pr_(im, name, x, y, K=1.6, rc=None, rd=(1, -1)):
    from props import PR as PP; f, pw, ph, pp, kw = PP[name]; r = Rel(); f(r); W2, H2 = int(pw * K), int(ph * K); s = r.draw(W2, H2, pp * K, (W2 / 2, H2 - 14 * K), math.radians(kw.get('ang', 0)), 4)
    if rc: s = rim(s, rc, rd, 1)
    over(im, s, int(x - W2 / 2), int(y - H2 + 14 * K))
def paper(im, x, y, w, h, a, c='#f4e4c0', ln=3, seed=0):
    rg = np.random.RandomState(seed); r = Rel(); r.add(np.array([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2 * .94, h / 2), (-w / 2, h / 2 * .96)]) / 50, 'paper', .02, 'smooth')
    s = r.draw(64, 64, 50, (32, 32), math.radians(a), 4); over(im, s, int(x) - 32, int(y) - 32)
    for i in range(ln): u = (i + 1) / (ln + 1) - .5; ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); n = int(h * .36); [dots(im, [(x + u * w * ca + (j - n / 2) * 1.8 * sa, y - u * w * sa + (j - n / 2) * 1.8 * ca, 1)], '#4a2c2a') for j in range(n) if rg.rand() < .8]
def tag(im, x, y, sw=0): [dots(im, [(x + sw * j // 6, y + j, 1)], '#c8a878') for j in range(5)]; paper(im, x + sw, y + 11, 8, 13, sw * 4, ln=1, seed=int(x))
def person(k, q, ppm, size, wk=None, wind=(-1.2, .2, .3), key=(.4, -.5, .7), t=.8, foot=8, wl=None, **kw): rec, H_, look = PK(k)[:3]; look = dict(look, eye='ink'); return fig(rec, H_, look, q, t, ppm, size, foot, wk, wind, key=key, wl=wl, **kw)
SNOWG = '#4a68a4 #6488c0 #88acd8 #c0dcf4 #ffffff'
@P('v1')
def p_v1():   # Мальчишка: дал каждому клинку имя
    w, h = 720, 324; im = back('tomb', w, h, 340, -26, skip=('near', 'moon')); im = tint(im, '#5878c0', .62, 6); glowb(im, 440, 250, 230, '#ff9a40', .55, sy=.8); X = np.arange(w); top = 280 - 22 * np.exp(-((X - 480) / 190) ** 2) + 3 * np.sin(X * .035)
    for k, p, x, a, sw_ in (('sw_iron', 92, 330, 96, 1), ('sp_ash', 104, 386, 84, -1), ('hv_cleaver', 88, 560, 98, 1), ('sw_crane', 98, 612, 82, 2), ('sw_snake', 86, 268, 101, -1), ('sp_hook', 96, 214, 86, 1)): stick(im, k, p, x, top[x] + 6, a, None, .72, '#ffd090'); tag(im, x + int(math.cos(math.radians(a)) * 10) + 5, int(top[x] - p * .50), sw_)
    stick(im, 'sw_none', 150, 676, top[676] + 6, 86, None, .72, '#8ab0f0'); q = P_(nidle_(0), yaw=60, lean=6, head=(2, 8), hr=(.30, -.02, -.10), wa=None, cr=.8, hl=(.32, .05, .08), el=(-.5, -.8, .4), er=(-.5, -.8, -.4), fr=(-.10, 0, 10, 0, -.10), fl=(.12, 0, 0, 0, .09)); f = person('boy', q, 118, (320, 240), key=(-.2, -.4, .8)); f = rim(f, '#ffd090', (-1, 0), 2); over(im, f, 500 - 160, int(top[500]) - 229); stick(im, 'sw_reed', 104, 556 - 6, top[550] + 6, 92, None, .72, '#ffd090'); tag(im, 552, int(top[550] - 46), 0)
    soil(im, top + 3, SNOWG, 5); pr_(im, 'lamp0', 436, top[436] + 5, 1.15, '#ffe0a0'); glowb(im, 436, int(top[436]) - 26, 60, '#ffb050', .8); rg = np.random.RandomState(6); dots(im, [(rg.randint(0, w), rg.randint(0, h), rg.choice([1, 1, 2, 2, 3])) for _ in range(210)], '#eef6ff'); return im
@P('v2')
def p_v2():   # Старик: роса до рассвета
    w, h = 720, 324; im = dawn(w, h, 520, 170, 520, -8); im = tint(im, '#c0c8f0', .22); X = np.arange(w); top = 284 - 18 * np.exp(-((X - 470) / 200) ** 2) + 3 * np.sin(X * .03)
    for k, p, x, a in (('sw_dawn', 112, 300, 97), ('sp_moon', 124, 238, 84), ('sw_night', 104, 650, 80), ('hv_scythe', 120, 700, 99), ('sw_ash', 92, 176, 95)): stick(im, k, p, x, top[min(x, w - 1)] + 6, a, None, .72, '#fff0c0'); dew(im, [(x + 2, int(top[min(x, w - 1)] - p * .42), 4), (x - 2, int(top[min(x, w - 1)] - p * .22), 3)])
    stick(im, 'hv_moon', 168, 556, top[556] + 8, 92, None, .70, '#fff4d0'); dew(im, [(562, 150, 7), (548, 196, 5), (566, 226, 4)]); q = P_(nidle_(0), yaw=60, lean=18, head=(6, 0), hr=(.44, .02, -.12), wa=None, cr=.4, hl=(.36, -.24, .16), el=(-.5, -.7, .4), er=(-.5, -.8, -.4), fr=(-.16, 0, 0, 0, -.11), fl=(.16, 0, 0, 0, .10)); f = person('old', q, 124, (380, 300), key=(.7, -.3, .6)); f = rim(f, '#fff0c0', (1, -1), 2); over(im, f, 476 - 190, int(top[476]) - 289); r = Rel(); r.add(bez((-.06, .05, 1), (.04, .07), (.09, -.02), (.10, -.17, 1), (.03, -.11), (-.02, -.20, 1), (-.08, -.07)), 'white', .035, 'smooth'); over(im, r.draw(50, 60, 100, (25, 22), 0, 4), 537 - 25, 141 - 20)
    soil(im, top + 3, '#7a7aac #9490c0 #b4aad0 #e4d0e0 #fffaf0', 5); embers(im, 40, ['#ffffff', '#fff4d0'], 8); return im
@P('v3')
def p_v3():   # Солдат: перекличка
    w, h = 720, 324; im = back('tomb', w, h, 640, -30, skip=('near', 'moon', 'hill')); im = tint(im, '#d89070', .35, 4); X = np.arange(w); rg = np.random.RandomState(3); K = ['sw_iron', 'sw_rust', 'sp_ash', 'sw_iron', 'sp_ash', 'sw_ash', 'sp_guard']
    for r_, (y0, p, d, n) in enumerate(((216, 44, 23, 24), (238, 62, 32, 18), (268, 88, 46, 13))):
        t_ = y0 + 2 * np.sin(X * .02 + r_); soil(im, t_, ['#1a0c1c #2c1628 #4a2438 #7a3c48 #c87860', '#160a18 #26121f #42202e #74363c #d08060', '#10060f #1e0c18 #381824 #6a2c30 #e09068'][r_], r_ + 2)
        for i in range(n): x = 250 + i * d + (r_ * 13) % 20; x < w + 20 and stick(im, K[(i * 3 + r_) % 7], p, x, y0 + 4, 90 + rg.uniform(-2, 2), None if r_ == 2 else '#160a18 #301422 #5a2834 #a85848 #f0a078', .74, '#ffc090')
    top = 300 + 2 * np.sin(X * .03); q = P_(idle(0), yaw=62, z=-.005, lean=-3, head=(-4, -4), hr=(.13, -.05, -.02), wa=None, cr=.9, er=(-.2, -.9, -.6), hl=(-.02, -.56, .20), el=(-.5, -.8, .4), fr=(-.03, 0, 0, 0, -.09), fl=(.03, 0, 0, 0, .09)); f = person('sol', q, 146, (460, 360), key=(.6, -.4, .7), wind=(-2.4, .3, .5)); f = rim(f, '#ffd0a0', (1, -1), 2); over(im, f, 446 - 230, int(top[446]) - 349); soil(im, top, '#0a040a #160812 #2c121c #5a2628 #f0a070', 7); embers(im, 60, ['#ffb070', '#ffe0a0', '#e06040'], 4); return im
@P('v4')
def p_v4():   # Вор: принёс обратно
    w, h = 720, 324; im = back('tomb', w, h, 120, -20, skip=('near', 'moon')); im = tint(im, '#3a4c98', .70); M = moon(76, pal('#8ea8d8 #b0c8ec #d0e4fa #ecf6ff #ffffff #ffffff'), 5, hexc('#a0c0f0')); glowb(im, 612, 84, 220, '#5a80d0', .7); over(im, M, 612 - M.shape[1] // 2, 84 - M.shape[0] // 2); X = np.arange(w); top = 300 - 96 / (1 + np.exp(-(X - 440) / 46)) + 3 * np.sin(X * .05); D = '#060818 #0e1430 #1c2854 #34508c #88b0e8'
    for k, p, x, a in (('sw_iron', 78, 560, 97), ('sp_ash', 92, 604, 84), ('sw_rust', 70, 648, 99), ('hv_axe', 82, 696, 82), ('sw_crane', 66, 316, 101), ('sw_ash', 60, 262, 80)): stick(im, k, p, x, top[x] + 6, a, D, .72, '#b0d0ff')
    s_, sw_, sh_ = sw('sw_river', 116, 62); q = P_(G0, yaw=60, z=-.10, lean=22, head=(-10, -26), hr=(.22, -.08, -.10), wa=None, cr=.6, hl=(.24, .10, .10), el=(-.5, -.8, .4), er=(-.5, -.8, -.4), fr=(-.26, .02, 30, 0, -.11), fl=(.24, .10, 6, 0, .10)); f = person('thi', q, 122, (380, 300), wind=(-3, .4, .6), key=(.6, -.3, .7)); f = rim(tint(f, '#8098e0', .3), '#c8e0ff', (1, -1), 2); g = f.copy(); over(im, f, 452 - 190, int(top[452]) - 286); glowb(im, 486, 168, 70, '#50b0ff', .75); over(im, rim(s_, '#e0f8ff', (0, -1), 1), 490 - sw_ // 2, 164 - sh_ // 2); hnd = g.copy(); hnd[:, :222] = 0; hnd[:128] = 0; hnd[176:] = 0; over(im, hnd, 452 - 190, int(top[452]) - 286)
    for x, y, z in ((520, 146, 3), (528, 166, 4), (512, 190, 3), (534, 192, 2), (506, 214, 3)): dots(im, [(x, y, z), (x + z // 2, y - z, max(1, z // 2))], '#9ae0ff')
    soil(im, top + 3, D, 5); rg = np.random.RandomState(2); dots(im, [(rg.randint(0, w), rg.randint(0, 150), 1) for _ in range(70)], '#d8e8ff'); return im
@P('v5')
def p_v5():   # Поэт: каждому по строке
    w, h = 720, 324; im = back('tomb', w, h, 760, -24, skip=('near', 'moon')); im = tint(im, '#584890', .62); X = np.arange(w); top = 284 - 14 * np.exp(-((X - 470) / 200) ** 2) + 3 * np.sin(X * .03); glowb(im, 520, 226, 260, '#ff9040', .65, sy=.8); D = '#0a0618 #160c28 #2a1840 #50305c #c87c60'
    for k, p, x, a in (('hv_reaper', 120, 640, 97), ('sw_thunder', 108, 330, 98), ('sp_lotus', 122, 268, 85), ('sw_snake', 92, 698, 84), ('sw_rust', 80, 206, 94)): stick(im, k, p, x, top[x] + 6, a, None, .72, '#ffc080'); paper(im, x + 4, top[x] - p * .40, 13, 34, 3, ln=2, seed=x)
    f = person('poe', dict(sample(CL['com']['sit'][0], .3, True), head=(14, -6)), 124, (420, 300), wind=(-1, .2, .3), key=(.8, -.3, .5)); f = rim(f, '#ffd8a0', (1, -1), 2); over(im, f, 452 - 210, int(top[452]) - 286); paper(im, 526, top[526] - 10, 58, 20, -6, ln=7, seed=4)
    for i, (x, y, a, z) in enumerate(((566, 176, 24, 24), (604, 124, -18, 20), (540, 108, 38, 16), (640, 70, 12, 14), (586, 54, -30, 11), (668, 32, 20, 9), (420, 92, -14, 14), (380, 58, 26, 11))): paper(im, x, y, z * .8, z * 1.2, a, ln=2, seed=i)
    soil(im, top + 3, D, 5); pr_(im, 'lamp0', 500, top[500] + 5, 1.2, '#ffe0a0'); glowb(im, 500, int(top[500]) - 28, 60, '#ffb050', .8); embers(im, 50, ['#ffd080', '#ff9040'], 5, (380, 40, 700, 290)); return im
@P('v6')
def p_v6():   # Мясник: сварил суп мечу
    w, h = 720, 324; im = back('tomb', w, h, 460, -24, skip=('near', 'moon')); im = tint(im, '#705088', .55); X = np.arange(w); top = 284 - 14 * np.exp(-((X - 480) / 200) ** 2) + 3 * np.sin(X * .03); glowb(im, 420, 250, 280, '#ff7a30', .7, sy=.8)
    for k, p, x, a in (('sw_iron', 86, 250, 96), ('sp_ash', 100, 204, 84), ('hv_cleaver', 110, 306, 100), ('sw_crane', 90, 690, 82)): stick(im, k, p, x, top[x] + 6, a, None, .72, '#ffb070')
    stick(im, 'sw_none', 196, 604, top[604] + 8, 91, None, .68, '#ffb070'); glowb(im, 604, 150, 60, '#ff3020', .45); q = P_(G0, yaw=64, z=-.36, lean=8, head=(-4, 0), hr=(.42, -.06, -.12), wa=None, cr=.3, hl=(.42, -.06, .12), el=(-.5, -.8, .4), er=(-.5, -.8, -.4), fr=(-.34, .02, 60, 0, -.13), fl=(.18, 0, 0, 0, .13)); f = person('but', q, 116, (420, 320), key=(-.5, -.3, .7)); f = rim(f, '#ffc080', (-1, -1), 2); over(im, f, 484 - 210, int(top[484]) - 309)
    r = Rel(); r.add(bez((-.17, .05, 1), (.17, .05, 1), (.13, -.08), (.05, -.12), (-.05, -.12), (-.13, -.08)), 'bronze', .08, 'smooth'); r.add(circ((0, .05), (.165, .035)), 'ochre', .02, 'flat', None, .05); bx, by = 566, 136; over(im, r.draw(70, 50, 116, (35, 24), 0, 4), bx - 35, by - 24)
    for i in range(60): t = i / 60; xx = bx + math.sin(t * 9 + 1) * (3 + t * 11); dots(im, [(xx, by - 14 - t * 66, 2 if t < .5 else 1), (xx + 9 + math.sin(t * 7) * 4, by - 12 - t * 50, 1)], '#ffe8d0' if i % 3 else '#c8a0a0')
    soil(im, top + 3, '#0c0612 #1a0c1c #34162a #6a2c34 #e08050', 5); pr_(im, 'fire', 384, top[384] + 5, 1.5); r = Rel(); r.add(bez((-.20, .10, 1), (.20, .10, 1), (.22, -.06), (.10, -.18), (-.10, -.18), (-.22, -.06)), 'black', .10, 'smooth'); r.add(strip([(-.23, .11), (.23, .11)], .035), 'steel', .03, 'round', None, .04); over(im, r.draw(80, 60, 110, (40, 30), 0, 4), 384 - 40, int(top[384]) - 74); glowb(im, 384, int(top[384]) - 20, 80, '#ff8030', .7); embers(im, 60, ['#ffb040', '#ff7030', '#ffe0a0'], 5, (330, 60, 560, 290)); return im
if __name__ == '__main__':
    import sys; sel = sys.argv[1].split(',') if len(sys.argv) > 1 else list(PN); O = []
    for k in sel:
        im = PN[k](); 
        if im.shape[2] == 3: im = rgba(im)
        os.makedirs(OUT + '/../c', exist_ok=True); n = savep(f'{OUT}/../c/{k}.png', im); O.append(im); print(k, im.shape, 'цветов', n, os.path.getsize(f'{OUT}/../c/{k}.png') // 1024, 'КБ')
    W_ = max(i.shape[1] for i in O); H_ = sum(i.shape[0] + 6 for i in O); S = np.zeros((H_, W_, 3), np.uint8); S[:] = 30; y = 0
    for i in O: over(S, i, 0, y); y += i.shape[0] + 6
    cv2.imwrite('/tmp/sheet.png', cv2.resize(S, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST)[..., ::-1])
