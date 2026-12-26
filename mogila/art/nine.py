# Картины обликов: каждый в полный рост на своём месте. Они же воспоминания о девяти учениках
from comic import *
import comic, skins2, sys, time
from skins import SK, POST
from skins2 import h2, webP
from finds import F as FN
from anim import *
WEB = '/home/claude/blade/web/a/'
def lay(k):
    if k not in comic._L: comic._L[k] = {n: np.array(Image.open(f'{WEB}l_{k}_{n}.png').convert('RGBA')) for n in ('sky', 'moon', 'cloud', 'far', 'mid', 'hill', 'near')}
    return comic._L[k]
from PIL import Image
comic.lay = lay
W_, H_, FX, FY = 720, 324, 508, 296
QP = P_(idle(0), yaw=48, z=-.02, lean=-1, head=(-4, -20), hr=(.26, -.36, -.34), wa=None, er=(-.6, -.8, -.4), hl=(-.16, -.44, .34), el=(-.8, -.4, .6), cl=.4, fr=(-.24, 0, 0, 0, -.13), fl=(.22, 0, 0, 0, .10))
def P2_(**k): return P_(QP, **k)
def back_(k, cam=300, tn=None, kt=.5, skip=('moon',), dy=-20, dark=1.):
    im = back(k, W_, H_, cam, dy, skip=skip); im = im[..., :3]; 
    if tn: im = tint(np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]), tn, kt)[..., :3].copy()
    return (im * dark).astype(np.uint8)
def ground(im, P, y=292, a=5, sd=5, wob=.02, grass=None):
    X = np.arange(W_); top = y + a * np.sin(X * wob) + 2 * np.sin(X * .07 + 1); soil(im, top, P, sd)
    if grass:
        for i in range(170): r = np.random.RandomState(i + 900); x = r.randint(0, W_); g = r.randint(2, 9); s = r.choice([-1, 0, 1]); [dots(im, [(x + s * j // 3, top[x] + 3 - j, 1)], grass[0] if j < g - 1 else grass[1]) for j in range(g)]
    return top
TALL = dict(rainy=122, tenth=126, thunder=120, void=122, dragon=128, star=128, faces=124, icelord=128, saint=130, warlord=128, fox=132, demon=130, mute=134)
def put(im, n, q=None, ppm=None, x=FX, y=FY, rc=('#ffc080', '#ff8a50'), wind=(-1.6, .3, .6), key=(.60, -.50, .62), size=(520, 400), line=.05, amb=.15, ti=None):
    f = fig(*SK[n], q or QP, .9, ppm or TALL.get(n, 138), size, 10, None, wind, key=key, line=line, amb=amb); f = POST[n](f) if n in POST else f
    if ti: f = tint(f, *ti)
    f = rim(f, rc[0], (1, -1), 2); f = rim(f, rc[1], (-1, -1), 1, (.7,)); over(im, f, x - size[0] // 2, y - size[1] + 10); return f
def line(im, a, b, col, w=1):
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]))) + 1; [dots(im, [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, w)], col) for t in np.linspace(0, 1, n)]
def item(im, n, x, y, ppm=30, a=0., rc=None): r = Rel(); FN[n](r); s = int(ppm * 2.4); o = r.draw(s, s, ppm, (s / 2, s / 2), a, 4); o = rim(o, rc, (1, -1), 1) if rc else o; over(im, o, int(x - s / 2), int(y - s / 2))
def vign(im, k=.55): yy, xx = np.mgrid[0:H_, 0:W_]; d = np.hypot((xx - FX) / 460, (yy - 160) / 260); im[:] = np.clip(im * (1 - k * np.clip(d - .45, 0, 1))[..., None], 0, 255).astype(np.uint8)
D0 = '#07050c #110a18 #1f1224 #3a2030 #6a3a40'
B = {}
def A_(n):
    def d(f): B[n] = f; return f
    return d
@A_('smith')
def _():
    im = grad([(0, '#08050a'), (.45, '#1c0a10'), (.8, '#5a1a12'), (1, '#c04a18')], W_, H_); glowb(im, 640, 300, 330, '#ff6a18', .85, sy=.8); glowb(im, 420, 310, 200, '#a02810', .5); X = np.arange(W_)
    for i in range(9): stick(im, 'sw_iron', 92 + 5 * (i % 3), 300 + i * 50, 300, 90 + (i - 4) * 1.5, '#0a0508 #1c0a0c #4a140c #c04a14 #ffb040', .72, '#ffd070')
    ground(im, '#060308 #120810 #240e12 #4a1a12 #a04818', 296, 2); glowb(im, 500, 306, 260, '#ff7a20', .35, sy=.25); put(im, 'smith', rc=('#ffd080', '#ff7030')); embers(im, 150, ['#ff8a2a', '#ffc050', '#fff0a0', '#ff5018'], 5, (260, 20, W_, 310)); return im
def crowd(im, rows, seed=5, P='#16284c #2c5488 #5c98cc #b0dcf4 #f4feff'):
    """те, кто был клинками: ряды бледных людей, у каждого свой огонёк"""
    import json; J = json.load(open(WEB + 'mobs.json'))['c']; A = np.array(Image.open(WEB + 'mobs.png').convert('RGBA')); rg = np.random.RandomState(seed); C_ = pal(P); K = ['soldier', 'husk', 'collector', 'archer', 'monk', 'deserter', 'soldier', 'pirate', 'fox', 'elder', 'gu', 'ran', 'ho', 'husk']
    for y, sc, al, x0, x1, st in rows:
        x = x0 + rg.uniform(0, st)
        while x < x1:
            k = K[rg.randint(len(K))]; c = J[k + '_idle']['f']; f = c[rg.randint(len(c))]; q = A[f[1]:f[1] + f[3], f[0]:f[0] + f[2]].copy(); w, h = max(2, int(f[2] * sc)), max(2, int(f[3] * sc)); q = cv2.resize(q, (w, h), interpolation=cv2.INTER_AREA if sc < 1 else 0); m = q[..., 3] > 110; l = q[..., :3].astype(float).mean(-1) / 255; i = np.clip((l * 1.35 * 4 + bay(h, w) * .8).astype(int), 0, 4); o = np.zeros_like(q); o[..., :3] = C_[i]; fade = np.clip((h - np.arange(h)) / (h * .55), 0, 1)[:, None]; d = al * (.35 + .65 * fade); o[..., 3] = np.where(m, np.where(d > bay(h, w) * .34, np.clip(d * 1.05, 0, 1) * 255, 0), 0).astype(np.uint8)
            X, Y = int(x - f[4] * sc), int(y - h + rg.uniform(-2, 2)); g = o[..., 3:] / 255.; y0, y1, X0, X1 = max(0, Y), min(H_, Y + h), max(0, X), min(W_, X + w)
            if y1 > y0 and X1 > X0: a = g[y0 - Y:y1 - Y, X0 - X:X1 - X]; im[y0:y1, X0:X1] = (im[y0:y1, X0:X1] * (1 - a) + o[y0 - Y:y1 - Y, X0 - X:X1 - X, :3] * a).astype(np.uint8)
            if rg.rand() < .8: lx, ly = x + 9 * sc, Y + h * .42; glowb(im, lx, ly, 13 * sc + 5, '#ffb860', .55); dots(im, [(lx, ly, 2 if sc > .7 else 1)], '#fff2c0')
            x += st * rg.uniform(.75, 1.25)
