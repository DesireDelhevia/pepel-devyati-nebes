from spr import *
GR = {}
for b in ORD:
    n = b.split('.')[0]
    GR[b] = 'neck' if n in ('neck01', 'neck02') else 'hip' if n.startswith('pelvis') or n in ('root', 'spine05') else 'torso' if n[:5] == 'spine' or n in ('clavicle', 'shoulder01', 'breast') else 'uarm' if n[:8] == 'upperarm' else 'larm' if n[:8] == 'lowerarm' else 'hand' if n[:5] in ('wrist', 'metac', 'finge') else 'thigh' if n[:8] == 'upperleg' else 'shin' if n[:8] == 'lowerleg' else 'foot' if n[:4] in ('foot', 'toe1', 'toe2', 'toe3', 'toe4', 'toe5') else 'head'
GN = ['head', 'neck', 'torso', 'hip', 'uarm', 'larm', 'hand', 'thigh', 'shin', 'foot']; GM = np.zeros((len(ORD), len(GN)), np.float32)
for i, b in enumerate(ORD): GM[i, GN.index(GR[b])] = 1
def D2(a): return math.radians(a)
def P2(h, q):
    """поза в плоскости экрана: x вправо (вперёд), z вверх, y от зрителя. Углы в градусах"""
    g = q.get; s = Pose(h); yaw = D2(g('yaw', 62)); s.rot('root', Rax([0, 0, 1], yaw)); 
    s.rot('root', Rax([0, 1, 0], D2(g('hipp', 0)))); s.mov(np.array([g('x', 0), g('y', 0), g('z', 0)], float) - np.array([h.H['root'][0], h.H['root'][1], 0]) * 0)
    if g('spin'): s.rot('root', Rax([0, 1, 0], D2(g('spin'))), s.hd('spine04'))
    for b in ('spine05', 'spine04', 'spine03', 'spine02', 'spine01'): s.rot(b, Rax([0, 1, 0], D2(g('lean', 0)) / 5) @ Rax([0, 0, 1], D2(g('tw', 0)) / 5) @ Rax([1, 0, 0], D2(g('side', 0)) / 5))
    hp, hy = g('head', (0, 0))
    for b, k in (('neck01', .25), ('neck02', .2), ('head', .55)): s.rot(b, Rax([0, 1, 0], D2(hp) * k) @ Rax([0, 0, 1], D2(hy) * k))
    C = (s.hd('upperarm01.L') + s.hd('upperarm01.R')) / 2; k = h.H['head'][2] / 1.68; wa = g('wa')
    def arm(d, T, el, ax=None, fing=None):
        S = s.hd('upperarm01.' + d); u = nz(T - S); cl = 'clavicle.' + d; e = float(u[2]); L = np.linalg.norm(T - S); f = min(1, L / .5); side = nz(S - C); up = np.array([0, 0, 1.]); ax_ = np.cross(side, up); s.rot(cl, Rax(ax_, max(-.1, min(.55, e * .4 + .08)) * f)); s.rot(cl, Rab(side, nz(side + nz(u * [1, 1, 0]) * .28 * f))); s.ik('upperarm01.' + d, 'lowerarm01.' + d, 'wrist.' + d, T, np.array(el, float))
        fa = nz(s.hd('wrist.' + d) - s.hd('lowerarm01.' + d))
        if ax is not None: f_ = fa - ax * (fa @ ax); f_ = nz(f_) if np.linalg.norm(f_) > .12 else nz(np.cross(ax, [0, 1, 0])); pn = np.cross(f_, ax) * (1 if d == 'R' else -1); s.hand(d, f_, pn)
        elif fing is not None: s.hand(d, nz(np.array(fing[:3], float)), nz(np.array(fing[3:], float)))
    def v3(t, y): return np.array([t[0], t[2] if len(t) > 2 else y, t[1]], float) * k
    if g('hr') is not None:
        ax = None
        if wa is not None: a = D2(wa); o = D2(g('wo', 0)); ax = np.array([math.cos(a) * math.cos(o), math.sin(o), math.sin(a) * math.cos(o)])
        T = C + v3(g('hr'), -.16); er = g('er', (-.4, -.7, -.7))
        if ax is not None: T = T - ax * 0
        arm('R', T, (er[0], er[2], er[1]), ax, g('fr_')); s.curl('R', g('cr', 1. if wa is not None else .45), g('tr', 1.))
    if g('two') and wa is not None: G, A, n = s.grip('R'); w0 = np.linalg.norm(h.H['finger3-1.L'] - h.H['wrist.L']); T = G - A * g('two'); S = s.hd('upperarm01.L'); T = T - nz(T - S) * w0 * .8; el = g('el', (-.3, -.9, .6)); arm('L', T, (el[0], el[2], el[1]), A if g('two') > 0 else A); s.curl('L', 1.)
    elif g('hl') is not None:
        el = g('el', (-.4, -.7, .6)); wl = g('wl'); ax = None
        if wl is not None: a = D2(wl); o = D2(g('wlo', 0)); ax = np.array([math.cos(a) * math.cos(o), math.sin(o), math.sin(a) * math.cos(o)])
        arm('L', C + v3(g('hl'), .16), (el[0], el[2], el[1]), ax, g('fl_')); s.curl('L', g('cl', 1. if wl is not None else .4))
    for d, key, y0 in (('R', 'fr', -.10), ('L', 'fl', .10)):
        f = g(key)
        if f is None: continue
        A = h.H['foot.' + d][2]; pit = D2(f[2]) if len(f) > 2 else 0; yf = D2(f[3]) if len(f) > 3 else 0; y = f[4] if len(f) > 4 else y0; T = np.array([f[0] * k, y, f[1] * k + A * math.cos(pit) + (.13 * k * math.sin(pit) if pit > 0 else -.05 * k * math.sin(pit))]); kn = g('k' + key[1], (1, .1, 0)); s.ik('upperleg01.' + d, 'lowerleg01.' + d, 'foot.' + d, T, (kn[0], y0 * 1.5 + (kn[2] if len(kn) > 2 else 0), kn[1])); s.foot(d, D2(90 - (18 if d == 'R' else -8)) + yf * 0 - (0 if d == 'R' else .3), pit)
    return s
