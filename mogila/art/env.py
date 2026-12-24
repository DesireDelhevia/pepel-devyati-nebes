# Задники, земля и предметы окружения
from weap import *
def pal(s): return np.array([hexc(x) for x in s.split()], np.uint8)
def bay(h, w): return BAY[np.arange(h)[:, None] % 4, np.arange(w)[None] % 4]
def pnoise(w, h, px, py, seed=0):
    """периодический по x шум значений, период клеток px по ширине"""
    rg = np.random.RandomState(seed); G = rg.rand(py + 3, px); x = np.arange(w) / w * px; y = np.arange(h) / h * py; xi = x.astype(int); yi = y.astype(int); fx = x - xi; fy = y - yi; fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy); a = G[yi][:, xi % px]; b = G[yi][:, (xi + 1) % px]; c = G[yi + 1][:, xi % px]; d = G[yi + 1][:, (xi + 1) % px]; return (a * (1 - fx) + b * fx) * (1 - fy[:, None]) + (c * (1 - fx) + d * fx) * fy[:, None]
def fbm(w, h, px, py, seed=0, o=5, g=.5, ridge=False):
    s = 0; a = 1; t = 0
    for i in range(o):
        n = pnoise(w, h, px * 2 ** i, max(1, int(py * 2 ** i)), seed + i * 17); n = 1 - np.abs(2 * n - 1) if ridge else n; s = s + n * a; t += a; a *= g
    return s / t
def rampd(v, P, dith=.8):
    """v 0..1 → палитра P с упорядоченным дизерингом"""
    h, w = v.shape; k = len(P) - 1; q = np.clip(np.floor(v * k + .5 + (bay(h, w) - .5) * dith), 0, k).astype(int); return P[q]
def rgba(rgb, a=None): h, w = rgb.shape[:2]; o = np.zeros((h, w, 4), np.uint8); o[..., :3] = rgb; o[..., 3] = 255 if a is None else (np.asarray(a) * 255).astype(np.uint8); return o
def over(dst, src, x, y):
    h, w = src.shape[:2]; H, Wd = dst.shape[:2]; x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, Wd), min(y + h, H)
    if x0 >= x1 or y0 >= y1: return dst
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]; d = dst[y0:y1, x0:x1]; a = s[..., 3:4] / 255.; 
    if d.shape[2] == 4: da = d[..., 3:4] / 255.; oa = a + da * (1 - a); d[..., :3] = np.where(oa > 0, (s[..., :3] * a + d[..., :3] * da * (1 - a)) / np.maximum(oa, 1e-6), 0).astype(np.uint8); d[..., 3:4] = (oa * 255).round().astype(np.uint8)
    else: d[..., :3] = (s[..., :3] * a + d[..., :3] * (1 - a)).astype(np.uint8)
    return dst
def wrapover(dst, src, x, y): W_ = dst.shape[1]; x %= W_; over(dst, src, x, y); over(dst, src, x - W_, y); return dst
def sky(w, h, stops, seed=1, cloud=None, hz=.72):
    """stops: [(доля, цвет)], облака: (палитра, порог, растяжение)"""
    t = np.linspace(0, 1, h); C = np.array([hexc(c) for _, c in stops], float); T = [a for a, _ in stops]; n = 26; tq = np.floor(t[:, None] * n + bay(h, w) * 1.) / n; rgb = np.stack([np.interp(tq, T, C[:, i]) for i in range(3)], -1); return rgb.astype(np.uint8)
def clouds(w, h, P, seed=3, px=5, py=7, thr=.52, soft=.22, lit=(1, -1), str_=1., band=None):
    f = fbm(w, h, px, py, seed, 6, .55); f2 = np.roll(np.roll(f, int(lit[0] * -5), 1), int(lit[1] * -4), 0); yy = np.linspace(0, 1, h)[:, None]; m = 1. if band is None else np.exp(-((yy - band[0]) / band[1]) ** 2); a = np.clip((f - thr) / soft, 0, 1) * m; v = np.clip(.45 + (f - f2) * 5.5 * str_ + (f - thr) * .5, 0, 1); rgb = rampd(v, P); al = np.floor(a * 4 + bay(h, w)) / 4; return rgba(rgb, np.clip(al, 0, 1))
def moon(r, P, seed=5, halo=None):
    s = r * 2 + 80; y, x = np.mgrid[0:s, 0:s] - s / 2 + .5; d = np.hypot(x, y); n = fbm(s, s, 7, 7, seed, 4, .6); cr = 0
    rg = np.random.RandomState(seed)
    for _ in range(9): a, q, rr = rg.uniform(0, 6.28), rg.uniform(0, r * .8), rg.uniform(r * .06, r * .24); e = np.hypot(x - math.cos(a) * q, y - math.sin(a) * q); cr = cr - np.clip(1.15 - e / rr, 0, .32) + .5 * np.exp(-((e - rr) / 1.6) ** 2) * (x + y < math.cos(a) * q + math.sin(a) * q) * .5
    v = .80 + (n - .5) * .9 + cr * .9 - np.clip(d / r, 0, 1) ** 4 * .34 - (x + y) / r * .07; o = rgba(rampd(np.clip(v, 0, 1), P, .7), d < r)
    if halo is not None: q = np.clip(1 - (d - r) / 38, 0, 1) ** 1.6 * .62; qn = np.floor(q * 7 + bay(s, s)) / 7; m = d >= r; o[m, :3] = halo; o[m, 3] = (qn[m] * 255).astype(np.uint8)
    return o