@A_('melt')
def _():   # Перекличка: Большая печь погасла, три тысячи человек называют себя по очереди
    im = back_('ash', 640, '#5a7cc0', .74, dark=.62, skip=('cloud',)); glowb(im, 330, -10, 330, '#ffd9a0', .55, sy=1.25); glowb(im, 330, 150, 300, '#6090d0', .28, sy=.7); rg = np.random.RandomState(8)
    crowd(im, ((214, .34, .46, 40, 470, 11), (232, .46, .60, 24, 470, 17), (254, .62, .74, 8, 450, 25)), 5); top = ground(im, '#07070d #14151f #282c3c #454c60 #7c8698', 292, 3, 9)
    for x, p, a, k in ((70, 74, 97, 'sw_iron'), (188, 60, 84, 'sw_crane'), (286, 82, 92, 'hv_moon'), (650, 88, 86, 'sw_dawn'), (694, 64, 99, 'sw_iron'), (600, 54, 94, 'sp_ember')): stick(im, k, p, x, top[int(x)] + 6, a, '#0a0c16 #1c2234 #38445e #6c809c #b8d0e4', .72, '#d8ecff')
    crowd(im, ((292, .92, .86, -4, 400, 44),), 11); put(im, 'melt', None, ppm=118, rc=('#ffe0b0', '#ff8a40'), wind=(-1.4, .3, .5)); glowb(im, FX, 300, 150, '#ff8a30', .28, sy=.22); embers(im, 60, ['#ff9a3a', '#ffc860', '#fff0b0'], 6, (430, 90, 620, 300)); embers(im, 90, ['#cfe6ff', '#ffd89a', '#9cc4ec'], 7, (0, 40, 470, 240)); return im
def arrowb(im, x, y, L=46, a=0., cols=('#0c1020', '#5a6c98', '#c8d8f8'), f=('#7a1420', '#d83848')):
    """стрела в земле: древко, оперение"""
    d = np.array([math.sin(a), -math.cos(a)]); n = np.array([d[1], -d[0]]); line(im, (x + 1, y), (x + 1 + d[0] * L, y + d[1] * L), cols[0], 3); line(im, (x, y), (x + d[0] * L, y + d[1] * L), cols[1], 2); line(im, (x, y - 4), (x + d[0] * L, y - 4 + d[1] * L), cols[2], 1)
    for i in range(12):
        q = np.array([x, y]) + d * (L - 14 + i); w = 4.5 * (1 - abs(i - 4) / 9)
        for sd in (1, -1): line(im, q, q + n * sd * w - d * 3, f[0 if sd < 0 else 1], 1)
def paper(im, x, y, w, h, a, sd=0):
    """письмо на ветру"""
    c, s_ = math.cos(a), math.sin(a); P = np.array([[-w, -h], [w, -h * .8], [w * .9, h], [-w * .9, h * .85]]) @ np.array([[c, s_], [-s_, c]]) + [x, y]; cv2.fillConvexPoly(im, np.round(P).astype(np.int32), [int(v) for v in hexc('#e8dcbc')]); cv2.polylines(im, [np.round(P).astype(np.int32)], True, [int(v) for v in hexc('#2a2030')], 1)
    for i in range(3): u = -.45 + i * .42; A = np.array([[-w * .6, h * u], [w * (.55 - .2 * (i == 2)), h * (u + .06)]]) @ np.array([[c, s_], [-s_, c]]) + [x, y]; line(im, A[0], A[1], '#5a4c58', 1)
def skyl(im, x, y, k=1., on=1):
    """небесный фонарик"""
    w, h = 7 * k, 11 * k; glowb(im, x, y, 30 * k + 6, '#ff9a30', .55 * on); P = np.array([[-w * .72, h * .8], [w * .72, h * .8], [w, -h * .25], [w * .45, -h], [-w * .45, -h], [-w, -h * .25]]) + [x, y]; cv2.fillConvexPoly(im, np.round(P).astype(np.int32), [int(v) for v in hexc('#ffb848')]); Q = np.array([[-w * .3, h * .7], [w * .4, h * .7], [w * .5, -h * .2], [0, -h * .7], [-w * .3, -h * .2]]) + [x, y]; cv2.fillConvexPoly(im, np.round(Q).astype(np.int32), [int(v) for v in hexc('#ffe8a0')]); line(im, (x - w * .7, y + h * .8), (x + w * .7, y + h * .8), '#c03a18', max(1, int(1.6 * k)))
@A_('lampman')
def _():   # крыша над рынком, фонари уходят в небо
    im = back_('city', 260, '#5a66c0', .72, dark=.62, skip=('moon',)); rg = np.random.RandomState(12); glowb(im, 300, 330, 420, '#ff8a30', .50, sy=.45)
    for i in range(34): u = rg.rand(); skyl(im, rg.uniform(10, 700), 12 + 210 * u, .30 + .55 * u * rg.uniform(.6, 1.1), .8)
    X = np.arange(W_); top = 286 + 8 * np.sin(X * .009 + .6)
    for y in range(H_):   # черепица конька под ногами
        m = y > top; v = (y - top); r = np.floor(v / 9); c = ((X + (r % 2) * 9) / 18) % 1; L_ = .62 - v / 90 + .28 * np.sin(c * np.pi) - .5 * ((v % 9) < 1.6); pl = pal('#0c0810 #1c1424 #33243a #57405a #8a6a78'); i = np.clip((L_ * 4.2 + bay(1, W_)[0] * .5).astype(int), 0, 4); im[y][m] = pl[i][m]
    line(im, (0, int(top[0]) - 2), (719, int(top[-1]) - 2), '#a07a70', 3); put(im, 'lampman', rc=('#ffd890', '#ff9038'), wind=(-1.5, .3, .5), ppm=122); skyl(im, 392, 176, 1.5); skyl(im, 330, 96, 1.1); skyl(im, 250, 190, 1.25); skyl(im, 628, 70, 1.0); glowb(im, FX, 296, 190, '#ff9a40', .32, sy=.22); embers(im, 90, ['#ffb850', '#fff0b0', '#ff7a30'], 9, (300, 40, 700, 300)); return im
