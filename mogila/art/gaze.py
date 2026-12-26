# Взгляд: полоса с глазами крупно, как кадр манхвы. Для облика демона (своя у каждого облика) и второй фазы владык
# python3 gaze.py [имена] → web/c/g_имя.png; без имён рисует все; sheet = /tmp/gz.png
from comic import *
from comic import _L
from PIL import Image
W_, H_ = 720, 120
for n_, s_ in dict(redh='#1c0408 #4a0a12 #8c1620 #cc2c2c #f05a44 #ffb090', whh='#2c3048 #5a6284 #8e98b8 #bcc6dc #e2e8f4 #ffffff', inkh='#08080a #16161a #2c2c32 #505058 #8c8c94 #d8d8dc', vioh='#0c0418 #1e0c36 #381858 #5c2c88 #8a50b8 #c89ae8', bluh='#040c24 #0c2050 #183c84 #2c62b8 #5a98e0 #b0dcff', gcyan2='#04303a #0c7484 #1cb8c4 #60ecec #c0ffff #ffffff', gwht='#5a6070 #a0a8b8 #d8dee8 #f4f8ff #ffffff #ffffff', gor='#5a1804 #b03c08 #f07010 #ffa830 #ffe08a #ffffff', terra='#2a100a #5a2816 #8c4426 #b8653a #dc9058 #f8c890', porc='#28345c #5a6c9c #9cb0d4 #ccdaf0 #ecf4ff #ffffff').items():
    if n_ not in ID: ext(n_, s_)
GLOWS |= {ID[k] for k in ('gcyan2', 'gwht', 'gor')}
SKIN = '#3f2231 #7c4a4e #a86a64 #cc927e #e8bca0 #f8dcc4'
LONG = ((-3.5, -2.55, .62, 1), (-2.9, -2.2, .34, 1), (-2.0, -1.86, .20, .7), (-1.15, -.62, .36, .55), (-.55, .10, .34, .35), (.35, .62, .22, .55), (.95, .92, .16, .3), (2.55, 2.32, .30, 1), (3.0, 2.62, .36, 1), (3.6, 3.05, .62, 1))
SIDE = ((-3.6, -2.75, .60, 1), (-3.0, -2.45, .30, 1), (-1.9, -1.7, .16, .35), (.5, .30, .20, .3), (2.9, 2.5, .28, 1), (3.6, 2.9, .60, 1)); FEW = ((-3.7, -3.0, .5, 1), (3.7, 3.0, .5, 1))
EX = 1.306
def eye(e, s, o):
    T = lambda L: [((s * p[0] * .92, -.01 + (p[1] + .01) * (o['op'] if p[1] > -.1 else 1)) + tuple(p[2:])) for p in L]; q = s * EX
    e.add(bez(*T([(.84, -.17, 1), (1.16, .06), (1.60, .20), (2.18, .14, 1), (1.84, -.12), (1.30, -.21)]), n=10), o['wh'], .03, 'smooth', .1)
    if o['ir']:
        a, b = o['ir']; k = o['is']; e.add(circ((q, -.01), .205 * k), a, .02, 'flat', None, .02); e.add(circ((q, -.01), .165 * k), b, .02, 'flat', None, .025); pu = o['pu']
        if pu == 'slit': e.add(circ((q, -.01), (.038, .15 * k)), o['pm'], .02, 'flat', None, .04)
        elif pu == 'round': e.add(circ((q, -.01), .078 * k), o['pm'], .02, 'flat', None, .04)
        elif pu == 'star': e.add(np.array([(q + math.cos(i * math.pi / 4) * (.15 if i % 2 == 0 else .045), -.01 + math.sin(i * math.pi / 4) * (.15 if i % 2 == 0 else .045)) for i in range(8)]), o['pm'], .02, 'flat', None, .04)
        elif pu == 'ring': e.add(circ((q, -.01), .10), a, .02, 'flat', None, .04); e.add(circ((q, -.01), .06), b, .02, 'flat', None, .05)
        if pu != 'none': e.add(circ((q + .07, .07), .032), 'white', .02, 'flat', None, .05)
    e.add(bez(*T([(.72, -.22, 1), (1.10, .05), (1.60, .20), (2.24, .13, 1), (2.42, .26, 1), (1.70, .40), (1.04, .20)]), n=10), o['li'], .03, 'smooth', .1, .06); e.add(strip(bez(*T([(.92, -.24), (1.30, -.31), (1.80, -.24), (2.1, -.04)])), (.01, .035, .03, .01)), o['lo'], .02, 'round', None, .05)
    if o['brow']: b = o['bt']; e.add(strip(bez(*T([(.50, .10), (1.10, .38), (1.95, .64), (2.75, .62)])), (.10 * b, .22 * b, .17 * b, .02)), o['brow'], .04, 'smooth', None, .05)
