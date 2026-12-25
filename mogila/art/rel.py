# Рельеф: векторные формы → высота по расстоянию до края → свет → палитровые пиксели. Для оружия, предметов, картинок
from spr import *
from spr import _down, _quant
def ext(name, s):
    RAMP[name] = np.array([hexc(x) for x in s.split()], np.uint8); 
    if name not in ID: ID[name] = len(IDS); IDS.append(name)
for n_, s_ in dict(jade='#06231f #0e4338 #1c7058 #3fa67d #86d9a6 #dcffe0', flame='#4a0a08 #9c1c0c #e2480f #ff8c1f #ffd052 #fffbd0', ice='#10204a #234a8c #3f82c8 #74bdea #b8eaf8 #ffffff', blood='#1c0208 #48060f #850d18 #c41a22 #f0403a #ff9a80', night='#04040a #0a0b16 #141730 #242a52 #3f4a86 #7b8cd0', gblue='#0c2a5a #1656a4 #2a94e0 #5accff #b0f0ff #ffffff', gred='#5a0610 #b0121c #f0342c #ff6e4c #ffb890 #fff2dc', ggold='#5a3206 #a8660c #f0a81c #ffd84e #fff2a4 #ffffff', gviol='#2a0c5a #5a1ea8 #9040f0 #c080ff #e8c4ff #ffffff', ggreen='#063a24 #0c7a44 #1cc06a #6cf09c #c8ffd0 #ffffff', paper='#4a3422 #7a5a3a #b08a5a #d8b884 #f0dcb0 #fdf5dc', wood='#1c0f0c #3a2017 #5e3826 #865638 #ae7c50 #d8ac78', stone='#15151f #2a2b38 #454757 #666a78 #8f9498 #bcc0bc', silkw='#3a3448 #6a6078 #9c90a0 #c8bcc0 #ece2da #ffffff', bronze='#1a120e #3a2718 #644628 #94703c #c4a058 #eed894', dirt='#120c12 #22161c #382428 #523636 #705048 #947060').items(): ext(n_, s_)
# ткани, металл и мех обликов
for n_, s_ in dict(silver='#20243a #434c6a #7280a2 #a8b5cf #dae3f0 #ffffff', frost='#14264c #2a4e86 #5a90c4 #98c8e8 #d4effb #ffffff', crim='#1e0410 #48081a #7c0f22 #b01c2a #dc3c36 #ff8a66', void='#030208 #08060f #120d1e #201633 #38265a #6a48a0', plate='#0a0a12 #1a1824 #302a3c #554a5e #8c7c90 #d8c8d4', foxo='#4a1808 #8c3010 #cc5a18 #f48a30 #ffbc62 #ffecb0', milk='#3a3048 #6a5e78 #a698ac #d6cad4 #f4ece8 #ffffff', jadec='#04241e #0a4a3c #14806a #30b894 #7ce4c0 #dcfff0', goldb='#3a1a08 #7a4410 #c0841c #f0b830 #ffe272 #fffbd0', scale='#2a1006 #64300c #a8661a #d89a2c #f8d060 #fff6c0', dusk='#0c0a16 #1a1830 #2c2a4e #46467a #7070ac #b0b4e0', bark='#150e0c #2c1e18 #4c362a #75563f #a5815c #d8b98a', steelr='#1a080c #3e1016 #74181e #ac2c28 #d85a40 #f8a878', fur='#4a5068 #7c84a0 #b0b8cc #dadfea #f6f8fc #ffffff', deepb='#060c26 #0c1a4a #163078 #2850a8 #5a88d8 #b0d0ff', grave='#050908 #0c1614 #182a26 #2b463f #4c7468 #92c0ac', gcyan='#0a4a6a #1088b0 #30c8e8 #80f0ff #d0ffff #ffffff', rose='#2a0a1c #5e1a3c #a83a68 #e06c94 #f8a8c0 #ffe0ea').items(): ext(n_, s_)
GLOWS = {ID[k] for k in ('gblue', 'gred', 'ggold', 'gviol', 'ggreen', 'eye')}
def bez(*P, n=14):
    """сглаженная ломаная: точки (x,z) или (x,z,'c') — угол"""
    Q = [np.array(p[:2], float) for p in P]; c = [len(p) > 2 for p in P]; o = [Q[0]]
    for i in range(len(Q) - 1):
        a, b = Q[i], Q[i + 1]; ta = (b - a) if (i == 0 or c[i]) else (Q[i + 1] - Q[i - 1]) / 2; tb = (b - a) if (i + 2 >= len(Q) or c[i + 1]) else (Q[i + 2] - Q[i]) / 2
        for t in np.linspace(0, 1, n)[1:]: o.append((2 * t ** 3 - 3 * t * t + 1) * a + (t ** 3 - 2 * t * t + t) * ta + (-2 * t ** 3 + 3 * t * t) * b + (t ** 3 - t * t) * tb)
    return np.array(o)
