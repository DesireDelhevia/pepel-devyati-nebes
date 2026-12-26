# Звуки и музыка: синтез с нуля. Звуки → один FLAC + таблица, музыка → mp3 на землю
import numpy as np, json, subprocess, os, wave, sys
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
SR = 32000; OUT = '/home/claude/blade/web/s'; os.makedirs(OUT, exist_ok=True); rg = np.random.RandomState(7)
t_ = lambda d: np.arange(int(d * SR)) / SR; N = lambda d: rg.uniform(-1, 1, int(d * SR))
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [max(20, lo) / (SR / 2), min(hi, SR * .49) / (SR / 2)], 'band', output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, min(f, SR * .49) / (SR / 2), 'low', output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f / (SR / 2), 'high', output='sos'), x)
def env(n, a, d, p=2.): x = np.arange(n) / SR; return np.minimum(1, x / max(a, 1e-4)) * np.exp(-np.maximum(0, x - a) / d * p)
def swp(f0, f1, d, k=1.): t = t_(d); f = f0 * (f1 / f0) ** ((t / d) ** k); return np.sin(2 * np.pi * np.cumsum(f) / SR)
def mix(*L):
    n = max(len(a) + int(o * SR) for a, o, g in L); y = np.zeros(n)
    for a, o, g in L: i = int(o * SR); y[i:i + len(a)] += a * g
    return y
def fsw(x, f0, f1, q=.7):
    """шум с едущим фильтром"""
    n = len(x); f = f0 * (f1 / f0) ** (np.arange(n) / n); y = np.zeros(n); lo = ba = 0.
    for i in range(n): g = 2 * np.sin(np.pi * min(f[i], SR / 6.5) / SR); lo += g * ba; h = x[i] - lo - q * ba; ba += g * h; y[i] = ba
    return y
def ks(f, d, br=.5, dec=.996, pk=.2, seed=0):
    """щипок струны"""
    n = int(d * SR); p = SR / f; L = int(p); r = np.random.RandomState(seed + int(f)); e = r.uniform(-1, 1, L); e = lp(e, 800 + br * 9000, 1); e -= np.roll(e, max(1, int(L * pk))); b = np.zeros(n); b[:L] = e; fr = p - L; a = np.zeros(L + 2); a[0] = 1; a[L] += -dec * (1 - .5 * (1 - br * .5)) * (1 - fr * .5) ; a[L + 1] += -dec * (.5 * (1 - br * .5)) - dec * 0; y = lfilter([1.], np.concatenate([[1.], np.zeros(L - 1), [-dec * (.5 + br * .25), -dec * (.5 - br * .25)]]), b); return y * env(n, .001, d * .8, 1.2)