def mounts(w, h, y0, amp, P, seed=1, px=4, rough=.55, fog=None, fogh=70, lit=(.8, -.6), tex=1., peak=1.4, oct=7):
    r = fbm(w, 1, px, 1, seed, oct, rough, True)[0]; r = (r - r.min()) / (r.max() - r.min()); r = r ** peak; top = y0 - amp * r; yy, xx = np.mgrid[0:h, 0:w].astype(float); dep = yy - top[None]; H = fbm(w, h, px * 4, 9, seed + 50, 5, .6, True); q = fbm(w, h, px * 9, 3, seed + 90, 4, .6, True); g = np.gradient(H * 34 + q * 16 + top[None] * 0 + dep * .0); sl = np.gradient(top)[None]; v = .42 + (g[1] * lit[0] + g[0] * lit[1]) * .34 * tex + np.clip(sl * lit[0], -1, 1) * .22 * np.exp(-dep / 40) + .20 * np.exp(-dep / 7); v = cv2.GaussianBlur(np.clip(v, 0, 1).astype(np.float32), (0, 0), .8); rgb = rampd(v, P, .55)
    if fog is not None: f = np.clip((yy - (y0 - amp * .35)) / fogh, 0, 1) ** 1.1; f = np.floor(f * 9 + bay(h, w)) / 9; f = np.clip(f, 0, 1)[..., None]; rgb = (rgb * (1 - f) + np.array(hexc(fog)) * f).astype(np.uint8)
    return rgba(rgb, dep >= 0), top
def mono(r, w, h, ppm, org, ang, P, ss=4, lo=0., hi=1., **k):
    I, S, N, HT = r.draw(w, h, ppm, org, ang, ss, q=False, **k); cov = cv2.resize((I > 0).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA); s = cv2.resize(np.where(I > 0, S, 0).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA) / np.maximum(cov, 1e-3); rim = cv2.resize(np.where(I > 0, np.clip(N[..., 0] * .8 - N[..., 1] * .5, 0, 1), 0).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA) / np.maximum(cov, 1e-3); v = np.clip(lo + (hi - lo) * (s * .7 + rim * .5), 0, 1); K = len(P); return rgba(P[np.clip((v * K).astype(int), 0, K - 1)], cov > .45)
def fogfade(im, col, y0, y1, k=1.):
    h, w = im.shape[:2]; f = np.clip((np.arange(h)[:, None] - y0) / (y1 - y0), 0, 1) * k; f = np.floor(f * 8 + bay(h, w)) / 8; f = np.clip(f, 0, 1)[..., None]; im[..., :3] = (im[..., :3] * (1 - f) + np.array(hexc(col)) * f).astype(np.uint8); return im
def pine(seed=1, H=3.2, m='wood', leaf='leaf', dens=1., lean=.25, dead=False):
    rg = np.random.RandomState(seed); r = Rel(); n = 7; P = [(0, 0)]; x = 0
    for i in range(1, n): x += rg.uniform(-.16, .16) * H / 3 + lean * .10 * H; P.append((x, H * i / (n - 1) * .86))
    C = bez(*P, n=8); T = [];
    def br(p, a, L, w, d):
        q = [p]; b = a
        for j in range(3): b += rg.uniform(-.5, .5); q.append((q[-1][0] + math.cos(b) * L / 3, q[-1][1] + math.sin(b) * L / 3 * (.8 if d else 1)))
        c = bez(*q, n=5); r.add(strip(c, (w, w * .6, w * .25)), m, w * .5, 'round', z=rg.uniform(-.02, .02))
        if d > 0:
            for _ in range(2 + (dead * 1)): k = rg.randint(len(c) // 3, len(c)); br(tuple(c[k]), a + rg.uniform(-1.1, 1.1), L * rg.uniform(.4, .7), w * .5, d - 1)
        if not dead: T.append((c[-1], L)); T.append((c[len(c) // 2], L * .7))
    for i, t in enumerate(np.linspace(.42, .98, 7)): k = int(t * (len(C) - 1)); sd = 1 if i % 2 else -1; br(tuple(C[k]), (0.25 if sd > 0 else math.pi - .25) + rg.uniform(-.25, .25), H * (.40 - .26 * t) * rg.uniform(.8, 1.2), .05 * H / 3, 1 + dead)
    r.add(strip(C, (.20 * H / 3, .14 * H / 3, .10 * H / 3, .05 * H / 3)), m, .06, 'round', z=.03, pat=lambda u, v, d, I: I)
    for c, L in T:
        for _ in range(int(3 * dens)):
            a = rg.uniform(.16, .34) * H / 3 * (.6 + L); o = c + rg.normal(0, .08, 2) * [1.5, .5]; e = circ(o, (a * 1.25, a * .42), 22); e += rg.normal(0, .018, e.shape); r.add(e, leaf, .10, 'round', bev=a * .42, z=rg.uniform(.02, .16))
    return r
def bamboo(seed=1, H=6., w=.075, m='bam', leaf='leaf', bend=.4):
    rg = np.random.RandomState(seed); r = Rel(); C = bez((0, 0), (bend * .15, H * .35), (bend * .5, H * .7), (bend * 1.2, H), n=20); nd = .34
    r.add(strip(C, (w, w * .8, w * .5)), m, w * .5, 'round', pat=lambda u, v, d, I: np.where((v / nd % 1) < .055, ID['black'], I))
    for i in range(16):
        t = rg.uniform(.35, 1); p = C[int(t * (len(C) - 1))]; a = rg.uniform(-.9, .9) + (0 if rg.rand() < .5 else math.pi)
        for j in range(5): b = a + rg.uniform(-.6, .6) - .35 * math.copysign(1, math.cos(a)) * 0; L = rg.uniform(.22, .42); q = p + np.array([math.cos(b), math.sin(b) * .6 - .25]) * L; r.add(strip([p + (q - p) * .12, (p + q) / 2, q], (.012, .045, .004)), leaf, .012, 'ridge', z=rg.uniform(.0, .06))
    return r
