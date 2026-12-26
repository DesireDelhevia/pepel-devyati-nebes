# Облики девяти учеников и ещё три: вышивка точка в точку по ткани, крупные приметы силуэта
from skins import *
import skins
for n_, s_ in dict(clay='#24120e #54301f #8a5434 #b87c50 #d9a878 #f4dab6', patin='#0c2826 #194842 #307466 #58a68e #90d4b8 #dcfff0', porc='#38406a #7484ac #aebcd6 #d8e2f0 #f0f6fc #ffffff', cobalt='#0a1040 #142a78 #2048b0 #3f74dc #7eaaf4 #c8e0ff', plum='#12061a #2a0f36 #4a1c54 #743274 #a45a98 #dca0cc', toxic='#0c2408 #1c4c10 #38841c #6cc034 #aeea62 #ecffb8',
                       paperc='#3c2c24 #7c6248 #b89a70 #dcc498 #f2e2bc #fffbe6', iron='#0c0c12 #1e2028 #363a46 #565c6c #868e9e #c8d0da', tigr='#3a1606 #7c3a0c #c06c18 #e89c34 #fac868 #fff0b8', azure='#0c1838 #1c3468 #34609c #5c94c4 #94c8e4 #dcf6ff', starb='#050720 #0c1140 #161f66 #26348c #4658b8 #8ea0ec', bamb='#1c1a0c #423c1a #6e662c #9c9444 #c8c06c #f0eab0', wine='#1a0410 #400a22 #6e1636 #a02a4c #cc5470 #f4a0ac', teal2='#04201f #0a4242 #147070 #27a49c #68d6c8 #d0fff4').items(): ext(n_, s_)
for k_, v_ in dict(gred=2.6, ggold=2.2, gcyan=2.6, goldb=1.7, ink=2.2, cobalt=1.3, toxic=1.5, rose=1.5).items(): WGT[ID[k_]] = v_
_ = lambda m: ID[m]
# ── узоры: x поперёк, y вниз (метры), W и L размеры куска; ноль = ткань как есть ──
def h2(i, j, s=0): v = np.sin(i * 127.1 + j * 311.7 + s * 74.7) * 43758.5453; return v - np.floor(v)
def over(*F):
    def f(x, y, W, L):
        o = np.zeros(x.shape, np.int32)
        for g in F: q = g(x, y, W, L); o = np.where(q > 0, q, o)
        return o
    return f
def low(F, h, soft=0.):
    """узор только у подола: h метров снизу"""
    return lambda x, y, W, L: np.where(y > L - h + soft * np.sin(x * 14), F(x, y, W, L), 0)
def seig(m1, m2=0, r=.078, lw=.014):
    """волны чешуйкой"""
    def f(x, y, W, L):
        o = np.zeros(x.shape, np.int32); dn = np.zeros(x.shape, bool); j0 = np.floor(y / (r / 2))
        for k in (2, 1, 0): j = j0 + k; cx = (np.floor((x - (j % 2) * r) / (2 * r)) + .5) * 2 * r + (j % 2) * r; d = np.hypot(x - cx, y - j * r / 2); u = (d <= r) & (y <= j * r / 2) & ~dn; ln = (d > r - lw) | (np.abs(d - r * .52) < lw * .45); o = np.where(u, np.where(ln, _(m1), _(m2) if m2 else 0), o); dn |= u
        return o
    return f
def clouds(m1, m2, cw=.34, ch=.24, dens=.75, s=1, k=1.):
    def f(x, y, W, L):
        o = np.zeros(x.shape, np.int32); j = np.floor(y / ch); X = x + (j % 2) * cw / 2; i = np.floor(X / cw); a = h2(i, j, s); u = (X / cw - i - .5) * cw + (h2(i, j, s + 1) - .5) * .08; v = (y / ch - j - .5) * ch; fl = np.where(h2(i, j, s + 2) > .5, 1, -1); u = u * fl; d = np.full(x.shape, 9.)
        for cx, cy, r in ((-.075, .012, .036), (-.020, -.016, .054), (.045, .004, .042), (.088, .022, .024)): d = np.minimum(d, np.hypot(u - cx * k, v - cy * k) - r * k)
        d = np.where(v > .040 * k, 9, d); on = a < dens; o = np.where(on & (d < 0), np.where(d > -.014, _(m1), _(m2)), 0); c = np.hypot(u + .020 * k, v + .012 * k); o = np.where(on & (np.abs(c - .026 * k) < .007), _(m1), o); return np.where(on & (np.abs(v - .044 * k) < .008) & (np.abs(u) < .135 * k), _(m1), o)
    return f
def feath(m1, m2, w=.075, h=.085, tip=.62, b=.05, shaft=None):
    """перья черепицей, концы другим цветом"""
    def f(x, y, W, L):
        j = np.floor(y / h); v = y - j * h; q = lambda jj: (x / w + (jj % 2) * .5); u1 = (q(j - 1) % 1) - .5; up = v < b * np.sqrt(np.maximum(1 - (2 * u1) ** 2, 0)); J = np.where(up, j - 1, j); u = (q(J) % 1) - .5; e = (y - (J + 1) * h) / b; ed = np.abs(e - np.sqrt(np.maximum(1 - (2 * u) ** 2, 0))) < .24; I_ = np.floor(q(J)); far = (J + 1) * h / L + (h2(I_, J) - .5) * .10 > tip; o = np.where(far, _(m1), 0); o = np.where(ed & (e > -.2) | (np.abs(np.abs(u) - .5) < .05), np.where(far, _(shaft or m2), _(m2)), o); return np.where((np.abs(u) < .05) & ~far, _(m2), o)
    return f
def lamel(m1, m2=None, w=.050, h=.072, off=.5):
    """пластинки доспеха: щели и шнуровка"""
    def f(x, y, W, L): j = np.floor(y / h); u = (x / w + (j % 2) * off) % 1; v = (y / h) % 1; o = np.where((v > .80) | (u < .16), _(m1), 0); return np.where((np.abs(u - .58) < .17) & (np.abs(v - .30) < .15), _(m2), o) if m2 else o
    return f
def vines(m1, m2, m3, step=.20, a=.045, lam=.36, fl=.050):
    """лоза с листьями и цветами"""
    def f(x, y, W, L):
        i = np.floor(x / step); ph = h2(i, 0, 3) * 6.28; cx = (i + .5) * step; vx = cx + a * np.sin(y / lam * 6.283 + ph); o = np.where(np.abs(x - vx) < .010, _(m1), 0); k = np.floor(y / (lam / 4)); ly = (k + .5) * lam / 4; lx = cx + a * np.sin(ly / lam * 6.283 + ph); sd = np.where(k % 2 == 0, 1, -1); u, v = (x - lx) * sd - .030, y - ly; o = np.where((np.abs(u) / .034 + np.abs(v - u * .5) / .016 < 1), _(m1), o); q = lam * .75; k = np.floor(y / q + h2(i, 1, 5)); fy = (k + .5 - h2(i, 1, 5)) * q; fx = cx + a * np.sin(fy / lam * 6.283 + ph) + np.where(k % 2 == 0, .02, -.02); r = np.hypot(x - fx, y - fy); t = np.arctan2(y - fy, x - fx); R_ = fl * (.80 + .22 * np.cos(5 * t)); return np.where(r < R_, np.where(r < fl * .32, _(m3), _(m2)), o)
    return f