GZ = {}
def G_(n, **k): GZ[n] = k
def draw(n):
    o = dict(sk=SKIN, tn=('#8a70b0', .45), gl='#c01810', ga=.6, wh='bone', ir=('blood', 'gred'), is_=1., pu='slit', pm='ink', hair='hairdk', st=LONG, brow='hairdk', bt=1., op=1., li='ink', lo='leather', tr=None, pre=None, mid=None, over=None, post=None, two=True, sh=1.); o.update(GZ[n]); o['is'] = o.pop('is_')
    w, h = W_, H_; yy, xx = np.mgrid[0:h, 0:w]; u, v = (xx - w / 2) / 100, (h / 2 - yy) / 100
    sh = .56 + .16 * v - .20 * np.exp(-((np.abs(u) - 1.55) / .8) ** 2 - ((v - .10) / .30) ** 2) - .15 * np.clip(np.abs(u) - 2.2, 0, 2) + .22 * np.exp(-((u - .06) / .18) ** 2) * (v < .5) - .25 * np.exp(-((u + .30) / .16) ** 2) * (v < .25) + (fbm(w, h, 30, 8, 3, 3) - .5) * .08
    if o['top']if 'top' in o else 0: sh = sh - .34 * np.clip((v - o['top'] + .34) / .34, 0, 1)
    im = np.zeros((h, w, 4), np.uint8); im[..., :3] = rampd(np.clip(sh * o['sh'], 0, 1), pal(o['sk']), .8); im[..., 3] = 255
    if o['tn']: im = tint(im, *o['tn'])
    if o['pre']: im = o['pre'](im, u, v) if o['pre'].__code__.co_argcount == 3 else (o['pre'](im) or im)
    ex = [int(w / 2 - EX * 100), int(w / 2 + EX * 100)]
    if o['gl'] and o['two']:
        for x in ex: glowb(im, x, h // 2 + 2, 120, o['gl'], o['ga'])
    e = Rel()
    if o['two']:
        for s in (1, -1): eye(e, s, o)
    if o['mid']: o['mid'](e)
    if o['hair']:
        for x0, x1, wd, z in o['st']: e.add(strip(bez((x0, .80), (x0 * .6 + x1 * .4, .24), (x1, -.60 * z)), (wd, wd * .8, .02)), o['hair'], .05, 'smooth', None, .12)
    if o['over']: o['over'](e)
    s = e.draw(w, h, 100, (w / 2, h / 2), 0, 4); oi = e.oi
    if o['two'] and o['ir']:
        for x in ex:
            d = np.hypot(xx - x, yy - h / 2 - 1) / (16.5 * o['is']); an = np.arctan2(yy - h / 2 - 1, xx - x); rg = np.random.RandomState(11); st = np.interp(an, np.linspace(-np.pi, np.pi, 49), np.append(rg.uniform(-1, 1, 48), 0)); m = (oi == ID[o['ir'][1]]) & (d < 1.25); hot = o['pu'] == 'none'
            v = (1.15 - .75 * d ** 2) if hot else (.98 - .74 * d ** 1.6 + st * .16 * d); v = v + np.exp(-((xx - x + 5) ** 2 + (yy - h / 2 - 9) ** 2) / 60) * .16; C = rampd(np.clip(v, 0, 1), RAMP[o['ir'][1]], .9); s[m, :3] = C[m]; m = (oi == ID[o['ir'][0]]) & (d > .9) & (d < 1.4); C = rampd(np.clip(.42 - (d - 1) * 1.4 + st * .1, 0, 1), RAMP[o['ir'][0]], .8); s[m, :3] = C[m]
    over(im, s, 0, 0); im = im[..., :3]
    if o['gl'] and o['two']:
        for x in ex: glowb(im, x, h // 2 + 1, 62, o['gl'], o['ga'] * .30)
    if o['tr']:
        a, b = o['tr']
        for sx, d in ((ex[0], -1), (ex[1], 1)):
            for i in range(120): dots(im, [(sx + d * (22 + i), h / 2 + 1 - i * .16 + math.sin(i * .2) * 1.4, 2 if i < 50 else 1)], a if i < 60 else b)
    if o['post']: r = o['post'](im); im = im if r is None else r
    return im
# ── помощники ──
def top(m, y=.36, sag=.06, w=.07, m2=None, prof='round', n=1):
    def f(e): e.add(np.vstack([[(-3.9, 1.2), (3.9, 1.2)], bez((3.9, y - sag), (0, y + sag * .4), (-3.9, y - sag))]), m, .10, prof, .34, .16); m2 and e.add(strip(bez((-3.9, y - sag), (0, y + sag * .4), (3.9, y - sag)), w), m2, .07, 'round', None, .24)
    return f
def low(m, y=-.36, folds=5, nose=.12):
    def f(e):
        e.add(np.vstack([[(-3.9, -1.2)], bez((-3.9, y - .02), (-1.4, y - .06), (-.5, y + .02), (0, y + nose), (.5, y + .02), (1.4, y - .06), (3.9, y - .02)), [(3.9, -1.2)]]), m, .08, 'round', .12, .10)
        for i in range(folds): x = -3 + i * 6 / max(1, folds - 1); e.add(strip(bez((x, y - .10), (x * .7, y - .18), (x * .3, y - .22)), (.01, .05, .01)), m, .03, 'round', None, .17)
    return f
def seq(*F): return lambda e: [f(e) for f in F]
def crack(im, L, a, b=None, g=None, w=2):
    for P in L:
        rg = np.random.RandomState(int(abs(P[0][0] * 97 + P[0][1] * 13)) % 9999); q = []
        for (x0, y0), (x1, y1) in zip(P, P[1:]):
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 3)); q += [(x0 + (x1 - x0) * i / n + rg.uniform(-1.4, 1.4), y0 + (y1 - y0) * i / n + rg.uniform(-1.4, 1.4)) for i in range(n)]
        for i, (x, y) in enumerate(q):
            k = 1 - i / len(q); g and i % 5 == 0 and glowb(im, x, y, 16, g, .28); dots(im, [(x - 1, y, w + 1)], b) if b else None
        for i, (x, y) in enumerate(q): dots(im, [(x, y, w if i < len(q) * .6 else 1)], a)
    return im
def both(P): return [P, [(W_ - x, y) for x, y in P]]
def spark(im, n, cols, seed=1): embers(im, n, cols, seed); return im
def scalep(m1, m2, k=.17):
    def pat(U, V, d, idm): a = U / k; r = np.floor(V / (k * .62)); a = a + (r % 2) * .5; fx = a - np.floor(a) - .5; fy = V / (k * .62) - r; z = (fx ** 2 * 3.2 + (fy - .1) ** 2 * .8) > .62; o = idm.copy(); o[z] = ID[m2]; return o
    return pat
def wash(mat_from=None, col='#ffffff', k=.5):
    return lambda im: tint(im, col, k)