@A_('courier')
def _():   # дорога под луной, где его сняли стрелой
    im = back_('tomb', 330, '#5078d0', .86, dark=.60, skip=('moon',)); yy, xx = np.mgrid[0:H_, 0:W_]; mx, my, r = 372, 112, 74; d = np.hypot(xx - mx, yy - my); glowb(im, mx, my, 250, '#5c86e0', .60); m = d < r; tex = .90 + .10 * np.sin(xx * .09 + 1.7 * np.sin(yy * .07)) * np.sin(yy * .11 + xx * .03); L_ = np.clip(tex - .22 * (np.hypot(xx - mx + 26, yy - my + 14) < 20) - .16 * (np.hypot(xx - mx - 24, yy - my - 22) < 27) - .12 * (np.hypot(xx - mx - 34, yy - my + 30) < 12) - .30 * np.clip((d / r) ** 6, 0, 1), 0, 1); mp = pal('#5a74b8 #86a4dc #b4ccf0 #dce8fc #f6faff'); im[m] = mp[np.clip((L_ * 5 - .4 + bay(H_, W_) * .7).astype(int), 0, 4)][m]; hl = np.array(lay('tomb')['hill']); w0 = hl.shape[1]; q = hl[-150:, 360:360 + min(W_, w0 - 360)]; g = tint(q, '#1a2c5c', .82); a = g[..., 3:] / 255.; hh = min(150, H_ - 170); im[170:170 + hh, :g.shape[1]] = (im[170:170 + hh, :g.shape[1]] * (1 - a[:hh]) + g[:hh, :, :3] * a[:hh] * .62).astype(np.uint8)
    top = ground(im, '#04060e #0a1022 #15203e #26396a #4c6cae', 292, 4, 8, .015, ('#1c2c54', '#5c84c8'))
    for x, L, a in ((64, 58, .28), (112, 44, .20), (150, 62, .34), (232, 50, .24), (300, 40, .16), (610, 48, .30), (652, 60, .22), (694, 42, .36)): arrowb(im, x, int(top[x]) + 4, L, a)
    put(im, 'courier', rc=('#e8f2ff', '#6aa0ff'), wind=(-1.7, .35, .5), ppm=124)
    for i, (x, y, w, h, a) in enumerate(((404, 214, 9, 12, .5), (356, 178, 8, 10, -.4), (318, 232, 10, 13, 1.1), (268, 150, 7, 9, .2), (222, 206, 8, 11, -.8), (176, 118, 6, 8, .7), (590, 60, 6, 8, -.5))): paper(im, x, y, w, h, a, i)
    glowb(im, FX, 300, 170, '#4c88ff', .34, sy=.20); embers(im, 110, ['#70b0ff', '#c8e4ff', '#4070ff'], 4, (380, 120, 660, 306)); return im
@A_('rainy')
def _():
    im = back_('bamboo', 420, '#5a78c8', .72, dark=.8); glowb(im, FX, 150, 210, '#5080c0', .45); top = ground(im, '#04060e #0a1020 #14203a #24406a #4a7ab0', 294, 3, 6, .02, ('#1c3050', '#3a6a98')); put(im, 'rainy', rc=('#c8e8ff', '#6aa8e8'), wind=(-1.2, .2, .4)); rg = np.random.RandomState(3)
    for i in range(420):
        x, y, l = rg.randint(0, W_), rg.randint(-20, 300), rg.randint(6, 18)
        if abs(x - FX) < 78 and y > 30: continue
        line(im, (x, y), (x - l * .18, y + l), '#a8d4f8' if rg.rand() < .4 else '#5a86c0')
    for i in range(46):
        x = rg.randint(0, W_)
        if abs(x - FX) > 80: y = int(top[x]) + rg.randint(0, 18); line(im, (x - 4, y), (x + 4, y), '#8ac0f0'); dots(im, [(x - 5, y - 2, 1), (x + 5, y - 2, 1), (x, y - 4, 1)], '#d8f0ff')
    return im
