# Пиксельные люди: поза → ткань/волосы (XPBD) → растр 4× → палитровые пиксели
import ctypes as ct, numpy as np, math, numba as nb, cv2, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hum import *
_c = ct.CDLL(os.path.dirname(os.path.abspath(__file__)) + '/core.so'); fp = lambda a: a.ctypes.data_as(ct.c_void_p); fl = ct.c_float
PPM = 48; SS = 4
def hexc(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
R = dict(
 robe='#0b0c16 #161a2c #242b45 #394466 #5d6d94 #9bafd0', red='#2a0916 #5a0e1f #931927 #cb2c2d #ee563c #ff9c69', skin='#3f2231 #7c4a4e #bb8070 #e3b295 #f6d8bc #fff3e2', hair='#06060d #0f111e #1b2036 #2f3a5b #566790 #93aace',
 gold='#331b10 #683d15 #a56c1e #d9a238 #f6da78 #fffcd4', steel='#12141d #2a3041 #515c73 #8592a8 #bcc8d6 #eef4f8', leather='#100b11 #221620 #3a252f #5a3b41 #855f59 #b9917b', wrap='#29242e #4a434f #756b73 #a4999a #d1c7be #f4ede1',
 white='#2c2f45 #555a78 #8a90aa #bcc3d3 #e4e8ec #ffffff', ash='#1c1d2a #34374a #565b70 #838a9c #b4bbc6 #e2e7ea', teal='#07151b #0e2830 #184450 #2a6a72 #4f9a98 #95cfc2', ochre='#22120d #472517 #7a4320 #ad6c2f #d99d4f #f6d38a', violet='#130a20 #271440 #452469 #6d3e97 #9d6bc5 #d3a8ec',
 straw='#271a14 #4d3521 #7d5a34 #ae864e #d8b678 #f5e0ac', green='#0b1712 #152c20 #264a31 #437048 #719b62 #aac98a', bone='#2d2530 #5a4d52 #8f8076 #c0b29d #e4dac3 #fbf6e4', eye='#ff2a1c #ff2a1c #ff2a1c #ff2a1c #ff6a3a #ffd0a0', black='#050509 #0a0a12 #12131e #1d2030 #30354b #4c5470', blue='#0a1026 #142048 #223a78 #3a62b0 #6a98dc #b4d6f8', orange='#2c0f0a #5f1f0e #a03a14 #d9641f #f79a3c #ffd68a', ink='#050509 #050509 #050509 #0a0a12 #0a0a12 #12131e')
RAMP = {k: np.array([hexc(x) for x in v.split()], np.uint8) for k, v in R.items()}; IDS = ['-'] + list(RAMP); ID = {k: i for i, k in enumerate(IDS)}
WGT = np.ones(256, np.float32); 
for k, v in dict(eye=5, ink=4, gold=1.7, steel=1.15, skin=1.1).items(): WGT[ID[k]] = v
def tris(F):
    o = []
    for f in F:
        for k in range(1, len(f) - 1): o.append((f[0], f[k], f[k + 1]))
    return np.array(o, np.int32).reshape(-1, 3)
def normals(V, T):
    n = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); N = np.zeros_like(V)
    for k in range(3): np.add.at(N, T[:, k], n)
    return N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-12)
@nb.njit(cache=True)
def _down(I, S, Rr, G, D, SS, W, nid):
    H, Wd = I.shape; h, w = H // SS, Wd // SS; oi = np.zeros((h, w), np.int32); a = np.zeros((h, w, 4), np.float32); cnt = np.zeros(nid, np.float32); acc = np.zeros((nid, 4), np.float32); n = np.zeros(nid, np.float32)
    for y in range(h):
        for x in range(w):
            cnt[:] = 0; acc[:] = 0; n[:] = 0; tot = 0
            for j in range(SS):
                for i in range(SS):
                    Y = y * SS + j; X = x * SS + i; k = I[Y, X]
                    if k == 0: continue
                    tot += 1; cnt[k] += W[k]; n[k] += 1; acc[k, 0] += S[Y, X]; acc[k, 1] += Rr[Y, X]; acc[k, 2] += G[Y, X]; acc[k, 3] += D[Y, X]
            if tot < SS * SS * .42: continue
            b = np.argmax(cnt); oi[y, x] = b
            for q in range(4): a[y, x, q] = acc[b, q] / n[b]
    return oi, a