def ease(t, k='io'):
    if k == 'io': return t * t * (3 - 2 * t)
    if k == 'o': return 1 - (1 - t) ** 3
    if k == 'i': return t ** 2.6
    if k == 'l': return t
    if k == 'O': return 1 - (1 - t) ** 5
    if k == 'b': c = 1.9; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def sample(clip, t, loop=False):
    """clip: [(время, поза, плавность подхода)] или (функция, период)"""
    if callable(clip[0]): return clip[0]((t % clip[1]) / clip[1] if loop else min(1, max(0, t / clip[1])))
    if loop: T = clip[-1][0]; t = t % T
    if t <= clip[0][0]: return clip[0][1]
    for a, b in zip(clip[:-1], clip[1:]):
        if t <= b[0]: return lerp(a[1], b[1], ease((t - a[0]) / (b[0] - a[0] + 1e-9), b[2] if len(b) > 2 else 'io'))
    return clip[-1][1]
class Char:
    def __init__(s, rec, height, look):
        s.h = h = Hum(rec, height); s.L = look; g = look.get; ids, F, _ = sub(h, FB); s.ids = ids; s.V0 = h.V[ids]; s.W = h.W[ids]; s.T = tris(F); s.gw = s.W @ GM; gi = s.gw.argmax(1); N = normals(s.V0, s.T); s.tree = cKDTree(s.V0)
        s.ze = h.H['eye.L'][2]; s.ye = h.H['eye.L'][1]; s.yb = h.H['head'][1] + .02; V = s.V0; k = h.k
        off = np.array([g('off', {}).get(n, d) for n, d in zip(GN, (0, .002, .014, .016, .012, .012, .002, .018, .013, .010))]); of = s.gw @ off; s.gi = gi
        z, y, x = V[:, 2] - s.ze, V[:, 1] - s.yb, V[:, 0]; H = gi == 0; H |= (gi == 1) & (z > -.13); cap = H & (((z * 1. + y * .62) > .012) | ((y > .012) & (z > -.115))) & (z > -.115); s.cap = cap & (not g('bald')); hv = g('hairvol', .016); th_ = np.arctan2(x, y + .02); of = np.where(s.cap, hv * (1 + .5 * np.clip(y / .1, 0, 1)) * (1 + .42 * np.sin(th_ * 9 + z * 14 + 1.)), of); s.VC = V + N * of[:, None]
        if g('trous', 1): m = gi == 8; a = np.zeros(len(V)); zt = h.H['lowerleg01.L'][2]; q = np.clip((zt - V[:, 2]) / .22, 0, 1); a[m] = (np.sin(q[m] * np.pi) * .014); s.VC += N * a[:, None]
        tg = gi[s.T]; fg = np.where(tg[:, 1] == tg[:, 2], tg[:, 1], tg[:, 0]); c = V[s.T].mean(1); M = np.zeros(len(s.T), np.int32); mc = {n: g('mat', {}).get(n, d) for n, d in zip(GN, ('skin', 'skin', 'robe', 'robe', 'robe', 'leather', 'skin', 'robe', 'robe', 'leather'))}
        for i, n in enumerate(GN): M[fg == i] = ID[mc[n]]
        M[s.cap[s.T].sum(1) >= 2] = ID[g('hair', 'hair')]; s.c = c; s.fg = fg; s.M = M; zc, yc, xc = c[:, 2], c[:, 1], np.abs(c[:, 0])
        s.zw = h.H['upperleg01.L'][2] + .075 * k; belt = (np.abs(zc - s.zw) < g('beltw', .038)) & ((fg == 3) | (fg == 2))
        if g('boot'): M[(fg == 8) & (zc < g('bootz', .34))] = ID[g('boot')]; M[fg == 9] = ID[g('boot')]
        if g('wrap'): m = (fg == 8) & (zc < .33); M[m] = np.where((zc[m] * 100 / 3.4).astype(int) % 2 == 0, ID[g('wrap')], ID[g('wrap2', 'ash')])
        nz_ = h.H['neck01'][2]; front = (yc < .02) & (fg == 2) & (zc > s.zw)
        if g('lapel'):
            r = c[:, 0] * 1.; t = np.clip((nz_ - .01 - zc) / (nz_ - s.zw), 0, 1); w = .055 * (1 - t) + 0; d1 = -(r) + (.075 - .16 * t); d2 = r + (.075 - .16 * t); M[front & (t > 0) & (np.abs(d1) < .017)] = ID[g('lapel')]; u = front & (t > 0) & (np.abs(d2) < .017) & (d1 > .0); M[u] = ID[g('lapel')]; M[front & (d1 > .016) & (d2 > .016)] = ID[g('inner', 'white')]
        if g('belt'): M[belt] = ID[g('belt')]
        if g('beltz'): M[(np.abs(np.abs(zc - s.zw) - g('beltw', .038)) < .008) & ((fg == 3) | (fg == 2))] = ID[g('beltz')]
        if g('collar'): M[(fg == 1) | ((fg == 2) & (zc > nz_ - .015) & (xc < .085))] = ID[g('collar')]; q = s.gw[:, 1] * .016; s.VC += N * q[:, None]
        if g('cuff'):
            for d in 'LR': a, b = h.H['lowerarm01.' + d], h.H['wrist.' + d]; t = ((c - a) @ (b - a)) / ((b - a) @ (b - a)); sd = (c[:, 0] > 0) == (d == 'L'); M[(fg == 5) & sd & ((np.abs(t - .97) < .05) | (np.abs(t - .28) < .045))] = ID[g('cuff')]; M[(fg == 5) & sd & (t < .23)] = ID[mc['uarm']]
        if g('glove'): M[fg == 6] = ID[g('glove')]
        if g('paint'): g('paint')(s, c, fg, M)
        s.vt = {}; th_ = np.abs(np.arctan2(V[:, 0], -(V[:, 1] - h.H['spine01'][1]))) / np.pi; s.BA = np.column_stack([th_, V[:, 2] / k])
        for part, fn in g('bp', []): i_ = 200 + len(s.vt); u_ = np.isin(fg, part) & (M == ID[mc[GN[part[0]]]]); M[u_] = i_; s.vt[i_] = lambda u, v, fn=fn, m0=ID[mc[GN[part[0]]]]: (lambda o: np.where(o == 0, m0, o))(fn(u, v))   # узор на теле: u = угол от груди (0) к спине (1), v = высота в метрах
        s.hs = g('headk', 1.12); s.hc = h.H['neck03']; q = s.gw[:, 0:1]; s.VC = s.VC + (s.VC - s.hc) * (s.hs - 1) * q; s.sim = Sim(); s.sm = {}; s.build()
    def wt(s, P, bone=None):
        if bone: W = np.zeros((len(P), len(ORD)), np.float32); W[:, ORD.index(bone)] = 1; return W
        d, i = s.tree.query(P, k=6); w = 1 / (d + .004); w /= w.sum(1, keepdims=True); return (s.W[i] * w[..., None]).sum(1)
    def build(s):
        L = s.L; g = L.get; h = s.h; k = h.k; S = s.sim; s.P0 = []; s.PW = []; J = h.H
        def reg(P, W): s.P0.append(np.asarray(P).reshape(-1, 3)); s.PW.append(W)
        if g('coat'):
            c = g('coat'); nu, nv = c.get('nu', 26), c.get('nv', 12); a0 = c.get('open', .22); th = np.linspace(a0, 2 * np.pi - a0, nu); L_ = c['len'] * k; ctr = np.array([0, J['upperleg01.L'][1] + .0, s.zw - .01]); P = np.zeros((nu, nv, 3)); fl_ = c.get('flare', .16)
            for j in range(nv): t = j / (nv - 1); r = 1 + 0 * t; a = (.176 * k + fl_ * t * k); b = (.150 * k + fl_ * t * .95 * k); P[:, j] = ctr + np.column_stack([np.sin(th) * a, -np.cos(th) * b, np.full(nu, -L_ * t)])
            if c.get('rag'): rg = np.random.RandomState(c.get('seed', 3)); q = rg.uniform(1 - c['rag'], 1, nu); q = (q + np.roll(q, 1)) / 2; P[:, 1:] = P[:, :1] + (P[:, 1:] - P[:, :1]) * q[:, None, None]
            pin = np.zeros((nu, nv)); pin[:, 0] = 1; S.grid('coat', P, pin, .012, bend=c.get('bend', 1.5e-4), dr=c.get('dr', .9)); reg(P, s.wt(P.reshape(-1, 3)))
        for nm, c in g('strips', {}).items():
            n = c.get('n', 14); m = c.get('mw', 3); o = np.array(c['at'], float) * k; o = J[c['bone']] + o; d = nz(c.get('dir', (0, .5, -1))); w = nz(c.get('wd', (1, 0, 0))) * c['w'] * k; t = np.linspace(0, 1, n); P = o + (t[None, :, None] * d * c['len'] * k) + (np.linspace(-.5, .5, m)[:, None, None] * w * (1 - (1 - c.get('tip', 1)) * t[None, :, None])); pin = np.zeros((m, n)); pin[:, :c.get('np', 2)] = 1; S.grid(nm, P, pin, .01, bend=c.get('bend', 5e-4), dr=c.get('dr', 3.)); reg(P, s.wt(P.reshape(-1, 3), c['bone']))
        for nm, c in g('sleeves', {}).items():
            d = c['d']; a, b = J['lowerarm01.' + d], J['wrist.' + d]; u0 = J['upperarm01.' + d]; ax = nz(b - a); e1 = nz(np.cross(ax, [0, 1, 0])); e2 = np.cross(ax, e1); nu, nv = 14, c.get('nv', 9); t0 = c.get('t0', -.25); P = np.zeros((nu, nv, 3)); th = np.linspace(0, 2 * np.pi, nu, endpoint=False)
            for j in range(nv): t = j / (nv - 1); o = a + (b - a) * (t0 + (c.get('t1', 1.05) - t0) * t); r = (.055 + (c['r'] - .055) * t ** 1.3) * k; P[:, j] = o + np.cos(th)[:, None] * e1 * r + np.sin(th)[:, None] * e2 * r - np.array([0, 0, 1]) * (c['r'] * .5 * t ** 1.5) * k
            pin = np.zeros((nu, nv)); pin[:, :2] = 1; S.grid(nm, P, pin, .008, bend=1e-4, loop=True, dr=1.2); reg(P, s.wt(P.reshape(-1, 3)))
        s.locks = []
        for c in g('locks', []):
            bn = c.get('bone'); P = J[bn or 'head'] + np.array(c['p'], float) * k; P = P if bn else s.hc + (P - s.hc) * s.hs; I = None
            if c.get('sim', 1): S.chain('lock%d' % len(s.locks), P, .012, bend=c.get('bend', 3e-4), npin=c.get('np', 2), dr=c.get('dr', 2.4)); reg(P, s.wt(P, bn or 'head'))
            s.locks.append((P, c))
        s.hs_ = []
        for i in range(len(s.locks) - 1):
            a, b = s.locks[i][1], s.locks[i + 1][1]
            if a.get('grp') and a.get('grp') == b.get('grp'):
                A, Bq = S.parts['lock%d' % i][0], S.parts['lock%d' % (i + 1)][0]; n = min(len(A), len(Bq)); S.link(A[2:n], Bq[2:n], 1.5e-4); S.link(A[2:n - 1], Bq[3:n], 4e-4); S.link(A[3:n], Bq[2:n - 1], 4e-4); m = int(n * a.get('web', .72)); s.hs_.append((A[:m], Bq[:m]))
        if S.X: S.done(); s.P0 = np.vstack(s.P0); s.PW = np.vstack(s.PW)
        s.eyeP = []
        for sd in (1, -1): e = J['eye.L'] * [sd, 1, 1]; s.eyeP.append(s.hc + (e - s.hc) * s.hs)
    def caps(s, ps):
        h = s.h; k = h.k; H = ps.hd; o = []
        def c(a, b, r0, r1): o.append([*a, *b, r0 * k, r1 * k])
        hd = ps.p('head', h.H['head'] + np.array([0, .02, .075]) * k); c(hd, hd + [0, 0, .001], .105, .105); c(H('neck01'), H('head'), .062, .062); ax = nz(H('upperarm01.L') - H('upperarm01.R')) * .055 * k; 
        for q in (1, -1): c(H('spine05') + ax * q, H('spine01') + ax * q * 1.3, .118, .125); c(H('upperarm01.' + 'LR'[q < 0]), H('lowerarm01.' + 'LR'[q < 0]), .062, .05); c(H('lowerarm01.' + 'LR'[q < 0]), H('wrist.' + 'LR'[q < 0]), .052, .042)
        m = (H('upperleg01.L') + H('upperleg01.R')) / 2; e = (H('upperleg01.L') - m) * .55; c(m + e + [0, 0, .02], m - e + [0, 0, .02], .100, .100)
        for d in 'LR': c(H('upperleg01.' + d) + (m - H('upperleg01.' + d)) * .22, H('lowerleg01.' + d), .084, .064); c(H('lowerleg01.' + d), H('foot.' + d), .070, .052)
        return np.array(o, np.float32)
    def scene(s, ps, sc, extra=None):
        h = s.h; g = s.L.get; k = h.k; V = ps.verts(s.VC, s.W); sc.add(V, s.T, s.M, A=s.BA); sc.pt.update(s.vt)
        J = h.H; RH = lambda P: (np.asarray(P, float) @ ps.R['head'].T + ps.t['head'])
        if not g('noeye'):
            for sd, e in zip((1, -1), s.eyeP):
                f = np.array([0, -1, 0.]); q = lambda x, z, y=-.022: e + np.array([sd * x, y, z]) * k
                P = RH([q(-.017, .001), q(.020, .003), q(.020, .011), q(-.017, .009)]); sc.add(P, [(0, 1, 2), (0, 2, 3)], 'ink', two=True); P = RH([q(-.009, -.007, -.024), q(.008, -.006, -.024), q(.008, .003, -.024), q(-.009, .003, -.024)]); sc.add(P, [(0, 1, 2), (0, 2, 3)], g('eye', 'eye'), two=True)
                P = RH([q(-.020, .020), q(.026, .030), q(.024, .038), q(-.018, .029)]); sc.add(P, [(0, 1, 2), (0, 2, 3)], 'ink', two=True)
        for nm, (I, T, A) in s.sim.parts.items():
            if T is None: continue
            if nm == 'coat': T = T[:, ::-1]
            c = g('coat') if nm == 'coat' else g('strips', {}).get(nm) or g('sleeves', {}).get(nm); X = s.sim.X[I.ravel()]; m = ID[c['m']]; mb = ID[c.get('mb', c['m'])]; tr = c.get('trim'); M = np.full(len(T), m)
            if tr: vv = A[T].mean(1); M[vv[:, 1] > 1 - c.get('tw', .1)] = ID[tr]; e = c.get('te', 0); M[(vv[:, 0] < e) | (vv[:, 0] > 1 - e)] = ID[tr]
            if c.get('pat'):
                i_ = 230 + len([q for q in sc.pt if q >= 230]); M[:] = i_; loop = nm in g('sleeves', {})
                if loop: nu_ = I.shape[0]; A = A.copy(); A[:, 0] = np.abs(2 * np.repeat(np.arange(nu_), I.shape[1]) / nu_ - 1)
                W_ = c.get('pw') or (c['w'] if 'w' in c else 2 * np.pi * (.176 + .55 * c.get('flare', .16)) if nm == 'coat' else np.pi * c['r'] * .8); L_ = c.get('len', .30)
                def pf(u, v, c=c, m=m, tr=tr, W_=W_, L_=L_, loop=loop):
                    o = c['pat'](u * W_, v * L_, W_, L_); o = np.where(o == 0, m, o)
                    if tr:
                        tw, te = c.get('tw', .1), c.get('te', 0) if not loop else 0; e = np.minimum(u, 1 - u); o = np.where((v > 1 - tw) | (e < te), ID[tr], o)
                        if c.get('tr2'): g_ = c.get('tg', .022) / L_; o = np.where((v > 1 - tw - 2.1 * g_) & (v < 1 - tw - g_) & (e > te) | (e > te + .9 * te) & (e < te + 1.5 * te) & (v < 1 - tw - g_), ID[c['tr2']], o)
                    return o
                sc.pt[i_] = pf
            if mb != m: N = normals(X, T); sc.add(X, T, M, A=A, N=N); sc.add(X - N * .002, T[:, ::-1], np.full(len(T), mb), A=A, N=-N)
            else: sc.add(X, T, M, two=True, A=A)
        for i, (P, c) in enumerate(s.locks):
            X = s.sim.X[s.sim.parts['lock%d' % i][0]] if c.get('sim', 1) else (np.asarray(P) @ ps.R[c['bone']].T + ps.t[c['bone']] if c.get('bone') else RH(P)); n = len(X); t = np.linspace(0, 1, n); r = c['r'] * k * (np.interp(t, np.linspace(0, 1, len(c['prof'])), c['prof']) if 'prof' in c else np.clip(1 - t ** c.get('e', 2.2), .12, 1)); V, T = tube(X, r, c.get('kk', 6), up=(.3, 1, .2)); m_ = c.get('m', g('hair', 'hair')); sc.add(V, T, m_ if 'm2' not in c else np.where(np.arange(len(T)) // (2 * c.get('kk', 6)) >= (n - 1) * c.get('t2', .7), ID[c['m2']], ID[m_]))
        for A, Bq in s.hs_:
            n = len(A); X = np.vstack([s.sim.X[A], s.sim.X[Bq]]); T = np.array([t for j in range(n - 1) for t in ((j, n + j, n + j + 1), (j, n + j + 1, j + 1))]); sc.add(X, T, g('hair', 'hair'), two=True)
        for f in g('gear', []): f(s, ps, sc)
        if extra: extra(s, ps, sc)
    def warm(s, q, n=40, wind=(0, 0, 0), dt=1 / 60, frm=None):
        """осадить ткань: из исходной позы в q"""
        if not len(s.sim.X): return
        s.sim.X = s.P0.astype(np.float32).copy(); s.sim.Vv[:] = 0; p0 = None
        ps = P2(s.h, q); T = ps.verts(s.P0, s.PW).astype(np.float32); m = Pose(s.h); rt = ps.R['root']; X0 = s.P0 @ rt.T + ps.t['root']; s.sim.X = X0.astype(np.float32).copy(); s.sim.T0 = X0.astype(np.float32).copy(); c1 = s.caps(ps); sm = c1.copy(); sm[:, 6:] *= .2
        for i in range(n): t = min(1, (i + 1) / (n * .45)); Ti = X0 + (T - X0) * t; ci = c1.copy(); ci[:, 6:] *= .2 + .8 * t; s.sim.step(Ti, sm, ci, dt, wind, drag=1.6); sm = ci
        s.c0 = c1
    def advance(s, q, dt, wind=(0, 0, 0), vel=(0, 0, 0), **k):
        ps = P2(s.h, q)
        if len(s.sim.X): c1 = s.caps(ps); T = ps.verts(s.P0, s.PW).astype(np.float32); w = np.array(wind, float) - np.array(vel, float); s.sim.step(T, s.c0, c1, dt, w, **k); s.c0 = c1
        return ps
    def clip(s, clip, times, loop=False, wind=(-.6, 0, 0), vel=0., warm=50, cyc=2, dt=1 / 60, sc=None, extra=None, pre=None):
        """кадры в моменты times (с). vel — скорость бега для ткани"""
        out = []; meta = []; vf = vel if callable(vel) else (lambda t: vel); q0 = pre or sample(clip, 0, loop); s.warm(q0, warm, wind(0) if callable(wind) else wind); T = clip[1] if callable(clip[0]) else clip[-1][0]; t = -T * cyc if loop else -.05; ti = 0; times = sorted(times)
        while ti < len(times):
            nt = min(t + dt, times[ti]) if t >= -1e-9 or not loop else t + dt
            if t < 0 < nt: nt = 0
            q = sample(clip, nt, loop); wd = wind(nt) if callable(wind) else wind; ps = s.advance(q, max(nt - t, 1e-4), wd, (vf(max(nt, 0)), 0, 0)); t = nt
            if t >= times[ti] - 1e-6:
                S = Scene(**(sc or {})); s.scene(ps, S, extra); im = S.render(**s.L.get('rk', {})); G, A, n = ps.grip('R'); G2, A2, _ = ps.grip('L'); a = S.px(G); b = S.px(G + A * .5) - a; a2 = S.px(G2); b2 = S.px(G2 + A2 * .5) - a2; meta.append(dict(g=[round(float(v), 1) for v in a], a=round(math.degrees(math.atan2(-b[1], b[0])), 1), l=round(float(np.hypot(*b)) / (.5 * S.ppm), 2), g2=[round(float(v), 1) for v in a2], a2=round(math.degrees(math.atan2(-b2[1], b2[0])), 1), l2=round(float(np.hypot(*b2)) / (.5 * S.ppm), 2), bk=[round(float(v), 1) for v in S.px(ps.p('spine01', s.h.H['spine01'] + np.array([0, .10, .02]) * s.h.k))], ey=[round(float(v), 1) for v in S.px(s.eyeP[1] @ ps.R['head'].T + ps.t['head'])])); out.append(im); ti += 1
        return out, meta
