# Истинный облик клинков (игровой пиксель-арт): тот же клинок, но проснувшийся. python3 true.py [sheet|build] [имена]
import sys, re
from weap import *
from rel import ext, GLOWS
for n_, s_ in dict(gwhite='#2c3a5c #5c74a8 #9cb8ec #d4e6ff #f6fbff #ffffff', gflame='#6a1604 #c03c08 #ff7c18 #ffb838 #ffec98 #fffdea',
    tsteel='#07090f #10141f #1c2336 #2e3a58 #4c5f8c #a8bce8', tblood='#050103 #110307 #20060d #360a14 #571422 #b84450', tflame='#060203 #140507 #26090b #401110 #682016 #c86830', tice='#030812 #081428 #0f2546 #1a3c6c #2f6098 #88c4ec', tdark='#030207 #0a0616 #150d2a #251844 #3e2a6c #8468c0', tgold='#080502 #171004 #2c2008 #48360e #6e5418 #d0ac50', tjade='#010706 #04140f #08261c #0e3e2e #1a5e46 #58ac88', laq='#040308 #0c0a16 #181428 #2a2442 #463c68 #8478b4').items(): ext(n_, s_)
GLOWS |= {ID['gwhite'], ID['gflame']}
EL = {l[0]: l[1] for l in re.findall(r'^(?:for \(const l of `)?((?:sw|hv|sp|du)_\w+)\|[^|]+\|\d\|(\w+)\|', open('/home/claude/blade/web/js/data.js').read(), re.M)}
G = dict(steel='gwhite', blood='gred', flame='gflame', ice='gblue', dark='gviol', gold='ggold', jade='ggreen'); B = {e: 't' + e for e in G}
FIT = dict(steel='silver', blood='goldb', flame='goldb', ice='silver', dark='silver', gold='goldb', jade='goldb')
METAL = {'steel', 'ash', 'ice', 'bone', 'jade', 'night', 'flame', 'blood', 'silver', 'gold', 'bronze', 'ggold', 'gblue', 'gviol', 'gred', 'white', 'stone', 'wood', 'orange', 'yellow', 'red', 'black', 'violet'}
BODY = dict(du_mirror='silver', du_needle='tice'); NOVEIN = {'hv_abyss', 'du_mirror', 'hv_roll', 'du_fans'}
def area(P): x, y = P[:, 0], P[:, 1]; return abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1))) / 2
def inside(P, x, y): X, Y = P[:, 0], P[:, 1]; X2, Y2 = np.roll(X, -1), np.roll(Y, -1); c = (Y > y) != (Y2 > y); return bool((c & (x < (X2 - X) * (y - Y) / np.where(Y2 == Y, 1e-9, Y2 - Y) + X)).sum() % 2)
def vein(P, g, sd, w=.0055):
    """жилы: ломаные внутри самой формы, вдоль её длинной стороны"""
    rg = np.random.RandomState(sd); lo, hi = P.min(0), P.max(0); C = P - P.mean(0); ev = np.linalg.eigh(C.T @ C)[1][:, 1]; a0 = math.atan2(ev[1], ev[0]); S = []; n = int(np.clip(area(P) / .010, 2, 9)); k = 0
    while k < n:
        for _ in range(200):
            p = lo + (hi - lo) * rg.rand(2)
            if inside(P, *p): break
        a = a0 + (np.pi if rg.rand() < .5 else 0)
        for j in range(rg.randint(3, 7)):
            t = a + rg.uniform(-.85, .85); q = p + np.array([math.cos(t), math.sin(t)]) * rg.uniform(.035, .065)
            if not inside(P, *q): break
            S.append((p, q)); p = q
        k += 1
    def f(u, v, d, I):
        for p, q in S: e = q - p; L2 = e @ e; t = np.clip(((u - p[0]) * e[0] + (v - p[1]) * e[1]) / L2, 0, 1); I[np.hypot(u - p[0] - e[0] * t, v - p[1] - e[1] * t) < w * (1 - .35 * t)] = ID[g]
        return I
    return f
