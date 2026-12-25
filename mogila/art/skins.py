# Облики героя: те же движения, другой человек. Каждый облик — своя фигура, ткань, головной убор и вещи за спиной
from past import *
import past, sys
from tome import bust
newr = ext
Wv = WGT; Wv[ID['gcyan']] = 3; Wv[ID['goldb']] = 1.6; Wv[ID['scale']] = 1.2
def coat(L, m, mb, tr, **k): return dict(dict(len=L, m=m, mb=mb, trim=tr, tw=.08, te=.05, flare=.22, open=.28), **k)
def slv(m, mb, tr, r=.18): return dict(sl=dict(d='L', r=r, m=m, mb=mb, trim=tr), sr=dict(d='R', r=r, m=m, mb=mb, trim=tr))
def cape(m, mb=None, tr=None, w=.56, L=1.30, mw=6, n=14, **k): return dict(dict(bone='spine01', at=(0, .135, .02), dir=(0, .45, -1), wd=(-1, 0, 0), w=w, len=L, n=n, mw=mw, m=m, mb=mb or m, np=2, dr=2.2), **(dict(trim=tr, tw=.07, te=.06) if tr else {}), **k)
def ribbon(sd, m, L=1.7, w=.085, tr=None, **k): return dict(dict(bone='spine01', at=(sd * .13, .11, .05), dir=(sd * .3, 1, .25), wd=(.2, 0, 1), w=w, len=L, n=18, m=m, tip=.35, dr=4.2), **(dict(trim=tr, tw=.10) if tr else {}), **k)
def fur(m='fur', R=(.185, .155), r=.058, z=-.045, y=.015, bone='spine01', drop=.055, sd=2):
    def b(h, s):
        k = h.k; c = h.H['neck01'] + np.array([0, y, z]) * k; rg = np.random.RandomState(sd); n = 26; a = np.linspace(0, 2 * np.pi, n + 1); P = np.array([c + np.array([math.sin(t) * R[0], -math.cos(t) * R[1], -drop * (1 + math.cos(t)) * .5 + .012 * math.sin(5 * t)]) * k for t in a]); V, T = tube(P, r * k, 9, up=(0, 0, 1)); q = V - np.repeat(P, 9, 0); V = np.repeat(P, 9, 0) + q * rg.uniform(.74, 1.42, len(V))[:, None]; return [(V, T, m, True)]
    return at_bone(bone, b)
def spikes(L, m, bone='head'):
    """корона из шипов/рогов: L = [(точка, направление, длина, радиус)] в осях головы"""
    def b(h, s):
        k = h.k; o = []
        for p, d, ln, r in L:
            P = np.array([np.array(p, float) + nz(np.array(d, float)) * ln * t for t in (0, .45, 1)]) * k + h.H[bone]
            if bone == 'head': P = s.hc + (P - s.hc) * s.hs
            V, T = tube(P, np.array([r, r * .62, .002]) * k, 5, up=(.2, 1, .1)); o.append((V, T, m, True))
        return o
    return at_bone(bone, b)
def crown_ring(m='goldb', r=.108, z=.055, hh=.03):
    def b(h, s): k = h.k; c = h.H['head'] + np.array([0, .015, z + .06]) * k; c = s.hc + (c - s.hc) * s.hs; V, T = lathe([(r, 0), (r + .006, hh)], c, 18, k=k); return [(V, T, m, True)]
    return at_bone('head', b)
def dhorns(m='goldb', k_=1., up=.20, back=.26, out=.05):
    """рога дракона: назад и вверх, с отростком"""
    def b(h, s):
        k = h.k; o = []; c = h.H['head']
        for sd in (1, -1):
            for pts, rr in (([(.055, .02, .165), (.085, .08, .235), (.10 + out, .08 + back * .55, .27 + up * .4), (.09 + out, .08 + back, .27 + up)], (.026, .023, .016, .003)), ([(.093, .11, .25), (.12 + out, .15, .33), (.115 + out, .16, .39)], (.014, .010, .002))): P = np.array([(sd * x, y, z) for x, y, z in pts]) * k * np.array([1, 1, 1]) + c; P = c + (P - c) * k_; P = s.hc + (P - s.hc) * s.hs; V, T = tube(P, np.array(rr) * k * k_, 6, up=(0, .3, 1)); o.append((V, T, m, True))
        return o
    return at_bone('head', b)
