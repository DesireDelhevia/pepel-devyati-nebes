from chars import *
REC = mh.mm('male', mus=.70, wt=.40, race={'asian': .6, 'caucasian': .4}, ideal=.95, tall=.4)
def back_locks(n=13, ln=.64, r=.022, seed=1, m=None):
    rg = np.random.RandomState(seed); o = []
    for i in range(n):
        a = -1.25 + 2.5 * i / (n - 1); x = math.sin(a) * .085; y = .03 + math.cos(a) * .085; z0 = .085 - .05 * abs(math.sin(a)) + rg.uniform(-.01, .015); L = ln * (1 - .22 * abs(math.sin(a))) * rg.uniform(.88, 1.06); k = 9; P = [(x * .75, y * .72, z0 + .02), (x * 1.12, y * 1.12, z0 - .035)]
        for j in range(k): t = (j + 1) / k; P.append((x * (1.12 + .25 * t), y * 1.12 + .03 * t, z0 - .035 - L * t))
        o.append(dict(p=P, r=r * rg.uniform(.85, 1.15), e=2.4, grp=seed, **({'m': m} if m else {})))
    return o
def bangs(k=1.): 
    B = []
    for x, w, d, ln in ((-.055, .013, -.02, .12), (-.03, .015, -.028, .10), (-.005, .012, -.012, .085), (.02, .015, .02, .10), (.047, .014, .025, .13)):
        B.append(dict(p=[(x * .6, -.045, .175), (x * .95, -.088, .150), (x + d * .3, -.106, .118), (x + d * .8, -.106, .150 - ln * k), (x + d * 1.2, -.098, .135 - ln * k * 1.15)], r=w, sim=0, e=2.))
    for sd in (1, -1): B.append(dict(p=[(sd * .070, -.045, .135), (sd * .086, -.052, .09), (sd * .092, -.055, .03), (sd * .094, -.052, -.03), (sd * .094, -.048, -.09), (sd * .092, -.044, -.15), (sd * .09, -.04, -.21)], r=.013, e=2.6))
    return B
def pauldron(bone='R', m='steel', tr='gold', s0=1.):
    def f(s, ps, sc):
        h = s.h; k = h.k * s0; b = 'upperarm01.' + bone; c = h.H[b]; ax = nz(h.H['lowerarm01.' + bone] - c); out = nz(np.array([1 if bone == 'L' else -1, 0, .35])); fw = nz(np.cross(ax, out)); 
        for j, (d, r, a0) in enumerate(((-.035, .088, 1.15), (.02, .082, 1.0), (.07, .074, .9))):
            U = np.linspace(-a0, a0, 7); Vv = np.linspace(0, 1, 4); P = []
            for v in Vv:
                for u in U: P.append(c + ax * (d + v * .06) * k + (out * math.cos(u) + fw * math.sin(u)) * (r + .010 * v) * k)
            T = [];
            for a in range(3):
                for q in range(6): i = a * 7 + q; T += [(i, i + 1, i + 8), (i, i + 8, i + 7)]
            T = np.array(T); M = np.where(np.arange(len(T)) // 12 == 2, ID[tr], ID[m]); W = s.wt(np.array(P), b); X = ps.verts(np.array(P), W); sc.add(X, T, M, two=True)
    return f
def buckle(m='gold', r=.034):
    def f(s, ps, sc): h = s.h; k = h.k; c = np.array([0, h.H['root'][1] - .150 * k, s.zw]); a = np.linspace(0, 2 * np.pi, 9)[:8]; P = np.vstack([[c + [0, -.012, 0]], c + np.column_stack([np.cos(a) * r, 0 * a, np.sin(a) * r])]); d, i = s.tree.query(c); W = np.repeat(s.W[i][None], 9, 0); X = ps.verts(P, W); sc.add(X, [(0, 1 + j, 1 + (j + 1) % 8) for j in range(8)], m, two=True)
    return f
HERO = dict(hair='hair', lapel='red', inner='wrap', belt='red', beltz='gold', collar='robe', cuff='gold', wrap='wrap', wrap2='ash', mat={'foot': 'leather'}, beltw=.045,
  coat=dict(len=.70, m='robe', mb='red', trim='red', tw=.09, te=.045, flare=.20, open=.30, rag=.10), locks=back_locks() + bangs(),
  strips=dict(sc1=dict(bone='neck01', at=(.05, .075, .03), dir=(.2, 1, -.35), wd=(.3, 0, 1), w=.12, len=1.15, n=15, m='red', tip=.55), sc2=dict(bone='neck01', at=(.0, .08, .01), dir=(-.1, 1, -.7), wd=(.4, 0, 1), w=.10, len=.85, n=12, m='red', tip=.5),
    b1=dict(bone='spine05', at=(-.09, -.115, .06), dir=(-.1, -.1, -1), w=.055, len=.42, n=8, m='red', trim='gold', tw=.12)), gear=[pauldron('R'), buckle()])
def scarf_ring(s, ps, sc):
    h = s.h; k = h.k; c = h.H['neck01'] + np.array([0, .012, .018]) * k; a = np.linspace(0, 2 * np.pi, 15)[:14]; P = np.array([c + np.array([math.cos(t) * .088, math.sin(t) * .082, .022 * math.sin(t) + .012 * math.sin(3 * t)]) * k for t in a]); P = np.vstack([P, P[:1]]); V, T = tube(P, .034 * k, 6, up=(0, 0, 1)); W = s.wt(V, 'neck01'); sc.add(ps.verts(V, W), T, 'red')
HERO['gear'].append(scarf_ring)
STAND = dict(yaw=58, z=-.035, lean=3, tw=-4, head=(2, 8), hr=(.02, -.56, -.30), wa=-62, er=(-.7, -.6, -.5), hl=(.02, -.50, .26), el=(-.8, -.5, .5), fl_=(.3, .1, -1, 0, -1, 0), fr=(-.13, 0, 0, 0, -.12), fl=(.13, 0, 0, 0, .10))
if __name__ == '__main__':
    import time; c = Char(REC, 1.84, HERO); t = time.time(); f, m = c.clip([(0, STAND), (1, STAND)], [0, .3, .6], wind=(-2.2, 0, 0)); print('кадр', (time.time() - t) / 3, m[0]); print(sheet(f, 3, 7)); print(f[0].shape)