@nb.njit(cache=True)
def _quant(I, a, K, thr, soft):
    h, w = I.shape; s = a[:, :, 0].copy(); q = np.zeros((h, w), np.int32); line = np.zeros((h, w), np.uint8)
    for y in range(h):
        for x in range(w):
            if I[y, x] == 0: continue
            v = a[y, x, 0] * 2; m = 2.
            for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                Y, X = y + dy, x + dx
                if 0 <= Y < h and 0 <= X < w and I[Y, X] == I[y, x] and abs(a[Y, X, 3] - a[y, x, 3]) < thr * .6: v += a[Y, X, 0] * soft; m += soft
                if 0 <= Y < h and 0 <= X < w and I[Y, X] and a[y, x, 3] - a[Y, X, 3] > thr: line[y, x] = 1
            s[y, x] = v / m
    for y in range(h):
        for x in range(w):
            if I[y, x]: q[y, x] = max(0, min(K - 1, int(s[y, x] * K + a[y, x, 1] * 2.2 + a[y, x, 2] * 2.6)))
    for it in range(2):
        for y in range(1, h - 1):
            for x in range(1, w - 1):
                if not I[y, x]: continue
                c = 0; e = 0; m = 0
                for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                    if I[y + dy, x + dx] == I[y, x]: c += 1; e += q[y + dy, x + dx] == q[y, x]; m += q[y + dy, x + dx]
                if c >= 3 and e == 0: q[y, x] = int(round(m / c))
    return q, line
class Scene:
    """накапливает сетки одного кадра"""
    def __init__(s, w=176, h=136, cx=0., foot=12, ppm=PPM, ss=SS, el=0.06): s.w, s.h, s.cx, s.foot, s.ppm, s.ss, s.el = w, h, cx, foot, ppm, ss, el; s.V = []; s.N = []; s.T = []; s.A = []; s.M = []; s.D = []; s.n = 0; s.fx = []; s.pt = {}
    def add(s, V, T, m, two=False, A=None, N=None):
        V = np.asarray(V, float); T = np.asarray(T, np.int32); N = normals(V, T) if N is None else N; s.V.append(V); s.N.append(N); s.T.append(T + s.n); s.A.append(np.zeros((len(V), 2)) if A is None else np.asarray(A, float)); s.M.append(np.full(len(T), ID[m], np.int32) if isinstance(m, str) else np.asarray(m, np.int32)); s.D.append(np.full(len(T), 1 if two else 0, np.uint8)); s.n += len(V)
    def px(s, P):
        P = np.asarray(P, float); k = s.ppm; c, q = math.cos(s.el), math.sin(s.el); return np.array([(P[0] - s.cx) * k + s.w / 2, s.h - s.foot - (P[2] * c + P[1] * q) * k])
    def render(s, key=(.42, -.62, .66), rim=(-.80, -.35, .12), post=None, amb=.13, kd=.70, hem=.26, line=.075, raw=False):
        W, H, k = s.w * s.ss, s.h * s.ss, s.ppm * s.ss; V = np.vstack(s.V); N = np.vstack(s.N); T = np.vstack(s.T); A = np.vstack(s.A).astype(np.float32); M = np.concatenate(s.M); D = np.concatenate(s.D); c, q = math.cos(s.el), math.sin(s.el)
        vw = np.column_stack([(V[:, 0] - s.cx) * k + W / 2, H - s.foot * s.ss - (V[:, 2] * c + V[:, 1] * q) * k, (V[:, 1] * c - V[:, 2] * q) * k]).astype(np.float32); nv = np.column_stack([N[:, 0], -(N[:, 2] * c + N[:, 1] * q), -(N[:, 1] * c - N[:, 2] * q)]).astype(np.float32); vw = np.ascontiguousarray(vw); nv = np.ascontiguousarray(nv)
        Z = np.full((H, W), 1e9, np.float32); No = np.zeros((H, W, 3), np.float32); At = np.zeros((H, W, 2), np.float32); I = np.zeros((H, W), np.int32); Bk = np.zeros((H, W), np.uint8); T = np.ascontiguousarray(T, np.int32); M = np.ascontiguousarray(M, np.int32); D = np.ascontiguousarray(D)
        _c.raster(W, H, fp(vw), fp(nv), fp(A), len(T), fp(T), fp(M), fp(D), fp(Z), fp(No), fp(At), fp(I), fp(Bk))
        l = nz(np.array([key[0], key[1], key[2]])); S = 512; X = nz(np.cross([0, 1, .01], l)); Y = np.cross(l, X); LR = np.array([X, Y, -l]); ctr = np.array([W / 2, H * .55, 0.]); sc = S / (1.25 * max(W, H)); LM = np.zeros((3, 4), np.float32); LM[0, :3] = X * sc; LM[1, :3] = Y * sc; LM[2, :3] = -l; LM[0, 3] = S / 2 - X @ ctr * sc; LM[1, 3] = S / 2 - Y @ ctr * sc; lv = np.ascontiguousarray((vw @ LM[:, :3].T + LM[:, 3]).astype(np.float32)); SZ = np.full((S, S), 1e9, np.float32); two = np.ones(len(T), np.uint8); _c.raster(S, S, fp(lv), None, None, len(T), fp(T), fp(M), fp(two), fp(SZ), None, None, None, None)
        L = np.zeros((H, W), np.float32); O = np.zeros((H, W), np.float32); lf = np.array([l[0], l[1], l[2]], np.float32); LMf = LM.ravel().astype(np.float32); _c.shade(W, H, fp(Z), fp(No), fp(I), fp(lf), S, fp(SZ), fp(LMf), fl(2.2), fl(.10 * k), fp(L), fp(O))
        for q_, fn_ in s.pt.items():   # вышивка: мнимый материал заменяется узором по координатам ткани, точка в точку
            m_ = I == q_
            if m_.any(): I[m_] = fn_(At[..., 0][m_], At[..., 1][m_])
        if post: I = post(I, At, Bk, No).astype(np.int32)
        up = .5 - .5 * No[..., 1]; sh = (amb + kd * L + hem * up) * (.40 + .60 * O); r = nz(np.array(rim)); rm = np.clip(No @ r.astype(np.float32), 0, 1) * np.clip(1.15 - No[..., 2] * 1.35, 0, 1); hv = nz(l + np.array([0, 0, 1.])).astype(np.float32); gl = np.clip(No @ hv, 0, 1); g = np.zeros_like(gl); u = I == ID['skin']; sh[u] = np.clip(sh[u] * 1.0 + .16, 0, .93)
        for m_, p_, a_ in (('gold', 14, .9), ('steel', 16, .46), ('hair', 26, .42), ('leather', 12, .3), ('bone', 10, .3)): u = I == ID[m_]; g[u] = gl[u] ** p_ * a_ * (L[u] > .02)
        if raw: return I, sh, rm, No, Z, At
        oi, a = _down(I, sh.astype(np.float32), rm.astype(np.float32), g.astype(np.float32), np.where(I > 0, Z, 0).astype(np.float32), s.ss, WGT, len(IDS)); qi, ln = _quant(oi, a, 6, line * k, .55); out = np.zeros((s.h, s.w, 4), np.uint8); LUT = np.zeros((len(IDS), 6, 3), np.uint8)
        for n_, i_ in ID.items():
            if n_ != '-': LUT[i_] = RAMP[n_]
        qi = np.where(ln > 0, np.maximum(0, qi - 3), qi); m = oi > 0; out[m, :3] = LUT[oi[m], qi[m]]; out[m, 3] = 255
        nb4 = np.zeros((s.h, s.w), np.int32)
        for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)): t = np.roll(oi, (dy, dx), (0, 1)); nb4 = np.where((nb4 == 0) & (t > 0), t, nb4)
        nc_, lb_, st_, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8)
        for q_ in range(1, nc_):
            if st_[q_, 4] < 7: m[lb_ == q_] = False; out[lb_ == q_] = 0; oi[lb_ == q_] = 0
        nb4 = np.zeros((s.h, s.w), np.int32)
        for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)): t = np.roll(oi, (dy, dx), (0, 1)); nb4 = np.where((nb4 == 0) & (t > 0), t, nb4)
        e = (~m) & (nb4 > 0); e[0] = e[-1] = False; e[:, 0] = e[:, -1] = False; out[e, :3] = (LUT[nb4[e], 0] * .55).astype(np.uint8); out[e, 3] = 255; s.oi = oi; return out