@A_('crane')
def _():
    im = back_('snow', 200, '#c8b8d8', .3, dark=.85); M = moon(104, pal('#c8a0a8 #e0b8b0 #f0d0bc #f8e4cc #fff2de #fffaf0'), 9, hexc('#f0d8c8')); glowb(im, 560, 116, 260, '#c09088', .5); over(im, M, 560 - M.shape[1] // 2, 108 - M.shape[0] // 2); rg = np.random.RandomState(8)
    for i in range(9):
        x, y, s = 300 + i * 46 + rg.randint(-14, 14), 40 + int(46 * abs(i - 4) / 4) + rg.randint(-8, 8), rg.uniform(8, 13); u = rg.uniform(-.2, .7)
        for sd in (1, -1): line(im, (x, y), (x + sd * s * .6, y - s * u), '#f4ecf0', 2); line(im, (x + sd * s * .6, y - s * u), (x + sd * s * 1.3, y - s * u * .4), '#2a2430', 2)
        line(im, (x - 2, y + 1), (x + s * .8, y + 3), '#f4ecf0', 1); dots(im, [(x + s * .8, y + 3, 1)], '#d02828')
    top = ground(im, '#141020 #3a3454 #78749c #b8b4d0 #f0ecf8', 292, 4, 7); put(im, 'crane', rc=('#fff4e4', '#c8b0d0'), wind=(-2.4, .4, .8))
    for i in range(60): x = rg.randint(240, W_); g = rg.randint(20, 80); s = rg.uniform(-.25, .1); y = int(top[x]) + 6; line(im, (x, y), (x + s * g, y - g), '#2c2438' if rg.rand() < .7 else '#5a4a60')
    embers(im, 90, ['#ffffff', '#e8e0f4'], 4); return im
@A_('mute')
def _():
    im = back_('snow', 700, '#4a4a90', .7, dark=.62); glowb(im, 520, 130, 240, '#e08030', .35)
    r = Rel(); r.add(bez((-.30, 1.05, 1), (.30, 1.05, 1), (.62, .80), (.78, .10), (.88, -.62), (1.12, -.95, 1), (-1.12, -.95, 1), (-.88, -.62), (-.78, .10), (-.62, .80), (-.30, 1.05), n=8), 'bronze', .5, 'round', None, 0, lambda u, v, d, I: np.where((np.abs(v - .55) < .02) | (np.abs(v + .35) < .02) | (np.abs(v + .72) < .02), ID['goldb'], np.where((np.abs(v - .10) < .34) & (np.abs(np.abs(u) - .42) < .20) & (((u * 9) % 1 < .3) | ((v * 9) % 1 < .3)), ID['patin'], I))); b = r.draw(420, 360, 150, (210, 170), 0, 3); b = tint(b, '#7a70a0', .5); over(im, b, 520 - 210, -62)
    ground(im, '#0a0a18 #1c1e3a #3c4470 #7884b0 #c8d4f0', 294, 3, 7); put(im, 'mute', P2_(hr=(.16, -.12, -.10), hl=(.16, -.12, .10), er=(-.3, -.9, -.6), el=(-.3, -.9, .6)), rc=('#ffd890', '#ff9a50'), wind=(-.8, .2, .3)); embers(im, 120, ['#ffffff', '#c8d8f8'], 6); return im
@A_('clay')
def _():
    im = back_('canyon', 900, '#a05a40', .4, dark=.62); X = np.arange(W_); rg = np.random.RandomState(2); Q0 = P_(idle(0), yaw=50, hr=(.05, -.5, -.25), wa=None); g = fig(SK['clay'][0], 1.86, dict(SK['clay'][2], strips={}, gear=[skins2.sidebun()] + shoulders('clay', 'bark', 1.6)), Q0, .5, 74, (170, 170), 6, None, (0, 0, 0))
    for row, (y, s, pl) in enumerate(((236, 60, '#120a0e #2a161a #4a2a26 #6a3e30'), (262, 74, '#150c0e #38201c #6a3e2c #94603e'))):
        f = silh(cv2.resize(g, None, fx=s / 74, fy=s / 74, interpolation=cv2.INTER_NEAREST), pl); f = rim(f, '#d88a50', (1, -1), 1)
        for x in range(270 + row * 22, W_ + 40, 52): over(im, f, x - f.shape[1] // 2, y - f.shape[0] + 8 + rg.randint(-2, 2))
    ground(im, '#0a0608 #1c0e10 #3a1c18 #6e3a26 #b87048', 292, 3, 5); put(im, 'clay', rc=('#ffc890', '#58d8e8')); glowb(im, FX + 26, 72, 40, '#30c8e8', .45); embers(im, 70, ['#e0a060', '#ffd090', '#50d0e8'], 5); return im
@A_('faces')
def _():
    yy, xx = np.mgrid[0:H_, 0:W_]; v = .30 + .26 * np.sin(xx * .16 + .8 * np.sin(yy * .02)) + .12 * np.sin(xx * .41); v = v * (1 - .45 * np.clip((yy - 120) / 200, 0, 1)) + .10; im = rampd(np.clip(v, 0, 1), pal('#12030a #30060f #5e0c18 #941820 #c83a30'), .8); glowb(im, FX, 170, 250, '#ffb060', .55); fl_ = yy > 288; C = rampd(np.clip(.35 + .20 * np.sin(xx * .05 + (yy - 288) * .02) + .2 * (h2(xx // 46, yy * 0, 3) - .5) - (yy - 288) / 120, 0, 1), pal('#1c0c0a #3a1a12 #6a3420 #a05c34 #d89458'), .6); im[fl_] = C[fl_]
    for i, (n, x, y, s, a) in enumerate((('mask0', 330, 70, 26, .2), ('mask0', 640, 60, 22, -.25), ('mask0', 396, 156, 17, .35), ('mask0', 680, 170, 19, .1))): item(im, n, x, y, s, a, '#ffe0a0')
    glowb(im, FX, 306, 170, '#ffd890', .5, sy=.16); put(im, 'faces', P2_(hr=(.42, -.02, -.34), hl=(-.10, .30, .44), el=(-.4, -.6, .8)), rc=('#fff0c0', '#ff9a60'), wind=(-1.4, .3, .6)); embers(im, 110, ['#ffd060', '#ff70a0', '#60e0c0', '#fff0c0'], 12, (260, 10, W_, 280)); return im
def flower(im, x, y, r, c, c2, sd=0):
    yy, xx = np.mgrid[0:H_, 0:W_]; t = np.arctan2(yy - y, xx - x) + sd; d = np.hypot(xx - x, yy - y); R_ = r * (.72 + .28 * np.cos(5 * t)); m = d < R_; P = pal(c); im[m] = rampd(np.clip(1 - d / np.maximum(R_, 1) * .8 + .12 * np.cos(10 * t), 0, 1), P, .5)[m]; e = d < r * .22; im[e] = hexc(c2)
@A_('venom')
def _():
    im = back_('bamboo', 1100, '#6a3a90', .72, dark=.66); glowb(im, FX, 170, 230, '#6ac030', .32); rg = np.random.RandomState(6); top = ground(im, '#06040c #120a1c #241434 #3c2850 #5a7a30', 294, 3, 6, .02, ('#1c3a14', '#6cc034'))
    for i in range(34):
        x = rg.randint(250, W_); g = rg.randint(20, 110) if abs(x - FX) > 70 else rg.randint(8, 26); s = rg.uniform(-.2, .2); y = int(top[x]) + 5; line(im, (x, y), (x + s * g, y - g), '#1c4c10', 1); flower(im, x + s * g, y - g, rg.uniform(5, 11), *(('#3a0c24 #8a2050 #d85088 #ffa0c0', '#ffd860'), ('#1a0a30 #4a1c70 #8a48c0 #d0a0f0', '#c8ff60'), ('#40203a #a06088 #f0c0d0 #ffffff', '#ffd860'))[rg.randint(3)], rg.uniform(0, 6))
    put(im, 'venom', P2_(hr=(.38, -.08, -.22)), rc=('#c8ff90', '#d070e0'), wind=(-1.8, .3, .6))
    for i in range(16): x, y = rg.randint(260, W_), rg.randint(20, 240); s = rg.randint(2, 5); c = ['#b0ff60', '#ff90c0', '#c080ff'][i % 3]; [line(im, (x, y), (x + sd * s, y - s), c, 2) for sd in (1, -1)]; [line(im, (x, y), (x + sd * s, y + s // 2), c, 1) for sd in (1, -1)]; glowb(im, x, y, 14, c, .4)
    embers(im, 60, ['#a0f050', '#e0ffa0'], 9); return im
@A_('scribe')
def _():
    im = grad([(0, '#0a0608'), (.6, '#1c100c'), (1, '#3a2214')], W_, H_); glowb(im, 610, 230, 260, '#e08a30', .55); rg = np.random.RandomState(5)
    for i, x in enumerate((276, 330, 392, 446, 560, 622, 676)):
        w, h = 40 + 6 * (i % 3), 150 + 26 * ((i * 5) % 4); yy, xx = np.mgrid[0:h, 0:w]; g = h2(xx // 3 + i * 31, yy // 3) < .42; col = (xx // 13) % 1 == 0; t = g & ((xx % 13) > 3) & ((yy % 17) > 4) & (xx > 4) & (xx < w - 4) & (yy > 14) & (yy < h - 12); sh = .62 + .25 * np.sin(xx / w * 3.1) - .25 * (yy / h); s = rampd(sh, pal('#4a3420 #7a5c38 #a8855a #d0b080 #f0d8a8'), .5); s[t] = (30, 18, 16); 
        if i % 3 == 0: s[h - 40:h - 26, w // 2 - 7:w // 2 + 7] = (150, 26, 30)
        s = rgba(s); s[:4] = s[-5:] = (40, 24, 20, 255); s = tint(s, '#a07050', .45 if i % 2 else .7); over(im, s, x - w // 2, -8 + (i * 7) % 16)
    ground(im, '#080406 #180c0a #301a10 #5a341c #a06a34', 296, 1); put(im, 'scribe', P2_(hr=(.34, .06, -.26), cr=.9), rc=('#ffe0a0', '#c06838'), wind=(-.7, .3, .4)); item(im, 'lamp0', 650, 268, 30, 0, '#ffe0a0'); glowb(im, 676, 246, 60, '#ffc050', .7)
    for i in range(40): x, y = rg.randint(250, W_), rg.randint(10, 270); s = rgba(np.zeros((9, 9, 3), np.uint8)); m = h2(np.mgrid[0:5, 0:5][0] + i * 7, np.mgrid[0:5, 0:5][1] + i * 3) < .5; [dots(im, [(x + a * 2, y + b * 2, 2)], '#e8c070' if i % 4 else '#e04838') for a in range(5) for b in range(5) if m[a, b]] if i < 17 else None
    return im
@A_('star')
def _():
    im = grad([(0, '#04041a'), (.45, '#0c1046'), (.8, '#2a3a90'), (1, '#8a90d8')], W_, H_); rg = np.random.RandomState(9); n = fbm(W_, H_, 9, 5, 5, 4); im = np.clip(im + (np.clip(n - .52, 0, 1) * 4)[..., None] * np.array([70, 50, 120]), 0, 255).astype(np.uint8)
    for i in range(420): x, y = rg.randint(0, W_), rg.randint(0, 280); dots(im, [(x, y, rg.choice([1, 1, 1, 2]))], ['#ffffff', '#b8c8ff', '#8090e0', '#ffe8b0'][rg.randint(4)])
    for i in range(22): x, y = rg.randint(240, W_), rg.randint(10, 240); s = rg.randint(3, 8); line(im, (x - s, y), (x + s, y), '#c8d8ff'); line(im, (x, y - s), (x, y + s), '#c8d8ff'); dots(im, [(x - 1, y - 1, 3)], '#ffffff')
    pts = [(300, 70), (352, 40), (398, 92), (372, 150), (300, 70)]; [line(im, a, b, '#6a80d0') for a, b in zip(pts, pts[1:])]; pts = [(600, 40), (650, 88), (706, 60), (690, 140)]; [line(im, a, b, '#6a80d0') for a, b in zip(pts, pts[1:])]
    C = clouds(W_, 130, pal('#2a3080 #5058b0 #8a90d8 #c0c4f0 #f0f2ff'), 23, 4, 9, .50, .2, (1, -1), 1., (.4, .2)); over(im, C, 0, 226); glowb(im, FX, 130, 200, '#6080e0', .4); put(im, 'star', rc=('#ffffff', '#80a0ff'), wind=(-2.2, .3, .7)); over(im, np.roll(C, 200, 1), 0, 270); return im
@A_('tenth')
def _():
    im = grad([(0, '#04050e'), (.5, '#0a1028'), (1, '#1c2450')], W_, H_); yy, xx = np.mgrid[0:H_, 0:W_]; d = np.hypot(xx - FX, yy - 150); a = np.arctan2(yy - 150, xx - FX); glowb(im, FX, 150, 250, '#c08a30', .5); v = np.sin(a * 9 + .4 * np.sin(d * .05)); R0 = 132 + 5 * np.sin(a * 7) + 3 * np.sin(a * 23); ring_ = (d > R0 - 30) & (d < R0 + 14) & (np.sin(a * 5.5 + 1.1) > -.86); sh = .72 - .30 * (yy - 40) / 260 + .10 * v; C = rampd(np.clip(sh, 0, 1), pal('#2c3466 #6a78a8 #a8b4d4 #d8e2f0 #ffffff'), .6); im[ring_] = C[ring_]; bl = ring_ & ((np.abs(d - R0 + 8) < 7) & (np.abs(((a * 11) % 1) - .5) < .30) | (np.abs(d - R0 + 24) < 2) | (np.abs(d - R0 - 7) < 1.6)); im[bl] = rampd(np.clip(sh, 0, 1), pal('#0a1040 #142a78 #2048b0 #3f74dc'), .5)[bl]; ed = cv2.dilate(ring_.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & ~cv2.erode(ring_.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool); im[ed] = (255, 210, 90)
    rg = np.random.RandomState(4)
    for i in range(9): t = -math.pi * .5 + (i - 4) * .52; x, y = FX + math.cos(t) * 196, 170 + math.sin(t) * 138; item(im, 'cup10', x, min(y, 258), 13, 0, '#ffe090'); glowb(im, x, min(y, 258), 26, '#e0a030', .35)
    ground(im, '#04050c #0a0e20 #161e40 #2c3a70 #c09040', 296, 2); glowb(im, FX, 304, 200, '#ffc850', .5, sy=.14); put(im, 'tenth', rc=('#fff0b0', '#6090ff'), wind=(-1.8, .3, .8)); embers(im, 130, ['#ffd050', '#fff0a0', '#ffffff', '#6a90f0'], 7, (240, 10, W_, 300)); return im
@A_('tiger')
def _():
    im = back_('snow', 1300, '#c07040', .55, dark=.7); glowb(im, 600, 190, 260, '#e07828', .5); rg = np.random.RandomState(6); ground(im, '#0c0808 #241614 #503024 #a07050 #f0d8b8', 292, 5, 7)
    for i in range(70): x = rg.randint(230, W_); g = rg.randint(30, 150); s = rg.uniform(-.30, .30); y = 300; [dots(im, [(x + s * j, y - j, 2 if j < g * .4 else 1)], '#1a0e10' if rg.rand() < .7 else '#4a2818') for j in range(g)] if abs(x - FX) > 60 else None
    for x, y in ((318, 214), (662, 188)): [(glowb(im, x + sd * 9, y, 16, '#ffb020', .8), dots(im, [(x + sd * 9 - 3, y - 1, 2), (x + sd * 9 - 1, y - 2, 3), (x + sd * 9 + 1, y - 1, 2)], '#ffe060'), dots(im, [(x + sd * 9, y - 2, 1), (x + sd * 9, y, 1)], '#1a0a04')) for sd in (1, -1)]
    put(im, 'tiger', P2_(lean=8, hr=(.30, -.30, -.34), hl=(.24, -.20, .30), cr=.9, cl=.9), rc=('#ffe0a8', '#ff8a40'), wind=(-2.6, .4, .6)); embers(im, 90, ['#fff4e0', '#ffc070'], 5); return im
@A_('spider')
def _():
    im = back_('abyss', 500, '#50308a', .45, dark=.75); M = moon(92, pal('#3a1a5a #5a2c88 #8450b8 #b080e0 #d8b8f8 #f4e8ff'), 9, hexc('#9a68d0')); glowb(im, 540, 120, 260, '#6030a0', .6); over(im, M, 540 - M.shape[1] // 2, 108 - M.shape[0] // 2); yy, xx = np.mgrid[0:H_, 0:W_]; X, Y = xx - 540, yy - 96; r = np.hypot(X, Y); a = np.arctan2(Y, X) / (2 * math.pi) * 18; t = np.abs((a % 1) - .5) * 2; w = ((1 - t) * r * math.pi / 18 < .9) | (((r + 9 * (1 - t * t)) % 26) < 1.3); im[w & (r < 330)] = np.clip(im[w & (r < 330)].astype(int) + 60, 0, 255).astype(np.uint8)
    ground(im, '#040308 #0c0814 #1c1230 #38245c #7a58b0', 294, 4, 6); put(im, 'spider', P2_(hr=(.30, -.18, -.40), hl=(-.02, -.10, .46), cr=.3, cl=.2), rc=('#e8d0ff', '#ff5050'), wind=(-1.4, .3, .6)); rg = np.random.RandomState(3)
    for i in range(7): x, l = rg.randint(260, W_), rg.randint(40, 170); line(im, (x, 0), (x, l), '#8a78b0'); dots(im, [(x - 2, l, 5)], '#0a0610'); dots(im, [(x - 1, l + 2, 1), (x + 1, l + 2, 1)], '#ff4030'); [line(im, (x, l + 2), (x + sd * 6, l - 2 + j * 4), '#0a0610') for sd in (1, -1) for j in range(3)]
    embers(im, 60, ['#c090ff', '#ff5a50'], 9); return im
def bolt(im, x, y, y1, sd, c=('#fff8d0', '#ffd850')):
    rg = np.random.RandomState(sd)
    while y < y1:
        nx, ny = x + rg.randint(-22, 23), y + rg.randint(12, 30); line(im, (x, y), (nx, ny), c[1], 3); line(im, (x, y), (nx, ny), c[0], 1)
        if rg.rand() < .3: line(im, (nx, ny), (nx + rg.randint(-40, 40), ny + rg.randint(14, 34)), c[1], 1)
        x, y = nx, ny
@A_('thunder')
def _():
    im = back_('sea', 700, '#3a4a90', .6, dark=.62); C = clouds(W_, 170, pal('#0a0c20 #161c3c #28346a #44589c #7a94d0'), 11, 4, 9, .46, .25, (1, 1), 1., (.6, .3)); over(im, C, 0, -34); glowb(im, 600, 60, 260, '#5a78e0', .6)
    for x, y1, s in ((340, 210, 3), (640, 250, 5), (700, 190, 8)): bolt(im, x, 40, y1, s); glowb(im, x, 90, 110, '#90a8ff', .45)
    ground(im, '#04060e #0a1020 #182444 #34508a #90b8f0', 294, 3, 6); put(im, 'thunder', P2_(hr=(.40, .10, -.38), hl=(-.18, .22, .46), el=(-.4, -.6, .8), cr=.9, cl=.9, lean=-4), rc=('#fff0b0', '#80b0ff'), wind=(-2.4, .3, 1.)); embers(im, 90, ['#fff0a0', '#a0c8ff', '#ffffff'], 8); return im
# ── прежние облики: своя земля, свой свет ──
OLD = dict(hero=('tomb', 300, None, 0, '#ff7030', ('#ffc080', '#ff8a50'), ['#ff8a4a', '#ffc070'], 1.), wander=('canyon', 300, None, 0, '#ffb050', ('#ffe0a0', '#ff9a50'), ['#f0a840', '#d8742c'], .85), shade=('city', 500, '#4a30a0', .7, '#6030c0', ('#c8a0ff', '#6a40c0'), ['#7a40d0', '#c8a0ff'], .6), warlord=('canyon', 1200, '#c04030', .4, '#ff5020', ('#ffd070', '#ff6030'), ['#ff7a30', '#ffd070'], .7), saint=('gate', 300, None, 0, '#fff0b0', ('#ffffff', '#80f0c0'), ['#fff0a0', '#ffffff'], .9), frostman=('snow', 900, '#5a80c8', .35, '#80b8f0', ('#ffffff', '#80c0ff'), ['#ffffff', '#c8ecff'], .85), reaper=('abyss', 200, '#30a070', .5, '#20a060', ('#c8ffd8', '#30d880'), ['#30d880', '#80ffb0'], .8), icelord=('snow', 400, '#4070d0', .55, '#60c0f8', ('#ffffff', '#60d0ff'), ['#ffffff', '#c8ecff'], .75), fox=('bamboo', 700, '#5060b0', .5, '#50b8ff', ('#ffffff', '#58c0ff'), ['#58c0ff', '#e0faff'], .75), emperor=('city', 900, '#c04030', .45, '#ffb040', ('#fff0a0', '#ff5040'), ['#ff5a60', '#ffd060'], .7), dragon=('sea', 300, '#c09040', .5, '#ffd050', ('#fff4b0', '#ffb030'), ['#ffd050', '#fff0a0'], .75), void=('abyss', 900, '#6030c0', .55, '#a050ff', ('#ecd0ff', '#a050ff'), ['#a050ff', '#d8a0ff'], .7), demon=('tomb', 700, '#c02020', .5, '#ff2818', ('#ffb080', '#ff3420'), ['#ff3a20', '#ff8a40'], .7))
def old(n):
    if n == 'ink':
        yy, xx = np.mgrid[0:H_, 0:W_]; p = fbm(W_, H_, 60, 40, 3, 4); im = rampd(np.clip(.80 + (p - .5) * .5, 0, 1), pal('#8a7a68 #b8a890 #d8ccb4 #ece4d2 #f8f4ea'), .5); q = fbm(W_, H_, 10, 6, 8, 4)
        for k, (y0, a, c) in enumerate(((150, 60, '#a8a090'), (200, 46, '#787068'), (246, 30, '#484440'))): X = np.arange(W_); t = y0 - a * np.abs(np.sin(X * .008 + k * 1.7)) - 16 * np.sin(X * .031 + k); m = (yy > t[None]) & (yy < t[None] + 70); al = np.clip(1 - (yy - t[None]) / 70, 0, 1) * (.35 + q); al = np.where(m, np.floor(al * 5 + bay(H_, W_)) / 5, 0)[..., None]; im = np.clip(im * (1 - np.clip(al, 0, 1)) + np.array(hexc(c)) * np.clip(al, 0, 1), 0, 255).astype(np.uint8)
        d = np.hypot(xx - 600, yy - 76); m = d < 44; im[m] = np.clip(im[m] * .25 + np.array([196, 44, 40]) * .75, 0, 255).astype(np.uint8); dk = np.clip(1 - xx / 420, 0, 1)[..., None]; im = (im * (1 - .82 * dk)).astype(np.uint8); soil(im, np.full(W_, 298.), '#1a1816 #2c2826 #484440 #787068 #a8a090', 5, .4); put(im, 'ink', rc=('#fbf7ec', '#23232b'), wind=(-2, .3, .6)); return im
    k, cam, tn, kt, gl, rc, em, dk = OLD[n]; im = back_(k, cam, tn, kt, (), dark=dk); glowb(im, FX, 170, 250, gl, .42); P = dict(tomb=D0, canyon='#0a0608 #1c0e10 #3a1c18 #6e3a26 #b87048', city='#08060a #18101a #30202c #5a3a3a #a06a48', gate='#1c1830 #3c3460 #7a6ea0 #b8a8c8 #f0e0e0', snow='#141020 #3a3454 #78749c #b8b4d0 #f0ecf8', abyss='#040308 #0c0814 #1c1230 #38245c #6a4a98', bamboo='#040808 #0a1614 #142a26 #26483a #4a7a58', sea='#04060c #0c1420 #1c2c40 #3c5468 #7a98a8')[k]; ground(im, P, 294, 3, 6)
    if n in ('hero', 'demon'):
        lk = dict(HERO) if n == 'hero' else BK['demon'][2]; f = fig(REC, 1.84, lk, QP, .9, 140, (520, 400), 10, None, (-2, .3, .8), key=(.60, -.50, .62)); f = rim(f, rc[0], (1, -1), 2); f = rim(f, rc[1], (-1, -1), 1, (.7,)); over(im, f, FX - 260, FY - 390)
    else: put(im, n, rc=rc)
    embers(im, 90, em, 6, (230, 10, W_, 300)); return im
# ── пир: стол, хозяин с чашей, девятый клинок ──
from past import PK
from anim import SIT
def u1():
    w, h = 720, 300; im = grad([(0, '#0c0508'), (.4, '#2a0e10'), (.75, '#5a2014'), (1, '#8a3a1c')], w, h); yy, xx = np.mgrid[0:h, 0:w]
    for x in range(18, w, 76): m = (np.abs(xx - x) < 7) & (yy < 236); im[m] = (np.array([46, 16, 16]) * (.6 + .5 * (np.abs(xx - x)[m] < 3))[:, None]).astype(np.uint8)
    for y in (26, 40): im[y:y + 5] = (58, 22, 18); im[y] = (110, 48, 30)
    for i, x in enumerate(range(56, w, 76)): glowb(im, x, 66, 70, '#ff9030', .6); r = Rel(); r.add(bez((-.10, .42, 1), (-.30, .20), (-.30, -.10), (-.10, -.34, 1), (.10, -.34, 1), (.30, -.10), (.30, .20), (.10, .42, 1), n=6), 'orange', .2, 'round', None, 0, lambda u, v, d, I: np.where((np.abs((u / .15 % 1) - .5) > .40), ID['crim'], np.where(np.hypot(u, v) < .2, ID['ggold'], I))); r.add(rect_(-.14, .38, .14, .48), 'bark', .05, 'smooth', .02, .05); r.add(rect_(-.14, -.42, .14, -.32), 'bark', .05, 'smooth', .02, .05); o = r.draw(44, 56, 46, (22, 28), .06 * math.sin(i * 2.1), 4); over(im, o, x - 22, 42); line(im, (x, 26), (x, 46), '#2a1010')
    glowb(im, 360, 210, 340, '#ff9a40', .45, sy=.5); G = ['smith', 'rainy', 'crane', 'mute', None, 'clay', 'faces', 'venom', 'scribe', 'star']; Q0 = P_(idle(0), yaw=36, z=-.42, lean=4, head=(4, -14), hr=(.24, -.12, -.20), wa=None, er=(-.5, -.8, -.5), hl=(.24, -.14, .20), el=(-.5, -.8, .5), cr=.7, cl=.7)
    for i, n in enumerate(G):
        x = 54 + i * 68
        if n is None: rec, H0, lk = BK['demon'][:3]; f = fig(rec, H0, lk, P_(Q0, yaw=18, z=-.36, lean=-6, head=(-8, -4), hr=(.26, .20, -.24)), .6, 80, (260, 240), 8, None, (-.6, 0, .3), amb=.22, key=(.1, -.6, .7)); f = rim(f, '#ffd090', (0, -1), 2)
        else:
            rec, H0, lk = SK[n]; lk = dict(lk, strips={k: v for k, v in lk.get('strips', {}).items() if k in ('f1', 'f2', 'f3', 'f4', 't1')}); f = fig(rec, H0, lk, P_(Q0, yaw=36 + 4 * (i % 3)), .3 + .1 * i, 66, (230, 220), 8, None, (-.6, 0, .3), amb=.20); f = f if i < 4 else f[:, ::-1]; f = tint(f, '#b07860', .42); f = rim(f, '#ffb060', (1 if i < 4 else -1, -1), 1)
        over(im, f, x - f.shape[1] // 2 + (26 if n is None else 0), 262 - f.shape[0] + 8)
    T = yy >= 214; C = rampd(np.clip(.52 - (yy - 214) / 60 + .10 * np.sin(xx * .05 + np.sin(yy * .3)), 0, 1), pal('#160806 #34140c #5e2814 #944a20 #cc7a34'), .5); im[T] = C[T]; im[214:216] = (246, 176, 96); m = (yy >= 238); im[m] = (im[m] * .35).astype(np.uint8); im[238:240] = (120, 56, 30)
    for i in range(10): r = Rel(); FN['cup10' if i == 9 else 'bowlm'](r) if False else FN['cup10'](r); o = r.draw(24, 24, 11, (12, 12), 0, 6); over(im, o, 54 + i * 68 - 12 + (26 if i == 4 else 0) + (10 if i > 4 else 0), 196)
    item(im, 'cup9', 318, 196, 15); rec, H0, lk = PK['boy'][:3]; f = fig(rec, H0, dict(lk, strips=lk['strips']), P_(idle(0), yaw=-52, lean=10, head=(12, 8), hr=(.30, -.10, -.18), wa=None, er=(-.5, -.8, -.5), hl=(.30, -.14, .16), el=(-.5, -.8, .5), cr=.9, cl=.9), .5, 104, (260, 220), 8, None, (-.5, 0, .3), amb=.18); f = rim(f, '#ffd8a0', (-1, -1), 2); over(im, f, 652 - 130, 300 - 212); r = Rel(); r.add(bez((-.16, .52, 1), (-.20, .34), (-.42, .10), (-.36, -.34), (.36, -.34), (.42, .10), (.20, .34), (.16, .52, 1), n=6), 'porc', .24, 'round', None, 0, lambda u, v, d, I: np.where((np.abs(v - .30) < .04) | (np.abs(np.hypot((u / .3 % 1) - .5, (v + .06) * 2.2) - .28) < .09), ID['cobalt'], I)); r.add(strip(bez((.30, .22), (.62, .34), (.66, .52), n=6), (.12, .08, .07)), 'porc', .08, 'round', None, .02); o = r.draw(54, 50, 34, (24, 26), -.35, 4)[:, ::-1]; over(im, o, 588, 192); embers(im, 70, ['#ffb050', '#ffe0a0'], 4, (0, 60, w, 230)); return im
def rect_(x0, y0, x1, y1): return np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], float)
def u2():
    w, h = 340, 210; im = grad([(0, '#12060a'), (.5, '#4a1814'), (1, '#b05a24')], w, h); glowb(im, 200, 190, 220, '#ffa040', .6); f = bust(*BK['demon'][:3], ppm=226, w=w, h=h, yaw=34, hy=-12, lift=-.02); f = rim(f, '#ffd8a0', (1, -1), 2); over(im, f, -34, 0); glowb(im, 262, 140, 60, '#ffd070', .5); item(im, 'cup9', 264, 146, 56, -.12, '#fff0c0'); embers(im, 40, ['#ffb050', '#fff0a0'], 7); return im
def u3():
    w, h = 720, 290; im = rays(w, h, 330, 128, '#050307 #1c0408 #5a0a10 #c8301c #ff8a3a #fff4dc', 120, 60, 12, .72); rec, H0, lk = BK['demon'][:3]
    q = P_(G0, yaw=66, z=-.02, lean=-10, tw=-6, head=(10, 6), hr=(-.16, -.20, -.40), wa=None, cr=.2, hl=(.22, -.06, .34), el=(-.5, -.5, .8), cl=.2, fr=(-.24, 0, 10, 0, -.12), fl=(.20, 0, 0, 0, .10)); f = fig(rec, H0, lk, q, .5, 122, (430, 330), 14, None, (5, 0, 1.)); f = silh(f, '#070408 #1c0810 #4a1018 #8a2020 #d85a38'); f = rim(f, '#fff0d8', (1, -1), 2); over(im, f, 262 - 215, h - 322)
    rec, H0, lk = PK['boy'][:3]; q = P_(JUP, yaw=70, z=.0, lean=-14, head=(-8, 4), hr=(-.04, .10, -.46), wa=None, er=(-.4, -.4, -.8), hl=(-.02, .12, .46), el=(-.4, -.4, .8), cr=.05, cl=.05); b = fig(rec, H0, lk, q, .4, 128, (330, 300), 40, None, (7, 0, 2.)); b = rim(b, '#fff8e8', (1, -1), 2); X, Y = 352 - 165, h - 330
    s, sw_, sh_ = sw('sw_dawn', 176, 184); s = rim(s, '#ffffff', (0, -1), 1); x0, y0 = 500 - sw_ // 2, 124 - sh_ // 2; bk_ = s.copy(); cut = 352 - x0; bk_[:, max(0, cut):] = 0; fr_ = s.copy(); fr_[:, :max(0, cut)] = 0; over(im, b, X, Y); over(im, fr_, x0 + 34, y0); glowb(im, 392, 122, 104, '#fff4d0', 1.); glowb(im, 392, 122, 44, '#ffffff', 1.); [line(im, (392 + math.cos(t) * 10, 122 + math.sin(t) * 10), (392 + math.cos(t) * r_, 122 + math.sin(t) * r_), '#ffffff') for t, r_ in zip(np.linspace(0, 6.1, 14), (60, 24, 44, 30, 70, 26, 40, 58, 28, 46, 24, 66, 30, 42))]; rg = np.random.RandomState(4)
    for i in range(130): a = rg.normal(math.pi, .6); d = rg.uniform(8, 250); dots(im, [(346 + math.cos(a) * d, 120 - math.sin(a) * d + d * d / 900, rg.choice([1, 2, 2, 3]))], ['#fff0b0', '#ffd070', '#ffffff'][rg.randint(3)])
    item(im, 'cup10', 452, 226, 22, .7, '#ffe090'); [dots(im, [(452 + rg.normal(0, 26), 236 + rg.normal(0, 10), rg.choice([1, 2]))], '#e8b060') for _i in range(22)]; return im
UU = dict(u1=u1, u2=u2, u3=u3)
def saveu(n): im = np.asarray(UU[n]())[..., :3].astype(np.uint8).copy(); im = frame(im); Image.fromarray(im).quantize(220, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(f'/home/claude/blade/web/c/{n}.png', compress_level=9); return n, os.path.getsize(f'/home/claude/blade/web/c/{n}.png') // 1024
def make(n): im = B[n]() if n in B else old(n); im = np.asarray(im)[..., :3].astype(np.uint8).copy(); vign(im, .5 if n != 'ink' else .1); return frame(im) if False else im
def save(n):
    im = make(n); q = Image.fromarray(im).quantize(200, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); q.save(f'/home/claude/blade/web/c/k_{n}.png', compress_level=9); return n, os.path.getsize(f'/home/claude/blade/web/c/k_{n}.png') // 1024
if __name__ == '__main__':
    N = list(B) + list(OLD) + ['ink']; sel = sys.argv[2].split(',') if len(sys.argv) > 2 else N
    if sys.argv[1] == 'u': [print(*saveu(n)) for n in UU]; sys.exit()
    if sys.argv[1] == 'look': L = [make(n) for n in sel]; cv2.imwrite('/tmp/m.png', np.vstack([np.hstack(L[i:i + 2] + [np.zeros_like(L[0])] * (2 - len(L[i:i + 2]))) for i in range(0, len(L), 2)])[..., ::-1])
    else:
        from multiprocessing import Pool
        with Pool(2) as p:
            for r in p.imap_unordered(save, sel): print(*r, flush=True)
