# Эффекты: удары, искры, пыль, кольца, снаряды. Уровни 0..4 красятся палитрами стихий
from env import *; from pack import *
EL = dict(steel='#2a3a6a #5a7ab8 #a8c8f0 #f0f8ff #ffffff', blood='#3a0410 #a01020 #f03038 #ff9080 #fff0e8', flame='#5a1004 #d04010 #ff8c1c #ffd860 #fffce0', ice='#0c2a5a #2a78c8 #6cc8f8 #c8f4ff #ffffff', dark='#1c0840 #5a20b0 #a058ff #dcb0ff #ffffff', gold='#5a3004 #c07810 #ffc02c #fff090 #ffffff', jade='#04301c #108a50 #40d890 #b0ffd0 #ffffff')
def lev(v, d=.9): h, w = v.shape; q = np.clip(np.floor(v * 5 + (bay(h, w) - .5) * d), 0, 5).astype(int); return q  # 0 пусто, 1..5 уровни
def col(q, el): P = pal(EL[el]); o = np.zeros((*q.shape, 4), np.uint8); m = q > 0; o[m, :3] = P[q[m] - 1]; o[m, 3] = 255; return o
def arc(w, h, c, R, th, a0, a1, p0, p1, ell=1., rot=0., cut=0., sd=0, sharp=1.):
    """серп: от угла a0 к a1 (градусы), показан участок p0..p1 доли пути, cut — разрушение"""
    y, x = np.mgrid[0:h, 0:w].astype(float); dx, dy = x - c[0], -(y - c[1]); r_ = math.radians(rot); X = dx * math.cos(r_) + dy * math.sin(r_); Y = (-dx * math.sin(r_) + dy * math.cos(r_)) / ell; r = np.hypot(X, Y); a = np.degrees(np.arctan2(Y, X)); s = 1 if a1 > a0 else -1; t = ((a - a0) * s) % 360 / abs(a1 - a0); t = np.where(t > 360 / abs(a1 - a0) * .92, t - 360 / abs(a1 - a0), t); u = (t - p0) / (p1 - p0); tk = th * np.clip(np.sin(np.clip(u, 0, 1) ** 1.5 * np.pi * .93 + .06), 0, 1) ** .8; e = (R - r) / np.maximum(tk, .1); v = np.where((u > 0) & (u < 1) & (e > 0) & (e < 1), np.minimum(1, (1 - e) ** (.62 * sharp) * (.5 + .85 * u)), 0)
    if cut: n = fbm(w, h, 9, 26, sd, 3); st = np.sin(r * 1.35 + n * 9) * .5 + .5; v = np.where(st > cut * 1.05 - .05 * u, v * (1.15 - cut * .7), 0)
    return v
def streak(w, h, c, L, th, ang=0, p=1., cut=0., sd=0):
    y, x = np.mgrid[0:h, 0:w].astype(float); r = math.radians(ang); dx, dy = x - c[0], -(y - c[1]); X = dx * math.cos(r) + dy * math.sin(r); Y = -dx * math.sin(r) + dy * math.cos(r); t = X / L; tt = np.clip(t, 0, 1); k = th * np.where(tt < .74, (tt / .74) ** .75, ((1 - tt) / .26) ** .6); v = np.where((t > 1 - p) & (t < 1), np.clip(1 - np.abs(Y) / np.maximum(k, .01), 0, 1) ** .5 * (.6 + .8 * t), 0)
    if cut: n = fbm(w, h, 20, 14, sd, 3); v = np.where(n > .3 + cut * .35, v * (1 - cut * .35), 0)
    return v
AN = (104, 166); SZ = (250, 206)   # якорь — ступни героя
def sweep(cy, R, th, a0, a1, cx=6, ell=1., rot=0.): return [arc(*SZ, (AN[0] + cx, AN[1] - cy), R, th, a0, a1, p0, p1, ell, rot, cut, 3 + i) for i, (p0, p1, cut) in enumerate(((0, .55, 0), (.05, 1.0, 0), (.22, 1.0, .45), (.42, 1.0, .72)))]
def thrust(cy, L, th, ang=0, cx=14): return [streak(*SZ, (AN[0] + cx, AN[1] - cy), L * k, th * q, ang, p, cut, 5 + i) for i, (k, q, p, cut) in enumerate(((.7, .8, 1, 0), (1., 1., 1, 0), (1.08, .7, .75, .5), (1.12, .45, .5, .8)))]
SL = dict(sw1=sweep(52, 66, 24, 128, -62), sw2=sweep(50, 66, 24, -100, 122), sw3=thrust(60, 98, 9), sw4=sweep(46, 76, 34, 138, -52), hv1=sweep(48, 94, 40, 150, -44), hv2=sweep(48, 94, 38, -150, 118), hv3=[arc(*SZ, (AN[0], AN[1] - 46), 92, 60, 200, -160, p0, p1, .30, 0, c, 7) for p0, p1, c in ((0, .5, 0), (.2, .95, 0), (.45, 1, .4), (.6, 1, .7))],
 sp1=thrust(56, 132, 9), sp2=thrust(62, 134, 9, 12), sp3=sweep(50, 104, 26, -118, 112), sp4=sweep(44, 108, 34, 140, -40), du1=sweep(52, 56, 20, 128, -80), du2=[np.maximum(a, b * .9) for a, b in zip(sweep(50, 58, 18, 100, -70, 10), sweep(46, 48, 14, 70, -100, 2))], du3=[np.maximum(a, b) for a, b in zip(sweep(50, 66, 20, 20, 118), sweep(50, 66, 20, -4, -104))], du4=[arc(*SZ, (AN[0], AN[1] - 46), 62, 40, 200, -160, p0, p1, .34, 0, c, 9) for p0, p1, c in ((0, .5, 0), (.2, .95, 0), (.45, 1, .4), (.6, 1, .7))], air=sweep(54, 68, 26, 118, -78), plu=[np.maximum(streak(*SZ, (AN[0] + 9, AN[1] - 60), 74, 12, -90, p, c, 3), 0) for p, c in ((1, 0), (1, 0), (.8, .5), (.5, .8))])