# ── ткань ────────────────────────────────────────────────────────────
class Sim:
    def __init__(s): s.X = []; s.pin = []; s.rad = []; s.C = []; s.r = []; s.cm = []; s.F = []; s.n = 0; s.im = []; s.dg = []; s.parts = {}
    def pts(s, P, pin, rad=.012, m=1., dr=1.): i0 = s.n; s.dg.append(np.full(len(P), dr)); P = np.asarray(P, float); s.X.append(P); pin = np.broadcast_to(np.asarray(pin, np.uint8), (len(P),)); s.pin.append(pin.copy()); s.rad.append(np.broadcast_to(np.asarray(rad, float), (len(P),)).copy()); s.im.append(np.where(pin, 0, 1 / m)); s.n += len(P); return np.arange(i0, s.n)
    def link(s, a, b, comp=0., k=1.): P = np.vstack(s.X); a = np.asarray(a).ravel(); b = np.asarray(b).ravel(); s.C.append(np.column_stack([a, b])); s.r.append(np.linalg.norm(P[a] - P[b], axis=1) * k); s.cm.append(np.full(len(a), comp))
    def grid(s, name, P, pin, rad=.012, bend=2e-4, shear=2e-5, st=0., loop=False, dr=1.):
        nu, nv = P.shape[:2]; I = s.pts(P.reshape(-1, 3), np.asarray(pin).ravel(), rad, dr=dr).reshape(nu, nv); s.link(I[:, :-1], I[:, 1:], st); s.link(I[:-1], I[1:], st); s.link(I[:-1, :-1], I[1:, 1:], shear); s.link(I[1:, :-1], I[:-1, 1:], shear); s.link(I[:, :-2], I[:, 2:], bend); s.link(I[:-2], I[2:], bend)
        if loop: s.link(I[-1], I[0], st)
        q = I if not loop else np.vstack([I, I[:1]]); a, b, c, d = q[:-1, :-1].ravel(), q[1:, :-1].ravel(), q[1:, 1:].ravel(), q[:-1, 1:].ravel(); T = np.vstack([np.column_stack([a, b, c]), np.column_stack([a, c, d])]); s.F.append(T); u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing='ij'); s.parts[name] = (I, T - I.min(), np.column_stack([u.ravel(), v.ravel()])); return I
    def chain(s, name, P, rad=.012, bend=3e-4, npin=2, dr=2.): 
        I = s.pts(P, np.arange(len(P)) < npin, rad, dr=dr); s.link(I[:-1], I[1:]); s.link(I[:-2], I[2:], bend); s.parts[name] = (I, None, None); return I
    def done(s):
        s.X = np.vstack(s.X).astype(np.float32); s.pin = np.concatenate(s.pin).astype(np.uint8); s.rad = np.concatenate(s.rad).astype(np.float32); s.im = np.concatenate(s.im).astype(np.float32); s.C = np.ascontiguousarray(np.vstack(s.C).astype(np.int32)); s.r = np.concatenate(s.r).astype(np.float32); s.cm = np.concatenate(s.cm).astype(np.float32); s.F = np.ascontiguousarray((np.vstack(s.F) if s.F else np.zeros((0, 3))).astype(np.int32)); s.Vv = np.zeros_like(s.X); s.T0 = s.X.copy(); s.dg = np.concatenate(s.dg).astype(np.float32)
    def step(s, T1, c0, c1, dt, wind=(0, 0, 0), g=9.8, drag=1., turb=2., aero=18., sub=10):
        T1 = np.ascontiguousarray(T1, np.float32); c0 = np.ascontiguousarray(c0, np.float32); c1 = np.ascontiguousarray(c1, np.float32); G = np.array([0, 0, -g], np.float32); W = np.array(wind, np.float32); dgr = (s.dg * drag).astype(np.float32)
        _c.sim(s.n, fp(s.X), fp(s.Vv), fp(s.im), fp(s.pin), fp(s.T0), fp(T1), fp(s.rad), len(s.C), fp(s.C), fp(s.r), fp(s.cm), len(s.F), fp(s.F), fl(aero), len(c0), fp(c0), fp(c1), sub, fl(dt), fp(G), fp(W), fp(dgr), fl(turb), fl(0.)); s.T0 = T1
