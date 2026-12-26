# Музыка заново: сочинённые мелодии (цифровая запись цзяньпу), строящие струны, живые голоса сяо, ди, эрху, рога и хор.
# Мелодии и сборка: tunes.py. python3 mus.py проверяет строй струн
import numpy as np, json, subprocess, os, re, sys, wave
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
SR = 44100; OUT = '/home/claude/blade/web/s'; TAU = 2 * np.pi
mt = lambda m: 440 * 2 ** ((np.asarray(m, float) - 69) / 12)
def flt(x, f, kind, o=2): return sosfilt(butter(o, np.clip(np.asarray(f, float) / (SR / 2), 1e-4, .98), kind, output='sos'), x)
lp = lambda x, f, o=2: flt(x, f, 'low', o); hp = lambda x, f, o=2: flt(x, f, 'high', o); bp = lambda x, a, b, o=1: flt(x, [a, b], 'band', o)
_c = {}
def memo(fn):
    def g(*a):
        k = (fn.__name__,) + a
        if k not in _c: _c[k] = fn(*a)
        return _c[k]
    return g
# ── щипковые: струна Карплуса с точным строем, корпус, ноготь ──
KIND = dict(zheng=dict(br=.62, t60=(4.2, 1.7), pos=.13, body=((118, .5), (236, .7), (430, .5), (820, .35)), nail=.05, d=3.6), pipa=dict(br=.85, t60=(1.5, .75), pos=.09, body=((210, .4), (460, .8), (980, .6), (2100, .3)), nail=.11, d=1.6),
            bass=dict(br=.20, t60=(4.5, 2.6), pos=.22, body=((82, .9), (165, .5)), nail=.02, d=3.8), harp=dict(br=.42, t60=(4.8, 2.4), pos=.30, body=((150, .4), (320, .4)), nail=.02, d=4.2))
@memo
def pluck(m, kind, v=0):
    K = KIND[kind]; f = float(mt(m)); s = .5 - .34 * K['br']; P = SR / f - s; L = max(8, int(P)); f0 = SR / (L + s); n = int(K['d'] * SR * 1.02); r = np.random.RandomState(int(m * 17) + v * 101 + 7); e = r.uniform(-1, 1, L); e = lp(np.tile(e, 3), min(1200 + 9000 * K['br'], 7 * f + 1800), 1)[L:2 * L]; e -= np.roll(e, max(1, int(L * K['pos']))); e /= np.abs(e).max() + 1e-9
    T = np.interp(m, [36, 88], K['t60']); g = 10 ** (-3 / (T * f0)); b = np.zeros(n); b[:L] = e; a = np.zeros(L + 2); a[0] = 1; a[L] = -g * (1 - s); a[L + 1] = -g * s; y = lfilter([1.], a, b); y = np.interp(np.arange(int(K['d'] * SR)) * (f / f0), np.arange(n), y); y = y - y.mean()
    z = y.copy()
    for fc, q in K['body']: z += bp(y, fc * .8, fc * 1.25) * q
    k = int(.006 * SR); z[:k] += hp(r.uniform(-1, 1, k), 1800) * np.linspace(1, 0, k) * K['nail'] * 6; z *= np.minimum(1, np.arange(len(z)) / (SR * .0012)); q = int(.25 * SR); z[-q:] *= np.linspace(1, 0, q); return z / (np.abs(z).max() + 1e-9)
def bend(y, pts):
    """подтяжка струны: pts = (секунды, полутоны)"""
    k = np.cumsum(2 ** (np.interp(np.arange(len(y)) / SR, *pts) / 12)); return np.interp(k, np.arange(len(y)), y, right=0)