def bell(f, d, k=1.): t = t_(d); return sum(a * np.sin(2 * np.pi * f * m * t + m) * np.exp(-t * c / d * 3) for m, a, c in ((1, 1, 1), (2.76 * k, .5, 1.6), (5.4 * k, .3, 2.6), (8.93 * k, .16, 4), (.5, .4, .8)))
def drum(f=62, d=.7, nz=.3, k=2.4): n = int(d * SR); t = t_(d); return (np.sin(2 * np.pi * np.cumsum(f * (1 + k * np.exp(-t * 34))) / SR) * np.exp(-t * 6 / d * .8) + lp(N(d), 1400) * np.exp(-t * 34) * nz * 3)[:n]
def norm(x, p=.9): return x / (np.abs(x).max() + 1e-9) * p
def metal(f, d, s=0): r = np.random.RandomState(s); t = t_(d); return sum(r.uniform(.3, 1) * np.sin(2 * np.pi * f * r.uniform(1, 6.5) * t + r.uniform(0, 6)) * np.exp(-t * r.uniform(5, 16) / d) for _ in range(12)) / 6
S = {}
def add(k, x, v=1.): x = np.asarray(x); n = min(len(x), 400); x = x.copy(); x[-n:] *= np.linspace(1, 0, n); S[k] = norm(x, .95) * v
def sfxs():
    sw = lambda d, a, b, q=.5: fsw(N(d), a, b, q) * np.sin(np.linspace(0, np.pi, int(d * SR))) ** 1.6
    for i in range(3): add(f'step{i}', lp(N(.09), 900 + i * 200) * env(int(.09 * SR), .002, .03) + .4 * hp(N(.09), 2500) * env(int(.09 * SR), .004, .02), .16)
    add('jump', sw(.18, 500, 1900), .34); add('jump2', mix((sw(.22, 900, 3400), 0, 1), (swp(500, 1100, .16) * env(int(.16 * SR), .01, .06), 0, .3)), .42); add('land', mix((drum(70, .22, .5), 0, 1), (lp(N(.12), 700) * env(int(.12 * SR), .002, .04), 0, .7)), .38); add('dash', mix((sw(.26, 2600, 500), 0, 1), (sw(.2, 700, 2600), .02, .5)), .5)
    for i, (d, a, b) in enumerate(((.17, 1400, 4200), (.16, 1800, 3600), (.18, 1100, 4800))): add(f'swing{i}', mix((sw(d, a, b, .35), 0, 1), (metal(1900 + i * 300, .16, i) * env(int(.16 * SR), .03, .05), .03, .13)), .42)
    add('heavy', mix((sw(.34, 500, 2200, .4), 0, 1), (sw(.3, 160, 700, .5), 0, 1.2), (metal(900, .3, 5), .1, .12)), .62)
    for i in range(3): add(f'hit{i}', mix((drum(95 + i * 18, .16, .7, 3), 0, 1), (bp(N(.1), 1200, 5200) * env(int(.1 * SR), .001, .025), 0, .9), (metal(2300 + i * 260, .14, 9 + i), .0, .22)), .62)
    add('crit', mix((drum(80, .3, .8, 4), 0, 1.1), (bp(N(.18), 900, 7000) * env(int(.18 * SR), .001, .05), 0, 1), (metal(1700, .5, 21), 0, .5), (swp(2400, 500, .2) * env(int(.2 * SR), .002, .06), 0, .3)), .8); add('clang', metal(1500, .5, 33), .5); add('kill', mix((sw(.4, 3000, 300), 0, 1), (drum(60, .4, .5), 0, .8)), .5); add('hurt', mix((drum(110, .24, 1, 2), 0, 1), (lp(N(.2), 1600) * env(int(.2 * SR), .002, .06), 0, .8), (swp(420, 160, .2) * env(int(.2 * SR), .005, .08), 0, .5)), .7); add('die', mix((swp(300, 50, 1.2, .6) * env(int(1.2 * SR), .01, .6), 0, 1), (bell(98, 2.2), .1, .7), (sw(1., 1200, 120), 0, .5)), .8)
    add('alert', mix((ks(740, .3, .8), 0, 1), (ks(987, .3, .8), .05, .8)), .28); add('cast', mix((sw(.4, 300, 3000, .3), 0, 1), (sum(np.sin(2 * np.pi * f * t_(.4)) for f in (440, 660, 990)) * env(int(.4 * SR), .06, .16), 0, .22)), .48); add('boom', mix((drum(48, .8, 1.2, 4), 0, 1.2), (lp(N(.7), 1800) * env(int(.7 * SR), .003, .2), 0, 1)), .8); add('slam', mix((drum(42, .7, 1.4, 5), 0, 1.3), (lp(N(.4), 900) * env(int(.4 * SR), .002, .1), 0, 1), (bp(N(.5), 400, 1500) * env(int(.5 * SR), .05, .15), .04, .3)), .85)
    add('ready', mix((bell(1320, .5), 0, .7), (sw(.2, 2000, 6000), 0, .4)), .4); add('swap', mix((metal(2100, .3, 41), 0, .7), (sw(.18, 1500, 4000), 0, .8)), .42); add('drink', mix(*[(swp(260 + i * 40, 420 + i * 60, .09) * env(int(.09 * SR), .01, .03), i * .11, .8) for i in range(4)], (bell(880, .6), .45, .3)), .5)
    P = [523.3, 587.3, 698.5, 784, 880, 1046.5, 1174.7, 1396.9, 1568]
    add('level', mix(*[(ks(P[i], .9, .8), k * .075, .9) for k, i in enumerate((0, 2, 4, 5, 7))], (bell(523, 1.6), .3, .5)), .6); add('ui', ks(880, .10, .9), .22); add('open', mix((sw(.16, 700, 2600), 0, .8), (ks(587, .25, .7), .03, .6)), .3); add('shrine', mix((bell(392, 2.4), 0, 1), (bell(587, 2.2), .12, .6), (sw(.9, 400, 2400), 0, .25)), .6); add('chest', mix((lp(N(.12), 700) * env(int(.12 * SR), .002, .04), 0, 1), *[(ks(P[i], .7, .85), .12 + k * .06, .6) for k, i in enumerate((2, 4, 6, 8))]), .55); add('secret', mix(*[(bell(P[i] * .5, 1.8), k * .13, .7) for k, i in enumerate((0, 3, 4, 7, 8))], (sw(1.2, 300, 3000), 0, .3)), .65); add('quest', mix(*[(ks(P[i], 1., .7), k * .10, .8) for k, i in enumerate((3, 4, 6, 7))], (drum(70, .5), 0, .5)), .55)
    add('forge', mix((metal(1200, .7, 51), 0, .9), (metal(1250, .6, 52), .22, .9), (metal(1190, .8, 53), .44, 1.), (sw(.7, 5000, 1500), .46, .3)), .5); add('call', mix((sw(1.5, 120, 2600, .3), 0, 1), (bell(147, 2.4), 0, .9), (drum(44, .9, .5), 0, .8), *[(metal(700 + i * 160, .5, 60 + i), .7 + i * .12, .3) for i in range(6)]), .8)
    for r, ch in enumerate(((0, 2), (0, 2, 4), (0, 2, 4, 6), (0, 2, 4, 5, 7, 8)), 1): add(f'reveal{r}', mix((metal(1500 + r * 100, .6, 70 + r), 0, .5), (drum(60, .5, .8), 0, .5 + r * .1), *[(bell(P[i] * (1 if r < 4 else .5), 1. + r * .4), .05 + k * .07, .5) for k, i in enumerate(ch)], *(((bell(130, 3.), 0, .8), (sw(1.6, 300, 6000), 0, .4)) if r == 4 else ())), .5 + r * .08)
    for i in range(9): add(f'rune{i}', mix((ks(P[i], .6, .8), 0, 1), (bell(P[i] * 2, .4), 0, .12)), .42)
    add('learn', mix(*[(bell(P[i], 2.), k * .09, .6) for k, i in enumerate((0, 2, 3, 4, 7, 8))], (sw(1.4, 200, 4000), 0, .4), (drum(50, .8), 0, .7)), .7); add('miss', mix((swp(220, 120, .25) * env(int(.25 * SR), .005, .1), 0, 1), (lp(N(.1), 600) * env(int(.1 * SR), .002, .04), 0, .5)), .35); add('pick', mix((ks(698, .25, .9), 0, .8), (hp(N(.12), 3000) * env(int(.12 * SR), .01, .03), 0, .4)), .35); add('splash', mix((lp(N(.5), 1600) * env(int(.5 * SR), .01, .14), 0, 1), (bp(N(.4), 2000, 6000) * env(int(.4 * SR), .04, .1), .02, .5)), .5); add('break', mix((lp(N(.6), 1500) * env(int(.6 * SR), .002, .14), 0, 1), (drum(56, .5, 1.2), 0, 1), *[(bp(N(.06), 900, 3000) * env(int(.06 * SR), .001, .02), .08 + i * .05 + rg.rand() * .03, .6) for i in range(8)]), .75)
    gr = lp(np.sign(np.sin(2 * np.pi * np.cumsum(78 + 26 * np.sin(np.linspace(0, 3.1, int(1.2 * SR))) + 8 * lp(N(1.2), 30) * 6) / SR)) * .5 + N(1.2) * .35, 1100) * np.sin(np.linspace(0, np.pi, int(1.2 * SR))) ** .6; add('roar', mix((gr, 0, 1), (drum(40, .9, .6), 0, .8)), .8); add('demon', mix((gr[:int(.9 * SR)], 0, .8), (sw(1., 100, 3000, .3), 0, 1), (bell(110, 2.4, .96), 0, .9), (drum(38, 1., 1), 0, 1.1)), .9); add('off', sw(.5, 2000, 200), .3); add('perfect', mix((bell(1568, 1.2), 0, .6), (sw(.5, 6000, 400), 0, .7), (ks(784, .8, .8), .02, .6)), .55); add('warp', mix((sw(.8, 200, 5000, .3), 0, 1), (bell(784, 1.4), .3, .6)), .55); add('bow', mix((ks(180, .25, .9), 0, 1), (sw(.2, 2500, 5000), .01, .6)), .4); add('realm', mix((bell(98, 4.), 0, 1), (bell(147, 3.6), .2, .7), *[(bell(P[i] * .5, 2.6), .4 + k * .14, .55) for k, i in enumerate((0, 2, 4, 5, 7, 8))], (drum(36, 1.4, .8), 0, 1.1), (sw(2., 100, 5000), 0, .4)), .9)
    for i, f in enumerate((340, 220, 420)): add(f'type{i}', np.sin(2 * np.pi * f * t_(.035)) * env(int(.035 * SR), .003, .012), .12)
    # кадры манхвы: взгляд (удар барабана и звон стали), разрез (свист, тишина, удар)
    add('gaze', mix((drum(52, .7, .9, 3), 0, 1.1), (metal(2600, .8, 91), .02, .5), (bell(1760, .9), .02, .22), (sw(.22, 900, 7000, .3), 0, .7)), .62); add('slash', mix((sw(.16, 7000, 1200, .3), 0, 1.1), (metal(3100, .5, 93), .01, .6), (drum(38, 1.1, 1.3, 5), .17, 1.4), (lp(N(.9), 700) * env(int(.9 * SR), .003, .26), .17, .8)), .9)
    # гроза: далёкий раскат и близкий удар
    n = int(2.6 * SR); t = np.arange(n) / SR; rm = lp(N(2.6), 210) * (np.exp(-t * 1.5) * .9 + sum(np.exp(-((t - c) / w) ** 2) * g for c, w, g in ((.5, .16, .8), (.95, .22, .6), (1.5, .3, .4)))); add('thund0', mix((rm, 0, 1), (drum(34, 1.6, .5, 2), .02, .5)), .62); add('thund1', mix((bp(N(.30), 900, 9000) * env(int(.30 * SR), .001, .05), 0, 1), (rm, .05, 1.3), (drum(40, 1.2, 1.4, 4), .03, .9)), .85)
    # конь: копыта, ржание, фырканье
    for i in range(3): add(f'hoof{i}', mix((drum(104 + i * 13, .12, .35, 1.6) * env(int(.12 * SR), .001, .05), 0, 1), (lp(N(.10), 620 + i * 90) * env(int(.10 * SR), .001, .030), 0, .9), (bp(N(.05), 1100 + i * 260, 2700) * env(int(.05 * SR), .0008, .011), .002, .42)), .40)
    T = 1.42; n = int(T * SR); t = np.arange(n) / SR; f0 = np.interp(t, [0, .10, .42, .95, 1.42], [640, 1180, 1040, 640, 350]); w = 2 * np.pi * np.cumsum(10.2 + 2.4 * t) / SR; q = np.clip((t - .10) * 6, 0, 1); ph = 2 * np.pi * np.cumsum(f0 * (1 + .075 * q * np.sin(w))) / SR
    y = sum(a_ * np.sin(k * ph + k) for k, a_ in enumerate((.8, 1, .7, .5, .32, .2, .12, .07), 1)) * (1 - .42 * q * (.5 + .5 * np.sin(w + 1.3))) + bp(N(T), 900, 4200) * .55 * (.6 + .4 * np.sin(w)); y = bp(np.tanh(y * .8), 420, 3600) * np.interp(t, [0, .05, .7, 1.1, 1.42], [0, 1, .9, .55, 0]); add('neigh', y, .34)
    n = int(.5 * SR); t = np.arange(n) / SR; add('snort', (lp(N(.5), 1500) + .5 * bp(N(.5), 1500, 3800)) * (.35 + .65 * np.abs(np.sin(2 * np.pi * 13 * t))) * np.interp(t, [0, .03, .16, .5], [0, 1, .7, 0]), .22)
    # живность: ворон, крылья, кот, мышь под потолком, журавль
    def voice(d, F, form, br=.25, am=0, k=1.): n = int(d * SR); t = np.arange(n) / SR; f0 = np.interp(t / d, *F); ph = 2 * np.pi * np.cumsum(f0) / SR; y = sum(np.sin(h * ph + h * h * .7) / h ** k for h in range(1, 14)); y = y + N(d)[:n] * br * 3; y = y * (1 - am * (.5 + .5 * np.sin(2 * np.pi * am * 30 * t))) if am else y; return sum(bp(y, lo, hi) * g for lo, hi, g in form)
    for i, (a_, b_) in enumerate(((600, 430), (520, 350))): d = .30 + .06 * i; add(f'caw{i}', np.tanh(1.6 * voice(d, ([0, .15, 1], [a_ * .8, a_, b_]), ((900, 1700, 1), (2200, 3400, .7)), .8, .9, .5)) * np.interp(np.arange(int(d * SR)) / SR / d, [0, .08, .6, 1], [0, 1, .8, 0]), .22)
    add('flap', mix(*[(lp(N(.06), 1500 - i * 90) * np.sin(np.linspace(0, np.pi, int(.06 * SR))) ** 1.5, i * .062 + .004 * (i % 3), .95 - i * .09) for i in range(9)]), .24)
    n = int(1.7 * SR); t = np.arange(n) / SR; add('purr', lp(N(1.7)[:n], 420) * (.12 + .88 * (np.sin(2 * np.pi * 24.5 * t) > -.1)) * (.55 + .45 * np.sin(2 * np.pi * .62 * t - 1.2)) * np.interp(t, [0, .2, 1.4, 1.7], [0, 1, 1, 0]), .30)
    add('meow', voice(.52, ([0, .25, .6, 1], [470, 690, 600, 400]), ((500, 1100, 1), (1500, 2500, .5)), .06, 0, 1.1) * np.interp(np.arange(int(.52 * SR)) / SR, [0, .06, .32, .52], [0, 1, .8, 0]), .16)
    add('squeak', mix(*[(swp(6900 - i * 500, 4700, .036) * np.sin(np.linspace(0, np.pi, int(.036 * SR))), o_, g_) for i, (o_, g_) in enumerate(((0, 1), (.055, .8), (.13, .6)))]), .07)
    add('crane', np.tanh(1.3 * voice(.95, ([0, .1, .45, .5, 1], [700, 930, 880, 960, 760]), ((700, 1500, 1), (1900, 3200, .5)), .15, .95, .8)) * np.interp(np.arange(int(.95 * SR)) / SR, [0, .05, .42, .47, .54, .95], [0, 1, .7, .15, .9, 0]), .15)
    # голос клинков: гул перед именем, само имя, шёпот тысячи клинков
    n = int(1.25 * SR); t = np.arange(n) / SR; add('hum', (np.sin(2 * np.pi * np.cumsum(np.interp(t, [0, 1.25], [70, 150])) / SR) * .8 + sum(np.sin(2 * np.pi * f * t + i) * g for i, (f, g) in enumerate(((311, .22), (466, .16), (622, .12), (932, .09)))) * np.clip(t / 1.2, 0, 1) ** 2 + bp(N(1.25)[:n], 1500, 6000) * .35 * np.clip(t / 1.2, 0, 1) ** 3) * (1 - .45 * (.5 + .5 * np.sin(2 * np.pi * np.cumsum(5 + 14 * t) / SR))) * np.interp(t, [0, .15, 1.15, 1.25], [0, .5, 1, 0]), .5)
    add('trueName', mix((drum(44, 1.3, 1.2, 4), 0, 1.2), (sw(.3, 700, 8000, .3), 0, .6), (bell(110, 3.0, .99), .02, .8), (pad([146.8, 220, 293.7, 440], 2.9, 1500), .05, .9), (bell(587, 1.8), .30, .30), (bell(880, 1.7), .46, .26), (bell(1174, 1.6), .62, .22), (bell(1760, 1.5), .80, .14), (metal(2900, .8, 95), .01, .4)), .8)
    n = int(6.9 * SR); y = np.zeros(n); rw = np.random.RandomState(12)
    for i in range(120):
        at = 5.45 * (i / 120) ** .62; d = rw.uniform(.28, .75); m = int(d * SR); q = np.arange(m) / SR; f = rw.uniform(900, 2600); w = bp(rw.uniform(-1, 1, m), f * .75, f * 1.35) + .55 * bp(rw.uniform(-1, 1, m), f * 1.9, f * 2.6) + .25 * hp(rw.uniform(-1, 1, m), 5200); r = rw.uniform(4.5, 8.5); w *= np.clip(np.sin(2 * np.pi * r * q + rw.uniform(0, 6)) + .35, 0, 1) ** .8 * np.sin(np.pi * q / d) ** .5; b = int(at * SR); e = min(n, b + m); y[b:e] += w[:e - b] * rw.uniform(.4, 1) * (.5 + .7 * at / 5.45)
    k = int(5.62 * SR); y[k:] = 0; y[k - 200:k] *= np.linspace(1, 0, 200); q = np.arange(n) / SR; y += np.sin(2 * np.pi * np.cumsum(np.interp(q, [0, 5.6], [46, 92])) / SR) * np.interp(q, [0, 1.5, 5.55, 5.62, 6.9], [0, .10, .42, 0, 0]); g = bell(98, .9, .98); b = int(6.05 * SR); y[b:b + len(g)] += g[:n - b] * .5; add('whisper', y, .5)
    # находки и загадки: блеск вещи, наковальня, большой колокол, бумага
    add('glim', mix((bell(1568, .7), 0, .5), (bell(2093, .8), .09, .45), (bell(2637, .9), .19, .3)), .20)
    add('anv', mix((metal(1650, .8, 71), 0, 1), (bell(1244, .9, 1.02), 0, .5), (hp(N(.05), 4000) * env(int(.05 * SR), .0008, .012), 0, .8)), .42)
    add('gong', mix((bell(98, 4.4, .97), 0, 1), (bell(147, 3.6, .99), .01, .5), (bell(196, 2.8), .02, .35), (drum(52, .8, .5), 0, .6)), .85)
    add('paper', mix(*[(bp(N(.07 + .02 * (i % 3)), 1800 + 500 * (i % 4), 7000) * np.sin(np.linspace(0, np.pi, int((.07 + .02 * (i % 3)) * SR))) ** 1.4, i * .055, .9 - .1 * (i % 3)) for i in range(5)]), .16)
    x = []; J = {}; o = 0
    for k, v in S.items(): J[k] = [round(o / SR, 4), round(len(v) / SR, 4)]; x += [v, np.zeros(int(.03 * SR))]; o += len(v) + int(.03 * SR)
    x = np.concatenate(x); wv('/tmp/sfx.wav', x[:, None]); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/sfx.wav', '-c:a', 'flac', '-compression_level', '12', f'{OUT}/sfx.flac'], check=True); json.dump(J, open(f'{OUT}/sfx.json', 'w'), separators=(',', ':')); print('звуков', len(J), round(o / SR, 1), 'с', os.path.getsize(f'{OUT}/sfx.flac') // 1024, 'КБ')
