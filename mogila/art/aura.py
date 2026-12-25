# Эффекты обликов. Серые кадры красятся цветом облика прямо в игре: пламя вокруг тела, крылья, следы, лепестки, снег, дым, тушь
from env import *; from pack import *; from rel import *
import math
G5 = np.array([[70, 70, 76], [122, 122, 130], [176, 176, 182], [226, 226, 230], [255, 255, 255]], np.uint8)
def lev(v, d=.8): h, w = v.shape; return np.clip(np.floor(v * 5 + (bay(h, w) - .5) * d), 0, 5).astype(int)
def gray(v, d=.8): q = lev(v, d); o = np.zeros((*q.shape, 4), np.uint8); m = q > 0; o[m, :3] = G5[q[m] - 1]; o[m, 3] = 255; return o
def colr(q, P): o = np.zeros((*q.shape, 4), np.uint8); m = q > 0; o[m, :3] = P[q[m] - 1]; o[m, 3] = 255; return o
A = {}
def put(k, f, d, an=None, loop=0): h, w = f[0].shape[:2]; A[k] = dict(f=f, d=[d] * len(f) if np.isscalar(d) else d, loop=loop, anchor=an or (w // 2, h // 2))
# ── пламя вокруг тела ──
def flame(W, H, F, wb, ww, top, seed, k0=.5, k1=2.2, py=4):
    n1 = fbm(H, W, 3, py, seed, 4, .55).T; n2 = fbm(H, W, 5, py + 2, seed + 7, 4, .55).T; y, x = np.mgrid[0:H, 0:W].astype(float); x -= W / 2 - .5; z = (H - 4 - y) / top; o = []
    prof = np.where(z < 0, 0, np.interp(np.clip(z, 0, 1.25), [0, .12, .35, .62, .85, 1.0, 1.25], [wb * .8, wb * 1.05, ww, ww * .86, ww * .56, ww * .24, 0]))
    for i in range(F):
        a = np.roll(n1, -int(round(H * i / F)), 0); b = np.roll(n2, -int(round(H * i / F)), 0); n = np.abs(a - .5) * 1.1 + b * .55 + .05; n = np.clip(n, 0, 1); sw = np.sin(z * 5 - i / F * 2 * np.pi) * 3 * np.clip(z, 0, 1); v = 1 - np.abs(x + sw) / np.maximum(prof, .8) + (n - .5) * (k0 + k1 * np.clip(z, 0, 1.2)); v = np.where((z < -.02) | (prof <= 0), 0, v); o.append(np.clip(v, 0, 1))
    return o
put('auo', [gray(np.where(v > .04, .22 + v * .55, 0), .5) for v in flame(120, 160, 8, 22, 36, 122, 3, .75, 2.9, 5)], 70, (60, 155), 1)
put('aui', [gray(np.where(v > .10, .30 + v * .75, 0), .5) for v in flame(84, 132, 8, 14, 23, 98, 11, .65, 2.4, 5)], 70, (42, 127), 1)
put('flm', [gray(np.where(v > .05, .25 + v * .95, 0), .4) for v in flame(16, 26, 8, 4.4, 5.6, 21, 5, .3, 1.1, 2)], 65, (8, 20), 1)
put('flx', [gray(np.where(v > .05, .25 + v * .95, 0), .4) for v in flame(26, 40, 8, 7, 9, 33, 9, .35, 1.3, 3)], 65, (13, 33), 1)
# ── крылья ──
def wing(t, W=156, H=170, kx=1.):
    """перепончатое крыло, t — фаза взмаха; спина справа внизу"""
    f = math.sin(t * 2 * math.pi); g = math.sin(t * 2 * math.pi - .9); S = np.array([132. if kx > 0 else 24., 124.]); an = lambda a, l: np.array([-math.cos(math.radians(a)) * kx, -math.sin(math.radians(a))]) * l
    E = S + an(62 + 16 * f, 44); Wr = E + an(38 + 30 * g, 40); T = [Wr + an(a, l) for a, l in ((70 + 26 * g, 26), (12 + 30 * g, 50), (-22 + 26 * g, 52), (-52 + 22 * g, 50), (-78 + 14 * f, 46))]; R_ = [S + np.array([-2, 14.])]; ss = 4
    im = np.zeros((H * ss, W * ss), np.float32); P = lambda L: np.round(np.array(L) * ss).astype(np.int32); q = T[1:] + [R_[0] + an(-60, 12)]; mem = [Wr]
    pts = [S, E, Wr, T[1]]
    for a, b in zip(q[:-1], q[1:]): m = (a + b) / 2; c = m + (np.array(Wr) - m) * .24; ts = np.linspace(0, 1, 9)[1:]; pts += [(1 - u) ** 2 * a + 2 * u * (1 - u) * c + u * u * b for u in ts]
    pts += [R_[0]]; cv2.fillPoly(im, [P(pts)], .42); 
    yy, xx = np.mgrid[0:H * ss, 0:W * ss].astype(np.float32) / ss; d = np.hypot(xx - Wr[0], yy - Wr[1]); im = np.where(im > 0, np.clip(.34 + .30 * (d / 60) + .10 * np.sin(np.arctan2(yy - Wr[1], xx - Wr[0]) * 11), .2, .8), 0).astype(np.float32)
    ed = cv2.dilate((im == 0).astype(np.uint8), np.ones((ss * 2 + 1,) * 2, np.uint8)) * (im > 0); im = np.where(ed > 0, .97, im).astype(np.float32); bone = np.zeros_like(im)
    for a, b, w0, w1 in [(S, E, 5.4, 4.2), (E, Wr, 4.2, 3.2)] + [(Wr, k, 2.6, 1.) for k in T] + [(E, (T[-1] + R_[0]) / 2, 1.8, .8)]:
        for u in np.linspace(0, 1, 40): c = a + (b - a) * u; cv2.circle(bone, tuple(int(v) for v in np.round(c * ss)), int(max(1, (w0 + (w1 - w0) * u) * ss / 2)), 1., -1)
    im = np.where(bone > 0, .13, im); hi = np.roll(bone, ss, 0); im = np.where((bone > 0) & (hi == 0), .55, im); v = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA); a = cv2.resize((im > 0).astype(np.float32), (W, H), interpolation=cv2.INTER_AREA); v = np.where(a > .45, v / np.maximum(a, .01), 0); o = np.zeros((H, W, 4), np.uint8); q = np.clip((v * 6 + (bay(H, W) - .5) * .35).astype(int), 0, 5); LG = np.array([[34, 34, 40], [74, 74, 82], [118, 118, 126], [166, 166, 172], [214, 214, 218], [255, 255, 255]], np.uint8); m = v > 0; o[m, :3] = LG[q[m]]; o[m, 3] = 255; return o
put('wng', [wing(i / 10) for i in range(10)], 75, (132, 126), 1); put('wnf', [wing(i / 10, 112, 170, -.52) for i in range(10)], 75, (24, 126), 1)
# ── летит и падает ──
def rot_(k, w=9): return [None]
def petal(s, L, wd, bend=.0, n=8):
    o = []
    for i in range(n):
        a = i / n * 2 * math.pi; sq = .35 + .65 * abs(math.cos(a)); y, x = np.mgrid[0:s, 0:s].astype(float) - s / 2 + .5; r = a * .5 + .4; X = (x * math.cos(r) + y * math.sin(r)); Y = (-x * math.sin(r) + y * math.cos(r)) / sq; Y = Y - bend * X * X; k = np.clip(1 - (X / L) ** 2, 0, 1); v = np.where((np.abs(X) < L) & (np.abs(Y) < wd * k), .62 + .38 * (Y < 0) - .3 * (np.abs(Y) < .5) * 0, 0); o.append(gray(v, .1))
    return o
put('pet', petal(9, 3.6, 2.3), 90, None, 1); put('lef', petal(11, 5., 2.0, .05), 90, None, 1); put('fth', petal(15, 7., 2.4, .05), 100, None, 1)
SN = ['0010100 0001000 1011101 0110110 1011101 0001000 0010100', '00100 01110 11011 01110 00100', '010 111 010', '10001 01010 00100 01010 10001']
def bits(s): b = np.array([[int(c) for c in r] for r in s.split()]); o = np.zeros((*b.shape, 4), np.uint8); o[b > 0] = 255; return o
def pad(im, s): o = np.zeros((s, s, 4), np.uint8); h, w = im.shape[:2]; y, x = (s - h) // 2, (s - w) // 2; o[y:y + h, x:x + w] = im; return o
put('sno', [pad(bits(s), 7) for s in SN], 200)
# осколок льда, поворот
def shard(a, s=17):
    y, x = np.mgrid[0:s, 0:s].astype(float) - s / 2 + .5; X = x * math.cos(a) + y * math.sin(a); Y = -x * math.sin(a) + y * math.cos(a); k = np.where(X > 0, (1 - X / 7.5), (1 + X / 5.)); v = np.where((np.abs(Y) < 2.6 * k) & (k > 0), np.where(Y < -.3, .98, np.where(Y < .8, .72, .45)), 0); return gray(v, .05)
put('shd', [shard(i / 16 * 2 * math.pi) for i in range(16)], 100, None, 1)
# дым и души
def smoke(s, F, sd):
    y, x = np.mgrid[0:s, 0:s] - s / 2 + .5; o = []; n = fbm(s, s, 4, 4, sd, 4)
    for i in range(F): t = i / (F - 1); R = s * (.20 + .26 * t); v = np.clip(1.1 - np.hypot(x, y + t * 5) / R + (np.roll(n, i * 3, 0) - .5) * 1.1, 0, 1) * (1 - t * .35); o.append(gray(np.where(n > t * .72 - .05, v * .85, 0), .7))
    return o
put('smk', smoke(34, 8, 4), 85); put('smk2', smoke(52, 8, 9), 90)
def wisp(i, F=8, w=22, h=34):
    y, x = np.mgrid[0:h, 0:w].astype(float); x -= w / 2 - .5; p = i / F * 2 * math.pi; z = (h - 9 - y); cx = np.where(z > 0, np.sin(z * .28 + p) * z * .16, 0); r = np.where(z > 0, np.clip(6.6 * (1 - z / 25.) ** .8, 0, 9), np.sqrt(np.clip(6.6 ** 2 - z * z, 0, None))); v = np.where((np.abs(x - cx) < r) & (z < 25), .35 + .75 * (1 - np.abs(x - cx) / np.maximum(r, .5)), 0); e = (np.hypot(x - 2.4, z - 1.5) < 1.5) | (np.hypot(x + 2.0, z - 1.5) < 1.5); return gray(np.where(e, .16, v), .5)
put('wsp', [wisp(i) for i in range(8)], 80, (11, 25), 1)
# ── следы на земле ──
def lotus(t, w=40, h=20):
    y, x = np.mgrid[0:h, 0:w].astype(float); x -= w / 2 - .5; z = h - 3 - y; v = np.zeros((h, w)); g = min(1, t * 2.4); f = max(0, t - .55) / .45
    for a, l, b in ((-72, 15, .5), (72, 15, .5), (-44, 15, .66), (44, 15, .66), (-18, 14, .82), (18, 14, .82), (0, 13, 1.)):
        r = math.radians(a * g); X = x * math.sin(r) + z * math.cos(r); Y = x * math.cos(r) - z * math.sin(r); L = l * (.35 + .65 * g); k = 3.4 * np.sin(np.clip(X / L, 0, 1) * math.pi) ** .8; v = np.where((X > 0) & (X < L) & (np.abs(Y) < k), np.maximum(v * 0, b - .25 * (np.abs(Y) / np.maximum(k, .2))), v)
    n = fbm(w, h, 8, 4, 3, 3); return gray(np.where(n > f * 1.05 - .02, v, 0), .3)
put('lot', [lotus(i / 7) for i in range(8)], 70, (20, 17))
def frostp(t, w=44, h=18):
    y, x = np.mgrid[0:h, 0:w].astype(float); x -= w / 2 - .5; z = h - 3 - y; v = np.zeros((h, w)); rg = np.random.RandomState(4); f = max(0, t - .6) / .4
    for i in range(9): a = math.radians(-80 + 20 * i + rg.uniform(-6, 6)); L = rg.uniform(7, 17) * min(1, t * 3 + .2); X = x * math.sin(a) + z * math.cos(a) * 1.; Y = x * math.cos(a) - z * math.sin(a); k = 1.9 * (1 - X / L); v = np.where((X > 0) & (X < L) & (np.abs(Y) < k), np.where(Y < 0, 1., .62), v)
    n = fbm(w, h, 8, 4, 8, 3); return gray(np.where(n > f * 1.05 - .02, v, 0), .2)
put('frs', [frostp(i / 7) for i in range(8)], 70, (22, 15))
def inkp(t, w=46, h=16, sd=2):
    y, x = np.mgrid[0:h, 0:w].astype(float); x -= w / 2 - .5; y -= h - 5; n = fbm(w, h, 7, 3, sd, 4); r = 1 - np.hypot(x / (20 * min(1, .35 + t * 3)), y / 4.6); f = max(0, t - .5) / .5; v = np.where(r + (n - .5) * 1.4 > .12, 1, 0); return gray(np.where(n > f * 1.05 - .02, v, 0), 0)
put('ikp', [inkp(i / 7) for i in range(8)], 75, (23, 11))
def brush(t, w=150, h=44):
    """мазок кистью: сухой хвост, рваный край"""
    y, x = np.mgrid[0:h, 0:w].astype(float); u = x / w; n = fbm(w, h, 5, 14, 6, 4); s = fbm(w, h, 2, 30, 9, 3); c = h / 2 + 6 * np.sin(u * 3.0) - 3; k = 12 * np.sin(np.clip(u * 1.05 + .06, 0, 1) * math.pi) ** .45 * (.62 + .38 * u); v = np.where((np.abs(y - c) < k * (1 + (n - .5) * .5)) & (s > .30 + .36 * (1 - u) ** 1.6), 1, 0); f = max(0, t - .3) / .7; return gray(np.where(s * .6 + n * .4 > f * .95 - .02, v, 0), 0)
put('brs', [brush(i / 7) for i in range(8)], [40, 40, 50, 60, 60, 60, 60, 60], (128, 24))
def drip(i): s = 9; y, x = np.mgrid[0:s, 0:s] - s // 2; r = (3.2, 2.4, 1.6, 1.)[i]; return gray(np.where(np.hypot(x, y) < r, 1, 0), 0)
put('drp', [drip(i) for i in range(4)], 100)
# молния: короткие ломаные
def bolt(sd, s=46):
    rg = np.random.RandomState(sd); im = np.zeros((s * 4, s * 4), np.float32); P = [np.array([s * .5, 2.])]; 
    for i in range(6): P.append(np.array([s * .5 + rg.uniform(-9, 9), 2 + (i + 1) * (s - 6) / 6]))
    def seg(P, w):
        for a, b in zip(P[:-1], P[1:]): cv2.line(im, tuple(int(v) for v in a * 4), tuple(int(v) for v in b * 4), 1., w)
    seg(P, 9); k = rg.randint(1, 4); q = [P[k], P[k] + np.array([rg.choice([-1, 1]) * rg.uniform(7, 12), 7]), P[k] + np.array([rg.choice([-1, 1]) * rg.uniform(9, 16), 15])]; seg(q, 6); v = cv2.resize(im, (s, s), interpolation=cv2.INTER_AREA); return gray(np.where(v > .22, .45 + v * .7, 0), .1)
put('blt', [bolt(i) for i in (3, 5, 8, 11, 14, 21)], 45, (23, 23))
# круг знаков за спиной
def halo(i, F=12, s=92, n=12):
    y, x = np.mgrid[0:s, 0:s] - s / 2 + .5; r = np.hypot(x, y); a = (np.arctan2(y, x) / (2 * math.pi) + i / F / n) % 1; t = (a * n) % 1; v = np.zeros((s, s)); v = np.where(np.abs(r - 43) < 1.0, .75, v); v = np.where(np.abs(r - 31) < .8, .55, v); q = (r > 33) & (r < 41); u = (t - .5) * 2 * math.pi * r / n / 1.; w = r - 37; g = (np.floor(a * n) * 7 % 5).astype(int); gl = [(np.abs(u) < .9) | (np.abs(w) < .8) & (np.abs(u) < 5), (np.abs(np.abs(u) - 3) < .9) | (np.abs(w) < .8) & (np.abs(u) < 3), (np.abs(np.abs(u) + np.abs(w) - 3.4) < .9), (np.abs(w - 2.4) < .8) & (np.abs(u) < 4) | (np.abs(u) < .9) & (w < 3), (np.abs(w + u * .7) < .9) & (np.abs(u) < 4) | (np.abs(w - 2.6) < .7) & (np.abs(u) < 4)]
    for k, m in enumerate(gl): v = np.where(q & (g == k) & m, 1., v)
    return gray(v, .1)
put('hal', [halo(i) for i in range(6)], 90, (46, 46), 1)
# блик глаза и звёздочка
def star(r, s=17): y, x = np.mgrid[0:s, 0:s] - s // 2; ax, ay = np.abs(x), np.abs(y); v = np.where((ay < 1) & (ax < r * .5), 1. - ax / (r * .5 + .01) * .6, np.where((ax < 1) & (ay < r * .5), 1. - ay / (r * .5 + .01) * .6, 0)); return gray(np.maximum(v, np.where(np.hypot(x, y) < r * .22, 1, 0)), 0)
put('str', [star(r) for r in (3, 7, 12, 16, 12, 7, 3)], 50)
# огненное колесо под ногами, для полёта на клинке
def disc_(i, F=6, w=92, h=22): y, x = np.mgrid[0:h, 0:w].astype(float); x -= w / 2 - .5; y -= h / 2 - .5; r = np.hypot(x / 42, y / 8.5); a = np.arctan2(y / 8.5, x / 42) / (2 * math.pi) + i / F / 6; n = np.sin(a * 6 * 2 * math.pi + r * 7); return gray(np.where((r < 1) & (r > .42), np.clip(.35 + .5 * (r - .4) + .35 * n, 0, 1), 0), .7)
put('dsk', [disc_(i) for i in range(6)], 60, (46, 11), 1)
# ── облики девяти: знаки, бабочки, круги дождя и звука, паучки, чаши, лица ──
def glyph7(sd): rg = np.random.RandomState(sd); b = np.zeros((9, 9), np.float32); [b.__setitem__((slice(y, y + 1), slice(1, 8)), 1) for y in rg.choice([1, 3, 4, 6, 7], 2, False)]; [b.__setitem__((slice(1, 8), slice(x, x + 1)), 1) for x in rg.choice([2, 4, 6], 1 + sd % 2, False)]; b[rg.randint(1, 8), rg.randint(1, 8)] = 1; return gray(b, 0)
put('gly', [glyph7(i) for i in (2, 5, 9, 12, 17, 23)], 200)
def butter(i):
    w = [5.2, 4.2, 2.2, 1.0, 2.2, 4.2][i]; y, x = np.mgrid[0:11, 0:13].astype(float); x -= 6; y -= 5; X = np.abs(x) / w; v = np.where((np.hypot((X - .55) / .5, (y + 1.6) / 2.6) < 1) | (np.hypot((X - .45) / .36, (y - 1.8) / 1.9) < 1), np.where(X > .82, .45, .85), 0); v = np.where((np.abs(x) < .6) & (np.abs(y) < 3), .25, v); return gray(v, .1)
put('btf', [butter(i) for i in range(6)], 60, None, 1)
def ripp(t, w=40, h=12, k=1.): y, x = np.mgrid[0:h, 0:w].astype(float); x -= w / 2 - .5; y -= h / 2 - .5; r = np.hypot(x / (w * .46), y / (h * .42)); R0 = .18 + .80 * t; return gray(np.where(np.abs(r - R0) < .11 * (1 - t * .5), (1 - t * .75) * k, np.where((t > .3) & (np.abs(r - R0 * .5) < .09), .45 * (1 - t), 0)), .5)
put('rip', [ripp(i / 7) for i in range(8)], 60)
def sound(t, s=120): y, x = np.mgrid[0:s, 0:s].astype(float) - s / 2 + .5; r = np.hypot(x, y); a = np.arctan2(y, x) / (2 * math.pi); R0 = 12 + 44 * (1 - (1 - t) ** 2); return gray(np.where((np.abs(r - R0) < 1.3 * (1.2 - t)) & (((a * 24 + t) % 1) < 1.1 - t), 1 - t * .7, np.where((np.abs(r - R0 * .72) < .8) & (((a * 16) % 1) < .8 - t), .55 * (1 - t), 0)), .4)
put('son', [sound(i / 8) for i in range(9)], 55)
def spid(i): b = [bits('0100000100 1010001010 1011111010 0111111100 1011111010 1010001001 0100000010'), bits('1000000010 0100000100 1011111010 0111111100 0111111100 1100000110 1000000010')][i]; b[..., :3] = 255; return b
put('spi', [spid(i) for i in range(2)], 180, None, 1)
def cupo(i): r = Rel(); r.add(bez((-.42, .30, 1), (-.34, -.10), (-.18, -.30), (.18, -.30), (.34, -.10), (.42, .30, 1), n=6), 'milk', .20, 'round', None, 0, lambda u, v, d, I: np.where(np.abs(v - .10) < .06, ID['blue'], I)); r.add(circ((0, .30), (.42, .11), 18), 'ggold', .05, 'round', None, .14); return r.draw(12, 11, 12, (6, 6), (-.12, 0, .12, 0)[i], 6)
put('cuo', [cupo(i) for i in range(4)], 160, None, 1)
import riddle_masks as RM
put('fac', [RM.small(k) for k in ('joy', 'rage', 'woe', 'fear', 'calm')], 200)
if __name__ == '__main__':
    atlas('wfx', A, (0, 0), 1024); L = [A['auo']['f'][0], A['auo']['f'][3], A['aui']['f'][0], A['wng']['f'][0], A['wng']['f'][3], A['wnf']['f'][7], A['lot']['f'][3], A['frs']['f'][3], A['ikp']['f'][3], A['brs']['f'][1], A['brs']['f'][4], A['blt']['f'][1], A['hal']['f'][0], A['wsp']['f'][1], A['smk']['f'][2], A['flx']['f'][1], A['str']['f'][3], A['dsk']['f'][0], A['shd']['f'][2], A['pet']['f'][1]]
    print(sheet(L, 10, 2))
