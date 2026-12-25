# Текстуры земли для биомов: fill 128×128, top 256×48 (поверхность на строке 20), side 24×128 (воздух слева), ceil 256×40 (кромка на строке 14), wall 128×128
from env import *
def vor(n, s=128, seed=1, sq=1., sy=1.4):
    rg = np.random.RandomState(seed); P = rg.rand(n, 2) * s
    for _ in range(6):   # расслабление, чтобы камни были ровнее
        y, x = np.mgrid[0:s, 0:s]; D = np.stack([np.hypot((x - p[0] + s / 2) % s - s / 2, ((y - p[1] + s / 2) % s - s / 2) * sy) for p in P]); k = D.argmin(0)
        for i in range(n):
            m = k == i
            if m.any(): P[i] = (P[i] + [((x[m] - P[i][0] + s / 2) % s - s / 2).mean() * .8, ((y[m] - P[i][1] + s / 2) % s - s / 2).mean() * .8]) % s
    y, x = np.mgrid[0:s, 0:s]; wx = (fbm(s, s, 8, 8, seed + 3, 3) - .5) * 9; wy = (fbm(s, s, 8, 8, seed + 9, 3) - .5) * 9; D = np.stack([np.hypot((x + wx - p[0] + s / 2) % s - s / 2, ((y + wy - p[1] + s / 2) % s - s / 2) * sy) for p in P]); o = np.sort(D, 0); return D.argmin(0), o[1] - o[0]