def wv(p, x):
    w = wave.open(p, 'wb'); w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32700).astype('<i2').tobytes()); w.close()
# ── музыка ───────────────────────────────────────────────────────────
SC = dict(hira=[0, 2, 3, 7, 8], insen=[0, 1, 5, 7, 10], yo=[0, 2, 5, 7, 9], minp=[0, 3, 5, 7, 10], kumoi=[0, 2, 3, 7, 9]); mt = lambda n: 440 * 2 ** ((n - 69) / 12)
def note(sc, deg): return SC[sc][deg % 5] + 12 * (deg // 5)
def flute(f, d, v=1., bend=0.):
    n = int(d * SR); t = np.arange(n) / SR; vib = 1 + .006 * np.sin(2 * np.pi * 5.1 * t) * np.clip((t - .25) * 3, 0, 1); fr = f * vib * 2 ** (bend * np.exp(-t * 16) / 12); ph = 2 * np.pi * np.cumsum(fr) / SR; a = np.minimum(1, t / .07) * np.minimum(1, (d - t) / .12); br = bp(rg.uniform(-1, 1, n), f * .9, f * 3.2) * .5; return (np.sin(ph) + .28 * np.sin(2 * ph) + .10 * np.sin(3 * ph) + br * (.35 + .5 * np.exp(-t * 18))) * a * v
def pad(fs, d, cut=700, dt=.004):
    n = int(d * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for f in fs:
        for k in (-1, 0, 1): ph = (f * (1 + k * dt) * t + rg.rand()) % 1; y += 2 * ph - 1
    y = lp(y / len(fs), cut); return y * np.minimum(1, t / (d * .3)) * np.minimum(1, (d - t) / (d * .3))
def rev(x, d=2.6, w=.3):
    n = int(d * SR); r = np.random.RandomState(3); o = []
    for c in range(2): ir = r.normal(0, 1, n) * np.exp(-np.arange(n) / SR * 6.2 / d); ir = lp(ir, 4200); ir[:int(.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum()); o.append(fftconvolve(x[:, c], ir)[:len(x)] * w + x[:, c])
    return np.column_stack(o)
def track(name, bpm, root, sc, bars, seed, prog, lead=1., pluck=1., dr=None, padc=600, bass=1., dens=.55, wind=0., bellz=0., arp=False, lv=.9):
    r = np.random.RandomState(seed); bt = 60 / bpm; bar = bt * 4; T = bar * bars; n = int((T + 2.) * SR); L = np.zeros((n, 2)); D = np.zeros((n, 2))
    def put(y, t, g, pan=0., B=L): i = max(0, int(t * SR)); m = max(0, min(len(y), n - i)); B[i:i + m, 0] += y[:m] * g * (1 - max(0, pan)); B[i:i + m, 1] += y[:m] * g * (1 + min(0, pan))
    mot = [(r.choice([0, .5, 1, 1.5, 2, 2.5, 3, 3.5], p=[.2, .1, .15, .1, .2, .08, .12, .05]), r.randint(3, 11), r.choice([.5, 1, 1.5, 2])) for _ in range(5)]; mot = sorted({m[0]: m for m in mot}.values()); mot2 = [(a, int(np.clip(b + r.randint(-2, 3), 2, 12)), c) for a, b, c in mot]
    for b in range(bars):
        t0 = b * bar; ch = prog[b % len(prog)]; ro = root + note(sc, ch)
        if padc: put(pad([mt(ro), mt(ro + 7), mt(root + note(sc, ch + 2) + (0 if ch < 3 else 0))], bar * 1.25, padc), t0, .10, 0)
        if bass: put(ks(mt(ro - 12), bar, .25, .998), t0, .34 * bass, 0); (r.rand() < .5) and put(ks(mt(ro - 12), bt * 2, .25, .997), t0 + bt * 2.5, .22 * bass, 0)
        sec = (b // 4) % 4
        if pluck:
            if arp:
                for k in range(8): put(ks(mt(root + 12 + note(sc, ch + [0, 2, 4, 5, 7, 5, 4, 2][k])), bt * 1.4, .55, .995, seed=k), t0 + k * bt / 2, .17 * pluck * (1.15 if k % 4 == 0 else .85), .35 * (-1) ** k)
            else:
                for k in range(8):
                    if r.rand() < dens * (.55 + .45 * (k % 2 == 0)): put(ks(mt(root + 12 + note(sc, ch + int(r.choice([0, 1, 2, 3, 4, 5, 7])))), bt * 2, .5, .996, seed=k), t0 + k * bt / 2 + r.uniform(-.008, .008), .20 * pluck * r.uniform(.7, 1), .4 * (-1) ** k)
        if lead and sec in (1, 2, 3) and b % 2 == 0:
            for a, dg, du in (mot if sec != 2 else mot2): put(flute(mt(root + 12 + note(sc, dg)), du * bt * 1.1, 1, r.choice([0, 0, -1, -2])), t0 + a * bt * 2, .105 * lead, .12)
        if bellz and r.rand() < bellz: put(bell(mt(root + 24 + note(sc, int(r.randint(0, 5)))), 3.), t0 + r.randint(0, 8) * bt / 2, .045, r.uniform(-.5, .5))
        if dr:
            for k, c in enumerate(dr[b % len(dr)] if isinstance(dr, list) else dr):
                if c == 'X': put(drum(52, .8, .5), t0 + k * bt / 4, .52, 0, D)
                if c == 'x': put(drum(84, .35, .5), t0 + k * bt / 4, .26, .2, D)
                if c == 't': put(bp(N(.05), 1500, 4500) * env(int(.05 * SR), .001, .015), t0 + k * bt / 4, .15, -.3, D)
                if c == 'c': put(metal(3100, .4, 5), t0 + k * bt / 4, .07, .3, D)
                if c == 'a': put(mix((metal(1320 + (k % 8) * 40, .5, 61), 0, .8), (metal(2600, .25, 63), 0, .35), (drum(120, .12, .6, 1.5), 0, .5)), t0 + k * bt / 4, .13, .25 if k % 8 else -.2, D)
                if c == 'g': put(bell(82, 4., 1.02), t0 + k * bt / 4, .20, 0, D)
    if wind: w = lp(rg.normal(0, 1, n), 500); w = w * (1 + .7 * np.sin(2 * np.pi * np.arange(n) / SR / (T / 5))) ; L += np.column_stack([w, np.roll(w, 900)]) * wind
    y = rev(L, 3., .42) + rev(D, 1.6, .20); m = int(T * SR); y[:n - m] += 0; f = int(2. * SR); y = y[:m + f]; k = np.linspace(0, 1, f)[:, None]; head = y[:f].copy(); tail = y[m:m + f].copy(); y[:f] = head + tail; y[m:m + f] = y[:f]; y = y / np.abs(y).max() * lv; y = np.tanh(y * 1.25) / np.tanh(1.25); wv(f'/tmp/{name}.wav', y); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'/tmp/{name}.wav', '-c:a', 'libmp3lame', '-b:a', '96k', f'{OUT}/{name}.mp3'], check=True); return round(T, 4)
def music():
    J = {}
    J['tomb'] = track('tomb', 66, 50, 'hira', 16, 11, [0, 0, 3, 4], lead=1., pluck=.9, dens=.42, padc=520, wind=.05, bellz=.35, dr=['X...............', '................', '................', '............x...'])
    J['bamboo'] = track('bamboo', 84, 52, 'yo', 20, 23, [0, 3, 1, 2], lead=1.1, pluck=1., dens=.6, padc=620, wind=.03, dr=['X.......x.......', '....t.......t...', 'X.......x...x...', '....t.......t.t.'])
    J['snow'] = track('snow', 58, 55, 'insen', 14, 31, [0, 2, 0, 1], lead=.9, pluck=.8, dens=.35, padc=800, wind=.07, bellz=.6, dr=['g...............', '................', '................', '................'])
    J['city'] = track('city', 104, 50, 'kumoi', 24, 44, [0, 0, 3, 4, 0, 2, 3, 1], lead=1., pluck=1., arp=True, padc=560, dr=['X..t..x.t.x.t.t.', 'X..t..x.t.x.x.xc'])
    J['canyon'] = track('canyon', 92, 47, 'minp', 20, 57, [0, 3, 0, 4], lead=1., pluck=.9, dens=.5, padc=460, wind=.04, dr=['X.....x.X...x...', 'X.....x.X.x.x.x.'])
    J['gate'] = track('gate', 72, 57, 'yo', 16, 63, [0, 2, 3, 1], lead=1.1, pluck=.9, arp=True, padc=1100, bellz=.7, dr=['g...............', '................', 'X...............', '........x.......'])
    J['abyss'] = track('abyss', 54, 43, 'insen', 13, 71, [0, 1, 0, 3], lead=.55, pluck=.7, dens=.3, padc=380, wind=.08, bellz=.45, dr=['X...............', '........X.......', '................', 'g...............'])
    J['boss'] = track('boss', 148, 45, 'hira', 32, 85, [0, 0, 3, 3, 4, 4, 0, 1], lead=1.1, pluck=1.1, arp=True, padc=900, bass=1.3, dr=['X.x.X.x.X.xxX.x.', 'X.x.X.xxX.x.XxXc'], lv=.95)
    sea(J); ash(J); deep(J); song(J); json.dump(J, open(f'{OUT}/music.json', 'w')); print(J)
def sea(J):
    """Драконье море: прибой, вёсла, далёкий колокол; Старый Дракон: барабаны бури и низкие трубы"""
    J['sea'] = track('sea', 70, 48, 'kumoi', 16, 97, [0, 3, 1, 4, 0, 2, 3, 1], lead=1.05, pluck=.85, dens=.40, padc=640, wind=.13, bellz=.5, dr=['X.........x.....', '....t...........', 'X.........x...x.', '....t.......g...'])
    J['lung'] = track('lung', 138, 43, 'hira', 32, 103, [0, 0, 1, 1, 3, 3, 4, 2], lead=1.25, pluck=1.0, arp=True, padc=1250, bass=1.6, wind=.03, bellz=.18, dr=['X..xX..xX.X.XxXx', 'X..xX.xxX.X.XXXc', 'X..xX..xX.xxX.Xx', 'XxXxX.xxX.XxXXXc'], lv=.96)
def ash(J):
    """Пепельная гора: молоты по наковальне, глухой барабан печи, низкие мехи"""
    J['ash'] = track('ash', 82, 41, 'hira', 16, 121, [0, 0, 3, 1, 0, 4, 3, 1], lead=.75, pluck=.75, dens=.34, padc=520, wind=.07, bellz=.22, bass=1.35, dr=['X...a.....x.a...', 'X...a...x...a.a.', 'X...a.....x.a...', 'X..xa...X...a...'], lv=.92)
def song(J):
    """слепая Хэ играет на цитре: одна мелодия, щипки с подтяжкой, переборы, без барабанов"""
    bt = 60 / 58; T = bt * 4 * 8; n = int((T + 3) * SR); L = np.zeros((n, 2))
    def warp(y, c): k = np.cumsum(2 ** (np.interp(np.arange(len(y)) / SR, *c) / 12)); return np.interp(k, np.arange(len(y)), y)
    def put(m, t, d, g, pan=0., bend=None, vib=0):
        y = ks(mt(m), d + .9, .46, .9975, seed=int(t * 7)); y = warp(y, bend) if bend else y
        if vib: q = np.arange(len(y)) / SR; y = np.interp(np.arange(len(y)) + np.sin(2 * np.pi * 5.4 * q) * np.clip(q - .35, 0, 1) * vib * SR / 1000, np.arange(len(y)), y)
        i = int(t * SR); e = min(len(y), n - i); L[i:i + e, 0] += y[:e] * g * (1 - max(0, pan)); L[i:i + e, 1] += y[:e] * g * (1 + min(0, pan))
    M = [[(0, 69, 2, 'v'), (2, 70, .5), (2.5, 69, .5), (3, 65, 1)], [(0, 64, 1.5, 'u'), (1.5, 65, .5), (2, 62, 2, 'v')], [(0, 74, 1.5, 'v'), (1.5, 70, .5), (2, 69, 1), (3, 65, .5), (3.5, 64, .5)], [(0, 69, 2.6, 'uv')], [(0, 77, 1, 'v'), (1, 76, 1), (2, 74, 1, 'u'), (3, 70, 1)], [(0, 69, 2, 'v'), (2, 65, .5), (2.5, 69, .5), (3, 70, 1, 'u')], [(0, 69, 1), (1, 65, 1), (2, 64, 1, 'u'), (3, 65, .5), (3.5, 64, .5)], [(0, 62, 3, 'v')]]
    B = [(38, 50, 57, 62), (45, 52, 57), (34, 46, 53, 58), (41, 53, 57), (38, 50, 57, 65), (34, 46, 53, 62), (45, 52, 57, 64), (38, 50, 57, 62)]
    for b in range(8):
        t0 = b * 4 * bt
        for i, m in enumerate(B[b]): put(m, t0 + i * .085, 3.4, .30 if i == 0 else .19, -.25 + i * .12)
        put(B[b][1] + 12, t0 + 2.5 * bt, 1.6, .10, -.3)
        for q in M[b]: put(q[1], t0 + q[0] * bt + .02, q[2] * bt, .46, .12, ([0, .05, .20], [-2, -2, 0]) if 'u' in (q[3] if len(q) > 3 else '') else None, .34 if 'v' in (q[3] if len(q) > 3 else '') else 0)
        if b in (3, 7): [put(m, t0 + 2.75 * bt + i * .062, 1.2, .16 + .012 * i, .3 - i * .05) for i, m in enumerate([50, 52, 53, 57, 58, 62, 64, 65, 69, 70, 74, 76, 77] if b == 3 else [81, 77, 76, 74, 70, 69, 65, 64, 62, 58, 57, 53])]
    y = rev(L, 3.4, .55); m = int(T * SR); f = int(2.5 * SR); y = y[:m + f]; y[:f] += y[m:m + f] * np.linspace(1, 0, f)[:, None] ** .5; y[m:m + f] = y[:f]; y = np.tanh(y / np.abs(y).max() * 1.1) * .8; wv('/tmp/he.wav', y); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/he.wav', '-c:a', 'libmp3lame', '-b:a', '96k', f'{OUT}/he.mp3'], check=True); J['he'] = round(T, 4)
def deep(J):
    """Дно: сердце бьётся в пустоте, стеклянные капли; последний бой: колокол, хор низких труб, барабаны без передышки"""
    J['deep'] = track('deep', 50, 40, 'insen', 12, 207, [0, 0, 1, 0, 3, 1], lead=.35, pluck=.45, dens=.16, padc=330, wind=.07, bellz=.85, bass=.8, dr=['X...x...........', '................', 'X...x...........', '............X...'], lv=.86)
    J['god'] = track('god', 132, 45, 'insen', 32, 219, [0, 0, 1, 1, 3, 3, 4, 1], lead=1.3, pluck=1.05, arp=True, padc=1450, bass=1.7, wind=.02, bellz=.4, dr=['g.xXX.x.X.xXX.xx', 'X.xXX.x.X.xXXxXc', 'X.xXX.x.X.xXX.xx', 'XxXxX.xXXxXxXXXc'], lv=.96)
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'deep': J = json.load(open(f'{OUT}/music.json')); deep(J); json.dump(J, open(f'{OUT}/music.json', 'w')); print(J)
    if len(sys.argv) > 1 and sys.argv[1] == 'he': J = json.load(open(f'{OUT}/music.json')); song(J); json.dump(J, open(f'{OUT}/music.json', 'w')); print(J)
    if len(sys.argv) < 2 or sys.argv[1] == 's': sfxs()
    if len(sys.argv) < 2 or sys.argv[1] == 'm': music()
    if len(sys.argv) > 1 and sys.argv[1] == 'ash': J = json.load(open(f'{OUT}/music.json')); ash(J); json.dump(J, open(f'{OUT}/music.json', 'w')); print(J)
    if len(sys.argv) > 1 and sys.argv[1] == 'sea': J = json.load(open(f'{OUT}/music.json')); sea(J); json.dump(J, open(f'{OUT}/music.json', 'w')); print(J)
    os.system(f'du -ch {OUT}/* | tail -12')