def starsP(m1, m2, m3, cell=.085, s=5):
    """ночное небо: звёзды, созвездия, туман"""
    def f(x, y, W, L):
        n = np.sin(x * 9 + 2.2 * np.sin(y * 8)) + np.sin(y * 7 - x * 4 + 1) + .9 * (h2(np.floor(x / .021), np.floor(y / .021), 3) - .5); o = np.where(n > 1.5, _(m3), 0); i, j = np.floor(x / cell), np.floor(y / cell); px, py = lambda a, b: (a + .2 + .6 * h2(a, b, s)) * cell, lambda a, b: (b + .2 + .6 * h2(a, b, s + 1)) * cell
        for a, b in ((0, 0), (-1, 0), (0, -1)):
            I_, J = i + a, j + b; x0, y0 = px(I_, J), py(I_, J);
            for c, d, t in ((1, 0, .34), (0, 1, .30)): x1, y1 = px(I_ + c, J + d), py(I_ + c, J + d); dx, dy = x1 - x0, y1 - y0; q = np.clip(((x - x0) * dx + (y - y0) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1); D = np.hypot(x - x0 - q * dx, y - y0 - q * dy); o = np.where((h2(I_ * 3 + c, J * 5 + d, s + 7) < t) & (D < .0045), _(m2), o)
        x0, y0 = px(i, j), py(i, j); r = h2(i, j, s + 3); d = np.hypot(x - x0, y - y0); o = np.where(d < .006 + .012 * r * r, _(m1), o); return np.where((r > .86) & ((np.abs(x - x0) < .005) | (np.abs(y - y0) < .005)) & (d < .034), _(m1), o)
    return f
def flamP(m1, m2, m3, h=.34):
    def f(x, y, W, L): t = (L - y) / h; g = lambda k, p, q: (1 - np.abs(((x / k + p + .10 * np.sin(t * 5 + x * 9)) % 1) * 2 - 1)) ** q; a = .22 + .80 * g(.17, 0, 1.5) * (.6 + .4 * np.sin(x * 11)); b = .10 + .62 * g(.17, .03, 1.8) * (.6 + .4 * np.sin(x * 11)); c = .02 + .40 * g(.17, .05, 2.2); return np.where(t < c, _(m3), np.where(t < b, _(m2), np.where(t < a, _(m1), 0)))
    return f
def dragP(m1, m2, m3, a=.30, w=.040, n=1.35, y0=.12, y1=.82):
    """вышитый дракон: тело волной, гребень, лапы, голова с рогами"""
    def f(x, y, W, L):
        t = np.linspace(0, 1, 70); py = (y0 + (y1 - y0) * t) * L; px = W * .5 + W * a * np.sin(t * n * 6.283 + .4) * (1 - .25 * t); o = np.zeros(x.shape, np.int32); D = np.hypot(x[:, None] - px, y[:, None] - py); i = D.argmin(1); d = D[np.arange(len(x)), i]; ti = t[i]; wd = w * (1.05 - .80 * ti ** 1.6); g = wd + .020 * (np.abs(((ti * 24) % 1) - .5) * 2) * (ti < .93); o = np.where(d < g, _(m1), 0); o = np.where(d < wd * .72, np.where((ti * 34) % 1 < .42, _(m2), _(m1)), o); o = np.where(d < wd * .22, _(m2), o)
        for q, s in ((.24, 1), (.42, -1), (.62, 1)): k = int(q * 69); X, Y = (x - px[k]) * s, y - py[k]; o = np.where((np.abs(Y - X * .35) < .010) & (X > 0) & (X < .095) | (np.abs(np.hypot(X - .10, Y - .035) - .020) < .008), _(m1), o)
        hx, hy = px[0], py[0]; X, Y = x - hx, y - hy; o = np.where((np.abs(X) / .070 + np.abs(Y + .01) / .056 < 1), _(m1), o); o = np.where((np.hypot(np.abs(X) - .026, Y + .012) < .011), _(m3), o); return np.where((np.abs(np.abs(X) - .030 - (-Y - .04) * .45) < .009) & (Y < -.035) & (Y > -.105), _(m1), o)
    return f
def textP(m1, m2=None, cw=.112, gh=.074, x0=0., dens=.50, s=1):
    """столбцы письма"""
    def f(x, y, W, L): c = np.floor(x / cw); u = (x / cw - c) * cw - .014; g = np.floor(y / gh); v = (y / gh - g) * gh - .008; a, b = np.floor(u / .0145), np.floor(v / .0145); on = (a >= 0) & (a < 4.5) & (b >= 0) & (b < 4) & (h2(a + c * 7, b + g * 13, s) < dens) & (h2(c, g, s + 9) < .90); o = np.where(on, _(m1), 0); return np.where(np.abs(x / cw - c - .97) < .03, _(m2), o) if m2 else o
    return f
def patchP(m1, m2, m3, w=.20, h=.24, lw=.013):
    """ряса из лоскутов"""
    def f(x, y, W, L): j = np.floor(y / h); X = x / w + (j % 2) * .5; i = np.floor(X); u, v = (X - i) * w, (y / h - j) * h; q = h2(i, j, 4); o = np.where(q < .33, _(m2), np.where(q < .55, _(m3), 0)); return np.where((np.minimum(u, w - u) < lw) | (np.minimum(v, h - v) < lw), _(m1), o)
    return f
def tigP(m1, k=1., s=0):
    def f(x, y, W, L): c = np.abs(x / W - .5) * 2; v = np.sin(y * 34 * k + 2.0 * np.sin(x * 10 + s) + 1.2 * np.sin(y * 9 + x * 23)); return np.where(v > .30 + .75 * (1 - c) ** 2 + .25 * np.sin(x * 31 + y * 12), _(m1), 0)
    return f
def webP(m1, n=9, step=.15, x0=.5):
    def f(x, y, W, L): X, Y = x - W * x0, y + .10; r = np.hypot(X, Y); a = np.arctan2(X, Y) / (2.6 / n); t = np.abs((a % 1) - .5) * 2; return np.where(((1 - t) * r * 2.6 / n / 2 < .0075) | (((r + .05 * (1 - t * t) * step / .15) / step) % 1 < .11), _(m1), 0)
    return f
def kin(m1, c=.15, w=.0085, s=2, m2=None, w2=.02):
    """трещины по сетке Вороного: золото по фарфору, лава по коже"""
    def f(x, y, W=1, L=1):
        i, j = np.floor(x / c), np.floor(y / c); a = np.full(x.shape, 9.); b = np.full(x.shape, 9.)
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1): I_, J = i + di, j + dj; d = np.hypot(x - (I_ + h2(I_, J, s)) * c, y - (J + h2(I_, J, s + 1)) * c); b = np.where(d < a, a, np.minimum(b, d)); a = np.minimum(a, d)
        o = np.where(b - a < w2, _(m2), 0) if m2 else np.zeros(x.shape, np.int32); return np.where(b - a < w, _(m1), o)
    return f
def bolts(m1, step=.26, w=.012):
    def f(x, y, W, L): i = np.floor(x / step); c = (i + .5) * step; k = y / .11 + h2(i, 0, 2) * 4; z = c + .055 * (np.abs((k % 2) - 1) * 2 - 1) + .02 * np.sin(k * 5); return np.where(np.abs(x - z) < w, _(m1), 0)
    return f
def B2(F, sx=.55): return lambda u, v: F(u * sx, 3 - v, sx, 3.)   # узор ткани на тело
def blot(m, k=9., t=.9, s=0): return lambda x, y, W=1, L=1: np.where(np.sin(x * k * 2.1 + s + 1.7 * np.sin(y * k)) + np.sin(y * k * 1.6 + 1.3 * np.sin(x * k * 1.4 + s)) > t, _(m), 0)
# ── вещи ──
def bone2(bone, build):
    """жёсткая деталь; строка может нести узор: (V, T, материал, two, A, fn)"""
    st = {}
    def f(s, ps, sc):
        if 'g' not in st: st['g'] = build(s.h, s)
        for q in st['g']:
            V = np.asarray(q[0]) @ ps.R[bone].T + ps.t[bone]
            if len(q) > 4: i_ = 100 + len([v for v in sc.pt if 100 <= v < 200]); m0 = ID[q[2]]; sc.pt[i_] = lambda u, v, fn=q[5], m0=m0: (lambda o: np.where(o == 0, m0, o))(fn(u, v)); sc.add(V, q[1], np.full(len(q[1]), i_), two=q[3], A=q[4])
            else: sc.add(V, q[1], q[2], two=q[3])
    return f
def HC(s, h, p, bone='head'): c = h.H[bone] + np.array(p, float) * h.k; return s.hc + (c - s.hc) * s.hs if bone == 'head' else c
def ball(c, r, m, k, n=7): V, T = lathe([(.002, r), (r * .7, r * .7), (r, 0), (r * .7, -r * .7), (.002, -r)], c, n, k=k); return (V, T[:, ::-1], m, True)
def stick(a, b, r, m, k, n=6): V, T = tube(np.array([a, b]), r * k, n, up=(.31, 1, .17)); return (V, T, m, True)
def latheA(prof, c, n, k, fn, m, two=True, ax=None):
    """тело вращения с узором: u — доля круга (зеркально, без шва), v — доля высоты"""
    V, T = lathe(prof, c, n, k=k); q = len(prof); a = np.abs(2 * np.tile(np.arange(n), q) / n - 1); A = np.column_stack([a, np.repeat(np.arange(q) / (q - 1), n)])
    if ax is not None: V = (V - c) @ ax.T + c
    return (V, T[:, ::-1], m, two, A, fn)
def tilt(p=0, r=0): return Rax([1, 0, 0], math.radians(p)) @ Rax([0, 1, 0], math.radians(r))
def stove():
    """горн за спиной: чугун, щели с огнём, труба"""
    def b(h, s):
        k = h.k; c = h.H['spine01'] + np.array([0, .235, -.13]) * k; g = lambda u, v: np.where((np.abs(v - .52) < .085) & ((u * 6 % 1) < .60), _('flame'), np.where((np.abs(v - .24) < .035) | (np.abs(v - .80) < .035), _('bronze'), 0)); o = [latheA([(.002, .27), (.07, .26), (.125, .20), (.145, .08), (.145, -.10), (.120, -.24), (.05, -.27)], c, 14, k, g, 'iron')]; p = c + np.array([-.02, .02, .25]) * k; o.append((*tube(np.array([p, p + np.array([-.01, .03, .16]) * k, p + np.array([-.03, .10, .30]) * k]), np.array([.040, .040, .046]) * k, 8, up=(1, 0, 0)), 'iron', True)); o.append((*tube(np.array([p + np.array([-.028, .092, .285]) * k, p + np.array([-.036, .12, .335]) * k]), .058 * k, 8, up=(1, 0, 0)), 'bronze', True)); o.append(ball(p + np.array([-.036, .12, .335]) * k, .046, 'flame', k)); return o
    return bone2('spine01', b)
def straps(m='leather', b_='goldb'):
    def b(h, s): k = h.k; c = h.H['spine01']; return [(*tube(np.array([c + np.array(p) * k for p in ((sd * .10, .15, .10), (sd * .12, .02, .16), (sd * .115, -.10, .10), (sd * .10, -.13, -.04), (sd * .11, -.06, -.20), (sd * .10, .12, -.24))]), .020 * k, 5, up=(1, 0, 0)), m, True) for sd in (1, -1)] + [ball(c + np.array([sd * .113, -.135, .02]) * k, .026, b_, k, 6) for sd in (1, -1)]
    return bone2('spine01', b)
def parasol(m='cobalt', m2='milk', m3='crim', R=.56, tl=50, rl=-30):
    """раскрытый зонт за спиной: спицы, кольца, стебель"""
    def b(h, s):
        k = h.k; c = h.H['spine01'] + np.array([.02, .24, .60]) * k; ax = tilt(tl, rl); n = 32; g = lambda u, v: np.where(np.abs((u * 8 % 1) - .5) > .455, _(m3), np.where((v > .93) | (np.abs(v - .60) < .022), _(m3), np.where((v > .34) & (v < .56), _(m2), np.where((v >= .64) & (v < .93) & (np.abs(np.hypot((u * 8 % 1) - .5, (v - .78) * 3.2)) < .26), _(m2), np.where((v >= .64) & (v < .93) & (np.abs(np.hypot((u * 8 % 1) - .5, (v - .78) * 3.2) - .34) < .05), _('goldb'), 0)))))
        o = [latheA([(.004, .15), (R * .30, .115), (R * .62, .045), (R * .86, -.03), (R, -.085)], c, n, k, g, m, True, ax)]; tp = c + ax @ np.array([0, 0, .15]) * k; o.append(stick(c + ax @ np.array([0, 0, .12]) * k, c + ax @ np.array([0, .02, -1.12]) * k, .013, 'bark', k)); o.append(ball(tp, .026, 'goldb', k)); return o
    return bone2('spine01', b)