# ── поющие: одна непрерывная фаза на всю партию, скольжения, вибрато, дыхание ──
FORM = dict(erhu=([90, 280, 440, 640, 900, 1300, 1900, 2700, 3600, 5200, 9000], [.4, .9, 1.35, .75, 1.1, .85, .42, .60, .30, .10, .01]), horn=([60, 200, 400, 700, 1100, 1700, 2600, 4000], [.7, 1.1, 1.0, .65, .35, .14, .04, .0]), choir=([80, 250, 500, 730, 900, 1090, 1500, 2000, 2440, 3000, 4500], [.5, .7, .8, 1.25, .9, 1.0, .35, .22, .45, .20, .02]))
def sing(notes, n, kind, seed=1):
    r = np.random.RandomState(seed); P = np.full(n, 69.); A = np.zeros(n); V = np.zeros(n); C = np.zeros(n); er = kind in ('erhu', 'horn'); att, rel, gl, dep = dict(xiao=(.075, .16, .030, .20), dizi=(.035, .08, .022, .20), erhu=(.085, .15, .052, .30), horn=(.07, .20, .035, .10))[kind]; pe = -9; pm = None; last = 0
    for j, (t, d, m, o) in enumerate(notes):
        nx = notes[j + 1][0] if j + 1 < len(notes) else 1e9; tie = nx - (t + d) < .04; d_ = max(.05, d if tie else d - min(.06, d * .12)); i0 = int(t * SR); i1 = min(n, int((t + d_) * SR)); x = np.arange(i1 - i0) / SR
        if i1 <= i0: continue
        leg = pm is not None and t - pe < .04 and pm != m; s0 = pm if leg else m - (.9 if er else .35); p = m + (s0 - m) * np.exp(-x / gl)
        if '/' in o: p -= 2.0 * np.exp(-x / (gl * 1.7))
        if '\\' in o: p += 2.0 * np.exp(-x / (gl * 1.7))
        if '^' in o: p += 2.2 / (1 + np.exp((x - .085) / .011))
        P[last:i0] = P[last - 1] if last else m; P[i0:i1] = p; last = i1; a = np.minimum(1, (x + (.5 * att if leg else 0)) / att) * (.80 + .20 * np.sin(np.pi * np.clip(x / d_, 0, 1) ** .8)); a *= 1 if tie else np.minimum(1, (d_ - x) / min(rel, d_ * .5)); A[i0:i1] = a * (.93 + .07 * r.rand()); V[i0:i1] = dep * (1.7 if '~' in o else 1) * np.clip((x - .22) / .4, 0, 1); C[i0:i1] = np.exp(-x / .03) * (.35 if leg else 1); pe = t + d; pm = m
    P[last:] = P[last - 1]; k = int(.008 * SR); A = np.convolve(A, np.ones(k) / k, 'same'); q = np.interp(np.arange(n), np.arange(0, n + 4000, 4000), r.normal(0, 1, len(np.arange(0, n + 4000, 4000)))); vp = np.cumsum(TAU * (5.15 + .35 * q) / SR); f = mt(P + V * np.sin(vp) + .035 * np.roll(q, 9000)); ph = TAU * np.cumsum(f) / SR; y = np.zeros(n); on = A > 1e-4; nz = r.uniform(-1, 1, n)
    if er:
        F, G = FORM[kind]
        for h in range(1, 19 if kind == 'erhu' else 14):
            g = np.interp(f * h, F, G);
            if g[on].max() < .004: break
            y += np.sin(h * ph + h * h * .7) * g / h ** (.75 if kind == 'erhu' else .9) * A ** (1 + .10 * h)
        y += bp(nz, 1400, 5200) * A * (.030 if kind == 'erhu' else .008) * (1 + .5 * np.sin(ph))
    else:
        H = (1, .20, .13, .035, .018) if kind == 'xiao' else (1, .52, .44, .20, .17, .08, .06, .03)
        for h, g in enumerate(H, 1): y += np.sin(h * ph + h) * g * A ** (1 + .30 * (h - 1))
        y *= 1 + .35 * V * np.sin(vp + 1.); b = .16 if kind == 'xiao' else .07; y += lp(nz, 700) * 3 * np.sin(ph) * A * b + bp(nz, 1800, 6500) * (A * .012 + C * A * .11)
    return y / (np.sqrt((y[on] ** 2).mean()) + 1e-9) * .30
def pad(ms, d, kind='choir', seed=0):
    """хор или низкие смычки: каждый голос из трёх, медленно дышит"""
    n = int(d * SR); t = np.arange(n) / SR; y = np.zeros(n); r = np.random.RandomState(seed + int(sum(ms) * 7)); F, G = FORM['choir'] if kind == 'choir' else ([40, 90, 200, 400, 800, 1600], [.8, 1.1, 1, .45, .12, .0])
    for m in ms:
        for c in (-.055, .0, .06):
            f = float(mt(m + c)); w = 1 + .22 * np.sin(TAU * r.uniform(.10, .28) * t + r.uniform(0, 6)); vb = .07 * np.sin(TAU * r.uniform(4.6, 5.4) * t + r.uniform(0, 6)); ph = TAU * np.cumsum(f * 2 ** (vb / 12)) / SR + r.uniform(0, 6)
            for h in range(1, 13):
                if f * h > F[-1]: break
                y += np.sin(h * ph + r.uniform(0, 6)) * np.interp(f * h, F, G) / h ** .85 * w
    a = np.minimum(1, t / (d * .28)) * np.minimum(1, (d - t) / (d * .30)); return y / len(ms) / 3 * np.sin(np.clip(a, 0, 1) * np.pi / 2) * .5