def strip(C, w):
    """полоса переменной ширины вдоль линии"""
    C = np.asarray(C, float); w = np.interp(np.linspace(0, 1, len(C)), np.linspace(0, 1, len(np.atleast_1d(w))), np.atleast_1d(w)) if np.ndim(w) else np.full(len(C), w); d = np.gradient(C, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; n = np.column_stack([-d[:, 1], d[:, 0]]) * w[:, None] / 2; return np.vstack([C + n, (C - n)[::-1]])
def circ(c, r, n=40, a0=0, a1=2 * np.pi): t = np.linspace(a0, a1, n); r = np.broadcast_to(r, (2,)); return np.column_stack([c[0] + np.cos(t) * r[0], c[1] + np.sin(t) * r[1]])
class Rel:
    def __init__(s): s.L = []
    def add(s, P, m, h=.02, prof='ridge', bev=None, z=0., pat=None, hole=None): s.L.append((np.asarray(P, float), m, h, prof, bev, z, pat, hole)); return s
    def draw(s, w, h, ppm, org, ang=0., ss=4, sy=1., key=(.42, -.62, .66), rim=(-.80, -.35, .12), outline=True, amb=.16, kd=.66, hem=.24, q=True, flip=1, olf=None):
        W, H = w * ss, h * ss; k = ppm * ss; HT = np.full((H, W), -9., np.float32); I = np.zeros((H, W), np.int32); N = np.zeros((H, W, 3), np.float32); N[..., 2] = 1; ca, sa = math.cos(ang), math.sin(ang); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); xx = (xx + .5) / ss - org[0]; yy = -((yy + .5) / ss - org[1]); U = (xx * ca + yy * sa) / ppm; Vv = (-xx * sa + yy * ca) / ppm / sy * flip
        for P, m, ht, prof, bev, z, pat, hole in s.L:
            def tr(P): X = P[:, 0] * ca - P[:, 1] * sy * flip * sa; Y = P[:, 0] * sa + P[:, 1] * sy * flip * ca; return np.round(np.column_stack([(X * ppm + org[0]) * ss, (org[1] - Y * ppm) * ss]) * 16 - 8).astype(np.int32)
            M = np.zeros((H, W), np.uint8); cv2.fillPoly(M, [tr(P)], 1, cv2.LINE_8, 4)
            for hh in (hole or []): cv2.fillPoly(M, [tr(hh)], 0, cv2.LINE_8, 4)
            ys, xs = np.nonzero(M)
            if not len(ys): continue
            y0, y1, x0, x1 = max(ys.min() - 2, 0), min(ys.max() + 3, H), max(xs.min() - 2, 0), min(xs.max() + 3, W); mm = M[y0:y1, x0:x1]; pad = cv2.copyMakeBorder(mm, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0); d = cv2.distanceTransform(pad, cv2.DIST_L2, 5)[1:-1, 1:-1] / k; b = bev if bev else max(d.max(), 1e-6)
            if prof == 'ridge': f = np.minimum(d / b, 1) * ht
            elif prof == 'round': t = np.clip(d / b, 0, 1); f = np.sqrt(np.maximum(1 - (1 - t) ** 2, 0)) * ht
            elif prof == 'flat': f = np.where(d > 0, ht, 0) * 1.
            elif prof == 'cyl': v0, v1 = P[:, 1].min(), P[:, 1].max(); f = np.sqrt(np.maximum(1 - ((Vv[y0:y1, x0:x1] - (v0 + v1) / 2) / ((v1 - v0) / 2)) ** 2, 0)) * ht   # валик: высота только поперёк, стыки без швов
            else: t = np.clip(d / b, 0, 1); f = (t * t * (3 - 2 * t)) * ht
            f = cv2.GaussianBlur(f.astype(np.float32), (0, 0), .8 * ss / 4) if prof not in ('flat', 'cyl') else f.astype(np.float32); gx = cv2.Sobel(f, cv2.CV_32F, 1, 0, ksize=3) / 8 * k; gy = cv2.Sobel(f, cv2.CV_32F, 0, 1, ksize=3) / 8 * k; n = np.dstack([-gx, -gy, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True); tz = f + z; u = (mm > 0) & (tz >= HT[y0:y1, x0:x1] - 1e-6); HT[y0:y1, x0:x1][u] = tz[u]; N[y0:y1, x0:x1][u] = n[u]; idm = np.full(mm.shape, ID[m], np.int32)
            if pat: r = pat(U[y0:y1, x0:x1], Vv[y0:y1, x0:x1], d, idm); idm = r if r is not None else idm
            I[y0:y1, x0:x1][u] = idm[u]
        l = nz(np.array(key, float)).astype(np.float32); L = np.clip(N @ l, 0, 1); hz = np.where(I > 0, HT, 0); sh = np.ones((H, W), np.float32)
        for j in range(1, 7): st = j * .008 * k; M_ = np.float32([[1, 0, -l[0] * st], [0, 1, -l[1] * st]]); q_ = cv2.warpAffine(hz, M_, (W, H)); sh -= np.clip((q_ - hz - .008 * j * 1.2) / .012, 0, 1) * .16
        up = .5 - .5 * N[..., 1]; S = (amb + kd * L * np.clip(sh, .3, 1) + hem * up); r = nz(np.array(rim, float)).astype(np.float32); rm = np.clip(N @ r, 0, 1) * np.clip(1.15 - N[..., 2] * 1.1, 0, 1); hv = nz(l + np.array([0, 0, 1.])).astype(np.float32); gl = np.clip(N @ hv, 0, 1); g = np.zeros_like(gl)
        for m_, p_, a_ in (('gold', 12, .55), ('steel', 14, .5), ('bronze', 10, .4), ('ice', 12, .5), ('jade', 14, .5), ('night', 10, .4), ('blood', 10, .3), ('bone', 8, .2)): u = I == ID[m_]; g[u] = gl[u] ** p_ * a_
        for m_ in GLOWS: u = I == m_; S[u] = np.clip(.40 + .42 * S[u], 0, 1)
        if not q: return I, S, N, HT
        W8 = WGT.copy()
        for m_ in GLOWS: W8[m_] = 1.6
        oi, a = _down(I, S.astype(np.float32), rm.astype(np.float32), g.astype(np.float32), (-hz * k).astype(np.float32), ss, W8, 256); qi, ln = _quant(oi, a, 6, 1e9, .35); out = np.zeros((h, w, 4), np.uint8); LUT = np.zeros((256, 6, 3), np.uint8)
        for n_, i_ in ID.items():
            if n_ != '-': LUT[i_] = RAMP[n_]
        m = oi > 0; out[m, :3] = LUT[oi[m], qi[m]]; out[m, 3] = 255; s.oi = oi
        if outline:
            q_ = out.copy() if olf else None; outl(out, oi, LUT)
            if olf: Y_, X_ = np.mgrid[0:h, 0:w].astype(np.float32); X_ = X_ + .5 - org[0]; Y_ = -(Y_ + .5 - org[1]); no_ = ~olf((X_ * ca + Y_ * sa) / ppm, (-X_ * sa + Y_ * ca) / ppm / sy * flip) & (q_[..., 3] == 0); out[no_] = 0
        return out
def outl(out, oi, LUT, k=.5):
    h, w = oi.shape; nb4 = np.zeros((h, w), np.int32)
    for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        t = np.zeros_like(oi); t[max(dy, 0):h + min(dy, 0), max(dx, 0):w + min(dx, 0)] = oi[max(-dy, 0):h + min(-dy, 0), max(-dx, 0):w + min(-dx, 0)]; nb4 = np.where((nb4 == 0) & (t > 0), t, nb4)
    e = (oi == 0) & (nb4 > 0); out[e, :3] = (LUT[nb4[e], 0] * k).astype(np.uint8); out[e, 3] = 255
def glow(im, col, r=5, a=.8, ids=None, oi=None, lv=4):
    """ступенчатое пиксельное свечение вокруг ярких частей"""
    h, w = im.shape[:2]; src = np.isin(oi, list(ids)) if ids else im[..., 3] > 0; d = cv2.distanceTransform((~src).astype(np.uint8), cv2.DIST_L2, 5); out = im.copy(); B = BAY[np.arange(h)[:, None] % 4, np.arange(w)[None] % 4]
    v = np.clip(1 - d / r, 0, 1); q = np.floor(v * lv + B) / lv; m = (im[..., 3] == 0) & (q > 0); out[m, :3] = col; out[m, 3] = (q[m] * 255 * a).astype(np.uint8); return out
BAY = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) + .5) / 16
