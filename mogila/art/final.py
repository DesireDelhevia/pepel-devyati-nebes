# Концовка: заставка седьмой главы и кадры ленты «Дверь». final.py look|save [имена]
from nine import *
import nine, deep, deepl, boss
from deep import GOD, KN
from past import PK
import land0
BG_ = boss.BK['god']; H9 = 2.85
_D = {}
def dl():
    if not _D: _D.update(deepl.land())
    return _D
def under(w, h, cam=0, mx=None, my=8, dy=0, skip=(), dark=1., ms=1.):
    """дно холма: небо из острий, дыра, плиты, чёрная вода"""
    L = dl(); im = np.zeros((h, w, 3), np.uint8); over(im, np.tile(L['sky'], (1, 14, 1))[:, :w], 0, -20 + dy); M = L['moon'] if ms == 1 else cv2.resize(L['moon'], None, fx=ms, fy=ms, interpolation=cv2.INTER_AREA)
    if 'moon' not in skip: over(im, M, (w - M.shape[1]) // 2 if mx is None else mx, my)
    for n, p, d in (('cloud', .03, 40), ('roof', .08, 0), ('mid', .16, -34), ('hill', .30, -34), ('near', .55, -20)):
        if n not in skip: over(im, np.roll(np.tile(L[n], (1, 2, 1)), -int(cam * p), 1)[:, :w], 0, d + (dy if n != 'roof' else 0))
    return (im * dark).astype(np.uint8)
def body(q, ppm, size, t=.9, rc=('#e8d4ff', '#7a48e0'), wk=None, wind=(-1.2, .1, .5), look=None, foot=12): rec, H0, lk = BG_[0], H9, look or GOD; f = fig(rec, H0, lk, q, t, ppm, size, foot, wk, wind, key=(.55, -.5, .66), line=.04); f = rim(f, rc[0], (1, -1), 2); return rim(f, rc[1], (-1, -1), 1, (.7,))
def chain_(im, a, b, col='#4a3a78', hi='#b8a0f0', s=7):
    n = int(math.hypot(b[0] - a[0], b[1] - a[1]) / s)
    for i in range(n):
        t = i / max(1, n - 1); x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t + math.sin(t * math.pi) * 14; [dots(im, [(x + dx, y + dy, 1)], col) for dx in (-1, 0, 1, 2) for dy in range(-2, 4) if i % 2 or abs(dx - .5) < 1]; dots(im, [(x, y - 2, 1)], hi)
def c8():
    w, h = 720, 324; im = under(w, h, 300, 330, -6, skip=('near', 'hill', 'cloud'), dark=.92); glowb(im, 495, 158, 250, '#5a30b8', .45); X = np.arange(w); top = 292 + 3 * np.sin(X * .03); soil(im, top, '#020106 #07040f #100a22 #22164a #8a68e0', 5, .6); rg = np.random.RandomState(3)
    for i in range(70): x = rg.randint(0, w); y = 297 + rg.randint(0, 26); l = rg.randint(6, 40); im[y, x:min(w, x + l)] = hexc('#4a34a0' if i % 3 else '#c8a8ff')
    f = body(KN, 66, (420, 330)); chain_(im, (468, 206), (404, 26)); chain_(im, (520, 210), (600, 20)); over(im, f, 500 - 210, 306 - 330 + 6); r = f[::-1].copy(); r = r[24:]; r = (r * np.array([.45, .40, .75, .30])).astype(np.uint8); over(im, r[:40], 500 - 210, 299); embers(im, 90, ['#c8a0ff', '#8a50f0', '#ffffff'], 6, (250, 20, w, 300)); return im
def d1():
    w, h = 720, 340; im = np.zeros((h, w, 3), np.uint8); X = np.arange(w); yy, xx = np.mgrid[0:h, 0:w]; s = grad([(0, '#0c0a1c'), (.35, '#2a1838'), (.7, '#7a2c3c'), (1, '#e87850')], w, 128); im[:128] = s[..., :3]; glowb(im, 360, 100, 260, '#f08050', .35, sy=.6); M = moon(44, pal('#8e2c34 #b83c3a #e06a4a #f49a62 #ffc890 #ffeec8'), 9, hexc('#e8784e')); over(im, M, 470 - M.shape[1] // 2, 54 - M.shape[0] // 2)
    top = 112 - 40 * np.exp(-((X - 340) / 190) ** 2) + 3 * np.sin(X * .06) + 2 * np.sin(X * .13); bot = 190 + 6 * np.sin(X * .05 + 1) + 5 * np.sin(X * .11); L = under(w, 200, 500, None, -40, 0, ('mid', 'near', 'roof', 'cloud'), 1., .72); im[166:166 + 174] = L[:174]; g = (yy >= top[None]) & (yy < bot[None]); tx = fbm(w, h, 40, 24, 5, 4); v = np.clip(.18 + (tx - .5) * .9 + .55 * np.exp(-(yy - top[None]) / 5) + .5 * np.exp(-(bot[None] - yy) / 4), 0, 1); C = rampd(v, pal('#07050c #120c1a #22162a #3c2438 #6a3a48'), .6); im[g] = C[g]
    rg = np.random.RandomState(8); K = ['sw_iron', 'sw_dawn', 'sw_night', 'hv_moon', 'sw_crane', 'sw_ash', 'hv_abyss', 'sp_moon']
    for i in range(46):   # клинок виден сверху рукоятью, снизу остриём: тот же самый
        x = 14 + i * 15.4 + rg.uniform(-4, 4); k = K[rg.randint(len(K))]; p = rg.uniform(26, 44) * (1.25 if i % 7 == 3 else 1); a = 90 + rg.uniform(-12, 12); t0 = top[int(x)]; stick(im, k, p, x, t0 + 3, a, '#0c0812 #1c1220 #3a2030 #7a3c44 #f0a070', .60, '#ffb080')
        b0 = bot[int(x)]; l = rg.uniform(16, 40); an = math.radians(rg.uniform(-9, 9))
        for j in range(int(l)): cx = x + math.sin(an) * j; hw = 2.2 * min(1, (l - j) / 9); [dots(im, [(cx + q, b0 + j - 2, 1)], ('#241a40', '#5a4a90', '#e8e0ff', '#9a8cd0', '#322858')[int(q) + 2]) for q in range(-2, 3) if abs(q) <= hw]
        dots(im, [(x + math.sin(an) * l, b0 + l - 3, 2)], '#ffffff')
    f = fig(REC, 1.84, HERO, P_(idle(0), yaw=60, lean=4, head=(14, -10)), .9, 20, (80, 70), 6, None, (-5, .5, 1)); over(im, rim(f, '#ffd0a0', (1, -1), 1), 338 - 40, int(top[338]) - 63); f = body(KN, 20, (130, 110), foot=6); over(im, f, 360 - 65, 305 - 104); embers(im, 60, ['#c8a0ff', '#ffffff', '#8a50f0'], 6, (0, 200, w, 330)); return im
def d2():
    w, h = 720, 300; im = under(w, h, 640, None, -20, -8, ('near', 'mid', 'cloud'), .8); glowb(im, 360, 190, 330, '#90b8ff', .42); X = np.arange(w); soil(im, 268 + 2 * np.sin(X * .04), '#020208 #060814 #0e142c #1c2c58 #9cc8ff', 5, .6)
    G = ['smith', 'rainy', 'mute', 'clay', 'scribe', None, 'star', 'crane', 'venom', 'faces']; XS = [34, 94, 156, 212, 264, 360, 462, 522, 582, 652]; PQ = P_(idle(0), yaw=58, lean=6, head=(16, -8), hr=(.46, .16, -.10), wa=None, er=(-.4, -.8, -.4), hl=(.40, .06, .16), el=(-.4, -.8, .4), cr=1, cl=1)
    f = body(KN, 62, (420, 320), rc=('#ffffff', '#a8c8ff'), look=dict(GOD, gear=[g for i, g in enumerate(GOD['gear']) if i != 1], strips={})); over(im, f, 360 - 210, 276 - 316); glowb(im, 372, 176, 96, '#ffffff', .9)
    for i, n in enumerate(G):
        if n is None: continue
        rec, H0, lk = SK[n]; x = XS[i]; near = abs(i - 5); f = fig(rec, H0, dict(lk, strips={k: v for k, v in lk.get('strips', {}).items() if k in ('f1', 'f2')}), P_(PQ, yaw=58 - 3 * (near % 2)), .3 + .1 * i, 69 + 3 * (near % 3), (240, 240), 8, ('sw_iron', 'sw_dawn', 'sw_crane', 'sw_night')[i % 4], (-.5, .1, .3), ws=.9); f = f if i < 5 else f[:, ::-1]
        l = f[..., :3].astype(float).mean(-1) / 255; P = pal('#1c3464 #3c6cac #7cb4e4 #c8e8fc #ffffff'); q = np.clip((l * 1.5 * 4 + bay(*l.shape) * .8).astype(int), 0, 4); o = np.zeros_like(f); o[..., :3] = P[q]; fade = np.clip((f.shape[0] - np.arange(f.shape[0])) / 70., 0, 1)[:, None]; al = .30 + .70 * fade; o[..., 3] = np.where((f[..., 3] > 110) & (al > bay(*l.shape) * .55), 255 * np.clip(al, 0, 1), 0).astype(np.uint8); o = rim(o, '#ffffff', (1 if i < 5 else -1, -1), 1); over(im, o, x - 120, 276 - 236 + near % 2 * 4); glowb(im, x, 170, 46, '#70a8f0', .30)
    embers(im, 120, ['#ffffff', '#c8e4ff', '#90c0ff', '#ffe0a0'], 6, (0, 20, w, 280)); return im
def d3():
    w, h = 720, 300; im = grad([(0, '#1a1024'), (.35, '#4a2a40'), (.7, '#b0705a'), (1, '#f8d0a0')], w, h); im = np.asarray(im)[..., :3].copy(); glowb(im, 360, 230, 420, '#ffe0a0', .55, sy=.7); X = np.arange(w); yy, xx = np.mgrid[0:h, 0:w]; n = fbm(w, h, 90, 26, 6, 4); a = np.clip((n - .48) * 2.2, 0, 1) * np.clip((yy - 90) / 160., 0, 1); a = np.floor(a * 5 + bay(h, w)) / 5; im = np.clip(im * (1 - .5 * a[..., None]) + np.array([255, 240, 214]) * .5 * a[..., None], 0, 255).astype(np.uint8); soil(im, 264 + 3 * np.sin(X * .02), '#6a4048 #94605a #c08c70 #e8bc90 #fff0d0', 5, .5)
    S0 = sample(CL['com']['sit'][0], .3, True); rec, H0, lk = boss.BK['demon'][:3]; q = P_(S0, yaw=52, lean=6, head=(8, -10), hr=(.42, .02, -.16), wa=None, er=(-.4, -.8, -.4), hl=(.40, -.02, .14), el=(-.4, -.8, .4), cr=.7, cl=.7); f = fig(rec, H0, dict(lk, strips={}), q, .5, 118, (420, 320), 8, None, (-1.5, .1, .6), key=(.5, -.5, .7)); m = f[..., 3] > 0; f[m, :3] = np.clip(f[m, :3] * .55 + np.array([255, 226, 190]) * .42, 0, 255).astype(np.uint8); f = rim(f, '#fffbe8', (1, -1), 2); fade = np.clip((f.shape[0] - np.arange(f.shape[0])) / 90., 0, 1)[:, None]; f[..., 3] = np.where(m & (.25 + .75 * fade > bay(*m.shape) * .8), 255, 0); over(im, f, 226 - 210, 286 - 312)
    q = P_(S0, yaw=54, lean=12, head=(10, -6), hr=(.44, .06, -.12), wa=None, er=(-.4, -.8, -.4), hl=(.38, -.06, .16), el=(-.4, -.8, .4), cr=.9, cl=.8); b = fig(REC, 1.84, HERO, q, .5, 118, (420, 320), 8, None, (-1.5, .1, .6), key=(.4, -.5, .7)); b = rim(b, '#fff0c8', (1, -1), 2)[:, ::-1]; over(im, b, 500 - 210, 286 - 312)
    glowb(im, 362, 196, 90, '#fff4d0', .8); item(im, 'cup10', 362, 206, 34, -.05, '#ffffff'); rg = np.random.RandomState(5)
    for k in range(3):   # пар
        for j in range(60): x = 356 + k * 7 + math.sin(j * .13 + k * 2) * (2 + j * .10); y = 188 - j * 1.5; dots(im, [(x, y, 2 if j < 30 else 1)], '#fffaf0') if (j * 7 + k) % 5 < 4 - j // 20 else None
    embers(im, 80, ['#ffffff', '#fff0c0', '#ffd890'], 6, (0, 20, w, 260)); return im
def d4():
    w, h = 720, 320; L = dl(); im = np.zeros((h, w, 3), np.uint8); over(im, np.tile(L['sky'], (1, 14, 1))[:, :w], 0, 0); s = 300; y, x = np.mgrid[0:s, 0:s] - s / 2; d1_, d2_ = np.hypot(x, y), np.hypot(x - 24, y - 20); c = (d1_ < 92) & (d2_ > 88); v = np.clip(1.1 - (92 - d1_) / 26, 0, 1); o = np.zeros((s, s, 4), np.uint8); C = rampd(np.where(c, np.clip(.55 + v * .4, 0, 1), 0), pal('#5a2cc0 #9a68f8 #d0b0ff #f4ecff #ffffff'), .6); o[c, :3] = C[c]; o[c, 3] = 255; o[(d1_ < 92) & ~c] = (3, 2, 8, 255); glowb(im, 470, 138, 210, '#7a48e8', .5); over(im, o, 470 - 150, 138 - 150); over(im, np.roll(L['roof'], -400, 1)[:, :w], 0, 0); over(im, np.roll(L['hill'], -300, 1)[:, :w], 0, -40); X = np.arange(w); top = np.where(X < 470, 268 + 3 * np.sin(X * .04), 268 + (X - 470) ** 1.25 * .30); soil(im, top, '#030208 #0a0716 #17102c #2c2050 #a888f0', 5, .55)
    S0 = sample(CL['com']['sit'][0], .3, True); f = fig(REC, 1.84, HERO, P_(S0, yaw=66, head=(-12, -10)), .3, 104, (420, 320), 8, None, (-4, .4, 1.2), key=(.6, -.5, .6)); f = rim(f, '#e0c8ff', (1, -1), 2); over(im, f, 356 - 210, 282 - 312); stick(im, 'sw_none', 112, 262, 270, 96, None, .62, '#c8a8ff'); item(im, 'cup10', 408, 258, 24, 0, '#ffffff')
    for j in range(40): dots(im, [(406 + math.sin(j * .15) * (1 + j * .09), 244 - j * 1.3, 1)], '#e8dcff') if j % 4 else None
    embers(im, 60, ['#c8a0ff', '#ffffff', '#ffd8a0'], 6, (0, 90, w, 260)); return im
@A_('teach')
def _():
    im = under(W_, H_, 120, 344, -10, skip=('near', 'hill', 'mid'), dark=.95); glowb(im, FX, 150, 260, '#6a38d0', .5); X = np.arange(W_); soil(im, 294 + 3 * np.sin(X * .02), '#020106 #08050f #130c26 #2a1c58 #a080f0', 5, .6); put(im, 'teach', rc=('#f0e0ff', '#8a50f0'), wind=(-2.2, .3, .6), ppm=128); embers(im, 130, ['#c8a0ff', '#ffffff', '#8a50f0', '#ff8a70'], 6, (230, 10, W_, 300)); return im
F9 = dict(c8=c8, d1=d1, d2=d2, d3=d3, d4=d4)
def saved(n): im = np.asarray(F9[n]())[..., :3].astype(np.uint8).copy(); im = frame(im); Image.fromarray(im).quantize(220, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(f'/home/claude/blade/web/c/{n}.png', compress_level=9); return n, im.shape, os.path.getsize(f'/home/claude/blade/web/c/{n}.png') // 1024
if __name__ == '__main__':
    sel = sys.argv[2].split(',') if len(sys.argv) > 2 else list(F9)
    if sys.argv[1] == 'look':
        L = [np.asarray(F9[n]())[..., :3].astype(np.uint8) for n in sel]; H0 = max(i.shape[0] for i in L); L = [np.vstack([i, np.zeros((H0 - i.shape[0], i.shape[1], 3), np.uint8)]) for i in L]; L += [np.zeros_like(L[0])] * (len(L) % 2); cv2.imwrite('/tmp/m.png', np.vstack([np.hstack(L[i:i + 2]) for i in range(0, len(L), 2)])[..., ::-1])
    else: [print(*saved(n)) for n in sel]
