# Заставка с драконом: змей обвивает луну за спиной сторожа
from comic import *
import dragon
GU = dragon.GU
def path(pts, n, gap, neck=.82):
    c = bez(*pts, n=60); L = [c[0]]; 
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]); s = 0; o = []
    for i in range(n): o.append((np.interp(s, d, c[:, 0]), np.interp(s, d, c[:, 1]))); s += gap * (neck if i == 0 else 1)
    return o, d[-1], s
def wyrm(w, h, L, ppm, P, sel, mouth=.3, ha=None, legs=(5, 14, 24), thin=9):
    """кольца sel (номера) дракона по местам L (px, y вниз): RGBA-слой"""
    im = np.zeros((h, w, 4), np.uint8); n = len(L); OL = lambda q=1.: (lambda u, v: (np.abs(u) < GU * .56) | (v > .235 * q) | (v < -.30 * q))
    for i in sorted(sel, reverse=True):
        a, b = L[max(0, i - 1)], L[min(n - 1, i + 1)]; an = math.atan2(-(a[1] - b[1]), a[0] - b[0]); r = Rel(); olf = OL(); s = int(ppm * 1.5)
        if i == 0: dragon.head(r, P, mouth); s = int(ppm * 3.8); olf = None; an = an if ha is None else ha
        elif i == n - 1: dragon.tail(r, P); s = int(ppm * 2); olf = lambda u, v: u < GU * .5
        elif i in legs: dragon.leg(r, P); s = int(ppm * 1.8)
        elif i > n - thin: k = .62 + .38 * (n - 1 - i) / thin; dragon.body(r, P, k); olf = OL(k)
        else: dragon.body(r, P)
        s += s % 2; g = r.draw(s, s, ppm * (1.26 if i == 0 else 1), (s / 2, s / 2), an, 4, flip=1 if math.cos(an) > -1e-6 else -1, olf=olf); over(im, g, int(round(L[i][0])) - s // 2, int(round(L[i][1])) - s // 2)
    return im
def title():
    w, h = 800, 360; L = lay('tomb'); im = back('tomb', w, h, 260, 0, skip=('moon', 'hill', 'near')); M = moon(118, pal('#8e2c34 #b83c3a #e06a4a #f49a62 #ffc890 #ffeec8'), 9, hexc('#e8784e')); glowb(im, 500, 158, 330, '#a03420', .55)
    ppm = 66; gap = GU * ppm; P_L = dragon.PAL['lord']; pts = [(688, 122), (724, 86), (696, 46), (616, 34), (536, 52), (462, 104), (394, 172), (366, 236), (436, 274), (560, 240), (668, 200), (748, 210)]
    n = 44; D, tot, s = path(pts, n, gap); print('длина пути', round(tot), 'дракон', round(s)); BK_ = [i for i in range(n) if False]
    cut = [i for i, (x, y) in enumerate(D)]; 
    k0 = next(i for i in cut if i > 14 and math.hypot(D[i][0] - 500, D[i][1] - 150) > 122); front = [i for i in cut if i < k0]; bk = [i for i in cut if i >= k0]
    grade = lambda q, k=.86: rim(tint(q, '#9c5468', k), '#ffb468', (1, -1), 1, (.6,))
    b = wyrm(w, h, D, ppm, P_L, bk, legs=(6, 16, 30)); over(im, tint(b, '#7a3a48', .85), 0, 0)
    over(im, M, 500 - M.shape[1] // 2, 150 - M.shape[0] // 2)
    f_ = wyrm(w, h, D, ppm, P_L, front, .46, math.radians(203), legs=(6, 16, 30)); over(im, grade(f_), 0, 0)
    C = clouds(w, 200, pal('#2a1230 #4a1c3a #7a2c42 #b84c48 #f08a5c'), 23, 4, 9, .54, .2, (1, -1), 1., (.62, .26)); over(im, C, 0, 120); X = np.arange(w); q = L['hill']; over(im, np.roll(q, -640, 1)[:, :w], 0, 18)
    top = 318 - 40 * np.exp(-((X - 500) / 150) ** 4) + 5 * np.sin(X * .021) + 3 * np.sin(X * .07 + 1); Dd = '#0a0510 #150a18 #281020 #5a2028 #b84a38'
    for k, x, p, a in (('hv_moon', 690, 128, 74), ('sw_dawn', 296, 126, 104), ('hv_tiger', 776, 120, 98), ('sw_ash', 392, 92, 78), ('sw_crane', 612, 100, 98), ('hv_scythe', 196, 120, 96), ('hv_abyss', 70, 150, 82), ('sp_moon', 744, 120, 84)): stick(im, k, p, x, top[int(x)] + 6, a, '#0a0510 #150a18 #281020 #6a2830 #e07048', .74, '#ff9a60')
    for i in range(26): r = np.random.RandomState(i + 40); x = r.randint(0, w); stick(im, ['sw_iron', 'sw_reed', 'sw_ash', 'sp_ash', 'sw_rust', 'hv_cleaver'][r.randint(6)], r.uniform(36, 66), x, top[x] + 6, 90 + r.uniform(-24, 24), '#0a0510 #150a18 #281020 #5a2028 #c85a40', .7)
    q = P_(idle(0), yaw=64, lean=2, head=(4, -10), hr=(.20, -.44, -.30), wa=-46, hl=(-.12, -.48, .28), fr=(-.20, 0, 0, 0, -.12), fl=(.20, 0, 0, 0, .10)); f = fig(REC, 1.84, HERO, q, .9, 118, (420, 330), 8, 'sw_none', (-10, .5, 1.6), key=(.60, -.50, .62)); f = tint(f, '#a8809a', .55); f = rim(f, '#ffc080', (1, -1), 2); f = rim(f, '#ff8a50', (-1, -1), 1, (.7,)); over(im, f, 500 - 210, int(top[500]) - 311); glowb(im, 523, 81, 8, '#ff2a18', .8); soil(im, top + np.where(np.abs(X - 500) < 60, 3, 4), Dd, 5)
    for i in range(120): r = np.random.RandomState(i + 900); x = r.randint(0, w); g = r.randint(2, 7); s = r.choice([-1, 0, 1]); [dots(im, [(x + s * j // 3, top[x] + 4 - j, 1)], '#7a2c30' if j < g - 1 else '#d86a48') for j in range(g)]
    embers(im, 90, ['#ff8a4a', '#ffc070', '#ff5030', '#ffe0a0'], 3, (0, 30, w, 330)); return im
if __name__ == '__main__':
    im = title(); cv2.imwrite('/tmp/title.png', im[..., 2::-1] if im.shape[2] == 4 else im[..., ::-1])
    o = np.dstack([im[..., :3], np.full(im.shape[:2], 255, np.uint8)]).astype(np.uint8); print('цветов', savep('/home/claude/blade/web/c/title.png', o))