def ears(m='milk', m2='foxo'):
    def b(h, s):
        k = h.k; o = []; c = h.H['head']
        for sd in (1, -1):
            A = np.array([(sd * .030, .0, .185), (sd * .098, .02, .150), (sd * .098, -.02, .320), (sd * .060, .055, .165)]) * k + c; A = s.hc + (A - s.hc) * s.hs; o.append((A, np.array([(0, 1, 2), (1, 3, 2), (3, 0, 2)]), m, True)); B = A[:3] + np.array([0, -.006, 0]) * k; q = B.mean(0); o.append((q + (B - q) * .62, np.array([(0, 1, 2)]), m2, True))
        return o
    return at_bone('head', b)
def sidemask(m='milk', m2='red'):
    """маска лисы сбоку на голове"""
    def b(h, s):
        k = h.k; c = h.H['head'] + np.array([-.118, .035, .105]) * k; c = s.hc + (c - s.hc) * s.hs; q = lambda y, z, x=0.: c + np.array([x, y, z]) * k; o = [(np.array([q(-.075, .05), q(.075, .05), q(.06, -.02), q(.0, -.085, -.02), q(-.06, -.02), q(0, .0, -.028)]), np.array([(5, 0, 1), (5, 1, 2), (5, 2, 3), (5, 3, 4), (5, 4, 0)]), m, True), (np.array([q(-.075, .045), q(-.03, .05), q(-.068, .115)]), np.array([(0, 1, 2)]), m, True), (np.array([q(.075, .045), q(.03, .05), q(.068, .115)]), np.array([(0, 1, 2)]), m, True)]
        for sd in (-1, 1): o.append((np.array([q(sd * .052, .022, -.024), q(sd * .018, .004, -.031), q(sd * .046, .004, -.026)]), np.array([(0, 1, 2)]), m2, True))
        return o
    return at_bone('head', b)
def tails(n=9, L=1.22, m='milk', m2='foxo', r=.074):
    """девять хвостов веером в плоскости экрана: от пояса назад и вверх"""
    o = []
    for i in range(n):
        q = i / (n - 1); a = -.30 + 1.85 * q; u = nz(np.array([.34 * math.sin(i * 2.4), math.cos(a), math.sin(a)])); P = []; k = 11; l = L * (1 - .16 * abs(q - .45) * 2)
        for j in range(k): t = j / (k - 1); b = .22 * math.sin(t * 2.6) * (1 if q > .4 else .6); P.append(np.array([.0, .09, -.03]) + u * l * t + np.array([0, -math.sin(a), math.cos(a)]) * b)
        o.append(dict(p=P, bone='spine05', r=r, prof=[.20, .42, .72, .95, 1.04, 1.0, .84, .58, .28, .06], m=m, m2=m2, t2=.68, np=7, bend=1e-6, dr=2.4, kk=8))
    return o
