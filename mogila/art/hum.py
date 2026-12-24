# Люди для пререндера: тело (MakeHuman CC0) → поза → ткань → волосы → кадр. Метры, z вверх, лицом к −y
import sys, json, math, os, numpy as np, bpy
from mathutils import Matrix, Vector, Quaternion
from scipy.spatial import cKDTree
sys.path.insert(0, '/home/claude/build'); import mh
V0G = mh.G; F0 = mh.F; FT0 = mh.FT; UV0 = mh.UV
def B(V): V = np.asarray(V) * .1; return np.column_stack([V[:, 0], -V[:, 2], V[:, 1]])
def fidx(pred): return [i for i, g in enumerate(V0G) if pred(g)]
FB = fidx(lambda g: g == 'body'); FEL = fidx(lambda g: g in ('helper-l-eye', 'helper-r-eye')); FLA = fidx(lambda g: 'eyelash' in g)
BN = {}  # кость -> (joint head, joint tail, parent)
for n, b in mh.SK['bones'].items(): BN[n] = (b['head'], b['tail'], b['parent'])
ORD = []
def _o(n):
    if n in ORD: return
    if BN[n][2]: _o(BN[n][2])
    ORD.append(n)
for n in BN: _o(n)
WI = {n: (np.array([a[0] for a in w], int), np.array([a[1] for a in w], float)) for n, w in mh.W.items() if w}
class Hum:
    def __init__(s, rec, h=None):
        s.Vm = mh.compose(rec); s.V = B(s.Vm); z0 = s.V[np.unique(np.concatenate([F0[i] for i in FB]))][:, 2].min(); s.V[:, 2] -= z0; k = 1.
        J = mh.joints(s.Vm); s.J = {k_: B(np.array([v]))[0] - [0, 0, z0] for k_, v in J.items()}
        if h: H = s.V[np.unique(np.concatenate([F0[i] for i in FB]))][:, 2].max(); k = h / H; s.V *= k; s.J = {a: b * k for a, b in s.J.items()}
        s.k = k; s.H = {n: s.J[BN[n][0]] for n in BN}; s.T = {n: s.J[BN[n][1]] for n in BN}
        n = len(s.V); s.W = np.zeros((n, len(ORD)), np.float32)
        for i, b in enumerate(ORD):
            if b in WI: s.W[WI[b][0], i] = WI[b][1]
        q = s.W.sum(1, keepdims=True); s.W /= np.where(q > 0, q, 1)
# ── поза ─────────────────────────────────────────────────────────────
def nz(v): v = np.asarray(v, float); return v / (np.linalg.norm(v) + 1e-12)
def Rax(a, t):
    a = nz(a); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
def Rab(a, b):
    a = nz(a); b = nz(b); c = np.cross(a, b); d = float(a @ b); s = np.linalg.norm(c)
    if s < 1e-7: return np.eye(3) if d > 0 else Rax(np.cross(a, [0.3, 1, .2]), math.pi)
    return Rax(c / s, math.atan2(s, d))
def Rbasis(x, y, X, Y):
    """поворот, что переводит пару (x,y) в (X,Y)"""
    def f(a, b): a = nz(a); b = nz(b - a * (a @ b)); return np.column_stack([a, b, np.cross(a, b)])
    return f(np.asarray(X, float), np.asarray(Y, float)) @ f(np.asarray(x, float), np.asarray(y, float)).T
