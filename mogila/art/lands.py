# Задники остальных земель
from props import *; from terr import *; import land0
from pack import savep, OUT
H1, WL = 360, 1024
def grad(stops): return rgba(np.tile(sky(8, H1, stops), (1, 8, 1)))
def monoP(name, P, ppm=None, ang=0., flip=False, hi=1., lit=None):
    f, w, h, pp, kw = PR[name]; r = Rel(); f(r); k = (ppm or pp) / pp; w2, h2 = int(w * k) + 4, int(h * k) + 4; org = (w2 // 2, h2 - int(14 * k)); im = mono(r, w2, h2, pp * k, org, math.radians(kw.get('ang', 0) + ang), P, 4, 0, hi)
    if lit is not None:
        I, S_, N, HT = r.draw(w2, h2, pp * k, org, math.radians(kw.get('ang', 0) + ang), 4, q=False); m = cv2.resize((np.isin(I, [ID['lampy'], ID['lampr']])).astype(np.float32), (w2, h2), interpolation=cv2.INTER_AREA) > .5; im[m, :3] = hexc(lit)
    return (im[:, ::-1] if flip else im), (w2 // 2, h2 - int(14 * k))
def ground(L, top, P, seed, fog=None, fy=(250, 330), k=.9, tex=1.1):
    yy = np.arange(H1)[:, None]; g = yy >= top[None]; tx = fbm(WL, H1, 40, 20, seed, 4); hc = rampd(np.clip(.25 + (tx - .5) * tex + .6 * np.exp(-(yy - top[None]) / 4), 0, 1), P, .6); L[g] = 0; L[g, :3] = hc[g]; L[g, 3] = 255
    if fog: fogfade(L, fog, *fy, k)
    return L
def line(y0, amp, px, seed): t = fbm(WL, 1, px, 1, seed, 4, .45)[0]; return y0 - amp * (t - t.min()) / (t.max() - t.min())
def put(L, im, an, x, y): return wrapover(L, im, int(x) - an[0], int(y) - an[1])
def blank(): return np.zeros((H1, WL, 4), np.uint8)
def sun(r, P, halo, seed=3): return moon(r, pal(P), seed, hexc(halo))
def bamboo_():
    rg = np.random.RandomState(4); L = dict(sky=grad([(0, '#06141c'), (.25, '#0d2c34'), (.5, '#24564e'), (.68, '#5c8c6c'), (.82, '#a8bd86'), (1, '#d2d6a0')])); L['moon'] = sun(34, '#8fae9a #b4ccaa #d2e0bc #e8f0d0 #f8fae6 #ffffff', '#a8c8a0'); L['cloud'] = clouds(WL, 200, pal('#123a3c #245650 #4c8068 #8cb084 #c6d6a0'), 21, 4, 8, .50, .22, (1, -1), 1., (.6, .3)); L['far'] = mounts(WL, H1, 236, 110, pal('#2e625a #417868 #5a9078 #80ac88'), 15, 5, .48, '#9ab884', 66, tex=.6, peak=1.7)[0]
    def grove(P, n, sc, y0, amp, seed, fog, fy, thick=1.):
        G = blank(); top = line(y0, amp, 3, seed); A = [monoP('bam%d' % (i + 1), P, 44 * sc) for i in range(4)]
        for i in range(n): x = rg.randint(0, WL); im, an = A[rg.randint(4)]; put(G, im if rg.rand() < .5 else im[:, ::-1], an, x, top[x] + rg.randint(2, 14))
        ground(G, top, P[:4], seed); return fogfade(G, fog, *fy, .92)
    L['mid'] = grove(pal('#1f4c48 #2a5e54 #3a7462 #548c70'), 90, .52, 262, 26, 31, '#86a87c', (150, 300)); L['hill'] = grove(pal('#10302e #18403a #245446 #3a7054'), 74, .78, 292, 34, 32, '#4a7a62', (190, 350)); L['near'] = grove(pal('#06171a #0a2222 #12302a #1e4636'), 40, 1.25, 326, 22, 33, '#1c3e36', (230, 420)); return L, dict(moon=-.30, bg='#0a1a1c')
def snow_():
    rg = np.random.RandomState(6); L = dict(sky=grad([(0, '#080c24'), (.22, '#14204c'), (.45, '#2c4a86'), (.62, '#5f86bc'), (.78, '#a6c0de'), (1, '#e4ecf6')])); yy, xx = np.mgrid[0:H1, 0:64]; L['moon'] = sun(30, '#9ab4d4 #bccfe4 #d8e4f0 #ecf2fa #ffffff #ffffff', '#9cb8e0', 9); C = clouds(WL, 200, pal('#20366a #3a5c94 #6c92c2 #aac4e0 #e6eef8'), 41, 4, 8, .50, .22, (1, -1), 1., (.6, .3))
    n = fbm(WL, 200, 6, 2, 77, 4); y = np.arange(200)[:, None]; w = 70 + 34 * np.sin(np.arange(WL)[None] / WL * 4 * np.pi) + (n - .5) * 60; au = np.clip(1 - np.abs(y - w) / 34, 0, 1) * np.clip(fbm(WL, 200, 60, 1, 78, 3) * 1.6 - .35, 0, 1); q = np.floor(au * 5 + bay(200, WL)) / 5; m = (q > 0) & (C[..., 3] < 60); C[m, :3] = (96, 226, 190); C[m, 3] = (q[m] * 110).astype(np.uint8); L['cloud'] = C
    M, top = mounts(WL, H1, 236, 150, pal('#4a6c9c #7a9cc6 #b4cde6 #f0f6fc'), 25, 4, .5, '#b4cce4', 90, tex=.9, peak=1.6); L['far'] = M; M, top = mounts(WL, H1, 268, 96, pal('#2a4470 #4a6c9e #88a8cc #dce8f4'), 27, 6, .52, '#8eaed0', 60, tex=1.); P = pal('#16264a #22386a #36568c #7ea0c8 #e8f0f8')
    for x, nme, s in ((180, 'cityA', .62), (260, 'cityC', .55), (600, 'cityB', .60), (840, 'cityC', .72), (905, 'cityA', .5)): im, an = monoP(nme, P, 48 * s, lit='#ffd890'); put(M, im, an, x, top[x] + 30)
    fogfade(M, '#8eaed0', 236, 300, .95); L['mid'] = M
    def pines(P, n, sc, y0, amp, seed, fog, fy):
        G = blank(); tp = line(y0, amp, 3, seed); A = [monoP(k, P, 48 * sc) for k in ('snowpine1', 'snowpine2')]
        for i in range(n): x = rg.randint(0, WL); im, an = A[rg.randint(2)]; put(G, im, an, x, tp[x] + 5)
        ground(G, tp, P[1:], seed, tex=.5); return fogfade(G, fog, *fy, .85)
    L['hill'] = pines(pal('#1a2c50 #2a4472 #4a6c9e #90b0d4 #dce8f4'), 46, .55, 296, 40, 42, '#9cb8d8', (250, 360)); L['near'] = pines(pal('#0c1630 #14244a #223a68 #3e5e92 #7898c2'), 22, 1.05, 330, 26, 43, '#3e5e92', (290, 460)); return L, dict(moon=-.70, bg='#1c2c50')
def city_():
    rg = np.random.RandomState(8); L = dict(sky=grad([(0, '#0e0a24'), (.24, '#2a1844'), (.46, '#6a2e5c'), (.62, '#b8505c'), (.76, '#ee8a5c'), (.9, '#ffbe78'), (1, '#ffd896')])); L['moon'] = sun(26, '#f08a50 #ffb060 #ffd080 #ffe8a8 #fff6d0 #ffffff', '#ffb070', 11); L['cloud'] = clouds(WL, 200, pal('#3a1c4c #6e305c #b04e5c #ee8a60 #ffc88c'), 51, 5, 8, .49, .2, (-1, 1), 1.1, (.55, .33)); L['far'] = mounts(WL, H1, 228, 60, pal('#6a3458 #84405c #a4525e #cc7064'), 35, 6, .5, '#e08a64', 60, tex=.5, peak=1.8)[0]
    F = L['far']; y = np.arange(H1)[:, None]; sea = y >= 226; t = fbm(WL, H1, 24, 90, 5, 3); v = np.clip(.62 - (y - 226) / 130 * .5 + (t - .5) * 1.1, 0, 1); C = rampd(np.broadcast_to(v, (H1, WL)), pal('#3a2050 #6a305c #a8505e #ee9464 #ffd48c'), .6); m = np.broadcast_to(sea, (H1, WL)); F[m, :3] = C[m]; F[m, 3] = 255
    def roofs(P, n, sc, y0, amp, seed, fog, fy, lit):
        G = blank(); tp = line(y0, amp, 3, seed); A = [monoP(k, P, 48 * s * sc, lit=lit) for k in ('cityA', 'cityB', 'cityC', 'houseB') for s in (.85, 1.)]; X = np.sort(rg.uniform(0, WL, n))
        for x in X: im, an = A[rg.randint(len(A))]; put(G, im if rg.rand() < .5 else im[:, ::-1], an, x, tp[int(x) % WL] + rg.randint(4, 30))
        ground(G, tp + 22, P[:4], seed); return fogfade(G, fog, *fy, .8)
    L['mid'] = roofs(pal('#4a2450 #60305a #7e4060 #a85868'), 26, .42, 262, 14, 52, '#c87864', (200, 330), '#ffd070'); L['hill'] = roofs(pal('#2a1638 #3c1e46 #5a2e52 #84445c'), 16, .72, 306, 16, 53, '#7a4058', (230, 400), '#ffc850'); G = blank(); tp = line(330, 8, 4, 54); P = pal('#120a1e #1c1028 #2e1a38 #4a2a48')
    for x in range(20, WL, 146): im, an = monoP('lantern', P, 62, lit='#ff7a48'); put(G, im, an, x, tp[x] + 4)
    for x in (90, 420, 700): im, an = monoP('stall', P, 56, lit='#ff9a58'); put(G, im, an, x, tp[x] + 4)
    L['near'] = ground(G, tp, P, 55); return L, dict(moon=-.62, moony=70, bg='#180e20')
def canyon_():
    rg = np.random.RandomState(9); L = dict(sky=grad([(0, '#26103a'), (.22, '#5a1e48'), (.44, '#a83c44'), (.62, '#e87040'), (.8, '#ffb060'), (1, '#ffe0a0')])); L['moon'] = sun(44, '#ff9a4a #ffb860 #ffd880 #fff0b0 #ffffe0 #ffffff', '#ffc070', 13); L['cloud'] = clouds(WL, 200, pal('#5a2048 #943848 #d85e44 #ffa05c #ffdc9c'), 61, 3, 9, .52, .18, (-1, -1), 1., (.5, .33))
    def mesa(y0, amp, P, seed, px, fog, fh):
        t = fbm(WL, 1, px, 1, seed, 3, .4)[0]; t = (t - t.min()) / (t.max() - t.min()); s = np.clip((t - .42) * 6, 0, 1) * .72 + np.clip((t - .7) * 7, 0, 1) * .28; top = y0 - amp * s + (fbm(WL, 1, 60, 1, seed + 1, 3)[0] - .5) * 7; yy = np.arange(H1)[:, None]; dep = yy - top[None]; q = np.random.RandomState(seed)
        z = yy + (fbm(WL, H1, 5, 3, seed + 4, 3) - .5) * 34 + (fbm(WL, H1, 60, 20, seed + 5, 3) - .5) * 5; bd = np.cumsum(q.uniform(4, 21, 60)) - 30; k_ = np.clip(np.searchsorted(bd, z), 1, len(bd) - 1); tone = q.uniform(-.16, .16, len(bd) + 1)[k_]; lo = bd[k_] - z; hi = z - bd[k_ - 1]; tone = tone + np.where(lo < 1.4, -.20, 0) + np.where(hi < 1.6, .16, 0)
        X = np.arange(WL); cx = (X[None] + (fbm(WL, H1, 24, 9, seed + 6, 3) - .5) * 26).astype(int) % WL; c1 = fbm(WL, 1, 34, 1, seed + 7, 4, .6, True)[0]; g1 = np.gradient(cv2.GaussianBlur(np.tile(c1, 3)[None].astype(np.float32), (0, 0), 1.6)[0])[WL:2 * WL]; fl = np.clip(g1 / (np.abs(g1).max() + 1e-9) * 1.7, -1, 1)[cx]; crack = (c1[cx] > np.quantile(c1, .93))
        sl = np.gradient(cv2.GaussianBlur(top.astype(np.float32)[None], (0, 0), 3)[0]); stp = np.clip(s * 1.6, .25, 1)[None]; tx = fbm(WL, H1, 90, 40, seed + 3, 4); v = np.clip(.44 + tone * (.5 + .5 * stp) + fl * .20 * stp - crack * .16 * stp + (tx - .5) * .45 + np.clip(sl * .25, -.3, .3)[None] + .34 * np.exp(-dep / 2.2), 0, 1); o = rgba(rampd(v, P, .42), dep >= 0); return fogfade(o, fog, y0 - amp * .3, y0 - amp * .3 + fh, .95)
    L['far'] = mesa(238, 120, pal('#9a3c44 #b84e44 #d8684a #f08c58'), 65, 5, '#ffb868', 110); L['mid'] = mesa(270, 130, pal('#6e2438 #8c323a #b04a3e #d8704a'), 66, 7, '#e8884c', 100); H_ = mesa(300, 110, pal('#3e1428 #561c2e #7a2c32 #a8483a'), 67, 8, '#a8503c', 120); L['hill'] = H_; G = blank(); tp = line(330, 24, 4, 68); P = pal('#1c0a18 #2c101e #481a26 #7a2c2e')
    for i in range(9): x = rg.randint(0, WL); k = ('maple1', 'maple2', 'redrock', 'dead1')[rg.randint(4)]; im, an = monoP(k, P, 58); put(G, im, an, x, tp[x] + 5)
    L['near'] = ground(G, tp, P, 69); return L, dict(moon=-.34, bg='#2c101e')
def gate_():
    rg = np.random.RandomState(10); L = dict(sky=grad([(0, '#2a3a8c'), (.25, '#5a6cb8'), (.48, '#a49cd0'), (.66, '#e8b4b8'), (.82, '#ffd8a8'), (1, '#fff2cc')])); L['moon'] = sun(60, '#ffd890 #ffe8b0 #fff4d0 #ffffe8 #ffffff #ffffff', '#ffe8b8', 15); L['cloud'] = clouds(WL, 200, pal('#7a80c4 #b0a4d4 #ecc0c4 #ffe0c0 #fffaf0'), 71, 4, 6, .46, .22, (-1, -1), 1.3, (.5, .4))
    def sea(y0, amp, P, seed, px, a=1.):
        G = blank(); yy, xx = np.mgrid[0:H1, 0:WL].astype(float); rg2 = np.random.RandomState(seed); v = np.full((H1, WL), -1.); X = np.arange(px) * WL / px
        for x in np.concatenate([X, X + WL / px * .5]): r = rg2.uniform(.82, 1.28) * amp; cy = y0 - rg2.uniform(-.1, .36) * amp; dx = (xx - x + WL / 2) % WL - WL / 2; d = np.hypot(dx * .75, yy - cy); s = np.where(d < r, np.clip(.60 - (yy - cy) / r * .42 - dx / r * .12, 0, 1), -1); v = np.maximum(v, s) if False else np.where((s >= 0) & (np.sqrt(np.maximum(r * r - d * d, 0)) > np.where(v >= 0, G[..., 0] * 0. + 0, 0)), np.maximum(s, v), v)
        base = yy > y0 + amp * .3; v = np.where((v < 0) & base, .35, v); n = fbm(WL, H1, 40, 14, seed, 4); m = v >= 0; C = rampd(np.clip(v + (n - .5) * .5, 0, 1), P, .7); G[m, :3] = C[m]; G[m, 3] = 255; return G
    P = pal('#8478b4 #a894c4 #d4b0c4 #f4d4c4'); F = sea(246, 44, pal('#a8a0d4 #ccb4d4 #f0ccc8 #ffe8d0 #fffaf0'), 72, 12)
    for x, k, s in ((120, 'cityA', .5), (330, 'cityC', .62), (560, 'gate', .5), (760, 'cityA', .7), (930, 'cityC', .45)): im, an = monoP(k, P, 48 * s, lit='#fff0c0'); B_ = blank(); put(B_, im, an, x, 236); L.setdefault('_f', blank()); over(L['_f'], B_, 0, 0)
    T_ = L.pop('_f'); over(T_, F, 0, 0); L['far'] = T_; L['mid'] = sea(276, 52, pal('#8c8cc8 #b8a8d4 #e8c4cc #ffe4cc #fffcf4'), 73, 10); L['hill'] = sea(312, 58, pal('#7078b8 #9c98cc #d4b8d0 #fcdccc #fffaf0'), 74, 8); G = blank(); P2 = pal('#3c3a78 #54509a #7a70b4 #a894c8 #dcbcd0')
    for x in range(60, WL, 256): r = Rel(); col(r, 0, -.1, 5.2, .5, 'marb', .0); box(r, -.45, -.1, .45, .35, 'marb', .1, .06, .05); box(r, -.42, 5.0, .42, 5.4, 'marb', .1, .06, .05); im = mono(r, 70, 300, 50, (35, 290), 0, P2); put(G, im, (35, 290), x, 352)
    L['near'] = np.where(sea(352, 40, P2[:4], 75, 9)[..., 3:] > 0, sea(352, 40, P2[:4], 75, 9), G); return L, dict(moon=-.44, bg='#8c8cc8')
def abyss_():
    rg = np.random.RandomState(12); L = dict(sky=grad([(0, '#030208'), (.3, '#080518'), (.6, '#160c36'), (.85, '#2e1860'), (1, '#482888')])); L['moon'] = sun(20, '#5a30b0 #8048e0 #a878ff #d0b0ff #f0e4ff #ffffff', '#6a3cc8', 17); L['cloud'] = clouds(WL, 200, pal('#0c0820 #180f3a #2a1a5c #4a2c90 #7a4cd0'), 81, 4, 6, .50, .22, (1, 1), 1., (.6, .4))
    def cav(y0, amp, P, seed, px, fog, fy, stal=True):
        G = blank(); yy = np.arange(H1)[:, None]; t = fbm(WL, 1, px, 1, seed, 5, .55, True)[0]; t = (t - t.min()) / (t.max() - t.min()); top = y0 - amp * t ** 1.8; tx = fbm(WL, H1, 50, 14, seed + 1, 4, .55, True); v = np.clip(.1 + tx * .7 + .35 * np.exp(-(yy - top[None]) / 5), 0, 1); m = yy >= top[None]; C = rampd(v, P, .5); G[m, :3] = C[m]; G[m, 3] = 255
        if stal: t2 = fbm(WL, 1, px * 2, 1, seed + 9, 5, .6, True)[0]; b = 4 + 100 * np.clip(t2 - .45, 0, 1) ** 1.6 * amp / 60; m = yy < b[None]; G[m, :3] = C[m]; G[m, 3] = 255
        return G, top
    F, _ = cav(260, 120, pal('#1a1040 #241656 #342074 #4a2e98'), 82, 7, 0, 0); L['far'] = fogfade(F, '#3a2478', 200, 330, .8); M, top = cav(286, 110, pal('#0f0a28 #181038 #261a54 #3a287c'), 83, 9, 0, 0); P = pal('#2a1470 #4a2cb0 #7a50e8 #b090ff #e8dcff')
    for i in range(16): x = rg.randint(0, WL); k = ('crys1', 'crys2', 'crys3')[rg.randint(3)]; im, an = monoP(k, P, 40); put(M, im, an, x, top[x] + 5)
    L['mid'] = M; Hh, top = cav(316, 80, pal('#08061a #0e0a26 #181238 #281c58'), 84, 8, 0, 0)
    for i in range(7):   # рёбра великана
        x = 300 + i * 34; r = Rel(); r.add(strip(bez((-.1, -.3), (-.5, 1.4), (.0, 2.8), (.75, 3.2)), (.34, .26, .16, .04)), 'bone', .1, 'round'); im = mono(r, 110, 180, 44, (44, 172), 0, pal('#1c1640 #2c2260 #463888 #7864bc')); put(Hh, im, (44, 172), x, 322)
    L['hill'] = Hh; N_, top = cav(340, 50, pal('#040310 #070518 #0d0a26 #161038'), 85, 7, 0, 0, False); L['near'] = N_; return L, dict(moon=-.20, bg='#070418')
def sea_():
    import props2; PR.update(props2.P2); rg = np.random.RandomState(21); yy, xx = np.mgrid[0:H1, 0:WL].astype(float)
    L = dict(sky=grad([(0, '#040814'), (.22, '#0a1a36'), (.44, '#14405e'), (.60, '#2c7486'), (.72, '#74b0a8'), (.80, '#cfe0b4'), (1, '#7ab0ac')])); L['moon'] = sun(38, '#7cb4b8 #a4d0c4 #cce6d0 #e8f6e0 #f8fff0 #ffffff', '#8cd0c4', 19)
    L['cloud'] = clouds(WL, 200, pal('#081226 #12263e #20445c #3c7480 #8cbcac'), 91, 3, 7, .42, .26, (1, -1), 1.2, (.55, .35))
    def water(G, y0, P, seed, gl=0.):
        m = yy >= y0; n = fbm(WL, H1, 14, 90, seed, 4); n2 = fbm(WL, H1, 40, 120, seed + 3, 3); d = np.clip((yy - y0) / 70, 0, 1); v = np.clip(.62 - d * .40 + (n - .5) * .85 + (n2 - .5) * .35, 0, 1); v = np.where(yy < y0 + 1.5, .95, v); C_ = rampd(v, P, .5); G[m, :3] = C_[m]; G[m, 3] = 255
        if gl: w = 16 + (yy - y0) * .55; s = (np.abs(xx - 512) < w * (.4 + n)) & (np.sin(yy * 1.25 + n * 9) > .15) & m; G[s, :3] = hexc('#d8f0d0')
        return G
    def karst(P, n, y0, hr, wr, seed, fog, fy, k=.9):
        q = np.random.RandomState(seed); top = np.full(WL, 999.); X = np.arange(WL)
        for i in range(n):
            x0 = q.uniform(0, WL); h_ = q.uniform(*hr); w = q.uniform(*wr); dx = np.abs((X - x0 + WL / 2) % WL - WL / 2) / w; pr = np.where(dx < 1, 1 - np.minimum(dx, 1) ** q.uniform(2.6, 4.6), -1); top = np.minimum(top, np.where(pr > 0, y0 - h_ * pr, 999))
        top = top + (fbm(WL, 1, 90, 1, seed + 2, 4)[0] - .5) * 12; G = blank(); st = fbm(WL, H1, 130, 9, seed + 4, 4, .6); tx = fbm(WL, H1, 50, 34, seed + 5, 4); sl = np.gradient(cv2.GaussianBlur(np.where(top > 900, y0, top).astype(np.float32)[None], (0, 0), 2.)[0]); m = (yy >= top[None]) & (top[None] < 900) & (yy < y0 + 4); v = np.clip(.42 + (st - .5) * 1.0 + (tx - .5) * .4 + np.clip(-sl * .06, -.24, .24)[None] + .30 * np.exp(-np.clip(yy - top[None], 0, 400) / 6), 0, 1); C_ = rampd(v, P, .5); G[m, :3] = C_[m]; G[m, 3] = 255; return fogfade(G, fog, *fy, k)
    F = blank(); over(F, karst(pal('#3a7484 #4c8a94 #66a4a4 #8cc0b4'), 9, 256, (40, 120), (16, 44), 92, '#9cccb8', (150, 262), .85), 0, 0); water(F, 254, pal('#2a6478 #3c8090 #58a0a4 #90c8b8'), 93, 1); L['far'] = F
    M = blank(); P = pal('#122c40 #1c4256 #2c5e70 #4a8890'); [(lambda ia, x, y: put(M, ia[0], ia[1], x, y))(monoP(k, P, pp, lit='#ffd890'), x, y) for x, k, pp, y in ((210, 'cityC', 25, 226), (985, 'light', 26, 284))]; B2 = pal('#1c4256 #2a5a6c #42808a #6cacaa'); [(lambda ia, x: put(M, ia[0], ia[1], x, 292))(monoP(k, B2, pp, flip=f), x) for x, k, pp, f in ((640, 'ribs', 42, False), (838, 'ribs2', 38, True))]
    over(M, karst(pal('#14364c #1e4a60 #2e6676 #4c8a90'), 6, 280, (70, 165), (26, 58), 95, '#5c9ca0', (130, 296), .72), 0, 0); water(M, 280, pal('#10344a #1a4a60 #2c6c7c #529a9c'), 96); L['mid'] = M
    Hh = blank(); P = pal('#0a1e30 #102c42 #1a4258 #2e6474')
    for x, k, pp, y in ((130, 'wreckA', 44, 330), (520, 'wreckB', 50, 326), (760, 'wreckA', 34, 322), (330, 'basA', 60, 330), (930, 'basA', 50, 330)): im, an = monoP(k, P, pp, ang={130: -7, 760: 6}.get(x, 0), flip=x == 760); put(Hh, im, an, x, y)
    water(Hh, 312, pal('#0a2034 #0f2e44 #1a465c #347080'), 97); L['hill'] = Hh; G = blank(); tp = line(342, 16, 5, 98); P = pal('#050c18 #081424 #0e2032 #18344a')
    for i in range(16): x = rg.randint(0, WL); k = ('pierp', 'basB', 'anch', 'weed', 'corA', 'pierp')[rg.randint(6)]; im, an = monoP(k, P, 62); put(G, im, an, x, tp[x] + 6)
    L['near'] = ground(G, tp, P, 99); return L, dict(moon=-.50, bg='#0a1830')
ALL = dict(bamboo=bamboo_, snow=snow_, city=city_, canyon=canyon_, gate=gate_, abyss=abyss_, sea=sea_)
if __name__ == '__main__':
    import sys; O = []
    for k in (sys.argv[1].split(',') if len(sys.argv) > 1 else ALL):
        L, o = ALL[k]()
        for n, v in L.items(): savep(f'{OUT}/l_{k}_{n}.png', v)
        im = land0.mock(L, cam=300); O.append(cv2.resize(im, (1398 // 2 * 1, 644 // 2 * 1), interpolation=cv2.INTER_NEAREST))
    O += [np.zeros_like(O[0])] * (len(O) % 2); cv2.imwrite('/tmp/m.png', np.vstack([np.hstack(O[i:i + 2]) for i in range(0, len(O), 2)])[..., ::-1]); os.system(f'du -ch {OUT}/l_* | tail -1')
