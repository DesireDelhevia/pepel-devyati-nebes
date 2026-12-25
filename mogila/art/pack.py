# Упаковка кадров в атласы: PNG с палитрой + JSON
import numpy as np, json, io, os
from PIL import Image
OUT = '/home/claude/blade/web/a'
def savep(path, im):
    """без потерь в палитру, если цветов до 256"""
    h, w = im.shape[:2]; a = im.copy(); a[a[..., 3] == 0] = 0; v = a.reshape(-1, 4).view(np.uint32).ravel(); u, inv = np.unique(v, return_inverse=True)
    if 256 < len(u) <= 420:   # чуть больше палитры: самые редкие цвета сливаются с ближайшими
        n = np.bincount(inv.ravel(), minlength=len(u)); c = u.view(np.uint8).reshape(-1, 4).astype(int); o = np.argsort(n); bad = [i for i in o if c[i, 3] > 0][:len(u) - 256]; ok = np.setdiff1d(np.arange(len(u)), bad); mp = np.arange(len(u))
        for i in bad: mp[i] = ok[np.argmin((np.abs(c[ok] - c[i]) * [3, 4, 2, 9]).sum(1))]
        v = u[mp[inv.ravel()]]; a = v.view(np.uint8).reshape(h, w, 4).copy(); u, inv = np.unique(v, return_inverse=True)
    if len(u) <= 256:
        c = u.view(np.uint8).reshape(-1, 4); o = np.argsort(c[:, 3], kind='stable'); r = np.empty_like(o); r[o] = np.arange(len(o)); c = c[o]; p = Image.fromarray(r[inv].reshape(h, w).astype(np.uint8), 'P'); p.putpalette(c[:, :3].tobytes()); p.save(path, transparency=bytes(c[:, 3].tolist()), optimize=False, compress_level=9)
    else: Image.fromarray(a, 'RGBA').save(path, compress_level=9)
    return len(u)
def trim(im):
    a = im[..., 3] > 0
    if not a.any(): return 0, 0, 1, 1
    ys = np.nonzero(a.any(1))[0]; xs = np.nonzero(a.any(0))[0]; return int(xs[0]), int(ys[0]), int(xs[-1] - xs[0] + 1), int(ys[-1] - ys[0] + 1)
def shelf(rs, W=1024):
    """rs: [(w,h)] → позиции, высота. Полки с сортировкой по высоте"""
    o = sorted(range(len(rs)), key=lambda i: (-rs[i][1], -rs[i][0])); pos = [None] * len(rs); sh = []
    for i in o:
        w, h = rs[i]; w += 1; h += 1; b = None
        for s in sh:
            if s[1] >= h and s[2] + w <= W and (b is None or s[1] < b[1]): b = s
        if b is None: y = sh[-1][0] + sh[-1][1] if sh else 0; b = [y, h, 0]; sh.append(b)
        pos[i] = (b[2], b[0]); b[2] += w
    return pos, sh[-1][0] + sh[-1][1]
def atlas(name, clips, anchor, W=1024, extra=None):
    """clips: {имя: dict(f=[кадры], m=[мета]|None, d=[мс], loop=0/1, anchor=необяз.)}"""
    items = []; 
    for k, c in clips.items():
        for i, im in enumerate(c['f']): items.append((k, i, im, trim(im)))
    uniq = {}; rs = []; ref = []
    for k, i, im, (x, y, w, h) in items:
        s = im[y:y + h, x:x + w]; key = (w, h, s.tobytes())
        if key not in uniq: uniq[key] = len(rs); rs.append((w, h)); 
        ref.append(uniq[key])
    pos, H = shelf(rs, W); A = np.zeros((H, W, 4), np.uint8); J = {}
    for (k, i, im, (x, y, w, h)), r in zip(items, ref):
        px, py = pos[r]; A[py:py + h, px:px + w] = im[y:y + h, x:x + w]; c = clips[k]; an = c.get('anchor', anchor); J.setdefault(k, dict(f=[], d=c.get('d', [100] * len(c['f'])), l=int(c.get('loop', 0)))); f = [px, py, w, h, an[0] - x, an[1] - y]
        if c.get('m'): m = c['m'][i]; f += [round(m['g'][0] - an[0], 1), round(m['g'][1] - an[1], 1), round(m['a']), m['l']]; 
        if c.get('m') and c.get('two'): f += [round(m['g2'][0] - an[0], 1), round(m['g2'][1] - an[1], 1), round(m['a2']), m['l2']]; f += [round(m['bk'][0] - an[0]), round(m['bk'][1] - an[1]), round(m['ey'][0] - an[0]), round(m['ey'][1] - an[1])] if 'bk' in m else []
        J[k]['f'].append(f)
    n = savep(f'{OUT}/{name}.png', A); json.dump(dict(c=J, **(extra or {})), open(f'{OUT}/{name}.json', 'w'), separators=(',', ':')); print(name, A.shape[:2], 'цветов', n, os.path.getsize(f'{OUT}/{name}.png') // 1024, 'КБ', len(rs), 'кадров')