def eul(p=0, y=0, r=0): return Rax([0, 0, 1], y) @ Rax([1, 0, 0], p) @ Rax([0, 1, 0], r)  # наклон вперёд p>0 (лицо к −y), поворот y, крен r
class Pose:
    def __init__(s, h): s.h = h; s.R = {b: np.eye(3) for b in ORD}; s.t = {b: np.zeros(3) for b in ORD}
    desc = {b: [b] for b in ORD}
    def p(s, b, x): return s.R[b] @ np.asarray(x, float) + s.t[b]
    def hd(s, b): return s.p(b, s.h.H[b])
    def rot(s, b, R, c=None):
        c = s.hd(b) if c is None else c
        for d in Pose.desc[b]: s.R[d] = R @ s.R[d]; s.t[d] = R @ (s.t[d] - c) + c
    def mov(s, v):
        for d in ORD: s.t[d] = s.t[d] + v
    def ik(s, up, lo, end, T, pole, mx=.997):
        S = s.hd(up); E = s.hd(lo); W = s.hd(end); a = np.linalg.norm(E - S); b = np.linalg.norm(W - E); d = np.asarray(T, float) - S; L = np.linalg.norm(d); L = min(max(L, abs(a - b) + .01), (a + b) * mx); u = nz(d); T = S + u * L
        pv = np.asarray(pole, float); pv = nz(pv - u * (pv @ u)); x = (a * a - b * b + L * L) / (2 * L); y = math.sqrt(max(a * a - x * x, 0)); E2 = S + u * x + pv * y
        s.rot(up, Rab(E - S, E2 - S)); W = s.hd(end); s.rot(lo, Rab(W - s.hd(lo), T - s.hd(lo)))
    def hand(s, d, fing, palm):
        """fing: куда смотрят пальцы, palm: куда смотрит ладонь"""
        h = s.h; w = 'wrist.' + d; f0 = nz(h.H['finger3-1.' + d] - h.H[w]); q = h.H['finger2-1.' + d] - h.H['finger5-1.' + d]; n0 = nz(np.cross(f0, q)); n0 = n0 if d == 'R' else -n0
        R = s.R[w]; f1, n1 = R @ f0, R @ n0; M = Rbasis(f1, n1, fing, palm); ax = nz(s.hd(w) - s.hd('lowerarm01.' + d)); 
        g = Rbasis(ax, n1, ax, nz(np.asarray(palm, float) - 0)) ; tw = math.atan2(float(np.cross(nz(n1 - ax * (n1 @ ax)), nz(np.asarray(palm) - ax * (np.asarray(palm) @ ax))) @ ax), float(nz(n1 - ax * (n1 @ ax)) @ nz(np.asarray(palm) - ax * (np.asarray(palm) @ ax))))
        tw = max(-1.9, min(1.9, tw)); s.rot('lowerarm01.' + d, Rax(ax, tw * .28)); s.rot('lowerarm02.' + d, Rax(ax, tw * .42)); R = s.R[w]; s.rot(w, Rbasis(R @ f0, R @ n0, fing, palm))
    def curl(s, d, c=1., th=1., spread=0):
        h = s.h; w = 'wrist.' + d; f0 = nz(h.H['finger3-1.' + d] - h.H[w]); q = nz(h.H['finger2-1.' + d] - h.H['finger5-1.' + d]); n0 = nz(np.cross(f0, q)); n0 = n0 if d == 'R' else -n0
        c = c if isinstance(c, (list, tuple)) else [c] * 4
        for i, k in zip((2, 3, 4, 5), c):
            for j, a in zip((1, 2, 3), (1.25, 1.55, 1.0)):
                b = f'finger{i}-{j}.{d}'; dr = nz(h.T[b] - h.H[b]); ax = np.cross(dr, n0); s.rot(b, Rax(s.R[b] @ ax, a * k))
        for j, a in zip((1, 2, 3), (.35, .5, .6)):
            b = f'finger1-{j}.{d}'; dr = nz(h.T[b] - h.H[b]); ax = nz(np.cross(dr, n0 * .55 - q * .8)); s.rot(b, Rax(s.R[b] @ ax, a * th))
    def grip(s, d):
        """точка хвата и ось рукояти (от мизинца к указательному)"""
        h = s.h; w = 'wrist.' + d; f0 = nz(h.H['finger3-1.' + d] - h.H[w]); q = nz(h.H['finger2-1.' + d] - h.H['finger5-1.' + d]); n0 = nz(np.cross(f0, q)); n0 = n0 if d == 'R' else -n0
        q = nz(q - f0 * (f0 @ q)); c = np.mean([h.H[f'finger{i}-1.{d}'] for i in (2, 3, 4, 5)], 0) + n0 * .030 * h.k * 10 * .1 - f0 * .004; R = s.R[w]; return s.p(w, c), R @ q, R @ n0
    def foot(s, d, yaw=0, pitch=0):
        h = s.h; b = 'foot.' + d; f = nz((h.T[b] - h.H[b]) * [1, 1, 0]); f1 = s.R[b] @ f; X = Rax([0, 0, 1], yaw) @ np.array([0, -1, 0]); X = X * math.cos(pitch) + np.array([0, 0, -math.sin(pitch)]); U = Rax([0, 0, 1], yaw) @ np.array([0, -math.sin(pitch), math.cos(pitch)]); s.rot(b, Rbasis(f1, s.R[b] @ [0, 0, 1], X, U))
    def verts(s, V=None, W=None):
        V = s.h.V if V is None else V; W = s.h.W if W is None else W; o = np.zeros_like(V, dtype=float)
        for i, b in enumerate(ORD):
            w = W[:, i]; m = w > 0
            if m.any(): o[m] += w[m, None] * (V[m] @ s.R[b].T + s.t[b])
        return o