def burst(n, s, R0, R1, th, sd=0, jag=.35, f=6):
    """звезда удара"""
    rg = np.random.RandomState(sd); A = rg.uniform(0, 6.28, n); L = rg.uniform(1 - jag, 1, n); y, x = np.mgrid[0:s, 0:s] - s / 2 + .5; o = []
    for i in range(f):
        t = i / (f - 1); v = np.zeros((s, s)); a_ = R0 + (R1 - R0) * (1 - (1 - t) ** 2); b_ = R1 * .75 * t ** 1.5
        for a, l in zip(A, L): X = x * math.cos(a) + y * math.sin(a); Y = -x * math.sin(a) + y * math.cos(a); k = th * (1 - t) * np.clip(1 - X / (a_ * l), 0, 1) ** .6; v = np.maximum(v, np.where((X > b_ * l) & (X < a_ * l), np.clip(1.25 - np.abs(Y) / np.maximum(k, .05), 0, 1), 0))
        if t < .5: v = np.maximum(v, np.clip(1.3 - np.hypot(x, y) / (R0 * (1.1 - t)), 0, 1))
        o.append(v)
    return o
def ring(s, R0, R1, th, ell=1., f=6, sd=0):
    y, x = np.mgrid[0:s, 0:s] - s / 2 + .5; r = np.hypot(x, y / ell); n = fbm(s, s, 9, 9, sd, 3); o = []
    for i in range(f): t = i / (f - 1); R = R0 + (R1 - R0) * (1 - (1 - t) ** 2.2); w = th * (1 - t * .8); v = np.clip(1 - np.abs(r - R) / w, 0, 1) ** .6 * (1.1 - t * .6); o.append(np.where(n > t * .55, v, 0))
    return o
def puff(s, f=6, sd=0, R=.42, up=.18):
    rg = np.random.RandomState(sd); B = [(rg.uniform(-.5, .5), rg.uniform(-.2, .3), rg.uniform(.5, 1)) for _ in range(9)]; y, x = np.mgrid[0:s, 0:s] - s / 2 + .5; o = []; n = fbm(s, s, 8, 8, sd, 3)
    for i in range(f):
        t = i / (f - 1); v = np.zeros((s, s))
        for a, b, c in B: r = s * R * .42 * c * (.55 + t * .7); d = np.hypot(x - a * s * R * (.6 + t * 1.3), y - b * s * R + t * up * s); v = np.maximum(v, np.clip(1 - d / r, 0, 1) ** .5 * (.8 - .1 * (y - b * s * R) / r))
        o.append(np.where(n > t * .62 + .05, v * (1 - t * .25), 0))
    return o
def boom(s, f=8, sd=0):
    y, x = np.mgrid[0:s, 0:s] - s / 2 + .5; o = []; n = fbm(s, s, 6, 6, sd, 5, .6); r = np.hypot(x, y) / (s / 2)
    for i in range(f): t = i / (f - 1); R = .25 + .72 * (1 - (1 - t) ** 3); v = np.clip((R - r) * 3.2 + (n - .5) * 1.6, 0, 1) * np.clip(1.25 - t * .4, 0, 1); v = np.where(r < R * t ** 2 * 1.05 - (n - .5) * .8 * t, 0, v); o.append(np.where(n > t ** 2 * .75, v, 0))
    return o