def shard(r, c, L, a, g, b, w=.36, z=.02): ca, sa = math.cos(a), math.sin(a); Q = np.array([(-L / 2, 0), (0, L * w / 2), (L * .62, 0), (0, -L * w / 2)]); r.add(np.column_stack([c[0] + Q[:, 0] * ca - Q[:, 1] * sa, c[1] + Q[:, 0] * sa + Q[:, 1] * ca]), b, .012, 'ridge', None, z, edge(g, .009, False))
def flame(r, x0, x1, zf, n, h, g, lean=.10, sd=1, up=1, z=.004):
    rg = np.random.RandomState(sd)
    for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; k = h * (.7 + .5 * rg.rand()) * (.6 + .4 * math.sin((i + .5) / n * math.pi)); b = zf(x); r.add(bez((x - .035, b - .01 * up), (x + lean * .15, b + k * .45 * up), (x + lean, b + k * up, 1), (x + lean * .62, b + k * .35 * up), (x + .045, b - .01 * up)), g, .008, 'round', z=z)
def halo(r, c, R, g, w=.016, gaps=3, z=-.01, a0=.3):
    for i in range(gaps): a = a0 + i * 2 * np.pi / gaps; b = a + 2 * np.pi / gaps * .74; r.add(np.vstack([circ(c, R, 22, a, b), circ(c, R - w, 22, b, a)]), g, .008, 'round', z=z)
def ribbon(r, x, z0, L, g, amp=.05, up=1, w=(.026, .022, .004), z=-.008): r.add(strip(bez((x, z0), (x - L * .30, z0 + (.05 + amp) * up), (x - L * .62, z0 + (.03 - amp * .4) * up), (x - L, z0 + (.07 + amp) * up)), w), g, .006, 'round', z=z)
def horn(r, x, s, L, m, g, bend=.05): r.add(bez((x - .02, s * .02, 1), (x + .01, s * L * .55), (x + bend, s * L, 1), (x + .05, s * L * .5), (x + .035, s * .02, 1)), m, .018, 'ridge', None, .012, edge(g, .006, False))
def top(Ls):   # верхняя и нижняя кромка клинка: пересечения всех сторон с вертикалью x
    E = [(a, b) for P in Ls for a, b in zip(P, np.roll(P, -1, 0))]
    def f(x, s=1):
        z = [a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) for a, b in E if abs(b[0] - a[0]) > 1e-9 and min(a[0], b[0]) <= x <= max(a[0], b[0])]; return (max(z) if s > 0 else min(z)) if z else 0.
    return f
def true(k):
    e = EL[k]; g, b, ft = G[e], BODY.get(k, B[e]), FIT[e]; c = k[:2]; r0 = Rel(); W[k](r0); r = Rel(); bl = []; sd = sum(map(ord, k))
    for P, m, h, prof, bev, z, pat, hole in r0.L:
        x0, x1 = P[:, 0].min(), P[:, 0].max(); z0, z1 = P[:, 1].min(), P[:, 1].max(); A = area(P); ln = x1 - x0
        if c == 'sp' and ln > 1.2: r.add(strip([(x0, 0), (x1, 0)], (z1 - z0) * 1.12), 'laq', h, prof, bev, z, both(lambda u, v, d, I: np.where((np.abs(u) < .10) & ((u / .026 % 1) < .5), ID[ft], I), lambda u, v, d, I: np.where((np.abs((u + .8) / .26 % 1 - .5) < .05) & (np.abs(u) > .13), ID[g], I))); continue
        if z < -.013: r.add(P, g, h, prof, bev, z, None, hole); continue                     # кисти горят
        if ln > .13 and x1 < .10 and z1 - z0 < .08: r.add(P, 'laq', h, prof, bev, z, wrap('laq', g, .036), hole); continue   # рукоять
        if x1 < .02 and A < .006 or A < .0011 and x1 < .3: r.add(P, ft, h, prof, bev, z, None, hole); continue
        if x0 < .10 and x1 < .20 and z1 - z0 > .07 and c != 'sp': r.add(P * [1., 1.12], ft, h, prof, bev, z, edge(g, .006, False), hole); continue   # гарда
        if A > .0022 and m in METAL or m in METAL and x0 > .5:
            w = 1.10 if c != 'du' else 1.06; mz = (z0 + z1) / 2 if c != 'sp' else 0; Q = P.copy(); Q[:, 1] = mz + (Q[:, 1] - mz) * w; Q[:, 0] = np.where(Q[:, 0] > .3, .3 + (Q[:, 0] - .3) * 1.05, Q[:, 0]) if c in ('sw', 'hv') else Q[:, 0]
            f = [q for q in (pat, vein(Q, g, sd % 97 + len(bl), .0068 if A > .02 else .005) if ln > .14 and k not in NOVEIN else None, edge(g, .008 if A > .012 else .006, False)) if q]
            r.add(Q, b, h, prof, bev, z, both(*f), hole); bl.append(Q); continue
        r.add(P, g if ID.get(m) in GLOWS else m, h, prof, bev, z, pat, hole)
    if bl and k in ORN: ORN[k](r, top(bl), g, b, ft)
    return r