for b in reversed(ORD):
    if BN[b][2]: Pose.desc[BN[b][2]] = Pose.desc[BN[b][2]] + Pose.desc[b]
def lerp(a, b, t):
    if isinstance(a, dict): return {k: lerp(a[k], b.get(k, a[k]), t) if k in b else a[k] for k in a} | {k: b[k] for k in b if k not in a}
    if isinstance(a, (int, float)): return a + (b - a) * t
    if isinstance(a, (list, tuple, np.ndarray)): return [lerp(x, y, t) for x, y in zip(a, b)]
    return a if t < .5 else b
def mkpose(h, P):
    """P: root=[x,y,z] смещение таза, hip=[p,y,r], sp=[p,y,r], nk=[p,y,r], hl/hr=[x,y,z] кисть (м, в осях тела, от точки между плечами), el/er полюс локтя, fl/fr=[x,y,z] стопа от пола, kl/kr полюс колена, fyl/fyr поворот стоп, fpl/fpr носок, hol/hor=[пальцы(3), ладонь(3)], cl/cr сжатие"""
    s = Pose(h); g = P.get
    s.rot('root', eul(*g('hip', [0, 0, 0]))); s.mov(np.array(g('root', [0, 0, 0]), float))
    sp = np.array(g('sp', [0, 0, 0]), float)
    for b in ('spine05', 'spine04', 'spine03', 'spine02', 'spine01'):
        Rr = s.R[b]; s.rot(b, Rr @ eul(*(sp / 5)) @ Rr.T)
    nk = np.array(g('nk', [0, 0, 0]), float)
    for b, k in (('neck01', .2), ('neck02', .2), ('neck03', .15), ('head', .45)): Rr = s.R[b]; s.rot(b, Rr @ eul(*(nk * k)) @ Rr.T)
    RC = s.R['spine01']; C = (s.hd('upperarm01.L') + s.hd('upperarm01.R')) / 2
    for d, sg in (('L', 1), ('R', -1)):
        k = d.lower(); T = g('h' + k); fr = g('f' + k)
        if T is not None:
            Rw = RC if not g('w' + k) else np.eye(3); T = (C if not g('w' + k) else np.zeros(3)) + Rw @ np.array(T, float); S = s.hd('upperarm01.' + d); u = nz(T - S); cl = 'clavicle.' + d; lift = max(-.12, min(.5, float(u @ (RC @ [0, 0, 1])) * .42 + .12)); fwd = float(u @ (RC @ [0, -1, 0])) * .28
            s.rot(cl, Rax(RC @ [0, 1, 0], -sg * lift) @ Rax(RC @ [0, 0, 1], -sg * fwd)); s.ik('upperarm01.' + d, 'lowerarm01.' + d, 'wrist.' + d, T, RC @ np.array(g('e' + k, [sg * .5, .6, -.6]), float))
            ho = g('ho' + k)
            if ho: s.hand(d, Rw @ np.array(ho[:3], float), Rw @ np.array(ho[3:], float))
        if g('c' + k) is not None: s.curl(d, g('c' + k), g('t' + k, 1.))
        if fr is not None:
            H = h.H['foot.' + d]; s.ik('upperleg01.' + d, 'lowerleg01.' + d, 'foot.' + d, np.array(fr, float) + [0, 0, H[2]], np.array(g('k' + k, [sg * .25, -1, .1]), float)); s.foot(d, g('fy' + k, sg * .15), g('fp' + k, 0))
    return s