def shards(n=6, m='gviol', R=.36, L=.40, w=.045, a=1.25, z=.10, y=.24, zig=.25, sd=3):
    """осколки клинков, что висят за спиной веером"""
    def b(h, s):
        k = h.k; o = []; c = h.H['spine01'] + np.array([0, y, z]) * k; rg = np.random.RandomState(sd)
        for i in range(n):
            t = -a + 2 * a * i / (n - 1); d = np.array([math.sin(t), 0, math.cos(t)]); q = np.array([d[2], 0, -d[0]]); r0 = R * (1 + zig * (i % 2) * .6); l = L * rg.uniform(.8, 1.15); p = c + d * r0 * k; V = np.array([p, p + (d * l * .35 + q * w) * k, p + d * l * k, p + (d * l * .30 - q * w) * k, p + np.array([0, -.02, 0]) * k + d * l * .33 * k]); o.append((V, np.array([(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]), m, True))
        return o
    return at_bone('spine01', b)
def disc(m='goldb', R=.36, w=.022, z=.30, y=.16, rays=0, m2=None):
    """нимб за спиной"""
    def b(h, s):
        k = h.k; c = h.H['spine01'] + np.array([0, y, z]) * k; n = 40; a = np.linspace(0, 2 * np.pi, n + 1); P = np.array([c + np.array([math.sin(t), 0, math.cos(t)]) * R * k for t in a]); V, T = tube(P, w * k, 5, up=(0, 1, 0)); o = [(V, T, m, True)]
        for i in range(rays): t = i / rays * 2 * np.pi; d = np.array([math.sin(t), 0, math.cos(t)]); q = np.array([d[2], 0, -d[0]]); L_ = .13 if i % 2 else .08; o.append((np.array([c + (d * (R + .02) + q * .022) * k, c + d * (R + .02 + L_) * k, c + (d * (R + .02) - q * .022) * k]), np.array([(0, 1, 2)]), m2 or m, True))
        return o
    return at_bone('spine01', b)
def poles(m='bark', tip='goldb', x=.13, L=1.02):
    def b(h, s):
        k = h.k; o = []
        for sd in (1, -1): c = h.H['spine01'] + np.array([sd * x, .16, -.25]) * k; d = nz(np.array([sd * .10, .16, 1.])); P = np.array([c, c + d * L * k]); V, T = tube(P, .013 * k, 6, up=(0, 1, 0)); o.append((V, T, m, True)); V, T = lathe([(.002, .10), (.022, .04), (.004, 0)], c + d * L * k, 6, k=k); o.append((V, T[:, ::-1], tip, True))
        return o
    return at_bone('spine01', b)
def flag(sd, m, tr, x=.13): return dict(bone='spine01', at=(sd * (x + .098), .16 + .148, .69), dir=(-.15, 1, -.12), wd=(sd * .1, .16, 1), w=.36, len=.42, n=8, mw=5, m=m, trim=tr, te=.12, tw=.12, np=1, dr=3.)
def furhat(m='deepb', f='fur', tr='silver'):
    def b(h, s):
        k = h.k; c = h.H['head'] + np.array([0, .018, .13]) * k; c = s.hc + (c - s.hc) * s.hs; o = []; V, T = lathe([(.01, .165), (.06, .150), (.105, .10), (.120, .03)], c, 16, k=k); mm = np.where((np.arange(len(T)) // 2) % 4 == 0, ID[tr], ID[m]); o.append((V, T[:, ::-1], mm, True)); a = np.linspace(0, 2 * np.pi, 23); P = np.array([c + np.array([math.sin(t) * .118, -math.cos(t) * .122, .012]) * k * 1.0 for t in a]); V, T = tube(P, .040 * k, 8, up=(0, 0, 1)); rg = np.random.RandomState(5); q = V - np.repeat(P, 8, 0); V = np.repeat(P, 8, 0) + q * rg.uniform(.8, 1.25, len(V))[:, None]; o.append((V, T, f, True)); return o
    return at_bone('head', b)
def ghood(m, z=.13):
    """глубокий капюшон с открытым лицом и острым верхом"""
    def b(h, s): k = h.k; c = h.H['head'] + np.array([0, .03, z]) * k; c = s.hc + (c - s.hc) * s.hs; V, T = lathe([(.01, .205), (.05, .175), (.108, .115), (.142, .02), (.145, -.08), (.175, -.17)], c, 18, k=k); V[:, 1] += np.clip((V[:, 2] - c[2]) / k, 0, .3) * .25 * k; f = V[T].mean(1); keep = ~((f[:, 1] < c[1] - .055 * k) & (f[:, 2] < c[2] + .085 * k) & (np.abs(f[:, 0] - c[0]) < .10 * k)); return [(V, T[:, ::-1][keep], m, True)]
    return at_bone('head', b)
def hipgourd(m='ochre'):
    def b(h, s): k = h.k; c = h.H['upperleg01.R'] + np.array([-.13, -.02, .02]) * k; V, T = lathe([(.002, -.13), (.048, -.115), (.060, -.07), (.044, -.03), (.024, -.008), (.032, .02), (.030, .040), (.012, .06), (.002, .07)], c, 10, k=k); return [(V, T[:, ::-1], m, True)]
    return at_bone('spine05', b)
def skull(s, c, fg, M):
    f = (fg == 0) & (c[:, 1] < s.yb + .03) & (c[:, 2] - s.ze > -.13) & (c[:, 2] - s.ze < .09); M[f] = ID['bone']; ax = np.abs(c[:, 0]); z = c[:, 2] - s.ze
    M[f & (ax > .012) & (ax < .056) & (np.abs(z - .002) < .022)] = ID['ink']; M[f & (ax < .010) & (z > -.052) & (z < -.028)] = ID['ink']; M[f & (ax < .040) & (z > -.092) & (z < -.066) & (np.sin(c[:, 0] * 420) > .0)] = ID['ink']
def cracks(gm, dens=.93, parts=(2, 3, 4, 7)):
    def f(s, c, fg, M): v = np.sin(c[:, 2] * 46 + np.sin(c[:, 0] * 38 + c[:, 1] * 21) * 2.4) * np.cos(c[:, 0] * 30 + c[:, 2] * 17 + c[:, 1] * 24); M[np.isin(fg, parts) & (v > dens)] = ID[gm]
    return f
def scales(m='scale', m2='goldb', parts=(2, 3)):
    def f(s, c, fg, M): a = np.arctan2(c[:, 0], -c[:, 1]); r = np.floor(c[:, 2] * 34); v = (c[:, 2] * 34) % 1; u = np.abs(((a * 7 + (r % 2) * .5) % 1) - .5) * 2; q = np.isin(fg, parts); M[q] = ID[m]; M[q & (v < .30 + .35 * u * u)] = ID[m2]
    return f
def rows(m='steelr', m2='goldb', parts=(2, 3), k=26, t=.24):
    def f(s, c, fg, M): q = np.isin(fg, parts); M[q] = ID[m]; M[q & ((c[:, 2] * k) % 1 < t)] = ID[m2]
    return f
def seq(*F): return lambda s, c, fg, M: [f(s, c, fg, M) for f in F]
BM = dict(torso='black', hip='black', uarm='black', larm='black', thigh='black', shin='black', foot='black')
SK = {}
SK['wander'] = (REC, 1.84, dict(hair='hair', eye='ink', lapel='wrap', inner='ash', belt='bark', beltz='ochre', collar='wrap', wrap='wrap', wrap2='bark', mat=dict(torso='bark', hip='bark', uarm='bark', larm='wrap', thigh='ash', shin='wrap', foot='leather'), coat=coat(.62, 'bark', 'ash', 'ochre', rag=.35, flare=.18, tw=.05), locks=back_locks(9, .52, .020, 2), strips=dict(cp=cape('ochre', 'bark', None, .60, .74, rag=.3, n=9), sc1=dict(HERO['strips']['sc1'], len=.8)), gear=[hat('cone', 'straw', .31), fur('wrap', (.17, .145), .040, -.03), hipgourd()]))
SK['shade'] = (REC, 1.84, dict(hair='hair', eye='gviol', belt='violet', beltz='steel', collar='night', cuff='steel', wrap='night', wrap2='violet', glove='leather', mat=dict(torso='night', hip='night', uarm='night', larm='leather', thigh='night', shin='night', foot='black'), paint=facep('night', -.12, -.020), locks=bangs(.7), coat=coat(.40, 'night', 'violet', 'violet', open=.5, rag=.3, flare=.16, tw=.09), strips=dict(sc1=dict(HERO['strips']['sc1'], m='violet', len=1.55, w=.13), sc2=dict(HERO['strips']['sc2'], m='violet', len=1.30, w=.11)), gear=[hat('hood', 'night'), pauldron('R', 'steel', 'violet', 1.05), pauldron('L', 'steel', 'violet', 1.05), buckle('steel')]))
SK['warlord'] = (REC, 1.88, dict(hair='hair', eye='gred', lapel='goldb', inner='black', belt='black', beltz='goldb', collar='black', cuff='goldb', boot='steelr', mat=dict(torso='steelr', hip='steelr', uarm='black', larm='steelr', thigh='black', shin='steelr', foot='black'), paint=seq(rows(), facep('black', -.13, -.024)), locks=back_locks(9, .55, .022, 5), coat=coat(.58, 'steelr', 'black', 'goldb', open=.36, tw=.12, flare=.19), strips=dict(f1=flag(1, 'crim', 'goldb'), f2=flag(-1, 'crim', 'goldb')), gear=[hat('helm', 'plate', tr='goldb'), horns('goldb', 1.15), poles(), buckle('goldb', .042)] + shoulders('steelr', 'goldb', 1.42)))
SK['saint'] = (REC, 1.86, dict(hair='hair', eye='ggreen', lapel='jadec', inner='milk', belt='jadec', beltz='goldb', collar='milk', cuff='goldb', boot='milk', mat=dict(torso='milk', hip='milk', uarm='milk', larm='milk', thigh='milk', shin='milk', foot='jadec'), coat=coat(1.0, 'milk', 'jadec', 'jadec', flare=.28), sleeves=slv('milk', 'jadec', 'jadec', .20), locks=back_locks(15, .88, .021, 11) + bangs(.8) + topknot(), strips=dict(r1=ribbon(1, 'jadec', 1.8), r2=ribbon(-1, 'jadec', 1.65)), gear=[disc('ggold', .37, .016, .30, .17, 12), spikes([((0, .02, .22), (0, .1, 1), .13, .018), ((.035, .02, .215), (.5, .1, 1), .09, .013), ((-.035, .02, .215), (-.5, .1, 1), .09, .013)], 'goldb'), buckle('jadec', .036)]))
SK['ink'] = (REC, 1.84, dict(hair='hair', eye='red', lapel='black', inner='milk', belt='black', beltz='red', collar='milk', mat=dict(torso='milk', hip='milk', uarm='milk', larm='milk', thigh='black', shin='milk', foot='black'), coat=coat(.98, 'milk', 'black', 'black', flare=.26, tw=.34, te=.04, rag=.18), sleeves=slv('milk', 'black', 'black', .22), locks=back_locks(13, .78, .022, 7) + bangs() + topknot(), strips=dict(r1=ribbon(1, 'black', 1.5, .07), b1=dict(bone='spine05', at=(-.09, -.115, .06), dir=(-.1, -.1, -1), w=.05, len=.5, n=8, m='red')), gear=[buckle('red', .034)]))
SK['reaper'] = (REC, 1.90, dict(bald=1, noeye=1, belt='steel', beltz='bone', collar='grave', cuff='bone', glove='bone', mat=dict(torso='grave', hip='grave', uarm='grave', larm='bone', thigh='grave', shin='grave', foot='grave'), paint=seq(skull, lambda s, c, fg, M: M.__setitem__((fg == 2) & (c[:, 1] < .0) & (np.abs(c[:, 0]) < .145) & (np.abs(c[:, 0]) > .012) & (np.sin(c[:, 2] * 84) > .10) & (c[:, 2] > s.zw + .08), ID['bone'])), headk=1.2, coat=coat(1.02, 'grave', 'black', 'ggreen', rag=.55, flare=.24, seed=8, tw=.035, te=0), sleeves=slv('grave', 'black', None, .19), strips=dict(cp=cape('grave', 'black', None, .64, 1.40), ch=dict(bone='spine05', at=(-.12, -.12, .05), dir=(-.1, -.1, -1), w=.04, len=.60, n=9, m='steel')), gear=[ghood('grave'), spikes([((-.036, -.098, .098), (0, -1, 0), .026, .022), ((.036, -.098, .098), (0, -1, 0), .026, .022)], 'ggreen')] + shoulders('bone', 'grave', 1.30)))
SK['icelord'] = (REC, 1.88, dict(hair='silver', eye='gcyan', lapel='silver', inner='milk', belt='silver', beltz='deepb', collar='frost', cuff='silver', boot='silver', mat=dict(torso='frost', hip='frost', uarm='frost', larm='silver', thigh='deepb', shin='silver', foot='silver'), coat=coat(1.0, 'frost', 'deepb', 'silver', flare=.26), sleeves=slv('frost', 'deepb', 'silver', .19), locks=back_locks(15, .95, .022, 3, 'silver') + bangs(.9), strips=dict(cp=cape('fur', 'frost', 'silver', .62, 1.42)), gear=[fur('fur', (.20, .165), .070, -.04), spikes([((0, -.055, .19), (0, -.25, 1), .19, .017), ((.045, -.04, .185), (.35, -.2, 1), .15, .015), ((-.045, -.04, .185), (-.35, -.2, 1), .15, .015), ((.082, 0, .17), (.75, 0, 1), .11, .013), ((-.082, 0, .17), (-.75, 0, 1), .11, .013)], 'gcyan'), shards(6, 'gcyan', .40, .34, .040, 1.35, .10)]))
SK['fox'] = (REC, 1.84, dict(hair='milk', eye='foxo', lapel='red', inner='milk', belt='red', beltz='goldb', collar='milk', cuff='goldb', wrap='milk', wrap2='red', mat=dict(torso='milk', hip='milk', uarm='milk', larm='milk', thigh='milk', shin='milk', foot='red'), coat=coat(.74, 'milk', 'foxo', 'red', flare=.22, open=.34), sleeves=slv('milk', 'red', 'red', .20), locks=back_locks(13, .72, .021, 4, 'milk') + bangs(1.) + tails(), strips=dict(b1=dict(bone='spine05', at=(-.09, -.115, .06), dir=(-.1, -.1, -1), w=.06, len=.5, n=8, m='red', trim='goldb', tw=.12)), gear=[ears(), sidemask(), buckle('goldb')]))
SK['emperor'] = (REC, 1.90, dict(hair='milk', eye='ggold', lapel='goldb', inner='black', belt='goldb', beltz='crim', collar='crim', cuff='goldb', boot='black', mat=dict(torso='crim', hip='crim', uarm='crim', larm='goldb', thigh='black', shin='black', foot='goldb'), coat=coat(1.04, 'crim', 'black', 'goldb', flare=.28, tw=.09), sleeves=slv('crim', 'goldb', 'goldb', .21), locks=back_locks(15, 1.0, .023, 3, 'milk') + bangs(.95), strips=dict(r1=ribbon(1, 'goldb', 1.9, .08), r2=ribbon(-1, 'goldb', 1.7, .08), cp=cape('crim', 'black', 'goldb', .58, 1.45)), gear=[crown_ring('goldb', .110, .05, .035), spikes([((0, -.092, .145), (0, -.35, 1), .16, .020), ((.05, -.08, .145), (.4, -.3, 1), .11, .016), ((-.05, -.08, .145), (-.4, -.3, 1), .11, .016), ((.09, -.03, .15), (.8, -.1, 1), .09, .013), ((-.09, -.03, .15), (-.8, -.1, 1), .09, .013)], 'goldb'), buckle('goldb', .044)] + shoulders('goldb', 'crim', 1.38)))
SK['dragon'] = (REC, 1.90, dict(hair='hair', eye='ggold', lapel='goldb', inner='crim', belt='crim', beltz='goldb', collar='scale', cuff='goldb', boot='scale', mat=dict(torso='scale', hip='scale', uarm='scale', larm='goldb', thigh='crim', shin='scale', foot='goldb'), paint=seq(scales(parts=(2, 3, 4, 8)), facep('goldb', -.13, -.030)), locks=back_locks(11, .75, .022, 6) + [dict(p=[(sd * .06, -.10, .03), (sd * .10, -.15, .02), (sd * .16, -.10, .05), (sd * .22, .0, .06), (sd * .27, .12, .04), (sd * .30, .25, .0)], r=.011, m='ggold', bend=1e-5, np=3) for sd in (1, -1)], coat=coat(.66, 'crim', 'black', 'goldb', open=.34, tw=.10, flare=.22), strips=dict(cp=cape('crim', 'black', 'goldb', .64, 1.45)), gear=[hat('helm', 'scale', tr='goldb'), dhorns('goldb', 1.12), spikes([((0, -.10, .15), (0, -.45, 1), .14, .022), ((0, -.02, .235), (0, .15, 1), .12, .020), ((0, .06, .215), (0, .5, 1), .11, .018)], 'crim'), buckle('goldb', .046)] + shoulders('crim', 'goldb', 1.55)))
SK['void'] = (REC, 1.92, dict(hair='void', eye='gviol', belt='plate', beltz='gviol', collar='void', cuff='plate', boot='plate', glove='plate', mat=dict(head='void', torso='void', hip='void', uarm='void', larm='plate', thigh='void', shin='plate', foot='plate'), paint=cracks('gviol', .86), locks=back_locks(13, .95, .023, 9, 'void'), coat=coat(1.0, 'void', 'violet', 'gviol', rag=.45, flare=.24, tw=.05, te=.03, seed=6), strips=dict(cp=cape('violet', 'void', None, .66, 1.45)), gear=[horns('plate', 1.35), spikes([((-.036, -.106, .096), (0, -1, 0), .030, .024), ((.036, -.106, .096), (0, -1, 0), .030, .024)], 'gviol'), spikes([((0, -.09, .15), (0, -.2, 1), .17, .020), ((.045, -.07, .16), (.35, -.1, 1), .11, .015), ((-.045, -.07, .16), (-.35, -.1, 1), .11, .015)], 'plate'), shards(7, 'gviol', .44, .46, .050, 1.45, .12), buckle('gviol', .036)] + shoulders('plate', 'gviol', 1.42)))
SK['frostman'] = (REC, 1.88, dict(hair='silver', eye='gcyan', lapel='fur', inner='milk', belt='crim', beltz='silver', collar='deepb', cuff='fur', glove='milk', boot='milk', mat=dict(torso='deepb', hip='deepb', uarm='deepb', larm='deepb', thigh='deepb', shin='milk', foot='milk'), coat=coat(.92, 'deepb', 'milk', 'fur', flare=.22, tw=.13, te=.10, open=.20), sleeves=slv('deepb', 'milk', 'fur', .13), locks=back_locks(9, .62, .021, 4, 'silver') + bangs(.8), strips={k: dict(v) for k, v in HERO['strips'].items() if k in ('sc1', 'sc2')}, gear=[furhat(), fur('fur', (.19, .155), .062, -.045), buckle('silver', .036)]))
INKR = np.array([hexc(c) for c in '#08080c #23232b #56565e #a19d98 #dcd7cc #fbf7ec'.split()], float)
def inky(im):
    """тушь на бумаге: всё серое, красной остаётся только печать"""
    o = im.copy(); c = im[..., :3].astype(float); l = (c @ [.30, .56, .14]) / 255; r, g, b = c[..., 0], c[..., 1], c[..., 2]; red = (r > 1.8 * g) & (r > 1.7 * b) & (r > 90); h, w = l.shape; i = np.clip(np.round(np.clip(l * 1.12, 0, 1) * 5 + (bay(h, w) - .5) * .35), 0, 5).astype(int); o[..., :3] = INKR[i]; o[red, :3] = np.clip(c[red] * 1.05, 0, 255); return o
def tidy(im, k=64):
    """убрать обрывки лент, что оторвались от тела"""
    n, lb, st, _c = cv2.connectedComponentsWithStats((im[..., 3] > 0).astype(np.uint8), connectivity=8); o = im
    for q in range(1, n):
        if st[q, 4] < k: o = o.copy() if o is im else o; o[lb == q] = 0
    return o
POST = dict(ink=inky)
def sbuild(n):
    import mkhero, skins2; rec, H_, look = SK[n]; f = POST.get(n); mkhero.build(Char(rec, H_, look), 'k_' + n, post=(lambda i: tidy(f(i))) if f else tidy); return n
def main():
    a = sys.argv[1] if len(sys.argv) > 1 else 'build'
    if a == 'look':
        import mkhero; sel = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] != '-' else list(SK); cl = sys.argv[3].split(',') if len(sys.argv) > 3 else ['sw_idle', 'run', 'sw_a3']; z = int(sys.argv[4]) if len(sys.argv) > 4 else 2; L = []
        for n in sel:
            rec, H_, look = SK[n]; A = mkhero.frames(Char(rec, H_, look), only=cl, post=lambda i, f=POST.get(n): tidy(f(i) if f else i)); L += [A[c]['f'][min(3, len(A[c]['f']) - 1)] for c in cl if c in A]
        print(sheet(L, len(cl) * (4 if len(sel) > 3 else 1), z))
    elif a == 'face':
        sel = list(SK); from mobs import LK as L2; import dragon; r = Rel(); dragon.head(r, dragon.PAL['lord'], .22); r.L = r.L[:-1]; E = {k: dict(f=[bust(*L2[k][:3], ppm=196 * 1.84 / L2[k][1])], anchor=(0, 0)) for k in ('yue', 'ho', 'lin')}; E['lung'] = dict(f=[r.draw(104, 104, 62, (42, 56), 0, 4)], anchor=(0, 0)); atlas('fskin', {**{k: dict(f=[(POST.get(k) or (lambda i: i))(bust(*SK[k], ppm=196 * 1.84 / SK[k][1] * .92))], anchor=(0, 0)) for k in sel}, **E}, (0, 0), 512); print(sheet([E[k]['f'][0] for k in E], 4, 3))
    else:
        from multiprocessing import Pool; sel = sys.argv[2].split(',') if len(sys.argv) > 2 else list(SK)
        with Pool(2) as p:
            for n in p.imap_unordered(sbuild, sel): print('готов', n, flush=True)
if __name__ == '__main__':
    import skins, skins2; skins.main()