def beak():
    """маска журавля: длинный клюв, красное темя"""
    def b(h, s):
        k = h.k; c = HC(s, h, (0, 0, .085)); V, T = lathe([(.02, .125), (.075, .105), (.118, .045), (.124, .0), (.116, -.022)], c, 16, k=k); f = V[T].mean(1); keep = f[:, 1] < c[1] + .035 * k; mm = np.where(f[:, 2] > c[2] + .070 * k, ID['crim'], ID['milk']); o = [(V, T[:, ::-1][keep], mm[keep], True)]; a = c + np.array([0, -.105, .012]) * k; d = np.array([0, -1, -.34]); d = d / np.linalg.norm(d); P = np.array([a, a + d * .07 * k, a + d * .19 * k, a + d * .33 * k]); V, T = tube(P, np.array([.036, .026, .015, .003]) * k, 7, up=(0, 0, 1)); o.append((V, T, np.where(np.arange(len(T)) < 14, ID['goldb'], ID['iron']), True))
        for sd in (1, -1): e = c + np.array([sd * .062, -.103, .018]) * k; o.append(ball(e, .024, 'ink', k, 6)); o.append(ball(e + np.array([sd * .008, -.014, .004]) * k, .013, 'gred', k, 5))
        return o
    return bone2('head', b)
def plume(p0, d, L, m, m2, r=.012, sag=.35, n=13, side=0.):
    """длинное перо на голове: гнётся и качается"""
    d = nz(np.array(d, float)); P = []
    for i in range(n): t = i / (n - 1); P.append(np.array(p0, float) + d * L * t + np.array([side * t * t, .12 * L * t * t, -sag * L * t ** 2.4]))
    return dict(p=P, r=r, prof=[.7, .8, .9, 1.0, 1.1, 1.15, 1.2, 1.2, 1.1, .8, .2], m=m, m2=m2, t2=.62, np=3, bend=2e-7, dr=2.2, kk=5)
def tengai():
    """корзина вместо лица"""
    def b(h, s): k = h.k; c = HC(s, h, (0, -.004, .045)); g = lambda u, v: np.where((v > .50) & (v < .68) & (np.abs(u - .5) < .24) & ((u * 34 % 1) > .3), _('ink'), np.where((np.abs(v - .10) < .03) | (np.abs(v - .93) < .035), _('crim'), np.where(((u * 13) % 1 < .5) ^ ((v * 9) % 1 < .5), _('bamb'), 0))); return [latheA([(.004, .215), (.100, .200), (.150, .155), (.166, .06), (.172, -.05), (.176, -.165)], c, 22, k, g, 'straw')]
    return bone2('head', b)
def bigbeads(m='bark', m2='goldb', r=.046, n=16):
    def b(h, s):
        k = h.k; c = h.H['neck01'] + np.array([0, -.01, -.03]) * k; o = []
        for i in range(n): a = i / n * 2 * np.pi; q = .5 + .5 * math.cos(a); p = c + np.array([math.sin(a) * .185, -math.cos(a) * .150 - .025, -.05 - .25 * q ** 1.4]) * k; o.append(ball(p, r * (1.35 if i == 0 else 1), m2 if i % 4 == 0 else m, k))
        return o
    return bone2('spine01', b)
def backbell():
    """немой колокол за спиной"""
    def b(h, s): k = h.k; c = h.H['spine01'] + np.array([0, .27, -.20]) * k; g = lambda u, v: np.where((np.abs(v - .30) < .03) | (np.abs(v - .72) < .03) | (v > .95), _('goldb'), np.where((v > .36) & (v < .64) & ((u * 9 % 1) < .22), _('patin'), np.where((v > .34) & (np.sin(u * 23 + v * 9) + np.sin(v * 21 + u * 7) > 1.25), _('patin'), 0))); return [latheA([(.004, .26), (.07, .25), (.118, .20), (.134, .10), (.142, -.06), (.158, -.18), (.180, -.23), (.165, -.235)], c, 18, k, g, 'bronze'), (*tube(np.array([c + np.array([math.sin(t) * .05, 0, .27 + math.cos(t) * .05]) * k for t in np.linspace(-1.7, 1.7, 8)]), .016 * k, 6, up=(0, 1, 0)), 'goldb', True)]
    return bone2('spine01', b)
def sidebun(m='clay'):
    def b(h, s): k = h.k; c = HC(s, h, (-.035, .035, .215)); return [ball(c, .056, m, k, 9), (*tube(np.array([c + np.array([math.cos(t) * .044, math.sin(t) * .044, -.040]) * k for t in np.linspace(0, 6.29, 11)]), .014 * k, 5, up=(0, 0, 1)), 'crim', True), stick(c + np.array([-.10, .02, .0]) * k, c + np.array([.09, -.02, .012]) * k, .008, 'patin', k)]
    return bone2('head', b)
def arrows(L=((.09, .13, -.02, .5, .5), (-.05, .15, -.12, -.2, .3), (.12, .12, -.22, .3, -.1))):
    """стрелы, что остались в спине"""
    def b(h, s):
        k = h.k; o = []
        for x, y, z, a, e in L: c = h.H['spine01'] + np.array([x, y, z]) * k; d = nz(np.array([a * .5, 1., e])); q = c + d * .36 * k; o.append(stick(c, q, .009, 'bark', k)); [o.append((np.array([q - d * .11 * k, q - d * .02 * k, q + d * .02 * k + u * .040 * k, q - d * .09 * k + u * .040 * k]), np.array([(0, 1, 2), (0, 2, 3)]), 'crim', True)) for u in (np.array([1, 0, 0]), np.array([-1, 0, 0]), np.array([0, 0, 1.]), np.array([0, 0, -1.]))]
        return o
    return bone2('spine01', b)
def tuft(c0, m='moss', n=9, L=.10, bone='upperarm01.L', fl=None, sd=3):
    """трава на плече"""
    def b(h, s):
        k = h.k; rg = np.random.RandomState(sd); c = h.H[bone] + np.array(c0) * k; o = []
        for i in range(n): d = nz(np.array([rg.uniform(-.7, .7), rg.uniform(-.7, .7), 1.])); p = c + np.array([rg.uniform(-.05, .05), rg.uniform(-.05, .05), 0]) * k; o.append((*tube(np.array([p, p + d * L * .6 * k, p + (d + np.array([0, .3, -.1])) * L * rg.uniform(.8, 1.4) * k]), np.array([.011, .009, .002]) * k, 4, up=(1, .2, 0)), m, True))
        if fl: o.append(ball(c + np.array([.0, -.02, L * 1.15]) * k, .022, fl, k, 6))
        return o
    return bone2(bone, b)
def opcrown():
    """венец из помпонов и жемчуга"""
    def b(h, s):
        k = h.k; c = HC(s, h, (0, .01, .10)); g = lambda u, v: np.where((np.hypot((u * 7 % 1) - .5, (v * 3 % 1) - .5) < .30), np.where((np.floor(u * 7) + np.floor(v * 3)) % 2 == 0, _('rose'), _('milk')), 0); o = [latheA([(.03, .165), (.095, .135), (.128, .06), (.130, .012)], c, 18, k, g, 'goldb')]
        for i, a in enumerate(np.linspace(-1.25, 1.25, 7)): p = c + np.array([math.sin(a) * .115, -math.cos(a) * .115, .125 - .045 * abs(a)]) * k; o.append(ball(p, .030 if i % 2 else .036, ('crim', 'milk')[i % 2], k, 6))
        o.append(ball(c + np.array([0, -.075, .185]) * k, .042, 'gred', k)); return o
    return bone2('head', b)
def fpoles(A=((.34, .62), (.16, .74)), y=.17):
    def b(h, s): k = h.k; c = h.H['spine01'] + np.array([0, y, -.02]) * k; return [stick(c, c + np.array([sd * x, .10, z]) * k, .011, 'goldb', k) for sd in (1, -1) for x, z in A]
    return bone2('spine01', b)
def tflag(sd, x, z, m, tr, pat=None, y=.17, L=.46, w=.34): return dict(bone='spine01', at=(sd * x * .80, y + .10 * .8, -.02 + z * .80), dir=(sd * .55, 1, -.1), wd=(sd * x, .10, z), w=w, len=L, n=8, mw=5, m=m, trim=tr, te=.075, tw=.07, tip=.16, np=1, dr=3., **(dict(pat=pat) if pat else {}))
def bloom(L, bone='head'):
    """цветы: (точка, нормаль, радиус, лепестки, середина)"""
    def b(h, s):
        k = h.k; o = []
        for p, d, r, m, m2 in L:
            c = HC(s, h, p, bone); d = nz(np.array(d, float)); e1 = nz(np.cross(d, [.2, .3, 1])); e2 = np.cross(d, e1)
            for ly, (n, R_, up, mm) in enumerate(((5, 1., .15, m), (5, .62, .50, {'rose': 'wine', 'wine': 'rose', 'milk': 'rose', 'plum': 'violet'}.get(m, m)))):
                for i in range(n): a = i / n * 6.283 + ly * .5; u = e1 * math.cos(a) + e2 * math.sin(a); v = e2 * math.cos(a) - e1 * math.sin(a); q = lambda x, y, z: c + (u * x + v * y + d * z) * r * R_ * k; o.append((np.array([q(.08, 0, .05), q(.64, .30, .10 + up), q(1.12, 0, up * 1.2), q(.64, -.30, .10 + up), q(.55, 0, .02 + up * .5)]), np.array([(0, 4, 1), (1, 4, 2), (2, 4, 3), (3, 4, 0)]), mm, True))
            o.append(ball(c + d * r * .34 * k, r * .24, m2, k, 6))
        return o
    return bone2(bone, b)
def snake(m='toxic', m2='goldb'):
    """змея на плечах: лежит кольцом, голова у щеки"""
    def b(h, s):
        k = h.k; c = h.H['spine01'] + np.array([0, .0, .13]) * k; P = np.array([c + np.array(p) * k for p in ((.10, .17, -.52), (.20, .13, -.36), (.23, .02, -.18), (.225, -.05, -.02), (.17, -.08, .10), (.06, .10, .13), (-.09, .13, .13), (-.20, .02, .12), (-.225, -.10, .05), (-.17, -.19, .06), (-.13, -.22, .16), (-.12, -.20, .27), (-.115, -.24, .33))]); t = np.linspace(0, len(P) - 1, 46); i = np.clip(t.astype(int), 0, len(P) - 2); f = (t - i)[:, None]; Q_ = lambda a: P[np.clip(a, 0, len(P) - 1)]; P = .5 * (2 * Q_(i) + (Q_(i + 1) - Q_(i - 1)) * f + (2 * Q_(i - 1) - 5 * Q_(i) + 4 * Q_(i + 1) - Q_(i + 2)) * f ** 2 + (-Q_(i - 1) + 3 * Q_(i) - 3 * Q_(i + 1) + Q_(i + 2)) * f ** 3)
        r = np.interp(np.linspace(0, 1, 46), [0, .15, .5, .85, .93, .97, 1], [.006, .026, .036, .032, .026, .034, .012]) * k; V, T = tube(P, r, 8, up=(.3, .2, 1)); A = np.column_stack([np.abs(2 * np.tile(np.arange(8), 46) / 8 - 1), np.repeat(np.linspace(0, 1, 46), 8)]); g = lambda u, v: np.where(((v * 26) % 1 < .30) & (u > .25), _(m2), np.where(u < .16, _('milk'), 0)); hd = P[-2]; return [(V, T, m, True, A, g), ball(hd + np.array([-.022, -.018, .018]) * k, .012, 'gred', k, 5), ball(hd + np.array([.020, -.018, .018]) * k, .012, 'gred', k, 5)]
    return bone2('spine01', b)