def tube(P, r, k=6, up=(0, 1, 0)):
    """трубка с переменным радиусом по ломаной"""
    P = np.asarray(P, float); n = len(P); r = np.broadcast_to(r, (n,)); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9; a = np.cross(t, up); a /= np.linalg.norm(a, axis=1, keepdims=True) + 1e-9; b = np.cross(t, a); th = np.arange(k) / k * 2 * np.pi; V = (P[:, None] + r[:, None, None] * (a[:, None] * np.cos(th)[None, :, None] + b[:, None] * np.sin(th)[None, :, None])).reshape(-1, 3); T = []
    for i in range(n - 1):
        for j in range(k): q = (j + 1) % k; T += [(i * k + j, i * k + q, (i + 1) * k + q), (i * k + j, (i + 1) * k + q, (i + 1) * k + j)]
    return V, np.array(T, np.int32)
def sheet(ims, cols=8, z=4, bg=(58, 52, 72), path='/tmp/sheet.png'):
    h = max(i.shape[0] for i in ims); w = max(i.shape[1] for i in ims); n = len(ims); rows = (n + cols - 1) // cols; S = np.zeros((rows * h, cols * w, 3), np.uint8); S[:] = bg
    for k, im in enumerate(ims): y, x = (k // cols) * h, (k % cols) * w; a = im[..., 3:] / 255.; S[y:y + im.shape[0], x:x + im.shape[1]] = (S[y:y + im.shape[0], x:x + im.shape[1]] * (1 - a) + im[..., :3] * a).astype(np.uint8)
    S = cv2.resize(S, None, fx=z, fy=z, interpolation=cv2.INTER_NEAREST); cv2.imwrite(path, S[..., ::-1]); return S.shape