def crescent(f=4): return [np.maximum(arc(64, 90, (4, 45), 44 + i % 2, 26, 78, -78, 0, 1, 1., 0, 0), arc(64, 90, (-6, 45), 44, 18, 60, -60, 0, 1, 1., 0, .5, i) * .7) for i in range(f)]
def orb(s=26, f=4, sd=0): y, x = np.mgrid[0:s, 0:s] - s / 2 + .5; return [np.clip(1.25 - np.hypot(x, y) / (s * .36) + (np.roll(fbm(s, s, 5, 5, sd, 3), i * 5, 0) - .5) * .9, 0, 1) for i in range(f)]
def pillar(w=60, h=200, f=8, sd=0):
    y, x = np.mgrid[0:h, 0:w].astype(float); x -= w / 2 - .5; o = []
    for i in range(f): t = i / (f - 1); n = np.roll(fbm(w, h, 6, 16, sd, 4), -i * 14, 0); k = w * .40 * (np.sin(min(1, t * 1.9 + .15) * np.pi / 2) if t < .45 else 1 - (t - .45) / .62); v = np.clip(1.15 - np.abs(x) / np.maximum(k, .5) + (n - .5) * .9, 0, 1); hh = h * min(1, t * 4 + .25); o.append(np.where(h - y < hh * (1 + (n - .5) * .25), np.where(n > max(0, t - .5) * 1.1, v, 0), 0))
    return o
GEN = dict(hit=(burst(9, 64, 9, 30, 3.4, 3), 35), hit2=(burst(14, 110, 14, 54, 5, 5), 38), ring=(ring(150, 12, 72, 9), 40), gring=(ring(190, 12, 92, 10, .24), 42), boom=(boom(130, 8, 4), 50), orb=(orb(), 70), wave=(crescent(), 60), pil=(pillar(), 55), spark=([np.where(np.hypot(*(np.mgrid[0:7, 0:7] - 3.)) <= r, v, 0) for r, v in ((2.2, 1), (1.5, .9), (1, .7), (.5, .5))], 60))
DG_ = {'0': '01110 11011 11011 11011 11011 11011 01110', '1': '00110 01110 11110 00110 00110 00110 11111', '2': '11110 00011 00011 01110 11000 11000 11111', '3': '11110 00011 00011 01110 00011 00011 11110', '4': '11011 11011 11011 11111 00011 00011 00011', '5': '11111 11000 11110 00011 00011 11011 01110', '6': '01110 11000 11110 11011 11011 11011 01110', '7': '11111 00011 00110 00110 01100 01100 01100', '8': '01110 11011 11011 01110 11011 11011 01110', '9': '01110 11011 11011 01111 00011 00011 01110', '+': '000 000 010 111 010 000 000', '-': '000 000 000 111 000 000 000', '.': '00 00 00 00 00 11 11', ',': '00 00 00 00 00 11 01', 'K': '11011 11011 11110 11100 11110 11011 11011', 'M': '1000001 1100011 1110111 1101011 1100011 1100011 1100011', '%': '11001 11010 00010 00100 01000 01011 10011', '!': '11 11 11 11 11 00 11', '?': '11110 00011 00011 00110 00110 00000 00110'}
def digits():
    o = {}
    for ch, s_ in DG_.items():
        b = np.array([[int(c) for c in r] for r in s_.split()]); h, w = b.shape; P_ = np.zeros((h + 2, w + 2), int); P_[1:-1, 1:-1] = b; im = np.zeros((h + 2, w + 2, 4), np.uint8); d = cv2.dilate(P_.astype(np.uint8), np.ones((3, 3), np.uint8)); im[d > 0] = (14, 8, 18, 255); im[P_ > 0] = (255, 255, 255, 255); o['d_' + ch] = dict(f=[im], anchor=(0, 0))
    return o
if __name__ == '__main__':
    for el in EL:
        A = {k: dict(f=[col(lev(v, .5), el) for v in f], d=[34, 40, 46, 60], anchor=AN) for k, f in SL.items()}
        for k, (f, d) in GEN.items(): h, w = f[0].shape; A[k] = dict(f=[col(lev(v, .8), el) for v in f], d=[d] * len(f), anchor=(w // 2, h // 2 if k not in ('pil',) else h - 2), loop=k in ('orb', 'wave'))
        atlas('fx_' + el, A, AN, 1024)
    D = dict(dust='#3a2c34 #5a4650 #7c666c #a08c8c #c4b4ac', snowd='#6a8cb0 #94b4d2 #bcd4e8 #dceaf6 #ffffff', leafd='#0f3029 #1c5036 #357842 #68a84e #b0d878', blood_='#12040a #300812 #5a0c18 #8c1420 #c42430', soul='#0c1c4a #1c4aa0 #3c90f0 #90d8ff #ffffff')
    EL.update(D); A = {}
    for k in D: A['p_' + k] = dict(f=[col(lev(v, .6), k) for v in puff(46, 6, 2)], d=[55] * 6, anchor=(23, 30)); A['s_' + k] = dict(f=[col(lev(v, .4), k) for v in burst(11, 56, 7, 26, 3., 8, .6)], d=[45] * 6, anchor=(28, 28))
    A.update(digits()); atlas('fx', A, AN, 512); print(sheet([col(lev(SL[k][i], .5), e) for k, e in (('sw1', 'blood'), ('hv1', 'ice'), ('sp1', 'flame'), ('du3', 'dark')) for i in range(4)], 8, 1))