ORN = {}
def orn(*ks):
    def d(f):
        for k in ks: ORN[k] = f
        return f
    return d
# мечи: крылья у гарды и осколки у острия; каждому своё
def sw(sh=3, hr=.11, fl=0, rb=.30, hl=0, tip=1.02):
    def f(r, t, g, b, ft):
        for s in (1, -1): horn(r, .075, s, hr, ft, g)
        for i in range(sh): shard(r, (.42 + i * .20, (.11 + .018 * (i % 2)) * (1 if i % 2 == 0 else -1)), .10 - .012 * i, .10 * (1 if i % 2 == 0 else -1), g, b)
        if fl: flame(r, .22, .86, lambda x: t(x), fl, .085, g, .10, fl)
        if hl: halo(r, (.09, 0), hl, g)
        if rb: ribbon(r, -.19, 0, rb, g)
    return f
for k, q in dict(sw_iron=dict(sh=2, hr=.09), sw_reed=dict(sh=3, hr=.07, rb=.36), sw_rust=dict(sh=4, hr=.10), sw_crane=dict(sh=2, hr=.0, hl=.17), sw_river=dict(sh=3, hr=.08, hl=.13), sw_ash=dict(sh=0, hr=.10, fl=7), sw_snake=dict(sh=3, hr=.0), sw_thunder=dict(sh=4, hr=.13), sw_dawn=dict(sh=2, hr=.0, hl=.20), sw_none=dict(sh=4, hr=.15, fl=5), sw_yin=dict(sh=4, hr=.13, hl=.20)).items():
    ORN[k] = sw(**q) if q['hr'] else (lambda q: lambda r, t, g, b, ft: sw(**{**q, 'hr': .001})(r, t, g, b, ft))(q)
def hv(n=6, h=.11, x=(.2, 1.1), sh=2, hl=0, rb=.34):
    def f(r, t, g, b, ft):
        if n: flame(r, x[0], x[1], lambda q: t(q), n, h, g, .13, n)
        for i in range(sh): shard(r, (x[1] - .10 - i * .26, t(x[1] - .10 - i * .26, -1) - .06), .13 - .02 * i, -.12, g, b)
        if hl: halo(r, (.10, 0), hl, g, .02)
        if rb: ribbon(r, -.24, 0, rb, g, .06)
    return f
for k, q in dict(hv_cleaver=dict(x=(.2, .92), n=6), hv_club=dict(x=(.45, 1.15), n=5, h=.10), hv_axe=dict(n=0, sh=0, hl=0), hv_scythe=dict(n=0, sh=0), hv_tiger=dict(x=(.2, 1.2), n=7), hv_moon=dict(x=(.3, 1.2), n=5, sh=3), hv_bell=dict(n=0, sh=0), hv_reaper=dict(n=0, sh=0), hv_dragon=dict(x=(.25, 1.15), n=7, h=.14), hv_abyss=dict(x=(.2, 1.25), n=7, sh=3), hv_roll=dict(x=(.2, 1.1), n=6, sh=3)).items(): ORN[k] = hv(**q)
@orn('hv_abyss')
def _(r, t, g, b, ft):
    flame(r, .2, 1.25, lambda q: t(q), 8, .12, g, .13, 7); [shard(r, (1.15 - i * .28, t(1.15 - i * .28, -1) - .07), .14 - .02 * i, -.12, g, b) for i in range(3)]; ribbon(r, -.24, 0, .34, g, .06)
    for x, R_, o in ((.42, .125, .055), (.80, .060, .028), (1.06, .045, .022)): r.add(circ((x, .0), (R_, o)), 'laq', .012, 'flat', z=.040); r.add(circ((x, .0), (R_ * .84, o * .78)), g, .012, 'flat', z=.055); r.add(circ((x + R_ * .12, 0), (o * .26, o * .70)), 'laq', .010, 'flat', z=.075)
