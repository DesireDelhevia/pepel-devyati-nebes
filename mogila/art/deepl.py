# Дно: небо из острий клинков, дыра-затмение, чёрное зеркало. deepl.py land | props | save
from ash import *
import ash
WLL, HH = WL, H1
def gl(im, x, y, r, col, a=1., sy=1.):
    """мягкий свет ступенями"""
    h, w = im.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(float); d = np.hypot(((xx - x + w / 2) % w) - w / 2, (yy - y) / sy) / r; v = np.clip(1 - d, 0, 1) ** 1.8 * a; v = np.floor(v * 9 + bay(h, w)) / 9; return v[..., None] * np.array(hexc(col), float)
def hole(s=330, R0=96):
    """дыра: чёрный круг, вокруг тонкое кольцо света и языки, которые в него падают"""
    y, x = np.mgrid[0:s, 0:s] - s / 2 + .5; d = np.hypot(x, y); a = np.arctan2(y, x); o = np.zeros((s, s, 4), np.uint8); P = pal('#2a1260 #5a2cc0 #9a68f8 #d0b0ff #f4ecff #ffffff')
    n = fbm(s, s, 9, 9, 7, 4); sp = fbm(720, 1, 14, 1, 9, 4, .6, True)[0]; k = sp[((a + np.pi) / (2 * np.pi) * 719).astype(int)]; k2 = fbm(720, 1, 60, 1, 19, 3, .6, True)[0][((a + np.pi) / (2 * np.pi) * 719 + d * .55).astype(int) % 720]
    ring = np.exp(-np.abs(d - R0 - 3) / 3.2) * 1.25 + np.exp(-np.clip(d - R0, 0, None) / (10 + 34 * k)) * (.30 + .75 * k2) * (d > R0); ring = np.where(d < R0 - 2, 0, ring) * np.clip((s / 2 - d) / 26, 0, 1); v = np.clip(ring + (n - .5) * .16 * (ring > .1), 0, .999); m = np.floor(v * 7 + bay(s, s)) / 7 > .10; C = rampd(v, P, .7); o[m, :3] = C[m]; o[m, 3] = np.clip(v[m] * 340, 60, 255).astype(np.uint8)
    q = d < R0; o[q] = (0, 0, 0, 255); e = q & (d > R0 - 26) & (np.floor(np.clip((d - R0 + 26) / 26, 0, 1) ** 2 * (.25 + .5 * k) * 6 + bay(s, s)) / 6 > .30); o[e, :3] = pal('#120828')[0]; return o