# ── сцена Blender ────────────────────────────────────────────────────
def reset(w=640, hh=640, spp=24, transp=True):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = spp; s.cycles.use_denoising = True; s.cycles.max_bounces = 5; s.render.resolution_x = w; s.render.resolution_y = hh; s.render.resolution_percentage = 100; s.render.film_transparent = transp; s.render.use_persistent_data = True
    s.view_settings.view_transform = 'Standard'; W = bpy.data.worlds.new('w'); s.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.05, .05, .07, 1); return s
def mesh(name, V, F, mat=None, uv=None, smooth=True, sub=0):
    m = bpy.data.meshes.new(name); m.from_pydata([tuple(map(float, v)) for v in V], [], [list(map(int, f)) for f in F]); m.update(); o = bpy.data.objects.new(name, m); bpy.context.scene.collection.objects.link(o)
    if smooth: m.shade_smooth()
    if mat: m.materials.append(mat)
    if uv is not None: l = m.uv_layers.new(name='uv'); l.data.foreach_set('uv', np.asarray(uv, np.float32).ravel())
    if sub: q = o.modifiers.new('s', 'SUBSURF'); q.levels = 0; q.render_levels = sub
    return o
def sub(h, faces):
    """вырезать кусок базовой сетки: вершины, грани, uv, индексы"""
    fs = [F0[i] for i in faces]; ids = np.unique(np.concatenate(fs)); mp = {v: i for i, v in enumerate(ids)}; return ids, [[mp[v] for v in f] for f in fs], np.concatenate([UV0[FT0[i]] for i in faces])
def mat(name, col=(.5, .5, .5), rough=.6, metal=0, sss=0, emit=None, es=0, sheen=0, spec=.5, coat=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; I = p.inputs; I['Base Color'].default_value = (*col, 1); I['Roughness'].default_value = rough; I['Metallic'].default_value = metal; I['Specular IOR Level'].default_value = spec
    if sss: I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = (.012, .005, .003); I['Subsurface Scale'].default_value = 1
    if emit: I['Emission Color'].default_value = (*emit, 1); I['Emission Strength'].default_value = es
    if sheen: I['Sheen Weight'].default_value = sheen
    if coat: I['Coat Weight'].default_value = coat
    return m
def area(loc, target, size, power, col=(1, 1, 1)):
    d = bpy.data.lights.new('a', 'AREA'); d.energy = power; d.size = size; d.color = col; o = bpy.data.objects.new('a', d); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def camera(loc, target, lens=85, ortho=None):
    d = bpy.data.cameras.new('c'); d.lens = lens
    if ortho: d.type = 'ORTHO'; d.ortho_scale = ortho
    o = bpy.data.objects.new('c', d); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o; return o
def render(path, f=None):
    s = bpy.context.scene
    if f is not None: s.frame_set(f)
    s.render.filepath = path; bpy.ops.render.render(write_still=True)