# ── ударные ──
@memo
def drum(k, v=0):
    r = np.random.RandomState(v + 5); T = lambda d: np.arange(int(d * SR)) / SR
    if k in 'XxoO':
        f, d = dict(X=(52, 1.3), x=(86, .7), o=(128, .45), O=(41, 1.9))[k]; t = T(d); y = sum(g * np.sin(TAU * np.cumsum(f * q * (1 + .9 * np.exp(-t * 42))) / SR + v) * np.exp(-t * (3.6 + 2.6 * i) / d) for i, (q, g) in enumerate(((1, 1), (1.59, .42), (2.14, .26), (2.92, .13)))); y += lp(r.uniform(-1, 1, len(t)), 2200) * np.exp(-t * 90) * .75
    elif k == 't': t = T(.12); y = np.sin(TAU * 760 * t) * np.exp(-t * 60) + .45 * np.sin(TAU * 1830 * t) * np.exp(-t * 95)
    elif k == 'u': t = T(.14); y = np.sin(TAU * 540 * t) * np.exp(-t * 48) + .4 * np.sin(TAU * 1290 * t) * np.exp(-t * 80)
    elif k == 's': t = T(.09); y = hp(r.uniform(-1, 1, len(t)), 5200) * np.minimum(1, t / .012) * np.exp(-t * 46) * .8
    elif k == 'c': t = T(1.3); y = sum(r.uniform(.4, 1) * np.sin(TAU * 2350 * q * t + q * 9) * np.exp(-t * (3.4 + q)) for q in (1, 1.34, 1.81, 2.36, 2.95)) * .4
    elif k == 'g': t = T(7.5); y = sum(g * np.sin(TAU * 66 * q * t * (1 + .002 * np.exp(-t)) + q) * np.exp(-t * (.42 + .22 * i)) * np.minimum(1, t / (.012 + .05 * i)) for i, (q, g) in enumerate(((1, 1), (1.52, .8), (2.03, .65), (2.71, .5), (3.44, .42), (4.27, .34), (5.61, .25), (7.2, .16))))
    elif k == 'a': t = T(.9); y = sum(g * np.sin(TAU * q * t) * np.exp(-t * e) for q, g, e in ((1340, 1, 9), (2710, .55, 13), (4105, .30, 19), (610, .5, 26))) + hp(r.uniform(-1, 1, len(t)), 3000) * np.exp(-t * 160) * .5
    elif k == 'h': t = T(.55); y = np.sin(TAU * np.cumsum(46 * (1 + .5 * np.exp(-t * 26))) / SR) * np.exp(-t * 9)
    q = min(len(y), 900); y[-q:] *= np.linspace(1, 0, q); return y / (np.abs(y).max() + 1e-9)
@memo
def bell(m, d=4.5): f = float(mt(m)); t = np.arange(int(d * SR)) / SR; y = sum(g * np.sin(TAU * f * q * t + q) * np.exp(-t * e) for q, g, e in ((1, 1, 1.1), (2.0, .55, 1.6), (2.99, .30, 2.4), (4.21, .20, 3.6), (5.43, .10, 5.2), (.5, .25, .9))) * np.minimum(1, t / .002); y[-4000:] *= np.linspace(1, 0, 4000); return y / np.abs(y).max()
def hall(x, d, w, dark=4600):
    n = int(d * SR); r = np.random.RandomState(3); o = []
    for c in range(2):
        t = np.arange(n) / SR; ir = r.normal(0, 1, n) * np.exp(-t * 6.4 / d); ir = lp(ir, dark, 1) * .7 + lp(ir, dark * .35, 1) * np.minimum(1, t * 3) * .7; ir[:int(.018 * SR)] = 0
        for q in range(7): ir[int((.011 + .009 * q + .004 * r.rand()) * SR)] += (.9 - .1 * q) * (1 if r.rand() < .5 else -1) * 9
        ir /= np.sqrt((ir ** 2).sum()); o.append(fftconvolve(x[:, c], ir)[:len(x)] * w + x[:, c])
    return np.column_stack(o)