def land():
    rg = np.random.RandomState(47); yy, xx = np.mgrid[0:HH, 0:WLL].astype(float); L = dict(sky=grad([(0, '#020106'), (.30, '#05030f'), (.55, '#0c0722'), (.78, '#1c1144'), (.92, '#352070'), (1, '#4a2e94')])); L['moon'] = hole(); L['cloud'] = clouds(WLL, 200, pal('#070414 #0f0926 #1b1142 #33206e #5a3ca4'), 121, 4, 6, .52, .22, (1, 1), .9, (.5, .3))
    # ── изнанка холма: корни и тысячи острий, на каждом капля света ──
    R_ = blank(); t = fbm(WLL, 1, 9, 1, 77, 5, .55, True)[0]; t = (t - t.min()) / (t.max() - t.min()); bot = 34 + 46 * t ** 1.3; tx = fbm(WLL, HH, 46, 22, 78, 4, .55, True); PR_ = pal('#04030a #0a0716 #140e28 #251a44')
    BL = []; m0 = []
    for i in range(330):   # острия
        x = rg.uniform(0, WLL); b = bot[int(x) % WLL]; l = rg.uniform(14, 40) * (1 + .9 * (rg.uniform() ** 6)); w = rg.uniform(1.1, 2.6) * (l / 26) ** .5; an = rg.normal(0, .16); far_ = rg.uniform() < .45; BL.append((x, b, l, w, an, far_))
    PS = pal('#1c1634 #322858 #5a4a90 #9a8cd0 #e8e0ff'); PF = pal('#120e24 #1e1838 #342a58 #564886 #8a7cbc')
    for x, b, l, w, an, fr in sorted(BL, key=lambda q: -q[5]):
        P = PF if fr else PS; y0 = b - 10
        for j in range(int(l + 10)):
            y = y0 + j; hw = w * (1 if j < l - 6 else max(0, (l + 10 - j) / 16)) * (.8 if fr else 1); cx = x + math.sin(an) * j
            for q in range(int(math.floor(cx - hw)), int(math.ceil(cx + hw)) + 1):
                u = (q + .5 - cx) / max(hw, .6)
                if abs(u) > 1.15 or not 0 <= y < HH: continue
                k = 1.6 + u * 1.1 + (j / (l + 10)) * 1.2 + (.9 if abs(u) < .28 else 0); k += (BY4[int(y) & 3][q & 3] - .5) * .9; R_[int(y), q % WLL, :3] = P[int(np.clip(k, 0, 4))]; R_[int(y), q % WLL, 3] = 255
        ty, tx_ = int(b + l - 1), int(round(x + math.sin(an) * (l + 9)))   # капля света на острие
        if not fr or rg.uniform() < .35:
            for dy, dx, c in ((0, 0, 255), (1, 0, 190), (-1, 0, 200), (0, 1, 110), (0, -1, 110)):
                if 0 <= ty + dy < HH: R_[ty + dy, (tx_ + dx) % WLL] = (*((255, 250, 255) if c > 180 else (190, 160, 255)), c if c < 180 else 255)
    m = yy < bot[None]; v = np.clip(.12 + (tx - .5) * 1.0 + .62 * np.exp(-(bot[None] - yy) / 4.5), 0, 1); C = rampd(v, PR_, .6); R_[m, :3] = C[m]; R_[m, 3] = 255
    for i in range(26):   # корни
        x = rg.uniform(0, WLL); y = bot[int(x)] - 6; l = rg.uniform(26, 78); w = rg.uniform(1.2, 3.2); ph = rg.uniform(0, 6); vx = rg.normal(0, .25)
        for j in range(int(l)):
            cx = x + math.sin(j * .10 + ph) * 3.2 * j / l + vx * j; hw = w * (1 - j / l) + .5
            for q in range(int(cx - hw), int(cx + hw) + 1): R_[min(HH - 1, int(y + j)), q % WLL] = (*PR_[2 if q > cx else 1], 255)
    L['roof'] = R_
    # ── девять плит вдали и цепи к дыре ──
    M = blank(); PM = pal('#0a0718 #130d2a #221747 #43307e'); top = line(292, 14, 7, 123)
    for i in range(9):
        x = 57 + i * 113.8; h = (92, 70, 104, 64, 118, 76, 98, 66, 110)[i]; r = Rel(); k = 40; hh = h / k; r.add(np.array([(-.52, -.2), (.52, -.2), (.47, hh * .86), (.30, hh), (-.22, hh * 1.02), (-.46, hh * .90)]), 'stone', .18, 'smooth', .08, 0, lambda u, v, d, I: np.where((np.abs(u) < .17) & (np.sin(v * 24) > .1) & (v > .5) & (v < hh * .82), ID['black'], I)); im = mono(r, 70, h + 24, k, (35, h + 14), math.radians(rg.uniform(-7, 7)), PM); put(M, im, (35, h + 14), x, top[int(x) % WLL] + 8)
    for x, z in ((14, 268), (118, 250), (236, 262), (402, 246), (468, 270), (690, 254), (742, 268), (906, 250), (980, 264)): r = Rel(); chain(r, 0, 0, z / 34, .40, 'iron'); im = mono(r, 34, z + 6, 34, (17, z + 4), 0, PM); put(M, im, (17, 0), x, 0)
    ground(M, top, PM[:3], 124); fogfade(M, '#2c1a60', 210, 318, .8); L['mid'] = M
    # ── чёрное зеркало с дорожками света ──
    Hh = blank(); h0 = 304; m = yy >= h0; q = yy - h0; n = fbm(WLL, HH, 26, 90, 126, 4, .5, True); v = np.clip(.16 + .75 * np.exp(-q / 9.) + (n - .5) * 1.3 * np.exp(-q / 40.), 0, .999); C = rampd(v, pal('#04030c #080516 #120b2a #2a1a5c #6a48b8 #c8a8ff'), .8); Hh[m, :3] = C[m]; Hh[m, 3] = 255
    for i in range(210):
        x = rg.uniform(0, WLL); y = h0 + 2 + rg.uniform(0, 1) ** 1.6 * 46; l = int(rg.uniform(5, 26) * (1 + (y - h0) / 40)); c = (232, 214, 255) if rg.uniform() < .25 else (120, 84, 206)
        for j in range(l):
            if (j + int(y)) % 3 or j < l * .7: Hh[int(y), int(x + j) % WLL] = (*c, 255)
    L['hill'] = Hh
    N_ = blank(); PN = pal('#020207 #06040f #0d091c #1c1338'); top = line(338, 10, 6, 128)
    for i in range(34): x = rg.randint(0, WLL); p = rg.uniform(26, 58); im, w_, h_ = land0.swordy(('sw_iron', 'sw_dawn', 'sw_night', 'hv_moon', 'sp_ember')[rg.choice(5, p=[.4, .2, .16, .12, .12])], p, math.radians(-90 + rg.uniform(-30, 30)), PN); put(N_, im, (w_ // 2, h_ // 2), x, top[x] - p * rg.uniform(.3, .7) + 6)
    L['near'] = ground(N_, top, PN[:3], 129); return L
BY4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.
BIO['deep'] = dict(P='#030207 #090614 #130d26 #241a42 #463474 #9a80d8', gr='glassr #0a0718 #1a1236 #3a2870 #7a58cc #c8a8ff #ffffff', style='stone', hmax=0, soil=.92, wall='#030208 #07050f #0d0a1a #15102a', n=34)
def door(stage=0):
    """дверь с девятью замками в каменной арке. stage 1: открыта"""
    def f(r):
        a = np.linspace(0, np.pi, 19); W0, H0 = 1.42, 2.5; A = np.column_stack([np.cos(a) * W0, H0 + np.sin(a) * W0]); r.add(np.vstack([[(W0, -.1)], A, [(-W0, -.1)]]), 'stone', .26, 'smooth', .14, .0, lambda u, v, d, I: np.where((np.abs((np.arctan2(v - H0, u) * 3.2 if False else v / .52) % 1 - .5) > .46) & (np.hypot(u, np.maximum(0, v - H0)) > 1.02), ID['black'], I))
        for sd in (1, -1): r.add(np.array([(sd * 1.72, -.12), (sd * 1.12, -.12), (sd * 1.16, 2.36), (sd * 1.66, 2.36)]), 'stone', .20, 'smooth', .10, .08, worn('black', 'steel', 1., 3)); r.add(rect_(min(sd * 1.80, sd * 1.06), 2.30, max(sd * 1.80, sd * 1.06), 2.62), 'stone', .10, 'smooth', .05, .14); r.add(rect_(min(sd * 1.86, sd * 1.02), -.14, max(sd * 1.86, sd * 1.02), .18), 'stone', .12, 'smooth', .05, .14)
        w1 = 1.02; B = np.column_stack([np.cos(a) * w1, H0 + np.sin(a) * w1]); inner = np.vstack([[(w1, .02)], B, [(-w1, .02)]])
        if stage: r.add(inner, 'black', .02, 'flat', None, .34, lambda u, v, d, I: np.where((np.abs(u) > .96) | (np.hypot(u, np.maximum(0, v - 2.5)) > .96), ID['milk'], np.where((np.abs(u) > .88) | (np.hypot(u, np.maximum(0, v - 2.5)) > .88), ID['gviol'], np.where((np.abs(u) + .10 * np.sin(v * 7 + u * 5) > .74) | (np.hypot(u, np.maximum(0, v - 2.5)) > .76), ID['violet'], I))))
        else:
            r.add(inner, 'iron', .10, 'smooth', .06, .18, worn('black', 'steel', .8, 5)); r.add(rect_(-.035, .02, .035, H0 + w1 * .98), 'black', .02, 'flat', None, .30)
            for z in (.52, 1.42, 2.32): r.add(rect_(-w1 * .98, z - .09, w1 * .98, z + .09), 'bronze', .05, 'smooth', .03, .30, rivets('steel', .17, .028))
            for i in range(9): q = (i % 3 - 1) * .56; z = .97 + (i // 3) * .90 - (.0 if i % 3 == 1 else 0); r.add(circ((q, z), .165), 'bronze', .06, 'smooth', .03, .34); r.add(circ((q, z + .025), .058), 'black', .01, 'flat', None, .42); r.add(np.array([(q - .032, z), (q + .032, z), (q + .05, z - .10), (q - .05, z - .10)]), 'black', .01, 'flat', None, .42)
    return f
def rect_(a, b, c, d): return np.array([(a, b), (c, b), (c, d), (a, d)])
PD = {}
def qd(n, w, h, ppm, f): PD[n] = (f, w, h, ppm, {})
qd('door0', 200, 214, 46, door(0)); qd('door1', 200, 214, 46, door(1))
def cup9(r):
    r.add(np.array([(-.16, .30), (.16, .30), (.13, .08), (.07, .0), (-.07, .0), (-.13, .08)]), 'white', .07, 'smooth', .05, .0, lambda u, v, d, I: np.where((np.abs(v - .20 - .02 * np.sin(u * 60)) < .012), ID['deepb'], I)); r.add(rect_(-.17, .285, .17, .325), 'goldb', .02, 'round', None, .02); r.add(strip([(.14, .25), (.23, .23), (.22, .12), (.12, .10)], .030), 'white', .02, 'round', None, -.01); r.add(strip([(-.10, .28), (-.03, .18), (-.06, .05)], .014), 'goldb', .01, 'round', None, .06); r.add(strip([(.03, .30), (.06, .15), (.02, .02)], .012), 'goldb', .01, 'round', None, .06)
qd('cup9', 44, 48, 60, cup9)
def stone9(r):
    r.add(np.array([(-.70, -.08), (.70, -.08), (.60, .32), (.20, .46), (-.32, .42), (-.62, .26)]), 'stone', .22, 'smooth', .12, .0, worn('black', 'steel', 1., 2))
qd('sit9', 90, 48, 48, stone9)
if __name__ == '__main__':
    k = sys.argv[1]
    if k == 'land':
        L = land(); ims = []
        for c in (0, 900):
            im = np.zeros((322, 699, 3), np.uint8); over(im, np.tile(L['sky'], (1, 12, 1))[:, :699], 0, -20); over(im, L['moon'], 184, 8); [over(im, np.roll(L[n], -int(c * p), 1)[:, :699], 0, dy) for n, p, dy in (('cloud', .03, 40), ('roof', .08, 0), ('mid', .16, -34), ('hill', .30, -34), ('near', .55, -20))]; ims.append(im)
        cv2.imwrite('/tmp/m.png', cv2.resize(np.vstack(ims), None, fx=2, fy=2, interpolation=0)[..., ::-1])
    for n in PD: PR[n] = PD[n]; P_[n] = PD[n]
    if k in ('props', 'save'): R_ = {n: draw(n) for n in PD}
    if k == 'props': print(sheet([v[0] for v in R_.values()], 4, 4))
    if k == 'terr':
        T = biome('deep'); im = np.zeros((230, 500, 4), np.uint8); im[..., :3] = (30, 18, 60); im[..., 3] = 255; ys = np.full(500, 90); over(im, bake(T, ys, 500, 230), 0, 0); cv2.imwrite('/tmp/m.png', cv2.resize(im[..., :3], None, fx=3, fy=3, interpolation=0)[..., ::-1])
    if k == 'save':
        L = land(); [savep(f'{OUT}/l_deep_{n}.png', v) for n, v in L.items()]; T = biome('deep'); A = np.zeros((176, 512, 4), np.uint8); A[:128, :128] = T['fill']; A[:128, 128:256] = T['wall']; A[:128, 256:280] = T['side']; A[:16, 288:352] = plank(RAMP['iron']); A[128:176, :256] = T['top']; A[128:168, 256:512] = T['ceil']; savep(f'{OUT}/t_deep.png', A); atlas('p_deep', {n: dict(f=[R_[n][0]], anchor=R_[n][1]) for n in PD}, (0, 0), 512)