@orn('hv_axe')
def _(r, t, g, b, ft): r.add(bez((.92, .03, 1), (.96, .17), (.86, .27, 1), (.84, .12), (.80, .03, 1)), b, .02, 'ridge', None, 0, edge(g, .008, False)); halo(r, (.86, -.12), .30, g, .018, 3, -.02); [shard(r, (.86 + math.cos(a) * .36, -.12 + math.sin(a) * .36), .10, a, g, b) for a in (-.4, -1.57, -2.7)]; ribbon(r, -.40, 0, .3, g)
@orn('hv_scythe')
def _(r, t, g, b, ft): [shard(r, (.70 + i * .13, .14 + .03 * i), .12, .5, g, b) for i in range(3)]; halo(r, (.98, .0), .15, g, .016); ribbon(r, .80, .03, .42, g, .07); ribbon(r, .78, -.02, .30, g, .05, -1)
@orn('hv_bell')
def _(r, t, g, b, ft): halo(r, (.83, 0), .36, g, .02, 3, -.02); [shard(r, (.83 + math.cos(a) * .42, math.sin(a) * .42), .11, a, g, b) for a in (.1, 1.2, -1.0, 2.2, -2.2)]; ribbon(r, .55, .03, .5, g, .08); ribbon(r, .55, -.03, .4, g, .05, -1)
@orn('hv_reaper')
def _(r, t, g, b, ft): halo(r, (.90, .02), .17, g, .018); [shard(r, (1.10, s * .20), .12, s * .8, g, b) for s in (1, -1)]; ribbon(r, .70, .03, .5, g, .08); ribbon(r, .70, -.03, .4, g, .05, -1)
def sp(hl=.15, x=1.04, sh=2, rb=.5, d=.20):
    def f(r, t, g, b, ft):
        halo(r, (x, 0), hl, g, .015, 3, -.02)
        for i in range(sh): s = 1 if i % 2 == 0 else -1; shard(r, (x + .12 + .07 * (i // 2), s * (d + .02 * i)), .11, s * .35, g, b)
        ribbon(r, .92, .02, rb, g, .07); ribbon(r, .90, -.02, rb * .8, g, .05, -1)
        for s in (1, -1): horn(r, .94, s, .09, ft, g, -.06)
    return f
for k, q in dict(sp_ash=dict(hl=.12, d=.15), sp_fork=dict(hl=.17, sh=2), sp_hook=dict(hl=.16, sh=2), sp_ember=dict(hl=.13, sh=4), sp_guard=dict(hl=.15, sh=2), sp_moon=dict(hl=.21, sh=2, d=.24), sp_lotus=dict(hl=.24, sh=4, d=.26), sp_storm=dict(hl=.17, sh=4), sp_dragon=dict(hl=.24, sh=2, d=.28), sp_heaven=dict(hl=.24, sh=4, d=.28)).items(): ORN[k] = sp(**q)
def du(x=(.15, .55), n=3, h=.06, sh=2, rb=.24, hl=0):
    def f(r, t, g, b, ft):
        if n: flame(r, x[0], x[1], lambda q: t(q), n, h, g, .07, n)
        for i in range(sh): shard(r, (x[0] + .10 + i * .18, t(x[0] + .10 + i * .18, -1) - .05), .08, -.1, g, b)
        if hl: halo(r, (.06, 0), hl, g, .012)
        if rb: ribbon(r, -.14, 0, rb, g, .04, 1, (.020, .016, .003))
    return f
for k, q in dict(du_knives=dict(), du_sickle=dict(n=0, sh=0, hl=.09), du_short=dict(n=0, sh=3, hl=.10), du_fang=dict(n=4, h=.07), du_needle=dict(n=0, sh=3, x=(.2, .8), hl=.08), du_night=dict(n=4, h=.07), du_phoenix=dict(n=0, sh=0, hl=.13, rb=.36), du_mirror=dict(n=0, sh=3, hl=.12), du_fans=dict(n=0, sh=0, rb=.34), du_chak=dict(n=0, sh=0, rb=0)).items(): ORN[k] = du(**q)
@orn('du_fans')
def _(r, t, g, b, ft): [shard(r, (math.cos(a) * .54, math.sin(a) * .54), .10, a, g, b) for a in np.linspace(-.05, 1.35, 5)]; halo(r, (0, 0), .12, g, .012); ribbon(r, -.02, 0, .34, g, .05)
@orn('du_chak')
def _(r, t, g, b, ft): halo(r, (.16, 0), .33, g, .014, 5, -.02); [shard(r, (.16 + math.cos(a) * .10, math.sin(a) * .10), .09, a + 1.57, g, b) for a in (0, 2.09, 4.19)]
def draw(k, fn, *a, **q):
    old = W[k]; W[k] = lambda r: setattr(r, 'L', T_[k].L) or r
    try: return fn(k, *a, **q)
    finally: W[k] = old
T_ = {}
def prep(ks):
    for k in ks: T_[k] = true(k)
def hand(k, n=48, ppm=48, gap=2):
    r = Rel(); r.L = list(T_[k].L); P = np.vstack([q[0] for q in r.L]); R0 = int(np.hypot(P[:, 0], P[:, 1]).max() * ppm) + 7; o = []; col = RAMP[G[EL[k]]][2]; gi = ID[G[EL[k]]]
    for i in range(n): im = r.draw(R0 * 2, R0 * 2, ppm, (R0, R0), i * 2 * np.pi / n, 4); im = glow(im, col, 2.6, .55, [gi], r.oi, 2); im[R0 - gap:R0 + gap + 1, R0 - gap:R0 + gap + 1] = 0; o.append(im)
    return o, (R0, R0)
if __name__ == '__main__':
    ks = [k for k in sys.argv[2:] if k in KEYS] or KEYS; prep(ks); md = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if md == 'sheet':
        C = 5; cw, ch = 470, 260; R_ = (len(ks) + C - 1) // C; S = np.zeros((R_ * ch, C * cw, 3), np.uint8); S[:] = (26, 18, 34)
        for i, k in enumerate(ks):
            im = draw(k, big, 320, 172, 250, math.radians(27)); h = hand(k, 1)[0][0] if 0 else None; x, y = i % C * cw + 8, i // C * ch + 4; p = np.repeat(np.repeat(im, 1, 0), 1, 1); p = cv2.resize(p, None, fx=1.42, fy=1.42, interpolation=cv2.INTER_NEAREST); a = p[..., 3:] / 255.; s = S[y:y + p.shape[0], x:x + p.shape[1]]; s[:] = (s * (1 - a[:s.shape[0], :s.shape[1]]) + p[:s.shape[0], :s.shape[1], :3] * a[:s.shape[0], :s.shape[1]]).astype(np.uint8); cv2.putText(S, k, (x, y + 12), 0, .42, (255, 220, 120), 1)
        cv2.imwrite('/tmp/true.png', S[..., ::-1]); print(S.shape)
    else:
        from pack import atlas
        for k in ks: f, an = hand(k); atlas('v_' + k, dict(r=dict(f=f)), an, 1024)
        if len(ks) == len(KEYS):
            D = {}; I = {}
            for k in KEYS: D[k] = dict(f=[draw(k, big, 320, 172, 250, math.radians(27))], anchor=(0, 0)); I[k] = dict(f=[draw(k, big, 46, 46, 120, math.radians(45), gl=False)], anchor=(0, 0))
            atlas('vbig', D, (0, 0), 1024); atlas('vico', I, (0, 0), 512)