def light(H, k=1., key=(.42, -.62, .66)):
    p = np.pad(H, 2, mode='wrap'); gx = cv2.Sobel(p.astype(np.float32), cv2.CV_32F, 1, 0, ksize=3)[2:-2, 2:-2] / 8 * k; gy = cv2.Sobel(p.astype(np.float32), cv2.CV_32F, 0, 1, ksize=3)[2:-2, 2:-2] / 8 * k; n = np.dstack([-gx, -gy, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True); l = nz(np.array(key)); return np.clip(n @ l, 0, 1)
def fill(P, n=34, seed=1, gap=3.2, bump=5., tone=.24, base=.10, soil=None, sy=1.4, kind='rock'):
    s = 128; yy, xx = np.mgrid[0:s, 0:s]
    if kind == 'brick':
        bh, bw = 16, 32; r = yy // bh; xo = (xx + (r % 2) * bw // 2) % s; c = xo // bw; e = np.minimum(np.minimum(yy % bh, bh - 1 - yy % bh), np.minimum(xo % bw, bw - 1 - xo % bw)).astype(float); rg = np.random.RandomState(seed); t = rg.rand(8, 4)[r, c]; wob = (fbm(s, s, 16, 16, seed, 3) - .5) * 3; e = e + wob * .6; id_ = r * 4 + c
    elif kind == 'plank':
        bh = 11; r = np.minimum(yy // bh, s // bh); e = np.minimum(yy % bh, bh - 1 - yy % bh).astype(float) * 1.2; rg = np.random.RandomState(seed); t = rg.rand(20)[r]; g = fbm(s, s, 3, 60, seed, 4); e = e + 0; id_ = r
    else: id_, e = vor(n, s, seed, sy=sy); t = np.random.RandomState(seed + 1).rand(n)[id_]
    H = np.clip(e / (gap + 3), 0, 1) ** .6 * bump + fbm(s, s, 16, 16, seed + 5, 4) * bump * (.9 if kind != 'plank' else .0)
    if kind == 'plank': H = H + fbm(s, s, 2, 48, seed, 3) * 5
    v = base + light(H, 1.) ** 1.5 * .74 + (t - .5) * tone; v = np.where(e < gap * .45, .02, v)
    if soil is not None: q = fbm(s, s, 4, 4, seed + 30, 4); m = q > soil; v = np.where(m, .16 + (fbm(s, s, 32, 32, seed + 31, 3) - .35) * .55, v)
    return rgba(rampd(np.clip(v, 0, 1), P, .35))
def curveblade(r, x, y, L, a, w, m, z=0): r.add(strip(bez((x, y), (x + math.sin(a) * L * .35, y + L * .55), (x + math.sin(a) * L * (1. + abs(a) * .4), y + L * (.96 - abs(a) * .25)), n=5), (w, w * .8, w * .12)), m, w * .4, 'ridge', z=z)
def top(P, G, seed=1, style='grass', dens=1., hmax=11, lip=6, flower=None):
    """P палитра земли, G имя рампы травы"""
    W_, H_, S0 = 256, 48, 20; rg = np.random.RandomState(seed); o = np.zeros((H_, W_, 4), np.uint8); n1 = fbm(W_, 1, 32, 1, seed, 3)[0]; n2 = fbm(W_, 1, 12, 1, seed + 4, 4)[0]; yy = np.arange(H_)[:, None] - S0; tx = fbm(W_, H_, 64, 12, seed + 8, 3)
    if style in ('grass', 'moss', 'dry'):
        dp = lip + n2[None] * lip * 1.4 + (n1[None] - .5) * 4; m = (yy >= 0) & (yy < dp); v = np.clip(.78 - yy / dp * .62 + (tx - .5) * .7, 0, 1); C = rampd(v, RAMP[G][:5], .5); o[m, :3] = C[m]; o[m, 3] = 255; e = (yy >= dp) & (yy < dp + 1.6); o[e, :3] = P[0]; o[e, 3] = 255
        r = Rel(); k = 40
        for i in range(int(150 * dens)):
            x = rg.uniform(0, W_); cl = .35 + .9 * n1[int(x)] ** 1.5; L = rg.uniform(.35, 1) * hmax * cl + 2; a = rg.uniform(-.55, .55) + .25
            for q in (0, -W_, W_):
                if -20 < x + q < W_ + 20: curveblade(r, (x + q) / k, -(.6 + rg.rand()) / k, L / k, a, 2.1 / k, G, z=rg.uniform(0, .05))
        g = r.draw(W_, H_, k, (0, S0), 0, 4, outline=False, amb=.10, kd=.5, hem=.30); over(o, g, 0, 0)
        if flower:
            for i in range(9): x = rg.randint(6, W_ - 6); y = S0 - rg.randint(5, 9 + hmax // 2); o[y:y + 2, x:x + 2, :3] = hexc(flower); o[y:y + 2, x:x + 2, 3] = 255; o[y + 2:S0 + 1, x, :3] = RAMP[G][2]; o[y + 2:S0 + 1, x, 3] = 255
    elif style == 'snow':
        up = np.round(2 + n1 * 5); dp = lip + 3 + n2[None] * lip * 1.6; m = (yy >= -up[None]) & (yy < dp); v = np.clip(1.0 - (yy + up[None]) / (dp + up[None]) * .62 + (tx - .5) * .22, 0, 1); C = rampd(v, RAMP[G], .5); o[m, :3] = C[m]; o[m, 3] = 255
    elif style == 'stone':
        bw = 32; xx = np.arange(W_)[None]; e = np.minimum(xx % bw, bw - 1 - xx % bw); m = (yy >= 0) & (yy < 10); t = rg.rand(W_ // bw)[(xx // bw)]; v = np.clip(.86 - yy * .055 + (t - .5) * .25 + (tx - .5) * .4 + (yy < 2) * .12, 0, 1); v = np.where((e < 1) | (yy == 9), .04, np.where(yy == 8, .2, v)); C = rampd(np.broadcast_to(v, (H_, W_)), P, .3); m = np.broadcast_to(m, (H_, W_)); o[m, :3] = C[m]; o[m, 3] = 255
    elif style == 'plank':
        m = (yy >= 0) & (yy < 8); xx = np.arange(W_)[None]; v = np.clip(.85 - yy * .07 + (tx - .5) * .5, 0, 1); v = np.where((xx % 40 < 1) | (yy == 7), .05, v); C = rampd(np.broadcast_to(v, (H_, W_)), P, .3); m = np.broadcast_to(m, (H_, W_)); o[m, :3] = C[m]; o[m, 3] = 255
    elif style == 'sand':
        dp = lip + 2 + n2[None] * lip; m = (yy >= -np.round(n1[None] * 2)) & (yy < dp); v = np.clip(.95 - yy / dp * .5 + (tx - .5) * .3, 0, 1); C = rampd(v, RAMP[G], .6); o[m, :3] = C[m]; o[m, 3] = 255
    return o
def side(P, seed=1):
    s = 128; w = 24; rg = np.random.RandomState(seed); n = fbm(s, 1, 14, 1, seed, 4)[0]; x = np.arange(w)[None]; b = np.round(n * 4)[:, None]; t = fbm(w, s, 4, 32, seed + 2, 3); v = np.clip(.72 - (x - b) * .085 + (t - .5) * .8, 0, 1); a = (x >= b) & (x < b + 6 + 5 * fbm(s, 1, 20, 1, seed + 7, 3)[0][:, None]); return rgba(rampd(v, P, .4), a)
def ceil(P, seed=1, root=None, hang=9):
    W_, H_, S0 = 256, 40, 14; rg = np.random.RandomState(seed); n = fbm(W_, 1, 26, 1, seed, 4)[0]; yy = np.arange(H_)[:, None] - S0; dn = np.round((n ** 2.2) * hang)[None]; t = fbm(W_, H_, 50, 10, seed + 3, 3); v = np.clip(.10 + (yy + 6) * .03 + (t - .5) * .5, 0, 1); m = (yy >= -5) & (yy < dn); o = rgba(rampd(v, P, .4), m)
    if root:
        for i in range(16):
            x = rg.randint(0, W_); L = rg.randint(4, 22); q = x
            for j in range(L): q += rg.choice([-1, 0, 0, 0, 1]); o[min(S0 + j, H_ - 1), q % W_] = (*RAMP[root][1 + (j % 5 == 0)], 255)
    return o
BIO = dict(
 tomb=dict(P='#120d18 #1e1626 #302236 #48304a #66455e #8c6474', gr='mgrass #1c0c18 #3a1524 #6a2230 #a03a38 #d0603e #f0965a', style='grass', hmax=12, soil=.52, wall='#0c0912 #140f1c #1d1626 #281e32', n=30),
 bamboo=dict(P='#0b1418 #12211f #1c3530 #2c4d42 #45695a #6d9080', gr='bgrass #08181a #0f3029 #1c5036 #357842 #68a84e #b0d878', style='grass', hmax=14, soil=.50, wall='#070f12 #0c1819 #122322 #1a302c', n=30, flower='#e8f0b0'),
 snow=dict(P='#131a2c #1e2942 #30405e #485d7e #6a83a2 #9ab2c8', gr='snowr #46608c #6e8cb4 #9cb8d6 #c8dcec #eaf4fa #ffffff', style='snow', hmax=6, soil=.9, wall='#0c1120 #131a2e #1c263e #283552', n=26),
 city=dict(P='#1a1210 #2e1f1a #4a3228 #6e4c3a #96705a #c49e80', gr='stone', style='stone', hmax=0, soil=.9, wall='#110c0e #1c1416 #2a1e1e #3c2c2a', n=0, kind='brick'),
 canyon=dict(P='#1e0c10 #3a1618 #5e2620 #8c3e2a #b8623a #e09a5e', gr='sandr #7a3020 #a84c2a #d0743a #eca054 #fbcc80 #fff0c0', style='sand', hmax=5, soil=.6, wall='#14080c #241012 #361a18 #4c2620', n=22),
 gate=dict(P='#2a2440 #463c60 #6c6088 #9a8eb0 #c8bed0 #f4ecec', gr='marbr #6c6088 #9a8eb0 #c8bed0 #e8dfe2 #f8f2ea #ffffff', style='stone', hmax=0, soil=.9, wall='#1a1630 #282244 #3a325c #50467a', n=0, kind='brick'),
 sea=dict(P='#0a101c #142034 #22364e #365472 #587e98 #8cb2c2', gr='psand #34384c #5c6072 #8e8c90 #c0b49e #e4d8ba #fbf5de', style='sand', hmax=5, soil=.62, wall='#070c16 #0d1624 #162438 #21344c', n=24),
 abyss=dict(P='#07060e #0e0b1a #1a1430 #2a204a #40326a #64509a', gr='agrass #0a0820 #1a1044 #38207a #6a3ac0 #a870f0 #e0c0ff', style='moss', hmax=8, soil=.55, wall='#050409 #0a0812 #110d1e #1a142c', n=26))
def biome(k):
    b = BIO[k]; P = pal(b['P']); g = b['gr'].split(); 
    if len(g) > 1: ext(g[0], ' '.join(g[1:]))
    sd = sum(map(ord, k)); return dict(fill=fill(P[:5], b['n'] or 30, sd, soil=b['soil'], kind=b.get('kind', 'rock')), top=top(P, g[0], sd, b['style'], hmax=b['hmax'], flower=b.get('flower')), side=side(P, sd), ceil=ceil(P, sd, g[0] if b['style'] in ('grass', 'moss') else None), wall=fill(pal(b['wall']), 20, sd + 40, kind=b.get('kind', 'rock'), tone=.2, base=.0))
def bake(T, ys, W_, H_, x0=0, y0=0, dark=None):
    """прототип рисовальщика земли: ys — высота поверхности по столбцам"""
    o = np.zeros((H_, W_, 4), np.uint8); yy, xx = np.mgrid[0:H_, 0:W_]; X = xx + x0; d = yy - ys[None]; f = T['fill'][(yy + y0) % 128, X % 128].astype(float); D = pal(dark or '#0a0710')[0]; k = np.clip((d - 10) / 90, 0, 1) ** .7; k = np.floor(k * 6 + bay(H_, W_) * 1.) / 6; k = np.clip(k, 0, .92)[..., None]; f[..., :3] = f[..., :3] * (1 - k) + D * k; m = d >= 0; o[m] = f[m].astype(np.uint8); t = T['top']; r = d + 20; ok = (r >= 0) & (r < 48); q = t[np.clip(r, 0, 47).astype(int), X % 256]; u = ok & (q[..., 3] > 0); o[u] = q[u]; return o
if __name__ == '__main__':
    out = []
    for k in BIO: T = biome(k); x = np.arange(350); ys = np.round(70 + 16 * np.sin(x / 60.) + 6 * np.sin(x / 23.)).astype(int); im = np.zeros((190, 350, 4), np.uint8); im[..., :3] = (70, 54, 74); im[..., 3] = 255; over(im, bake(T, ys, 350, 190), 0, 0); c = T['ceil'][:, :110]; over(im, c, 235, 130); out.append(im)
    print(sheet(out, 3, 2))