def vials(L=((-.13, -.07, 'ggreen'), (-.155, .0, 'rose'), (-.15, .07, 'gcyan'))):
    def b(h, s): k = h.k; return [q for x, y, m in L for c in [h.H['upperleg01.R'] + np.array([x + .06, y, -.005]) * k] for q in ((lambda V, T: (V, T[:, ::-1], m, True))(*lathe([(.002, -.10), (.030, -.09), (.034, -.05), (.012, -.012), (.012, .012)], c, 7, k=k)), ball(c + np.array([0, 0, .02]) * k, .016, 'bark', k, 5))]
    return bone2('spine05', b)
def wingcap():
    """шапка писца с прямыми крыльями"""
    def b(h, s):
        k = h.k; c = HC(s, h, (0, .015, .085)); o = [latheA([(.004, .165), (.082, .155), (.100, .115), (.122, .055), (.126, .0)], c, 16, k, lambda u, v: np.where(np.abs(v - .93) < .07, _('goldb'), np.where((u * 10 % 1 < .12) & (v > .4), _('iron'), 0)), 'ink')]; V, T = lathe([(.004, .235), (.055, .225), (.075, .18), (.07, .12)], c + np.array([0, .045, 0]) * k, 12, k=k); o.append((V, T[:, ::-1], 'ink', True))
        for sd in (1, -1): a = c + np.array([sd * .10, .05, .055]) * k; q = lambda x, y, z: a + np.array([sd * x, y, z]) * k; o.append((np.array([q(0, 0, .020), q(.33, -.02, .035), q(.38, -.02, .012), q(.33, -.02, -.018), q(0, 0, -.012)]), np.array([(0, 1, 2), (0, 2, 3), (0, 3, 4)]), 'iron', True)); o.append((*tube(np.array([q(0, 0, .02), q(.33, -.02, .036), q(.385, -.02, .012), q(.33, -.02, -.02), q(0, 0, -.013)]), .0075 * k, 4, up=(0, 1, 0)), 'goldb', True))
        return o
    return bone2('head', b)
def bigbrush(sd=-1):
    """кисть в рост человека наискось за спиной"""
    def b(h, s): k = h.k; c = h.H['spine01'] + np.array([0, .19, -.10]) * k; d = nz(np.array([sd * .52, .10, 1.])); a = c - d * .52 * k; e = c + d * .50 * k; V, T = tube(np.array([e, e + d * .05 * k, e + d * .15 * k, e + d * .27 * k, e + d * .37 * k]), np.array([.030, .056, .062, .036, .003]) * k, 9, up=(0, 1, 0)); return [stick(a, e, .020, 'bamb', k), (V, T, np.where(np.arange(len(T)) < 40, ID['milk'], ID['ink']), True), ball(a, .026, 'crim', k), stick(e - d * .05 * k, e + d * .02 * k, .032, 'goldb', k, 8)]
    return bone2('spine01', b)
def swheel(n=9, m='silver', r0=.17, L=.46, C=None, z=.20, y=.20, w=.026):
    """колесо мечей за спиной"""
    def b(h, s):
        k = h.k; c = h.H['spine01'] + np.array([0, y, z]) * k; o = [(*tube(np.array([c + np.array([math.sin(t), 0, math.cos(t)]) * .150 * k for t in np.linspace(0, 6.284, 25)]), .017 * k, 5, up=(0, 1, 0)), 'goldb', True), (*tube(np.array([c + np.array([math.sin(t), 0, math.cos(t)]) * .10 * k for t in np.linspace(0, 6.284, 21)]), .009 * k, 5, up=(0, 1, 0)), 'ggold', True)]
        for i in range(n):
            t = (i + .5) / n * 6.283; d = np.array([math.sin(t), 0, math.cos(t)]); q = np.array([d[2], 0, -d[0]]); p = lambda a, b_, y_=0.: c + (d * a + q * b_ + np.array([0, y_, 0])) * k; mm = C[i] if C else m; r1 = r0 + .10; e = r1 + L
            o.append((np.array([p(r1, 0, -.012), p(r1, w), p(e - .07, w * .9), p(e, 0), p(e - .07, -w * .9), p(r1, -w), p(e - .07, 0, -.012)]), np.array([(0, 2, 1), (0, 6, 2), (6, 3, 2), (6, 4, 3), (0, 4, 6), (0, 5, 4)]), mm, True)); o.append(stick(p(r0, 0), p(r1, 0), .014, 'starb' if not C else 'ink', k)); o.append(stick(p(r1, -.055), p(r1, .055), .012, 'goldb', k))
        return o
    return bone2('spine01', b)
def bowl(n=7, R=.40, z=.20, y=.20, sd=4):
    """расколотая чаша нимбом: фарфор, синий узор, золотые швы"""
    def b(h, s):
        k = h.k; c = h.H['spine01'] + np.array([0, y, z]) * k; rg = np.random.RandomState(sd); o = []; g = lambda u, v: np.where((v < .10) | (v > .90) | (u < .07) | (u > .93), _('ggold'), np.where((np.abs(v - .74) < .055) | (np.abs(v - .24) < .035), _('cobalt'), np.where((np.abs(np.hypot((u * 3 % 1) - .5, (v - .50) * 2.4) - .30) < .10), _('cobalt'), 0)))
        for i in range(n):
            a0 = -2.35 + 4.7 * i / n + .06; a1 = -2.35 + 4.7 * (i + 1) / n - .06; r0 = R * rg.uniform(.97, 1.10); r1 = r0 + rg.uniform(.13, .20); m = 7; V = []; A = []
            for j in range(m):
                a = a0 + (a1 - a0) * j / (m - 1); jag = .02 * math.sin(j * 2.6 + i)
                for q, r in enumerate((r0 - jag, r0 * .5 + r1 * .5, r1 + jag)): V.append(c + np.array([math.sin(a) * r, -.05 * q, math.cos(a) * r]) * k); A.append((j / (m - 1), q / 2))
            T = [t for j in range(m - 1) for q in range(2) for t in ((j * 3 + q, j * 3 + q + 1, j * 3 + q + 4), (j * 3 + q, j * 3 + q + 4, j * 3 + q + 3))]; o.append((np.array(V), np.array(T), 'porc', True, np.array(A, float), g))
        return o
    return bone2('spine01', b)
def core(m='ggold', r=.040, z=-.13):
    """дыра в груди, что светится"""
    def b(h, s):
        k = h.k; f = s.V0[(s.gi == 2) & (np.abs(s.V0[:, 0]) < .03) & (np.abs(s.V0[:, 2] - h.H['spine01'][2] - z * k) < .03)]; y0 = f[:, 1].min() - .020 * k; c = np.array([0, y0, h.H['spine01'][2] + z * k]); a = np.linspace(0, 6.283, 9)[:8]; o = [(np.vstack([[c], c + np.column_stack([np.cos(a) * r, 0 * a, np.sin(a) * r * 1.2]) * k]), np.array([(0, 1 + j, 1 + (j + 1) % 8) for j in range(8)]), m, True)]
        for t, l in ((.5, .15), (1.4, .11), (2.5, .17), (3.6, .13), (4.4, .18), (5.5, .12)): d = np.array([math.cos(t), 0, math.sin(t)]); e = np.array([-d[2], 0, d[0]]); o.append((np.array([c + (d * r * .8 + e * .012) * k, c + (d * l * .6 + e * .02) * k, c + d * l * k, c + (d * l * .5 - e * .006) * k, c + (d * r * .8 - e * .012) * k]) + np.array([0, .004, 0]) * k, np.array([(0, 1, 3), (1, 2, 3), (0, 3, 4)]), m, True))
        return o
    return bone2('spine01', b)
def tigerhead(m='tigr', m2='ink'):
    """голова тигра вместо капюшона: морда нависает над лицом"""
    def b(h, s):
        k = h.k; c = HC(s, h, (0, .025, .135)); g = lambda u, v: np.where((np.sin(v * 21 + 2.4 * np.sin(u * 8)) > .42) & (u < .86), _(m2), 0); V, T = lathe([(.01, .185), (.085, .165), (.142, .100), (.162, .01), (.155, -.09), (.178, -.21)], c, 20, k=k); f = V[T].mean(1); keep = ~((f[:, 1] < c[1] - .03 * k) & (f[:, 2] < c[2] + .035 * k) & (np.abs(f[:, 0] - c[0]) < .115 * k)); A = np.column_stack([np.abs(2 * ((np.tile(np.arange(20), 6) / 20 + .75) % 1) - 1), np.repeat(np.arange(6) / 5, 20)]); o = [(V, T[:, ::-1][keep], m, True, A, g)]
        P = np.array([c + np.array(p) * k for p in ((0, -.080, .105), (0, -.165, .098), (0, -.235, .075), (0, -.272, .048), (0, -.285, .030))]); V, T = tube(P, np.array([.092, .080, .066, .050, .012]) * k, 10, up=(0, 0, 1)); q = np.arange(len(T)) // 20; o.append((V, T, np.where(q < 1, ID[m], ID['milk']), True)); o.append(ball(P[3] + np.array([0, -.022, .034]) * k, .027, m2, k, 6))
        for sd in (1, -1):
            e = c + np.array([sd * .078, -.128, .150]) * k; o.append(ball(e, .027, 'ggold', k, 6)); o.append(ball(e + np.array([sd * .006, -.022, 0]) * k, .011, 'ink', k, 5)); a = c + np.array([sd * .098, .01, .160]) * k
            for z, mm, y in ((1, m, 0), (.58, 'milk', -.014)): o.append((np.array([a + np.array([sd * -.052 * z, y, .0]) * k, a + np.array([sd * .046 * z, y + .01, -.035 * z]) * k, a + np.array([sd * .038 * z, y, .105 * z]) * k, a + np.array([0, .045 + y, .01]) * k]), np.array([(0, 1, 2), (1, 3, 2), (3, 0, 2)]), mm, True))
            f = c + np.array([sd * .045, -.225, .040]) * k; o.append((*tube(np.array([f, f + np.array([0, -.006, -.035]) * k, f + np.array([0, .010, -.090]) * k]), np.array([.017, .013, .002]) * k, 5, up=(1, 0, 0)), 'milk', True))
        return o
    return bone2('head', b)