def paintv(cols, f, k=1.25):
    """краска по коже: f(u, v) → маска, цвета палитрой по свету кожи"""
    def pre(im, u, v): m = f(u, v); l = im[..., :3].astype(float).mean(-1) / 255; C = rampd(np.clip(l * k, 0, 1), pal(cols), .7); im[m, :3] = C[m]; return im
    return pre
AB = np.abs
# ── облики ──
G_('demon', hair='redh', brow='redh', wh='night', ir=('gor', 'ggold'), gl='#ff4a10', ga=.5, tn=('#a07898', .5), tr=('#ffb040', '#e03818'), pre=paintv('#0a0408 #1a060c #2c0a10 #44101a #641824 #8a2430', lambda u, v: ((AB(AB(u) - 1.34 - v * .10) < .055 + (v + .2) * .02) & (v < -.17)) | ((AB(AB(u) - 1.10 + v * .2) < .04) & (v < -.20)) | ((AB(AB(u) - 1.62 - v * .3) < .04) & (v < -.18)) | ((AB(u) < .07 - AB(v - .34) * .16) & (v > -.02))), bt=1.15)
G_('hero', ir=('blood', 'gred'), gl='#c01810', ga=.45, tr=('#ff5a38', '#c02818'))
G_('wander', op=.72, hair='hairdk', st=SIDE, ir=('bronze', 'ggold'), pu='round', gl='#c87818', ga=.32, tn=('#7a6450', .5), over=seq(top('straw', .30, .05, .06, 'wood')), top=.34, post=lambda im: [dots(im, [(x, y, 1)], '#a07a3c') for y in range(0, 26, 4) for x in range((y // 4) % 2 * 6, 720, 12)] and None)
G_('lampman', hair='hairdk', st=SIDE, ir=('gor', 'ggold'), pu='round', gl='#ffa030', ga=.55, tn=('#a07a58', .42), over=seq(top('straw', .31, .06, .06, 'wood')), top=.33, post=lambda im: [glowb(im, 150, 20, 90, '#ffb040', .5), glowb(im, 570, 20, 90, '#ffb040', .5), embers(im, 50, ['#ffc860', '#fff0b0', '#ff8a30'], 8)] and None)
G_('courier', hair='silver', brow='steel', st=FEW, ir=('gblue', 'gcyan2'), pu='round', gl='#4890ff', ga=.62, tn=('#a8bcf0', .62), over=top('deepb', .30, -.09, .055, 'silver'), top=.30, post=lambda im: [glowb(im, 360, 118, 300, '#3c78ff', .30, sy=.22), embers(im, 46, ['#70b0ff', '#d0e8ff', '#4878ff'], 6)] and None)
G_('shade', hair='bluh', st=FEW, ir=('gviol', 'gviol'), pu='slit', gl='#7038d8', ga=.6, tn=('#6068b0', .6), mid=low('black', -.30, 6), over=top('night', .34, -.10, .05, 'deepb'), top=.30, brow='night', tr=('#b080ff', '#5828a8'))
G_('ink', sk='#101014 #38383e #74747a #a8a8ac #dcdcde #ffffff', tn=None, hair='inkh', brow='inkh', wh='white', ir=('inkh', 'gwht'), pu='round', gl=None, li='inkh', lo='inkh', post=lambda im: [dots(im, [(int(x), int(y), int(s))], '#0a0a0c') for x, y, s in np.random.RandomState(5).uniform((0, 0, 1), (720, 120, 5), (70, 3))] and None)
G_('warlord', hair='hairdk', st=SIDE, ir=('gred', 'gor'), gl='#e02810', ga=.6, tn=('#8a5a58', .5), op=.86, mid=seq(low('plate', -.26, 4, .06), lambda e: [e.add(np.array([(s * x - .10, -.40), (s * x + .10, -.40), (s * x * 1.02, -.18)]), 'bone', .08, 'round', None, .22) for s in (1, -1) for x in (.55, .95)]), over=top('plate', .32, .08, .12, 'goldb'), top=.34, tr=('#ff7040', '#b01810'))
G_('saint', hair='hairdk', st=SIDE, ir=('gold', 'ggold'), pu='round', gl='#ffc040', ga=.42, tn=('#d8c0b0', .25), op=.9, over=lambda e: [e.add(np.array([(math.cos(a) * .1 + 0, .62), (math.cos(a) * 3.4 - .06, .62 - AB(math.sin(a)) * .0 + .10), (math.cos(a) * 2.4, .52)]), 'ggold', .03, 'flat', None, .2) for a in ()] + [e.add(np.array([(0, .50), (.055, .32), (0, .12), (-.055, .32)]), 'ggold', .04, 'round', None, .2)], post=lambda im: [glowb(im, 360, -10, 230, '#ffd070', .55)] and None)
G_('frostman', hair='whh', brow='whh', st=SIDE, ir=('gblue', 'gcyan2'), pu='round', gl='#3898e0', ga=.42, tn=('#8aa8d8', .5), over=top('fur', .28, .04, .0), top=.30, post=lambda im: [dots(im, [(int(x), int(y), int(s))], '#ffffff') for x, y, s in np.random.RandomState(8).uniform((0, 0, 1), (720, 120, 3.4), (80, 3))] and None)
def skull(e):
    for s in (1, -1): e.add(bez((s * .62, -.14, 1), (s * .80, .24), (s * 1.40, .34), (s * 1.98, .20), (s * 2.06, -.18), (s * 1.50, -.46), (s * .92, -.40), (s * .62, -.14, 1), n=10), 'ink', .02, 'smooth', .2, .10); e.add(circ((s * 1.32, -.04), .11), 'ggreen', .03, 'flat', None, .16); e.add(circ((s * 1.32, -.04), .05), 'white', .02, 'flat', None, .20)
    e.add(np.array([(-.10, -.62), (0, -.26), (.10, -.62)]), 'ink', .03, 'flat', None, .12)
G_('reaper', sk='#1c2420 #4a5048 #8a8c78 #c0bca0 #e4dcc0 #fbf6e0', tn=None, wh='ink', ir=None, brow=None, hair=None, li='ink', lo='ink', gl='#18c060', ga=.7, mid=skull, over=top('grave', .40, -.14, .06, 'moss' if 'moss' in ID else 'green'), top=.30, tr=('#70ffa0', '#107040'))
G_('icelord', hair='whh', brow='whh', ir=('gcyan2', 'gwht'), pu='none', gl='#40d0f0', ga=.55, tn=('#9ac0e8', .5), over=lambda e: [e.add(np.array([(x - .13, .80), (x + .13, .80), (x + d, .80 - l)]), 'ice', .10, 'ridge', None, .26) for x, d, l in ((-2.1, .06, .42), (-1.2, .04, .50), (-.4, .02, .62), (.4, -.02, .56), (1.2, -.04, .46), (2.1, -.06, .40))], tr=('#c0ffff', '#3090c0'), post=lambda im: crack(im, both([(0, 96), (60, 84), (120, 98), (150, 90)]), '#e8ffff', '#88c8f0'))
G_('fox', hair='whh', brow='whh', ir=('gor', 'gred'), gl='#f06018', ga=.5, tn=('#e0c8c8', .35), pre=paintv('#4a0610 #8c1020 #c41c28 #ec4038 #ff7858 #ffb090', lambda u, v: ((AB(u) > 1.92) & (AB(u) < 2.75) & (AB(v - .02 - (AB(u) - 1.92) * .30) < .10 * (1 - (AB(u) - 1.92) / .83))) | ((AB(AB(u) - 2.45) < .30 - AB(v + .22) * 2.4) & (AB(v + .22) < .05)) | (((u / .10) ** 2 + ((v - .34) / .10) ** 2) < 1), .8), li='crim', bt=.7)
G_('emperor', hair='whh', brow='whh', st=SIDE, ir=('gviol', 'ggold'), pu='star', gl='#e09818', ga=.4, tn=('#d8b8c8', .3), op=.84, over=seq(top('goldb', .44, .0, .05, 'gold', 'ridge'), lambda e: [e.add(np.array([(x - .10, .46), (x + .10, .46), (x, .24)]), 'goldb', .08, 'ridge', None, .26) for x in (-1.5, -.75, 0, .75, 1.5)] + [e.add(circ((0, .50), .07), 'gred', .05, 'round', None, .36)]))
G_('dragon', sk='#2a1006 #64300c #a8661a #d89a2c #f8d060 #fff6c0', tn=None, hair=None, brow='goldb', bt=1.35, wh='night', ir=('gred', 'gor'), gl='#ff7010', ga=.5, tr=('#ffd060', '#d04810'), mid=lambda e: None, pre=lambda im, u, v: _scales(im, u, v, '#5a2a0a'), over=lambda e: [e.add(np.array([(s * .18, .8), (s * .50, .8), (s * .62, .20), (s * .30, .06)]), 'scale', .10, 'ridge', None, .2) for s in (1, -1)] + [e.add(np.array([(-.12, .8), (.12, .8), (.05, -.10), (-.05, -.10)]), 'crim', .12, 'ridge', None, .26)])
def _scales(im, u, v, c, k=.20):
    a = u / k; r = np.floor(v / (k * .6)); a = a + (r % 2) * .5; fx = a - np.floor(a) - .5; fy = v / (k * .6) - r; z = ((fx * 1.9) ** 2 + (1 - fy) ** 2) > .98; im[z, :3] = (im[z, :3] * .35 + np.array(hexc(c)) * .65).astype(np.uint8); return im
G_('void', sk='#030208 #08060f #120d1e #201633 #38265a #6a48a0', tn=None, hair='void', brow='void', wh='ink', ir=('gviol', 'gwht'), pu='none', gl='#8030ff', ga=.75, li='ink', lo='ink', tr=('#d0a0ff', '#6020c0'), post=lambda im: crack(im, both([(214, 78), (190, 96), (196, 119)]) + both([(150, 40), (110, 22), (84, 30), (40, 6)]) + both([(330, 0), (344, 24), (338, 40)]), '#e0c0ff', '#7028d8', '#6020d0'))
G_('tiger', hair='hairdk', st=FEW, brow='hairdk', bt=1.3, ir=('gor', 'ggold'), pu='round', gl='#e88018', ga=.42, tn=('#a87860', .4), pre=paintv('#0c0608 #1c0a0c #300e12 #4c141a #701c24 #9c2c30', lambda u, v: (AB(u) > .55) & (AB(u) < 2.6) & (v < -.22) & (np.sin(AB(u) * 13 + v * 9) > .62)), over=seq(top('foxo', .42, -.06, .0), lambda e: [e.add(np.array([(x - .10, .46), (x + .10, .46), (x + .01, .46 - l)]), 'bone', .09, 'round', None, .28) for x, l in ((-2.5, .22), (-1.9, .16), (-.95, .34), (-.45, .14), (0, .12), (.45, .14), (.95, .34), (1.9, .16), (2.5, .22))] + [e.add(strip(bez((x, .9), (x * .96, .64), (x * .90, .47)), (.16, .12, .02)), 'ink', .04, 'smooth', None, .26) for x in (-3.2, -2.4, -1.5, 1.5, 2.4, 3.2)]))
G_('spider', hair='vioh', brow='vioh', wh='ink', ir=('crim', 'gred'), pu='round', gl='#d01838', ga=.6, tn=('#b8a0c8', .4), li='vioh', over=lambda e: [e.add(circ((s * x, y), r), 'gred', .06, 'round', None, .24) for s in (1, -1) for x, y, r in ((.36, .30, .085), (.70, .44, .065), (.20, .48, .05))] + [e.add(circ((s * x - .02, y + .02), .018), 'white', .02, 'flat', None, .34) for s in (1, -1) for x, y in ((.36, .30), (.70, .44), (.20, .48))])
G_('thunder', sk='#0a1640 #183070 #2c54a8 #5088d8 #90c0f4 #d8f0ff', tn=None, hair='whh', brow='whh', wh='night', ir=('ggold', 'gwht'), pu='none', gl='#ffe060', ga=.55, bt=1.2, tr=('#fff4b0', '#f0b020'), post=lambda im: crack(im, both([(196, 40), (150, 16), (120, 30), (60, 4)]) + both([(240, 86), (262, 104), (250, 119)]), '#ffffff', '#ffd040', '#ffd040'))
G_('smith', hair='hairdk', st=SIDE, ir=('gor', 'gor'), pu='round', gl='#f07018', ga=.5, tn=('#6a4a48', .6), mid=seq(low('plate', -.24, 3, .10), lambda e: [e.add(circ((x, -.42), .05), 'steel', .06, 'round', None, .24) for x in (-2.2, -1.2, 1.2, 2.2)]), over=lambda e: e.add(strip(bez((-3.9, .46), (0, .54), (3.9, .46)), .20), 'crim', .07, 'round', None, .2), post=lambda im: spark(im, 46, ['#ffb040', '#ff7018', '#ffe090'], 4))
G_('rainy', hair='bluh', brow='bluh', ir=('gblue', 'gcyan2'), pu='round', gl='#3890e8', ga=.4, tn=('#a0b0e0', .42), post=lambda im: [[dots(im, [(x + i // 5, y + i, 1)], '#c8e8ff') for i in range(14)] for x, y in np.random.RandomState(3).randint((0, -8), (720, 110), (46, 2))] and None)
G_('crane', sk='#5a6078 #98a0b8 #c8d0e0 #e8ecf4 #fafcff #ffffff', tn=None, hair=None, brow=None, wh='ink', ir=('crim', 'gred'), pu='round', gl='#d02018', ga=.45, li='ink', lo='ink', pre=paintv('#2a040c #5c0a14 #a01820 #d83028 #f86048 #ffa080', lambda u, v: v > .24 + .10 * np.cos(u * 1.6) + np.clip(AB(u) - 1.6, 0, 3) ** 2 * .22, .66), over=lambda e: e.add(np.array([(-.24, .30), (0, .42), (.24, .30), (.10, -.9), (-.10, -.9)]), 'goldb', .16, 'ridge', None, .2), post=lambda im: [[dots(im, [(360 + s * (170 + k * 34 + i), 70 + k * 7 + i // 3, 1)], '#a8b0c8') for i in range(40)] for s in (1, -1) for k in range(6)] and None)
def basket(im):
    h, w = im.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; a = ((xx + (yy // 9 % 2) * 9) // 9 % 2 == 0); v = .42 + .30 * np.sin((yy % 9) / 9 * np.pi) * 1.0 + np.where(a, .16, -.10) + (fbm(w, h, 60, 40, 4, 3) - .5) * .3; C = rampd(np.clip(v, 0, 1), pal('#2a1c0c #5a4018 #8c6828 #bc9444 #e4c478 #f8e8b0'), .6); sl = (AB(yy - 60) < 26) & (xx % 24 > 7) & (AB(xx - 360) < 250); im[~sl, :3] = C[~sl]; sh = sl & ((yy < 37) | (xx % 24 < 10)); im[sh, :3] = (im[sh, :3] * .3).astype(np.uint8)
G_('mute', tn=('#604838', .75), hair=None, ir=('gor', 'ggold'), pu='round', gl='#f0a020', ga=.7, post=basket)
G_('clay', sk='#2a100a #5a2816 #8c4426 #b8653a #dc9058 #f8c890', tn=None, hair=None, brow='terra', wh='ink', ir=('gcyan2', 'gcyan2'), pu='ring', gl='#20c8c8', ga=.5, li='terra', lo='terra', tr=('#90ffff', '#108890'), post=lambda im: crack(im, both([(300, 0), (286, 26), (300, 44)]) + both([(206, 84), (170, 98), (176, 119)]) + both([(120, 60), (76, 70), (40, 52), (0, 64)]), '#1c0a06', '#6a3018'), over=lambda e: [e.add(np.array([(0, .50), (.10, .36), (0, .22), (-.10, .36)]), 'gcyan2', .06, 'ridge', None, .2)] + [e.add(circ((s * 2.35, -.34), .07), 'jadec', .06, 'round', None, .2) for s in (1, -1)])
G_('faces', sk='#58506a #a098ac #d8d0d8 #f4eef0 #ffffff #ffffff', tn=None, hair=None, brow='ink', bt=1.5, ir=('gold', 'ggold'), pu='round', gl='#e0a020', ga=.3, pre=paintv('#2a0410 #5c0a1c #a01428 #d82434 #f85048 #ff9078', lambda u, v: ((((AB(u) - 1.36) / 1.12) ** 2 + ((v - .02) / .40) ** 2) < 1) | (AB(u) < .05 + .13 * np.clip((v + .12) / .7, 0, 1) ** 1.6 * (v > -.12)) | ((AB(v + .46 - .10 * np.cos(u * 5)) < .035) & (AB(u) > .5)), .70), over=lambda e: [e.add(strip(bez((s * 2.5, .56), (s * 2.95, .34), (s * 2.75, .06), (s * 2.45, .16), (s * 2.6, .30)), (.02, .09, .08, .05, .02)), 'gold', .04, 'round', None, .1) for s in (1, -1)])
G_('venom', hair='vioh', brow='vioh', ir=('jadec', 'ggreen'), gl='#20b050', ga=.5, tn=('#b098c0', .4), li='vioh', over=lambda e: [e.add(strip(bez((-3.9, -.30), (-2.5, -.52), (-1.0, -.38), (.4, -.56), (1.8, -.40), (3.9, -.62)), (.24, .26, .27, .26, .24)), 'ggreen' if 0 else 'green', .10, 'round', None, .2, scalep('green', 'jadec', .10))])
def talis(e):
    P = np.array([(.72, .9), (1.98, .9), (1.94, -.9), (.76, -.9)]); e.add(P, 'paper', .05, 'smooth', .05, .26)
    for q in (((1.0, .34), (1.7, .36)), ((1.36, .54), (1.34, -.44)), ((.98, .06), (1.72, .08)), ((1.06, -.22), (1.30, -.12), (1.02, -.44)), ((1.62, -.14), (1.42, -.24), (1.70, -.46))): e.add(strip(bez(*q), (.05, .10, .07)), 'crim', .02, 'flat', None, .33)
G_('scribe', hair='hairdk', ir=('inkh', 'gwht'), pu='round', gl='#8090b8', ga=.3, tn=('#c8b8a8', .3), over=talis)
G_('star', hair='whh', brow='whh', st=SIDE, ir=('deepb', 'gblue'), pu='star', pm='white', gl='#4080f8', ga=.5, tn=('#a8b8e8', .42), post=lambda im: [dots(im, [(int(x), int(y), int(s))], '#ffffff') for x, y, s in np.random.RandomState(12).uniform((0, 0, 1), (720, 50, 3), (40, 3))] and [crack(im, [p], '#ffffff', None, '#4080ff', 1) for p in ([(40, 20), (96, 44), (150, 18)], [(680, 14), (620, 40), (566, 16)])] and None)
def porce(im, u, v): z = ((np.sin(u * 7 + np.sin(v * 9) * 1.3) * np.sin(v * 13 + u * 2.1)) > .62) & (AB(u) > 1.9); im[z, :3] = (im[z, :3] * .25 + np.array(hexc('#2450b0')) * .75).astype(np.uint8); return im
G_('tenth', sk='#28345c #5a6c9c #9cb0d4 #ccdaf0 #ecf4ff #ffffff', tn=None, hair='bluh', brow='bluh', st=SIDE, ir=('deepb', 'gblue'), pu='round', gl='#3870e0', ga=.35, pre=porce, post=lambda im: crack(im, both([(330, 0), (318, 30), (338, 58), (322, 90), (336, 119)])[:1] + [[(498, 84), (530, 100), (524, 119)], [(560, 40), (610, 26), (640, 40), (719, 20)], [(120, 0), (140, 28), (110, 50)]], '#fff0a0', '#c88a1c', '#f0b030'))
G_('melt', hair='hairdk', st=SIDE, ir=('gor', 'ggold'), pu='slit', gl='#ff6a18', ga=.55, tn=('#706070', .55), mid=low('plate', -.27, 5, .10), over=lambda e: [e.add(np.array([(x - .09, .95), (x + .09, .95), (x + d, .95 - l)]), m, .10, 'ridge', None, .26) for x, d, l, m in ((-2.6, .20, .56, 'steel'), (-1.7, .14, .62, 'silver'), (-.9, .06, .56, 'gor'), (-.2, .02, .70, 'steel'), (.5, -.04, .58, 'silver'), (1.3, -.10, .64, 'steel'), (2.2, -.18, .58, 'gor'))], tr=('#ffc060', '#d04010'), post=lambda im: crack(im, both([(230, 82), (214, 100), (226, 119)]), '#ffe080', '#f06018', '#ff7018'))
# ── владыки ──
def visor(e):
    e.add(rect(-3.9, -1, 3.9, 1), 'bronze', .10, 'round', .3, 0); e.add(np.vstack([bez((-2.9, .06), (-1.4, .20), (0, .14), (1.4, .20), (2.9, .06)), bez((2.9, -.06), (1.4, -.20), (0, -.10), (-1.4, -.20), (-2.9, -.06))]), 'ink', .02, 'flat', None, .12)
    for x in (-3.3, -2.2, -1.1, 0, 1.1, 2.2, 3.3): e.add(circ((x, .42), .05), 'goldb', .05, 'round', None, .14); e.add(circ((x, -.42), .05), 'goldb', .05, 'round', None, .14)
    for s in (1, -1): e.add(bez((s * .86, -.03, 1), (s * 1.3, .09), (s * 1.86, .03, 1), (s * 1.3, -.10), (s * .86, -.03, 1), n=8), 'gred', .02, 'flat', None, .16); e.add(circ((s * 1.32, -.0), .055), 'white', .02, 'flat', None, .2)
def forged(im):
    h, w = im.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; n = fbm(w, h, 26, 14, 9, 4); k = .72 + (n - .5) * 1.1 + .5 * np.exp(-((xx - 360) / 9.) ** 2) - .3 * np.exp(-((xx - 374) / 10.) ** 2); m = AB(yy - 60) > 22 + 0 * xx; im[...] = np.clip(im * np.where(m, k, 1)[..., None], 0, 255).astype(np.uint8)
    for x, y, l, a in ((90, 20, 46, .3), (560, 96, 60, -.2), (250, 14, 30, .5), (640, 22, 34, .7), (140, 100, 40, -.4)): [dots(im, [(x + i, y + i * a, 2 if i < l / 2 else 1)], '#f0d090' if i % 3 else '#fff0c0') for i in range(l)]
    for x in (228, 492): glowb(im, x, 60, 150, '#f02010', .6, sy=.5)
G_('b_ba', two=False, hair=None, gl=None, mid=visor, post=forged)
G_('b_rain', ir=('gblue', 'gblue'), pu='round', gl='#3070c0', ga=.4, tn=('#7088b0', .5), op=.82, over=seq(top('orange', .30, .10, .07, 'crim'), lambda e: [e.add(strip([(x * .5, .9), (x, .30)], .03), 'crim', .04, 'round', None, .28) for x in (-3.4, -2.4, -1.4, -.45, .45, 1.4, 2.4, 3.4)]), top=.36, post=GZ['rainy']['post'])
def wrink(im):
    for s in (1, -1):
        for k in range(4): [dots(im, [(360 + s * (252 + i), 60 + (k - 1.5) * (4 + i * .22), 1)], '#6a4038') for i in range(46)]
        for k in range(3): [dots(im, [(360 + s * (60 + i), 12 + k * 9 + 3 * math.sin(i * .06), 1)], '#7a4c40') for i in range(0, 110)]
G_('b_abbot', hair=None, brow='whh', bt=1.7, wh='milk', ir=('silver', 'gwht'), pu='none', gl='#b8c8e8', ga=.34, tn=('#c0a898', .25), op=.62, post=wrink)
G_('b_actor', sk='#2c2c48 #5c5c80 #9494b4 #c4c4dc #e8e8f4 #ffffff', tn=None, hair=None, brow='ink', bt=.8, wh='ink', ir=('ink', 'gviol'), pu='none', is_=.6, gl='#7828c0', ga=.35, li='ink', lo='ink', mid=lambda e: [e.add(strip(bez((s * x, -.18), (s * (x + .02), -.44), (s * x, -.9)), (.07, .10, .03)), 'crim', .03, 'round', None, .1) for s in (1, -1) for x in (1.16, 1.46)], post=lambda im: crack(im, [[(410, 0), (398, 30), (416, 62), (404, 119)]], '#14101c', '#50486c'))
G_('b_general', hair=None, brow='ash', bt=1.4, ir=('crim', 'gred'), pu='round', gl='#c02010', ga=.45, tn=('#8a6860', .4), op=.72, over=seq(top('steel', .28, .06, .12, 'goldb')), top=.34, post=lambda im: (wrink(im), crack(im, [[(560, 20), (520, 62), (500, 119)]], '#f0b8a0', '#7a2c28', None, 2)) and None)
G_('b_yin', hair='whh', brow='whh', st=SIDE, ir=('gblue', 'gwht'), pu='round', gl='#58a0f0', ga=.45, tn=('#d0c8d8', .25), op=.84, over=lambda e: [e.add(strip(bez((-3.9, .52), (0, .40), (3.9, .52)), .16), 'goldb', .08, 'round', None, .22), e.add(np.array([(0, .60), (.13, .40), (0, .16), (-.13, .40)]), 'gblue', .08, 'ridge', None, .32)], tr=('#d0ecff', '#3870c0'))
def dragon_(im):
    h, w = H_, W_; yy, xx = np.mgrid[0:h, 0:w]; u, v = (xx - w / 2) / 100, (h / 2 - yy) / 100; sh = .52 + .3 * v - .25 * np.exp(-((u / 1.7) ** 2 + (v / .5) ** 2)) + (fbm(w, h, 40, 20, 3, 3) - .5) * .3; im = np.zeros((h, w, 4), np.uint8); im[..., :3] = rampd(np.clip(sh, 0, 1), pal('#3a0a08 #7a1810 #b8341c #e0682c #f8a848 #ffe08a'), .8); im[..., 3] = 255; im = _scales(im, u, v, '#3a0808', .30); e = Rel()
    e.add(bez((-1.9, -.10, 1), (-.9, .40), (.5, .46), (1.9, .10, 1), (.8, -.42), (-.6, -.44), (-1.9, -.10, 1), n=12), 'ink', .03, 'smooth', .1, .06); e.add(bez((-1.66, -.08, 1), (-.8, .32), (.45, .38), (1.66, .09, 1), (.7, -.34), (-.55, -.36), (-1.66, -.08, 1), n=12), 'ggold', .03, 'smooth', .3, .10); e.add(circ((0, .01), (.52, .36)), 'gor', .02, 'flat', None, .14); e.add(circ((0, .01), (.42, .33)), 'gold', .02, 'flat', None, .15); e.add(circ((0, .01), (.075, .33)), 'ink', .02, 'flat', None, .2); e.add(circ((.18, .17), .07), 'white', .02, 'flat', None, .25)
    for x, d, l in ((-3.3, .5, .7), (-2.6, .5, .6), (-1.6, .4, .44), (-.5, .3, .38), (.7, .3, .40), (1.8, .4, .5), (2.8, .5, .66)): e.add(np.array([(x - .26, .95), (x + .26, .95), (x + d, .95 - l)]), 'goldb', .12, 'ridge', None, .26)
    s = e.draw(w, h, 100, (w / 2, h / 2), 0, 4); d = np.hypot((xx - 360) / 62., (yy - 60) / 40.); an = np.arctan2((yy - 60) * 1.5, xx - 360); st = np.interp(an, np.linspace(-np.pi, np.pi, 91), np.append(np.random.RandomState(4).uniform(-1, 1, 90), 0)); m = (np.isin(e.oi, [ID['ggold'], ID['gor'], ID['gold']])) & (AB(xx - 360) < 166); v = np.where(d < 1, .96 - .62 * d + st * .20 * d, .50 - .20 * (d - 1) + (fbm(w, h, 16, 8, 6, 3) - .5) * .5); C = rampd(np.clip(v, 0, 1), pal('#4a0c04 #a82c08 #f07010 #ffb030 #ffe27a #fffbe0'), .8); s[m, :3] = C[m]; r = m & (AB(d - 1) < .05); s[r, :3] = hexc('#5a1404'); over(im, s, 0, 0); im = im[..., :3]; return glowb(im, 360, 60, 150, '#ff9020', .30, sy=.7)
G_('b_lung', two=False, hair=None, gl=None, post=lambda im: dragon_(im))
def grille(e):
    e.add(rect(-3.9, -1, 3.9, 1), 'plate', .10, 'round', .3, 0); e.add(np.vstack([bez((-3.0, .16), (0, .26), (3.0, .16)), bez((3.0, -.20), (0, -.12), (-3.0, -.20))]), 'gor', .02, 'flat', None, .12)
    for i in range(13): x = -2.8 + i * 5.6 / 12; e.add(np.array([(x - .17, .32), (x + .17, .32), (x, -.04 - .05 * (i % 2))]), 'plate', .10, 'ridge', None, .2); e.add(np.array([(x + .06, -.34), (x + .40, -.34), (x + .23, -.02 + .05 * (i % 2))]), 'plate', .10, 'ridge', None, .18)
    for x, d, m in ((-3.4, .3, 'steel'), (-2.0, .2, 'gor'), (-.8, .1, 'silver'), (.6, -.1, 'steel'), (1.9, -.2, 'silver'), (3.2, -.3, 'gor')): e.add(np.array([(x - .12, 1.0), (x + .12, 1.0), (x + d, .34)]), m, .10, 'ridge', None, .3)
G_('b_melt', two=False, hair=None, gl=None, mid=grille, post=lambda im: [glowb(im, 360, 62, 330, '#ff6a10', .55, sy=.26), spark(im, 60, ['#ffb040', '#ff7018', '#ffe090'], 9)] and None)
G_('teach', hair='whh', brow='whh', ir=('gviol', 'gwht'), pu='ring', gl='#8a48f0', ga=.55, tn=('#c4b4cc', .30), op=.80, tr=('#d8b0ff', '#6028c0'), post=lambda im: crack(im, [[(512, 88), (530, 104), (522, 119)], [(560, 30), (604, 18), (640, 34), (700, 12)]], '#f0e0ff', '#8a48f0', '#7030e0', 1))
G_('b_god', sk='#120f18 #28232f #473f4e #6d6472 #9a909c #d0c8d0', tn=None, hair='whh', brow='whh', bt=1.2, wh='ink', ir=('gviol', 'gwht'), pu='round', is_=1.12, gl='#8a38ff', ga=.7, li='ink', lo='ink', op=.86, tr=('#e0c0ff', '#6a20d8'), post=lambda im: crack(im, both([(214, 80), (196, 98), (204, 119)]) + both([(262, 82), (270, 102), (258, 119)]) + [[(360, 0), (350, 22), (366, 44), (354, 70), (364, 96), (356, 119)]] + both([(120, 60), (74, 72), (30, 58), (0, 66)]), '#f4e8ff', '#8a48f0', '#7028f0', 1))
# ── прошлые жизни сторожа ──
def scar(P, a='#f0b8a0', b='#7a2c28'): return lambda im: crack(im, [P], a, b, None, 2)
scarf = low('red', -.44, 5, .05)
G_('b_boy', hair='bark', brow='bark', bt=.7, ir=('bark', 'bronze'), pu='round', is_=1.22, op=1.25, gl='#c08050', ga=.2, tn=('#d8b098', .2), over=scarf, st=((-3.4, -2.7, .5, 1), (-2.6, -2.2, .3, .8), (-1.7, -1.5, .3, .6), (-.8, -.5, .4, .7), (0, .2, .3, .5), (.8, .6, .3, .7), (1.7, 1.5, .3, .5), (2.7, 2.3, .34, .9), (3.5, 2.9, .5, 1)))
G_('b_old', hair='whh', brow='whh', bt=1.5, st=FEW, ir=('ash', 'silver'), pu='round', gl='#a0a8c0', ga=.2, tn=('#b89888', .3), op=.55, over=scarf, post=wrink)
G_('b_sol', hair=None, brow='hairdk', ir=('blue', 'gblue'), pu='round', gl='#5080c0', ga=.25, tn=('#a07860', .4), op=.85, over=seq(top('steel', .32, .05, .10, 'silver'), scarf), top=.34, post=scar([(170, 34), (206, 74), (214, 112)]))
G_('b_thi', hair='night', brow='night', st=FEW, ir=('jade', 'ggreen'), pu='slit', gl='#30a060', ga=.35, tn=('#605868', .55), op=.72, mid=low('black', -.24, 5), over=seq(top('night', .32, -.08, .0), lambda e: scarf(e)), top=.30)
G_('b_poe', hair='inkh', brow='inkh', bt=.6, st=LONG, ir=('violet', 'gviol'), pu='round', gl='#9070c0', ga=.25, tn=('#e0c8c0', .2), op=.66, over=scarf, post=lambda im: [dots(im, [(int(x), int(y), int(s))], '#0c0a14') for x, y, s in np.random.RandomState(21).normal((556, 88, 2), (22, 9, 1.4), (26, 3))] and None)
G_('b_ron', hair='hairdk', st=SIDE, ir=('bronze', 'gor'), pu='slit', gl='#d06818', ga=.4, tn=('#705848', .5), op=.68, over=seq(top('straw', .24, .08, .08, 'wood'), scarf), top=.30, post=scar([(470, 40), (520, 70), (580, 84)]))
G_('b_but', hair=None, brow='black', bt=2.0, ir=('blood', 'gred'), pu='round', is_=.8, gl='#b01c10', ga=.4, tn=('#b07868', .3), op=.78, over=scarf, post=lambda im: (scar([(420, 0), (470, 50), (520, 110)])(im), [dots(im, [(int(x), int(y), int(s))], '#8c1420') for x, y, s in np.random.RandomState(31).normal((150, 60, 2.6), (60, 30, 1.5), (40, 3))]) and None)
def names(): return list(GZ)
if __name__ == '__main__':
    L = [a for a in sys.argv[1:] if a != 'sheet'] or names(); S = []
    for n in L:
        im = draw(n); Image.fromarray(im).save(f'/home/claude/blade/web/c/g_{n}.webp', lossless=True, quality=100, method=6); q = im[..., ::-1].copy(); cv2.putText(q, n, (6, 14), 0, .45, (255, 255, 255), 1); S.append(q)
    if len(S) % 2: S.append(np.zeros_like(S[0]))
    cv2.imwrite('/tmp/gz.png', np.vstack([np.hstack(S[i:i + 2]) for i in range(0, len(S), 2)])); print(len(L))