# ── запись нот: 6, 1 3' ; _ пополам, . с половиной, - ещё доля; ~ / \ ^ * украшения; | такт (проверяется) ──
TK = re.compile(r"([b#]?)([0-7])([',]*)([_.\-]*)([~/\\^*]*)$"); MAJ = (0, 2, 4, 5, 7, 9, 11)
def jp(s, key, beats=4, at=0.):
    o = []; b = at
    for i, bar in enumerate(q for q in s.split('|') if q.strip()):
        b0 = b
        for tk in bar.split():
            g = TK.match(tk); assert g, tk; ac, dg, oc, du, orn = g.groups(); d = 1. * .5 ** du.count('_') * (1.5 if '.' in du else 1) + du.count('-'); (dg != '0') and o.append((b, d, key + MAJ[int(dg) - 1] + 12 * (oc.count("'") - oc.count(',')) + (ac == '#') - (ac == 'b'), orn)); b += d
        assert abs(b - b0 - beats) < 1e-6, (i, bar, b - b0)
    return o
class Piece:
    def __init__(s, name, bpm, key, bars, beats=4, seed=1): s.name = name; s.bt = 60 / bpm; s.key = key; s.beats = beats; s.T = bars * beats * s.bt; s.n = int((s.T + 9) * SR); s.L = np.zeros((s.n, 2)); s.D = np.zeros((s.n, 2)); s.r = np.random.RandomState(seed); s.bars = bars
    def put(s, y, t, g, pan=0., B=None):
        B = s.L if B is None else B; i = int(max(0, t) * SR); m = min(len(y), s.n - i)
        if m > 0: B[i:i + m, 0] += y[:m] * g * min(1, 1 - pan); B[i:i + m, 1] += y[:m] * g * min(1, 1 + pan)
    def voice(s, kind, txt, bar, g, pan=0., oct=0, sd=1):
        N = [(max(0, (b * s.bt) + s.r.uniform(-.008, .012)), d * s.bt, m, o) for b, d, m, o in jp(txt, s.key + 12 * oct, s.beats, bar * s.beats)]; s.put(sing(N, s.n, kind, sd), 0, g, pan)
    def pl(s, kind, m, t, g, pan=0., orn=''):
        y = pluck(m, kind, int(s.r.randint(0, 3)))
        if '/' in orn: y = bend(y, ([0, .05, .19], [-2, -2, 0]))
        if '~' in orn: q = np.arange(len(y)) / SR; y = np.interp(np.arange(len(y)) + np.sin(TAU * 5.3 * q) * np.clip(q - .30, 0, 1) * .30 * SR / 1000, np.arange(len(y)), y)
        s.put(y, t + s.r.uniform(-.004, .006), g * s.r.uniform(.86, 1.06), pan)
    def tune(s, kind, txt, bar, g, pan=0., oct=0):
        """мелодия щипками; * дробь"""
        for b, d, m, o in jp(txt, s.key + 12 * oct, s.beats, bar * s.beats):
            if '*' in o: k = max(2, int(d * s.bt * 12.5)); [s.pl(kind, m, b * s.bt + i * d * s.bt / k, g * (.45 + .45 * np.sin(np.pi * (i + .6) / k)), pan) for i in range(k)]
            else: s.pl(kind, m, b * s.bt, g * 1.35, pan, o)
    def arp(s, kind, ch, pat, bars, g, pan=.22, step=.5, oct=0, swing=0., prob=1.):
        """перебор: ch строка ступеней на такт (снизу вверх), pat номера нот, x пауза"""
        for b in bars:
            C = ch[(b - bars[0]) % len(ch)].split(); M = [jp(q + '-' * 0, s.key + 12 * oct, 1)[0][2] for q in C]; Q = (pat[b % len(pat)] if isinstance(pat, (list, tuple)) else pat).split()
            for i, q in enumerate(Q):
                if q == 'x' or s.r.rand() > prob: continue
                for w in q.split('+'): s.pl(kind, M[int(w) % len(M)] + 12 * (int(w) // len(M)), (b * s.beats + i * step + (swing if i % 2 else 0)) * s.bt, g * 1.55 * (1.12 if i == 0 else .80 + .12 * (i % 4 == 0)), pan * (-1) ** i)
    def pads(s, ch, bars, g, kind='choir', oct=0, over=1.35, each=1):
        for b in range(bars[0], bars[-1] + 1, each): M = [jp(q, s.key + 12 * oct, 1)[0][2] for q in ch[((b - bars[0]) // each) % len(ch)].split()]; s.put(pad(tuple(M), s.beats * s.bt * each * over, kind, b % 3), max(0, b * s.beats * s.bt - .25), g * 1.5)
    def drums(s, pat, bars, g=1.):
        V = dict(X=.60, x=.34, o=.26, O=.62, t=.13, u=.13, s=.07, c=.07, g=.30, a=.11, h=.55); P = dict(t=-.35, u=.35, s=.25, c=-.3, a=.3, o=.2, x=-.12)
        for b in bars:
            q = pat[(b - bars[0]) % len(pat)].replace(' ', '')
            for i, c in enumerate(q):
                if c != '.': s.put(drum(c, int(s.r.randint(0, 3)) if c in 'XxoOsa' else 0), (b * s.beats + i * s.beats / len(q)) * s.bt + s.r.uniform(-.003, .005), V[c] * g * s.r.uniform(.84, 1.05) * (1 if i % (len(q) // s.beats) == 0 else .82), P.get(c, 0.), s.D)
    def bells(s, L, g=.10): [s.put(bell(jp(q, s.key, 1)[0][2]), b * s.bt, g * 1.4, s.r.uniform(-.5, .5)) for b, q in L]
    def gliss(s, b, a, z, d, g=.10, kind='zheng'):
        """пробег по всем струнам от a до z (мидиноты), только ступени лада"""
        S = [m for m in range(min(a, z), max(a, z) + 1) if (m - s.key) % 12 in (0, 2, 4, 7, 9)]; S = S if z > a else S[::-1]; [s.pl(kind, m, b * s.bt + d * (i / len(S)) ** 1.15, g * 1.5 * (.55 + .45 * i / len(S)), -.4 + .8 * i / len(S)) for i, m in enumerate(S)]
    def wind(s, g, f=480): w = lp(s.r.normal(0, 1, s.n), f, 1); t = np.arange(s.n) / SR; w *= 1 + .7 * np.sin(TAU * t / (s.T / 4)); s.put(w, 0, g); s.L[:, 1] += np.roll(w, 1100) * g * .5
    def done(s, wet=.42, d=3.2, rms=-21., br='96k', dry=.16):
        y = hall(s.L, d, wet) + hall(s.D, 1.5, dry); y = np.column_stack([hp(y[:, c], 32) for c in (0, 1)]); m = int(s.T * SR); f = s.n - m; y[:f] += y[m:]; F = int(2. * SR); y = np.vstack([y[:m], y[:F]])
        e = np.sqrt(lp((y ** 2).mean(1), 3., 1).clip(1e-9)); ref = np.sqrt((y ** 2).mean()); y *= (np.minimum(1, (ref * 1.5 / e) ** .45))[:, None]; y *= 10 ** (rms / 20) / np.sqrt((y ** 2).mean()); pk = np.abs(y).max(); y = np.where(np.abs(y) > .6, np.sign(y) * (.6 + .36 * np.tanh((np.abs(y) - .6) / .36)), y); p = f'/tmp/mus_{s.name}.wav'; w = wave.open(p, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32700).astype('<i2').tobytes()); w.close()
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', p, '-c:a', 'libmp3lame', '-b:a', br, f'{OUT}/{s.name}.mp3'], check=True); print(f'{s.name}: {s.T:.1f} с, пик {pk:.2f}, {os.path.getsize(OUT + "/" + s.name + ".mp3") // 1024} КБ', flush=True); return round(s.T, 4)
R = lambda a, b: list(range(a, b))
if __name__ == '__main__':
    for kd in KIND:
        o = []
        for m in (45, 52, 57, 62, 65, 69, 74, 77, 81, 86):
            y = pluck(m, kd); f = float(mt(m)); w = y[3000:3000 + 2 ** 15] * np.hanning(2 ** 15); s_ = np.abs(np.fft.rfft(w, 2 ** 19)); fr = np.arange(len(s_)) * SR / 2 ** 19; q = (fr > f * .94) & (fr < f * 1.06); o.append(round(1200 * np.log2(fr[q][s_[q].argmax()] / f), 1))
        print(kd, 'строй, центов:', o)