def paws(m='tigr'):
    """лапы шкуры, связанные на груди"""
    def b(h, s): k = h.k; c = h.H['spine01']; o = []; [o.extend([(*tube(np.array([c + np.array(p) * k for p in ((sd * .17, .04, .11), (sd * .13, -.10, .06), (sd * .055, -.165, -.05), (-sd * .015, -.180, -.12))]), np.array([.050, .046, .040, .044]) * k, 7, up=(1, 0, 0)), m, True)] + [ball(c + np.array([-sd * .015 + q, -.200, -.150]) * k, .013, 'milk', k, 5) for q in (-.024, 0, .024)]) for sd in (1, -1)]; return o
    return bone2('spine01', b)
def spider(m='ink', m2='violet', n=4):
    """паучьи ноги из спины: колено выше головы, острый конец у земли"""
    def b(h, s):
        k = h.k; o = []; c = h.H['spine01'] + np.array([0, .15, -.06]) * k
        for i in range(n):
            q = i / (n - 1)
            for sd in (1, -1): P = np.array([(sd * .05, .02, .06 - .10 * i), (sd * (.26 + .05 * q), .16 + .10 * q, .34 - .22 * q), (sd * (.40 + .16 * q), .30 + .12 * q, .56 - .40 * q), (sd * (.66 + .08 * q), .36 + .20 * q, .16 - .42 * q), (sd * (.76 + .06 * q), .40 + .26 * q, -.38 - .22 * q)]) * k + c; V, T = tube(P, np.array([.030, .027, .034, .020, .002]) * k, 6, up=(0, 1, .2)); o.append((V, T, np.where(np.arange(len(T)) // 12 == 1, ID[m2], ID[m]), True)); o.append(ball(P[2], .036, m2, k, 6))
        return o
    return bone2('spine01', b)
def eyes6(m='gred'): return spikes([((sd * x, y, z), (sd * .2, -1, .1), .020, r) for sd in (1, -1) for x, y, z, r in ((.022, -.112, .152, .015), (.055, -.098, .160, .014), (.040, -.088, .188, .012))], m)
def drums(n=8, R=.44, z=.20, y=.22):
    """кольцо громовых барабанов"""
    def b(h, s):
        k = h.k; c = h.H['spine01'] + np.array([0, y, z]) * k; o = [(*tube(np.array([c + np.array([math.sin(t), 0, math.cos(t)]) * R * k for t in np.linspace(-2.45, 2.45, 34)]), .014 * k, 5, up=(0, 1, 0)), 'goldb', True)]
        for i in range(n):
            t = -2.35 + 4.7 * i / (n - 1); p = c + np.array([math.sin(t), 0, math.cos(t)]) * R * k; r = .082; a = np.arange(14) / 14 * 6.283
            for yy, m in ((-.045, 'milk'), (.045, 'milk')): o.append((np.vstack([[p + np.array([0, yy, 0]) * k], p + np.column_stack([np.cos(a) * r, 0 * a + yy, np.sin(a) * r]) * k]), np.array([(0, 1 + j, 1 + (j + 1) % 14) for j in range(14)]), m, True, np.vstack([[(0, 0)], np.column_stack([np.cos(a), np.sin(a)])]), lambda u, v: (lambda rr, th: np.where(rr > .84, _('goldb'), np.where((rr < .62) & (((th / 6.283 * 3 + rr * 1.1) % 1) < .55), _('crim'), 0)))(np.hypot(u, v), np.arctan2(v, u))))
            q = np.vstack([p + np.column_stack([np.cos(a) * r * 1.04, 0 * a + yy, np.sin(a) * r * 1.04]) * k for yy in (-.045, .045)]); o.append((q, np.array([v for j in range(14) for v in ((j, (j + 1) % 14, 14 + (j + 1) % 14), (j, 14 + (j + 1) % 14, 14 + j))]), 'crim', True))
        return o
    return bone2('spine01', b)
def wild(m='silver', n=15, L=.30, sd=5):
    """волосы дыбом"""
    rg = np.random.RandomState(sd); o = []
    for i in range(n): a = -2.5 + 5.0 * i / (n - 1); x, y = math.sin(a) * .075, .03 + math.cos(a) * .075; l = L * rg.uniform(.75, 1.25); d = nz(np.array([math.sin(a) * .8, .45 + math.cos(a) * .55, 1.05 - .5 * (i % 2)])); o.append(dict(p=[(x, y, .11 + .05 * (1 - abs(a) / 2.5)), tuple(np.array([x, y, .13]) + d * l * .45), tuple(np.array([x, y, .13]) + d * l)], r=.030, sim=0, e=1.5, m=m))
    return o
def halfface(m, m2=None):
    def f(s, c, fg, M): q = (fg == 0) & (c[:, 1] < s.yb + .02) & (M == ID['skin']); M[q & (c[:, 0] > 0)] = ID[m]
    return f
def opface(s, c, fg, M):
    """грим: белое лицо, алые крылья у глаз, чёрная бровь"""
    q = (fg == 0) & (c[:, 1] < s.yb + .03) & (M == ID['skin']); x, z = np.abs(c[:, 0]), c[:, 2] - s.ze; M[q] = ID['milk']; M[q & (np.abs(z - x * .55 + .010) < .022) & (x > .014)] = ID['crim']; M[q & (x < .016) & (z > -.085) & (z < -.062)] = ID['crim']; M[q & (x < .010) & (z > .02)] = ID['crim']
def tatto(m, parts=(4, 5)):
    def f(s, c, fg, M): v = np.sin(c[:, 2] * 40 + 2.2 * np.sin(c[:, 0] * 26 + c[:, 1] * 9)); M[np.isin(fg, parts) & (v > .62) & (M == ID['skin'])] = ID[m]
    return f
PG = lambda **k: k
# ── облики девяти ──
SK['smith'] = (MB if False else REC, 1.90, dict(hair='hair', eye='flame', belt='leather', beltz='goldb', cuff='bronze', glove='leather', boot='iron', bootz=.40, beltw=.055, mat=dict(torso='skin', hip='leather', uarm='skin', larm='iron', thigh='bark', shin='iron', foot='iron'), paint=seq(facep('iron', -.13, -.012), lambda s, c, fg, M: M.__setitem__((fg == 2) & (c[:, 1] < .02) & (np.abs(c[:, 0]) < .135) & (c[:, 2] < s.h.H['spine01'][2] + .02), ID['leather'])),
    bp=[((2,), B2(kin('ggold', .13, .008, 3, 'gred', .022))), ((4,), B2(kin('ggold', .11, .008, 5, 'gred', .022), .4))], coat=coat(.62, 'leather', 'bark', 'bronze', open=.14, flare=.17, tw=.07, te=.05, pat=over(lambda x, y, W, L: np.where((np.hypot((x / .16 % 1) - .5, (y / .16 % 1) - .5) < .11), _('bronze'), 0), low(flamP('crim', 'orange', 'goldb', .22), .30))), locks=wild('hair', 9, .13, 3), strips=dict(b1=dict(bone='spine05', at=(-.09, -.115, .06), dir=(-.1, -.1, -1), w=.06, len=.5, n=8, m='crim', trim='goldb', tw=.12)), gear=[stove(), straps(), hat('band', 'crim', z=.066), pauldron('R', 'iron', 'bronze', 1.7), pauldron('L', 'iron', 'bronze', 1.25), buckle('goldb', .050)]))
# ── Пепельная гора: сплав трёх тысяч клинков ──
def blds(bone, L):
    """клинки, растущие из доспеха: (точка, направление, длина, полуширина, материал)"""
    def b(h, s):
        k = h.k; o = []; c = h.H[bone]
        for p, d, ln, w, m in L:
            d = nz(np.array(d, float)); q = nz(np.cross(d, (0, 1, .15))); n = nz(np.cross(d, q)); P = np.array(p, float) * k + c
            if bone == 'head': P = s.hc + (P - s.hc) * s.hs
            T_ = P + d * ln * k; M_ = P + d * ln * .80 * k; V = np.array([P + q * w * k, P + n * w * .35 * k, P - q * w * k, P - n * w * .35 * k, M_ + q * w * .8 * k, M_ + n * w * .28 * k, M_ - q * w * .8 * k, M_ - n * w * .28 * k, T_]); F = []
            for i in range(4): j = (i + 1) % 4; F += [(i, j, 4 + j), (i, 4 + j, 4 + i), (4 + i, 4 + j, 8)]
            o.append((V, np.array(F), m, True)); g = P + d * .02 * k; o.append((np.array([g - q * w * 2.4 * k, g + q * w * 2.4 * k, g + q * w * 2.4 * k + d * .035 * k, g - q * w * 2.4 * k + d * .035 * k]), np.array([(0, 1, 2), (0, 2, 3)]), 'bronze', True))
        return o
    return at_bone(bone, b)
_fan = [((math.sin(a) * .10, .20, .06 + math.cos(a) * .04), (math.sin(a) * 1.05, .30, math.cos(a) * 1.0), L, .031, m) for a, L, m in ((-1.62, .62, 'silver'), (-1.22, .74, 'steel'), (-.82, .82, 'orange'), (-.42, .90, 'silver'), (0, .96, 'steel'), (.42, .90, 'silver'), (.82, .82, 'steel'), (1.22, .74, 'orange'), (1.62, .62, 'silver'))]
SK['melt'] = (REC, 1.92, dict(hair='hair', eye='ggold', belt='bronze', beltz='ggold', beltw=.055, cuff='bronze', glove='iron', boot='iron', bootz=.42, collar='ink', mat=dict(torso='iron', hip='ink', uarm='ink', larm='iron', thigh='ink', shin='iron', foot='iron'), paint=seq(facep('iron', -.13, -.028), cracks('orange', .84, (2, 3, 4, 8))),
    bp=[((2,), B2(kin('orange', .15, .010, 4, 'gred', .024))), ((4,), B2(kin('orange', .12, .009, 6, 'gred', .022), .4))], coat=coat(.84, 'ink', 'crim', 'bronze', open=.32, flare=.22, rag=.42, seed=12, tw=.06, te=.03, pat=over(kin('orange', .27, .011, 9, 'gred', .024), low(flamP('crim', 'orange', 'goldb', .30), .32))), locks=back_locks(11, .66, .022, 6) + bangs(.8),
    strips=dict(cp=cape('ink', 'crim', None, .60, 1.22, rag=.5, pat=over(kin('orange', .33, .012, 15, 'gred', .026), low(flamP('crim', 'orange', 'goldb', .34), .38)))), gear=[blds('spine01', _fan), blds('head', [((x, .01, .135), (x * 3.6, .12, 1), l, .017, m) for x, l, m in ((-.085, .13, 'silver'), (-.045, .20, 'steel'), (0, .27, 'silver'), (.045, .20, 'orange'), (.085, .13, 'silver'))]), blds('upperarm01.R', [((-.05, .0, .06), (-.7, .1, 1), .26, .024, 'steel'), ((-.08, .02, .03), (-1.2, .2, .7), .22, .022, 'orange')]), blds('upperarm01.L', [((.05, .0, .06), (.7, .1, 1), .26, .024, 'steel'), ((.08, .02, .03), (1.2, .2, .7), .22, .022, 'silver')]), pauldron('R', 'iron', 'bronze', 1.55), pauldron('L', 'iron', 'bronze', 1.55), core('ggold', .046, -.10), buckle('ggold', .046)]))
SK['rainy'] = (REC, 1.84, dict(hair='deepb', eye='gcyan', lapel='milk', inner='cobalt', belt='milk', beltz='silver', collar='azure', cuff='silver', mat=dict(torso='azure', hip='azure', uarm='azure', larm='azure', thigh='deepb', shin='milk', foot='bark'), coat=coat(1.02, 'azure', 'deepb', 'milk', flare=.27, tw=.045, te=.035, tr2='cobalt', pat=over(low(seig('milk', 'cobalt', .085), .46), lambda x, y, W, L: np.where((y < L - .46) & (np.abs(((x + y * .22) / .065 % 1) - .5) < .11) & (((y / .16 + h2(np.floor((x + y * .22) / .065), 0) * 3) % 1) < .55), _('milk'), 0))), sleeves=slv('azure', 'deepb', 'milk', .22), locks=back_locks(15, .98, .021, 12, 'deepb') + bangs(.9), strips=dict(r1=ribbon(1, 'milk', 1.6, .08), r2=ribbon(-1, 'cobalt', 1.8, .09), b1=dict(bone='spine05', at=(-.09, -.115, .06), dir=(-.1, -.1, -1), w=.05, len=.6, n=8, m='cobalt')), gear=[parasol('cobalt', 'milk', 'crim'), bloom([((-.095, -.02, .13), (-1, -.4, .3), .062, 'milk', 'goldb')]), buckle('silver', .036)]))
for q_ in ('sl', 'sr'): SK['rainy'][2]['sleeves'][q_].update(pat=low(seig('milk', 'cobalt', .06), .17), tw=.06)
SK['crane'] = (REC, 1.88, dict(hair='hair', eye='gred', lapel='ink', inner='crim', belt='crim', beltz='goldb', collar='milk', cuff='goldb', glove='ink', boot='ink', mat=dict(torso='milk', hip='milk', uarm='milk', larm='ink', thigh='milk', shin='ink', foot='ink'), coat=coat(1.00, 'milk', 'silver', 'ink', flare=.25, tw=.0, te=.03, rag=.30, seed=5, pat=feath('ink', 'silver', .090, .100, .70, .06, 'iron')), sleeves=slv('milk', 'silver', 'ink', .31), locks=back_locks(9, .92, .019, 3) + topknot(), strips=dict(cp=cape('milk', 'ink', None, .74, 1.02, rag=.0, pat=feath('ink', 'silver', .10, .11, .58, .07, 'iron')), r1=ribbon(1, 'crim', 1.5, .055), r2=ribbon(-1, 'crim', 1.3, .05)), gear=[beak(), fur('milk', (.180, .150), .060, -.04), buckle('goldb', .036)]))
for q_ in ('sl', 'sr'): SK['crane'][2]['sleeves'][q_].update(pat=feath('ink', 'silver', .080, .075, .56, .05, 'iron'), tw=.0, t1=1.10)
SK['mute'] = (REC, 1.90, dict(hair='hair', noeye=1, bald=1, lapel='goldb', inner='ochre', belt='bark', beltz='goldb', collar='orange', glove='wrap', wrap='wrap', wrap2='bark', mat=dict(torso='orange', hip='orange', uarm='orange', larm='wrap', thigh='bark', shin='wrap', foot='bark'), coat=coat(1.02, 'orange', 'crim', 'goldb', flare=.26, tw=.05, te=.03, pat=patchP('goldb', 'ochre', 'crim')), sleeves=slv('orange', 'crim', 'goldb', .21), strips=dict(st=dict(bone='spine01', at=(.14, -.09, .13), dir=(-.25, -.45, -1), wd=(1, -.3, .2), w=.15, len=1.0, n=14, mw=4, m='bark', trim='goldb', tw=.06, te=.16, np=2, dr=2.4), sb=dict(bone='spine01', at=(-.10, .13, .10), dir=(-.1, .4, -1), wd=(1, 0, 0), w=.16, len=1.1, n=14, mw=4, m='bark', trim='goldb', tw=.06, te=.16, np=2, dr=2.4)), gear=[tengai(), bigbeads(), backbell()]))
for q_ in ('sl', 'sr'): SK['mute'][2]['sleeves'][q_].update(pat=patchP('goldb', 'ochre', 'crim', .13, .15), tw=.08)
SK['clay'] = (REC, 1.90, dict(hair='clay', eye='gcyan', belt='crim', beltz='goldb', collar='patin', glove='clay', beltw=.05, cuff='clay', mat=dict(head='clay', neck='clay', torso='clay', hip='clay', uarm='patin', larm='patin', thigh='patin', shin='clay', foot='bark'), paint=facep('clay', -.2, .3), bp=[((2, 3), B2(over(lamel('bark', 'crim', .088, .092), kin('gcyan', .30, .009, 8)))), ((4, 5), B2(kin('gcyan', .24, .008, 3), .4)), ((8,), B2(over(lamel('bark', None, .10, .085, 0), kin('gcyan', .24, .008, 5)), .4))], locks=beard('clay', .09, .035)[-2:], coat=coat(.62, 'clay', 'bark', 'patin', open=.28, flare=.20, tw=.10, te=.06, pat=over(lamel('bark', 'crim', .098, .104), blot('patin', 6, 1.5, 1), kin('gcyan', .28, .010, 6))), strips=dict(cp=cape('patin', 'bark', None, .52, 1.02, rag=.45, seed=6)), gear=[sidebun(), spikes([((-.036, -.100, .098), (0, -1, 0), .026, .022), ((.036, -.100, .098), (0, -1, 0), .026, .022)], 'gcyan'), arrows(), tuft((.05, .0, .09), 'moss', 13, .13, 'upperarm01.L', 'rose'), tuft((-.05, .02, .09), 'moss', 10, .11, 'upperarm01.R', None, 5), buckle('goldb', .050)] + shoulders('clay', 'bark', 1.85)))
SK['faces'] = (REC, 1.84, dict(hair='hair', eye='ink', lapel='goldb', inner='rose', belt='rose', beltz='goldb', collar='goldb', cuff='goldb', boot='ink', mat=dict(torso='teal2', hip='teal2', uarm='teal2', larm='milk', thigh='rose', shin='ink', foot='milk'), paint=opface, bp=[((2,), B2(clouds('goldb', 'rose', .24, .18, .9, 3)))], coat=coat(.98, 'teal2', 'rose', 'goldb', flare=.27, tw=.05, te=.035, tr2='rose', pat=over(clouds('goldb', 'milk', .36, .26, .5, 6), dragP('goldb', 'rose', 'gred', .36, .046, 1.3, .10, .72), low(seig('goldb', 'cobalt', .075), .24))), sleeves=slv('milk', 'rose', 'rose', .20), locks=[plume((.035, .02, .23), (.25, .55, 1), 1.30, 'bark', 'tigr', .013, .52), plume((-.035, .02, .23), (-.25, .75, 1), 1.30, 'bark', 'tigr', .013, .52)] + back_locks(9, .60, .019, 3), strips=dict(f1=tflag(1, .34, .62, 'rose', 'goldb'), f2=tflag(-1, .34, .62, 'rose', 'goldb'), f3=tflag(1, .16, .78, 'teal2', 'milk'), f4=tflag(-1, .16, .78, 'teal2', 'milk'), b1=dict(bone='spine05', at=(-.0, -.125, .06), dir=(0, -.1, -1), w=.12, len=.62, n=9, mw=4, m='goldb', trim='rose', tw=.12, te=.14)), gear=[opcrown(), fpoles(((.34, .62), (.16, .78))), buckle('gred', .042)] + shoulders('goldb', 'rose', 1.25)))
for q_ in ('sl', 'sr'): SK['faces'][2]['sleeves'][q_].update(t1=1.45, tw=.10)
SK['venom'] = (REC, 1.84, dict(hair='void', eye='ggreen', lapel='toxic', inner='plum', belt='toxic', beltz='goldb', collar='plum', cuff='toxic', glove='plum', boot='plum', mat=dict(torso='plum', hip='plum', uarm='plum', larm='plum', thigh='void', shin='plum', foot='plum'), paint=tatto('toxic', (0,)), coat=coat(1.02, 'plum', 'toxic', 'toxic', flare=.27, tw=.03, te=.025, rag=.16, seed=7, pat=vines('toxic', 'rose', 'goldb', .22, .05, .40, .056)), sleeves=slv('plum', 'toxic', 'toxic', .23), locks=back_locks(17, 1.05, .022, 6, 'void') + bangs(1.), strips=dict(cp=cape('void', 'plum', 'toxic', .56, 1.36, rag=.3, pat=vines('toxic', 'rose', 'goldb', .19, .04, .44, .052)), b1=dict(bone='spine05', at=(-.09, -.115, .06), dir=(-.1, -.1, -1), w=.055, len=.55, n=8, m='toxic')), gear=[bloom([((-.105, -.015, .165), (-1, -.55, .35), .128, 'rose', 'goldb'), ((-.050, -.075, .215), (-.4, -.8, .9), .070, 'milk', 'goldb'), ((-.10, .075, .10), (-1, .5, .1), .072, 'wine', 'goldb')]), bloom([((.165, -.03, .13), (.5, -.6, .9), .110, 'rose', 'goldb'), ((-.17, .02, .14), (-.8, -.3, .9), .080, 'milk', 'ggold')], 'spine01'), snake(), vials(), buckle('ggreen', .036)]))
for q_ in ('sl', 'sr'): SK['venom'][2]['sleeves'][q_].update(pat=vines('toxic', 'rose', 'goldb', .16, .035, .30, .045), tw=.05)
SK['scribe'] = (REC, 1.86, dict(hair='hair', eye='ink', lapel='crim', inner='ink', belt='ink', beltz='crim', collar='ink', cuff='crim', mat=dict(torso='paperc', hip='paperc', uarm='paperc', larm='paperc', thigh='ink', shin='paperc', foot='ink'), bp=[((2,), B2(textP('ink', None, .105, .074)))], coat=coat(1.02, 'paperc', 'ink', 'crim', flare=.26, tw=.035, te=.028, pat=over(textP('ink', 'wine'), lambda x, y, W, L: np.where((np.abs(((x / .52) % 1) - .5) < .10) & (np.abs(((y + np.floor(x / .52) * .23) / .62 % 1) - .5) < .075), np.where((np.abs(((x / .52) % 1) - .5) < .055) & (np.abs(((y + np.floor(x / .52) * .23) / .62 % 1) - .5) < .040) & (h2(np.floor(x / .014), np.floor(y / .014)) < .5), _('paperc'), _('crim')), 0))), sleeves=slv('paperc', 'ink', 'ink', .24), locks=back_locks(9, .60, .020, 5), strips=dict(cp=cape('paperc', 'paperc', 'bark', .40, 1.50, pat=textP('ink', 'wine', .100, .074, 0, .5, 4)), t1=dict(bone='head', at=(0, -.168, .150), dir=(0, -.12, -1), wd=(1, 0, 0), w=.135, len=.25, n=6, mw=4, m='milk', np=1, dr=3., pat=lambda x, y, W, L: np.where((y < .022), _('crim'), np.where((np.abs(x - W / 2) < .012) & (y > .04) & (y < .19) | (np.abs(np.abs(y - .115) - .045) < .012) & (np.abs(x - W / 2) < .036) | (np.abs(y - .115) < .011) & (np.abs(x - W / 2) < .030), _('crim'), 0))), r1=ribbon(1, 'paperc', 1.75, .11, pat=textP('ink', None, .110, .085)), r2=ribbon(-1, 'paperc', 1.55, .11, pat=textP('ink', None, .110, .085))), gear=[wingcap(), bigbrush(), buckle('crim', .040)]))
for q_ in ('sl', 'sr'): SK['scribe'][2]['sleeves'][q_].update(pat=over(textP('ink', None, .07, .055, 0, .6, 3), lambda x, y, W, L: np.where(y > L * (.60 + .16 * np.sin(x * 26) + .10 * np.sin(x * 57)), _('ink'), 0)), tw=.10)
SK['star'] = (REC, 1.90, dict(hair='silver', eye='gcyan', lapel='goldb', inner='starb', belt='goldb', beltz='starb', collar='starb', cuff='goldb', glove='starb', boot='milk', bootz=.40, mat=dict(torso='milk', hip='milk', uarm='starb', larm='milk', thigh='starb', shin='milk', foot='goldb'), bp=[((2,), B2(over(lamel('silver', None, .10, .11, 0), lambda x, y, W, L: np.where((np.abs(np.hypot(x, y - 1.62) - .055) < .012) | (np.hypot(x, y - 1.62) < .022), _('goldb'), 0))))], coat=coat(.86, 'starb', 'milk', 'goldb', flare=.25, open=.30, tw=.04, te=.035, tr2='silver', pat=starsP('milk', 'silver', 'cobalt')), locks=back_locks(15, 1.0, .022, 3, 'silver') + bangs(.95) + topknot('silver'), strips=dict(cp=cape('starb', 'milk', 'goldb', .66, 1.48, pat=starsP('milk', 'silver', 'cobalt', .10, 11)), r1=ribbon(1, 'milk', 1.7, .06)), gear=[swheel(), crown_ring('goldb', .108, .05, .022), spikes([((0, -.092, .135), (0, -.30, 1), .11, .014), ((.045, -.08, .135), (.45, -.25, 1), .075, .011), ((-.045, -.08, .135), (-.45, -.25, 1), .075, .011)], 'goldb'), buckle('gcyan', .038)] + shoulders('milk', 'goldb', 1.42)))
SK['tenth'] = (REC, 1.86, dict(hair='deepb', eye='ggold', lapel='ggold', inner='deepb', belt='deepb', beltz='ggold', collar='porc', cuff='ggold', glove='porc', boot='porc', bootz=.40, mat=dict(head='porc', neck='porc', torso='porc', hip='porc', uarm='porc', larm='porc', thigh='deepb', shin='porc', foot='porc'), paint=halfface('porc'), bp=[((2,), B2(over(vines('cobalt', 'cobalt', 'goldb', .19, .05, .34, .050), kin('ggold', .22, .009, 4)))), ((0,), B2(kin('ggold', .16, .007, 9), .45)), ((4, 5), B2(over(vines('cobalt', 'cobalt', 'porc', .13, .03, .30, .040), kin('ggold', .20, .009, 6)), .3)), ((8, 6), B2(kin('ggold', .16, .009, 2), .3))], coat=coat(1.02, 'porc', 'deepb', 'ggold', flare=.27, tw=.028, te=.025, tr2='cobalt', pat=over(vines('cobalt', 'cobalt', 'porc', .24, .06, .46, .062), low(seig('cobalt', 0, .075), .20), kin('ggold', .30, .009, 7))), sleeves=slv('porc', 'deepb', 'ggold', .22), locks=back_locks(15, .98, .022, 3, 'deepb') + bangs(1.), strips=dict(cp=cape('deepb', 'porc', 'ggold', .60, 1.46, pat=over(clouds('cobalt', 'azure', .34, .24, .8, 5), kin('ggold', .34, .008, 12))), r1=ribbon(1, 'crim', 1.8, .06), r2=ribbon(-1, 'crim', 1.6, .055)), gear=[bowl(), core(), buckle('ggold', .040), spikes([((.060, -.02, .19), (.35, .1, 1), .19, .020)], 'ggold')]))
for q_ in ('sl', 'sr'): SK['tenth'][2]['sleeves'][q_].update(pat=over(vines('cobalt', 'cobalt', 'porc', .17, .04, .30, .045), kin('ggold', .20, .009, 3)), tw=.05)
# ── из лавки и за подвиги ──
SK['tiger'] = (REC, 1.88, dict(hair='hair', eye='ggold', belt='leather', beltz='bone', collar='leather', cuff='tigr', glove='leather', wrap='wrap', wrap2='tigr', mat=dict(torso='skin', hip='leather', uarm='skin', larm='leather', thigh='bark', shin='wrap', foot='leather'), paint=tatto('crim', (0, 4)), bp=[((2,), B2(over(lambda x, y, W, L: np.where((np.abs(((x * 2.4 + y) / .15 % 1) - .5) < .10) & (x < .20), _('crim'), 0))))], coat=coat(.50, 'tigr', 'leather', 'milk', open=.36, flare=.18, tw=.10, te=.05, rag=.34, seed=9, pat=tigP('ink')), locks=back_locks(9, .55, .022, 5) + bangs(.8), strips=dict(cp=cape('tigr', 'milk', None, .70, 1.16, rag=.2, pat=tigP('ink', .95, 2)), tl=dict(bone='spine05', at=(0, .14, .02), dir=(.1, .5, -1), wd=(0, 0, 1), w=.075, len=.95, n=13, m='tigr', tip=.6, dr=2.4, pat=lambda x, y, W, L: np.where((y / .13 % 1 < .38) | (y > L * .88), _('ink'), 0))), gear=[tigerhead(), paws(), fur('milk', (.185, .155), .045, -.055), buckle('bone', .044)]))
SK['spider'] = (REC, 1.88, dict(hair='void', eye='gred', lapel='silver', inner='violet', belt='violet', beltz='silver', collar='void', cuff='silver', glove='void', boot='void', mat=dict(torso='void', hip='void', uarm='void', larm='violet', thigh='void', shin='void', foot='void'), bp=[((2,), B2(webP('silver', 9, .10, .0)))], coat=coat(.98, 'void', 'violet', 'silver', flare=.24, tw=.025, te=.03, rag=.42, seed=4, pat=webP('silver', 15, .16)), sleeves=slv('void', 'violet', 'silver', .20), locks=back_locks(15, 1.02, .021, 8, 'void') + bangs(1.05), strips=dict(cp=cape('violet', 'void', 'silver', .60, 1.30, rag=.35, pat=webP('silver', 9, .15))), gear=[spider(), eyes6(), spikes([((.045, -.03, .19), (.5, -.1, 1), .15, .014), ((-.045, -.03, .19), (-.5, -.1, 1), .15, .014), ((0, -.05, .20), (0, -.2, 1), .11, .014)], 'silver'), buckle('gred', .040)] + shoulders('void', 'silver', 1.30)))
SK['thunder'] = (REC, 1.92, dict(hair='silver', eye='ggold', belt='goldb', beltz='crim', cuff='goldb', beltw=.05, wrap='goldb', wrap2='azure', mat=dict(head='azure', neck='azure', torso='azure', hip='deepb', uarm='azure', larm='azure', hand='azure', thigh='deepb', shin='azure', foot='azure'), glove='azure', paint=facep('azure', -.3, .3), bp=[((2,), B2(bolts('ggold', .20, .010))), ((4,), B2(bolts('ggold', .16, .010), .4))], coat=coat(.66, 'deepb', 'crim', 'goldb', open=.24, flare=.23, tw=.07, te=.045, tr2='crim', pat=over(clouds('azure', 'milk', .34, .24, .55, 4), bolts('ggold', .30, .013))), locks=wild('silver', 17, .32), strips=dict(r1=ribbon(1, 'goldb', 1.9, .10, 'crim'), r2=ribbon(-1, 'goldb', 1.75, .10, 'crim'), b1=dict(bone='spine05', at=(0, -.125, .06), dir=(0, -.1, -1), w=.13, len=.55, n=8, mw=4, m='crim', trim='goldb', tw=.14, te=.16)), gear=[drums(), spikes([((.050, -.055, .19), (.3, -.25, 1), .12, .021), ((-.050, -.055, .19), (-.3, -.25, 1), .12, .021)], 'bone'), bigbeads('milk', 'goldb', .030, 18), buckle('ggold', .050)]))
# ── учитель: девять клинков в спине ──
from god9 import TEACH
def satchel(m='leather', m2='silver', m3='crim'):
    """сумка с письмами на бедре: клапан, печать, ремень через грудь"""
    def b(h, s):
        k = h.k; c = h.H['spine05'] + np.array([-.205, .02, -.06]) * k; q = lambda x, y, z: c + np.array([x, y, z]) * k; w, d, t = .115, .125, .050
        V = np.array([q(-t, -d, .0), q(-t, d, .0), q(t, d, .0), q(t, -d, .0), q(-t * 1.2, -d * 1.06, -w * 1.9), q(-t * 1.2, d * 1.06, -w * 1.9), q(t * .8, d * 1.06, -w * 1.9), q(t * .8, -d * 1.06, -w * 1.9)]); T = np.array([(0, 1, 2), (0, 2, 3), (4, 0, 3), (4, 3, 7), (1, 5, 6), (1, 6, 2), (0, 4, 5), (0, 5, 1), (3, 2, 6), (3, 6, 7), (4, 6, 5), (4, 7, 6)])
        F = np.array([q(-t * 1.25, -d * 1.02, .012), q(-t * 1.25, d * 1.02, .012), q(-t * 1.75, d * .92, -w * 1.05), q(-t * 1.75, 0, -w * 1.38), q(-t * 1.75, -d * .92, -w * 1.05)]); o = [(V, T, m, True), (F, np.array([(0, 1, 2), (0, 2, 3), (0, 3, 4)]), 'bark', True), ball(q(-t * 1.9, 0, -w * 1.10), .030, m3, k, 7), ball(q(-t * 2.15, 0, -w * 1.10), .014, m2, k, 5)]
        L = h.H['spine01']; o.append((*tube(np.array([q(0, -d * .2, .0), L + np.array([-.10, -.14, -.10]) * k, L + np.array([.02, -.155, .08]) * k, L + np.array([.12, -.06, .17]) * k, L + np.array([.13, .08, .15]) * k, L + np.array([.04, .16, -.02]) * k, L + np.array([-.10, .15, -.22]) * k, q(0, d * .3, .0)]), .017 * k, 5, up=(1, 0, 0)), 'bark', True)); return o
    return bone2('spine05', b)
def mast(m='bark', z=1.02, x=.07):
    """древко вымпела за спиной, наверху наконечник и кисть"""
    def b(h, s): k = h.k; c = h.H['spine01'] + np.array([x, .185, -.36]) * k; d = nz(np.array([.05, .10, 1.])); e = c + d * (z + .42) * k; V, T = lathe([(.002, .12), (.030, .055), (.012, .02), (.020, .0), (.004, -.02)], e, 7, k=k); return [stick(c, e, .014, m, k), (V, T[:, ::-1], 'silver', True), ball(e + np.array([0, .0, -.05]) * k, .026, 'crim', k, 6)]
    return bone2('spine01', b)
def lett(i, L=.5): a = i * 2.1; return dict(bone='spine05', at=(-.20 + .03 * math.sin(a), .06 + .04 * math.cos(a), -.05), dir=(-.35 + .2 * math.sin(a), 1, -.2 + .35 * math.cos(a)), wd=(.9, .25, .5), w=.15, len=L, n=9, mw=3, m='paperc', dr=4.6, tip=.0, pat=textP('ink', None, .055, .046, 0., .60, i))
SK['courier'] = (REC, 1.86, dict(hair='silver', eye='gcyan', lapel='silver', inner='steel', belt='leather', beltz='silver', collar='deepb', cuff='silver', glove='leather', boot='leather', bootz=.40, beltw=.045, mat=dict(torso='night', hip='night', uarm='night', larm='leather', thigh='steel', shin='leather', foot='leather'), locks=bangs(1.05), coat=coat(.90, 'night', 'deepb', 'silver', rag=.42, flare=.25, tw=.05, te=.035, seed=4, open=.30, pat=over(low(seig('cobalt', 'azure', .080), .34), lambda x, y, W, L: np.where((np.abs(((x + y * .10) / .19 % 1) - .5) < .035) & (y < L - .40), _('deepb'), 0))), sleeves=slv('night', 'deepb', 'silver', .165),
    strips=dict(cp=cape('deepb', 'night', 'silver', .62, 1.22, rag=.38, seed=2, pat=low(over(lamel('cobalt', 'azure', .11, .10)), .34)), fl=dict(bone='spine01', at=(.105, .275, .94), dir=(.10, 1, -.10), wd=(.05, .10, 1), w=.46, len=1.06, n=14, mw=6, m='milk', trim='crim', tw=.09, te=.07, tip=.38, np=2, dr=3.0, pat=lambda x, y, W, L: np.where(np.abs(np.hypot(x - W * .5 * (np.max(x) > W * .6), y - .30) - .120) < .024, _('crim'), np.where((np.hypot(x - W * .5 * (np.max(x) > W * .6), y - .30) < .056), _('crim'), 0))), l1=lett(1, .40), l2=lett(2, .30), l3=lett(4, .46)), gear=[ghood('deepb', .115), fur('silver', (.165, .142), .036, -.045), satchel(), mast(), arrows(((.09, .13, -.06, .4, .45), (-.06, .15, -.16, -.2, .25), (.12, .12, -.28, .3, .05))), buckle('silver', .036)] + shoulders('leather', 'silver', 1.15)))
def paperlamp(c, r, k, m='ggold', m2='crim', L=.10, sq=1.10):
    """бумажный фонарь: рёбра, крышки, кисть, верёвка"""
    g = lambda u, v: np.where((v < .13) | (v > .87), _('goldb'), np.where(((u * 5) % 1) < .16, _(m2), 0)); o = [latheA([(.004, r * sq), (r * .46, r * sq * .98), (r * .84, r * .62), (r, 0), (r * .84, -r * .62), (r * .46, -r * sq * .98), (.004, -r * sq)], c, 12, k, g, m)]; o.append(stick(c + np.array([0, 0, r * sq]) * k, c + np.array([0, 0, r * sq + L]) * k, .006, 'ink', k, 4)); o.append((*tube(np.array([c + np.array([0, 0, -r * sq]) * k, c + np.array([0, .004, -r * sq - .05]) * k, c + np.array([0, .012, -r * sq - .13]) * k]), np.array([.012, .020, .010]) * k, 5, up=(1, 0, 0)), 'gred', True)); return o
def lampole():
    """гнутый шест фонарщика за спиной: три фонаря"""
    def b(h, s):
        k = h.k; c = h.H['spine01']; P = np.array([(.10, .17, -.62), (.08, .20, -.10), (.05, .24, .42), (.03, .22, .80), (.02, .10, 1.04), (.01, -.10, 1.12), (.0, -.30, 1.06)]) * k + c; t = np.linspace(0, len(P) - 1, 26); Q = np.array([[np.interp(x, range(len(P)), P[:, i]) for i in range(3)] for x in t]); V, T = tube(Q, np.linspace(.020, .010, 26) * k, 6, up=(1, .1, .1)); o = [(V, T, 'bamb', True)]
        for q, r, m, m2 in ((25, .115, 'ggold', 'crim'), (20, .085, 'gred', 'goldb'), (14, .095, 'ggold', 'orange')): p = Q[q]; L = .10; o += paperlamp(p + np.array([0, 0, -(r * 1.1 + L)]) * k, r, k, m, m2, L)
        return o
    return bone2('spine01', b)
def brimlamps(n=7, R=.27, z=.115):
    """огоньки по краю шляпы"""
    def b(h, s):
        k = h.k; o = []
        for i in range(n): a = (i + .5) / n * 2 * np.pi; p = HC(s, h, (math.sin(a) * R, -math.cos(a) * R, z)); q = p + np.array([0, 0, -.075]) * k; o += [stick(p, q, .005, 'ink', k, 4), ball(q, .024, 'ggold' if i % 2 else 'flame', k, 6)]
        return o
    return bone2('head', b)
SK['lampman'] = (REC, 1.86, dict(hair='hair', eye='ggold', lapel='goldb', inner='crim', belt='crim', beltz='goldb', collar='leather', wrap='wrap', wrap2='goldb', beltw=.05, mat=dict(torso='leather', hip='leather', uarm='leather', larm='wrap', thigh='bark', shin='wrap', foot='leather'), locks=back_locks(9, .52, .019, 3) + bangs(.6), coat=coat(.94, 'bark', 'crim', 'goldb', rag=.22, flare=.25, tw=.05, te=.04, seed=7, open=.30, pat=over(low(seig('goldb', 'ochre', .085), .30), clouds('ochre', 'goldb', .30, .22, .40, 5))), sleeves=slv('bark', 'crim', 'goldb', .175),
    strips=dict(cp=cape('paperc', 'straw', None, .66, 1.26, rag=.34, seed=3, pat=over(lambda x, y, W, L: np.where((np.abs((y / .25 % 1) - .5) > .465) | (np.abs(((x + .125 * (np.floor(y / .25) % 2)) / .25 % 1) - .5) > .47), _('bark'), 0), textP('bark', 'crim', .125, .083, 0., .46, 2))), n1=lett(1, .44), n2=lett(3, .34), sc=ribbon(1, 'crim', 1.1, .06)), gear=[hat('cone', 'straw', .33), brimlamps(), lampole(), fur('wrap', (.165, .142), .036, -.045), satchel('leather', 'goldb', 'crim')]))
SK['teach'] = TEACH
NEW = ['smith', 'rainy', 'crane', 'mute', 'clay', 'faces', 'venom', 'scribe', 'star', 'tenth', 'tiger', 'spider', 'thunder', 'teach']
