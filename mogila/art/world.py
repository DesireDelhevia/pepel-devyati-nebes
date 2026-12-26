# Карта мира: настоящий мир игры в миниатюре 1:8. world.py shot = снять землю и постройки из самой игры, world.py map = положить на пейзажи
import sys, os, json, base64, subprocess, time, re, numpy as np, cv2
A = '../a/'; O = './out/'; os.makedirs(O, exist_ok=True); W, H, Z = 3320, 330, 2      # Z точек карты на тайл
JS = r'''async () => {
  const G = __g.g, WD = __g.WD, H = G.hero, v = __v, gm = G.sys.game, TS = 16, VW = 2048, VH = 1024; for (let i = 0; i < 100 && !document.querySelector('#boot.rdy'); i++) await new Promise(r => setTimeout(r, 100));
  gm.loop.stop(); v.hold = 1; v.w = VW; v.h = VH; gm.scale.resize(VW, VH); G.onSize(); for (const [, o] of G.live) o.destroy(); G.live.clear(); for (const a of G.actors) a.gone(); G.actors = [];
  const keep = ['prop', 'npc', 'water', 'fall', 'shrine', 'stone', 'lava', 'lfall', 'buck', 'valve', 'shut', 'press', 'vent']; G.ents = G.ents.filter(e => keep.includes(e.k)); G.ents.forEach((e, i) => { e.i = i; }); G.cine = { update() { } }; G.lt.setVisible(false);
  const hid = () => { for (const s of [G.sky, G.old]) s?.o.forEach(q => { q.i.setVisible(false); q.b?.setVisible(false); }); for (const k of ['sp', 'gl', 'wp']) H[k]?.setVisible?.(false); };
  const c = document.createElement('canvas'); c.width = VW; c.height = VH; const x = c.getContext('2d', { willReadFrequently: true }); const MW = WD.W * 2, MH = WD.H * 2, out = new Float32Array(MW * MH * 4); let t = 1e6; const base = new Set(G.children.list);
  const reg = (tx, ty) => WD.REG[WD.regAt(tx * TS + 8, ty * TS + 8)].id; const log = [];
  for (let cy = 0; cy < WD.H * TS; cy += VH) for (let cx = 0; cx < WD.W * TS; cx += VW) {
    const R = new Set(); for (let j = 0; j < 64; j += 4) for (let i = 0; i < 128; i += 4) if (cx / TS + i < WD.W && cy / TS + j < WD.H) R.add(reg(cx / TS + i, cy / TS + j));
    for (const id of R) {
      for (let q = 0; q < 60; q++) { G.snapSky(id); if (G.sky?.id === id) break; await new Promise(r => setTimeout(r, 100)); }
      G.cx = cx; G.cy = cy; hid(); G.drawLand(); G.stream(); for (const o of G.anims_) o.tick(.001); for (const a of G.actors) { try { a.update(.001); a.draw(); } catch { } } for (const l of document.querySelectorAll('#tags b')) l.remove(); G.cam.setScroll(cx, cy);
      const px = []; for (const bg of ['#000000', '#ffffff']) { G.cam.setBackgroundColor(bg); t += 17; gm.step(t, 17); x.drawImage(gm.canvas, 0, 0); px.push(x.getImageData(0, 0, VW, VH).data); }
      const [K, S] = px; for (let j = 0; j < VH / 8; j++) for (let i = 0; i < VW / 8; i++) { const mx = cx / 8 + i, my = cy / 8 + j; if (mx >= MW || my >= MH || reg(mx >> 1, my >> 1) !== id) continue; let r = 0, g = 0, b = 0, a = 0; for (let q = 0; q < 8; q++) for (let p = 0; p < 8; p++) { const o = ((j * 8 + q) * VW + i * 8 + p) * 4; r += K[o]; g += K[o + 1]; b += K[o + 2]; a += 255 - (S[o] - K[o] + S[o + 1] - K[o + 1] + S[o + 2] - K[o + 2]) / 3; } const o = (my * MW + mx) * 4; out[o] = r / 64; out[o + 1] = g / 64; out[o + 2] = b / 64; out[o + 3] = Math.max(0, a / 64); }
    }
    log.push([cx, cy, [...R].join('+')]);
  }
  const u = new Uint8Array(out.length); for (let i = 0; i < out.length; i++) u[i] = Math.max(0, Math.min(255, Math.round(out[i]))); let s = ''; const B = []; for (let i = 0; i < u.length; i += 32768) B.push(String.fromCharCode.apply(null, u.subarray(i, i + 32768))); s = btoa(B.join(''));
  return { s, surf: [...WD.surf].map(v => Math.round(v / 8)), n: log.length };
}'''
def shot():
    from playwright.sync_api import sync_playwright
    port = 8650; srv = subprocess.Popen(['python3', '-m', 'http.server', str(port), '-d', '..'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(.8)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=os.environ.get('CHROME') or next((q for q in ('/usr/bin/google-chrome', '/usr/bin/chromium') if os.path.exists(q)), None), args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
            c = b.new_context(viewport={'width': 2048, 'height': 1024}, device_scale_factor=1); c.add_init_script("try{localStorage.setItem('mogila-noacc','1')}catch{}"); pg = c.new_page(); pg.on('pageerror', lambda e: print('ERR', str(e)[:300])); pg.set_default_timeout(900000)
            pg.goto(f'http://localhost:{port}/index.html?dev=1'); pg.wait_for_function('window.__g', timeout=90000); t = time.time(); r = pg.evaluate(JS); print('снято', r['n'], 'кусков за', round(time.time() - t), 'с'); b.close()
    finally: srv.kill()
    a = np.frombuffer(base64.b64decode(r['s']), np.uint8).reshape(H * Z, W * Z, 4).copy(); np.save(O + 'world_raw.npy', a); json.dump(r['surf'], open(O + 'world_surf.json', 'w')); print(a.shape, a[..., 3].mean())
if __name__ == '__main__' and sys.argv[1:] == ['shot']: shot()
# ── сборка: пейзажи земель, порода, пещеры ──
REG = [('snow', 30, 560, 140), ('bamboo', 560, 1060, 176), ('tomb', 1060, 1500, 178), ('city', 1500, 1980, 179), ('canyon', 1980, 2520, 172), ('sea', 2520, 3320, 178)]
ROCK = dict(snow=(58, 78, 122), bamboo=(34, 62, 56), tomb=(74, 44, 74), city=(76, 56, 52), canyon=(112, 48, 42), sea=(36, 62, 92), abyss=(44, 28, 84), gate=(150, 130, 180), ash=(84, 50, 38))
def lay(r):
    """пейзаж земли целиком, как его видит герой: 1024×360"""
    im = np.zeros((420, 1024, 3), np.float32); rd = lambda n: cv2.imread(A + f'l_{r}_{n}.png', -1).astype(np.float32)
    sk = rd('sky'); sk = sk if sk.shape[2] == 3 else sk[..., :3]; t = np.tile(sk, (1, 16, 1)); im[:360] = t; im[360:] = t[-1:]
    def put(q, x, y, a=1.):
        h, w = q.shape[:2]; y0, x0 = max(0, y), max(0, x); y1, x1 = min(420, y + h), min(1024, x + w)
        if y1 <= y0 or x1 <= x0: return
        s = q[y0 - y:y1 - y, x0 - x:x1 - x]; k = s[..., 3:] / 255 * a; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - k) + s[..., :3] * k
    im[0] = sk[0, 0]; MX = dict(tomb=(.52, -6), bamboo=(.30, -6), snow=(.66, -6), city=(.58, 60), canyon=(.34, 10), gate=(.44, 0), sea=(.50, -6), ash=(.40, 2))[r]
    put(rd('moon'), int(MX[0] * 900), MX[1] + 20); put(rd('cloud'), 0, 6)
    for n, oy in (('far', -14), ('mid', -14), ('hill', -14)):
        q = rd(n); q[:, :, 3] *= np.clip((np.arange(q.shape[0]) - 22) / 74, 0, 1)[:, None] ** 1.3; put(q, 0, oy); b = q[-2:-1, :, :3].mean(1, keepdims=True); im[oy + 360:] = b
    return im[:, :, ::-1]
def build():
    a = np.load(O + 'world_raw.npy').astype(np.float32); HH, WW = a.shape[:2]; surf = np.array(json.load(open(O + 'world_surf.json')), np.float32); surf = np.interp(np.arange(WW), np.arange(len(surf)) * Z, surf)
    yy, xx = np.mgrid[0:HH, 0:WW].astype(np.float32); sky = np.zeros((HH, WW, 3), np.float32); wt = np.zeros((HH, WW, 1), np.float32); F = 90
    for i, (r, x0, x1, base) in enumerate(REG):
        L = lay(r); g = base * Z - 238 - 20 + 6; X0, X1 = max(0, x0 * Z - F) if i else 0, min(WW, x1 * Z + F) if i < len(REG) - 1 else WW; n = X1 - X0; S = np.zeros((HH, n, 3), np.float32); T = np.tile(L, (1, n // 1024 + 2, 1)); s = (T.shape[1] - n) // 2 if n > 1024 else (1024 - n) // 2; T = T[:, s:s + n]
        for y in range(HH): S[y] = T[min(max(y - g, 0), 419)]
        up = np.clip((g - np.arange(HH)) / 260., 0, 1)[:, None, None]; S *= 1 - .45 * up
        w = np.ones(n, np.float32); xs = np.arange(X0, X1)
        if i: w *= np.clip((xs - (x0 * Z - F)) / (2 * F), 0, 1)
        if i < len(REG) - 1: w *= np.clip(((x1 * Z + F) - xs) / (2 * F), 0, 1)
        w = (w * w * (3 - 2 * w))[None, :, None]; sky[:, X0:X1] += S * w; wt[:, X0:X1] += w
    sky /= np.maximum(wt, 1e-3)
    # небесные врата: своё небо над могилой и городом
    L = lay('gate'); x0, x1 = 1060 * Z, 1790 * Z; n = x1 - x0; T = np.tile(L, (1, n // 1024 + 2, 1))[:, :n]; g = 84 * Z - 238 - 14; S = np.stack([T[min(max(y - g, 0), 419)] for y in range(HH)]) * .86; m = np.clip((240 - yy[:, x0:x1]) / 70, 0, 1) * np.clip((xx[:, x0:x1] - x0) / 150, 0, 1) * np.clip((x1 - xx[:, x0:x1]) / 150, 0, 1); m = (m * m * (3 - 2 * m))[..., None]; sky[:, x0:x1] = sky[:, x0:x1] * (1 - m) + S * m
    # Пепельная гора: зал великой кузни под городом
    L = lay('ash'); x0, x1 = 1493 * Z, 1976 * Z; n = x1 - x0; T = np.tile(L, (1, n // 1024 + 2, 1))[:, :n]
    for y0, y1, base in ((214, 266, 264), (266, 330, 300)): g = base * Z - 238 - 14; S = np.stack([T[min(max(y - g, 0), 419)] for y in range(y0 * Z, min(HH, y1 * Z))]); sky[y0 * Z:y1 * Z, x0:x1] = S[:sky[y0 * Z:y1 * Z].shape[0]]
    # мир
    al = a[..., 3:] / 255; col = a[..., :3]; ty, tx = (yy / Z), (xx / Z); reg = np.zeros((HH, WW, 3), np.float32)
    for r, x0, x1, _ in REG: reg[:, x0 * Z if x0 > 30 else 0:x1 * Z] = ROCK[r]
    ab = np.clip((ty - 214) / 30, 0, 1) * np.clip((tx - 1010) / 60, 0, 1) * np.clip((1550 - tx) / 60, 0, 1); reg = reg * (1 - ab[..., None]) + np.array(ROCK['abyss'], np.float32) * ab[..., None]; am = np.clip((ty - 200) / 26, 0, 1) * np.clip((tx - 1486) / 14, 0, 1) * np.clip((2000 - tx) / 50, 0, 1); reg = reg * (1 - am[..., None]) + np.array(ROCK['ash'], np.float32) * am[..., None]; gm = ((ty < 112) & (tx > 1080) & (tx < 1760))[..., None]; reg = np.where(gm, np.array(ROCK['gate'], np.float32), reg); reg = cv2.GaussianBlur(reg, (0, 0), 46)
    lum = col.mean(2); dep = np.clip((yy - surf[None]) / 300, 0, 1); rng = np.random.default_rng(5); n1 = cv2.resize(rng.random((HH // 3 + 1, WW // 5 + 1)).astype(np.float32), (WW, HH), interpolation=0); n2 = cv2.resize(rng.random((HH // 14 + 1, WW // 40 + 1)).astype(np.float32), (WW, HH), interpolation=cv2.INTER_CUBIC); st = .5 + .5 * np.sin((yy + n2 * 26 + 6 * np.sin(xx / 47)) / 7.5)
    rock = reg * ((.62 - .34 * dep) * (.82 + .10 * n1 + .16 * n2 + .12 * (st > .72)))[..., None]
    solid = np.clip(1 - (lum - 9) / 26, 0, 1)[..., None] * (al > .9); dark = cv2.GaussianBlur(solid[..., 0] if solid.ndim == 3 else solid, (0, 0), 1.2)[..., None]   # где порода почти чёрная, рисуем слои земли
    # пещеры отличаем по фону: спросим у мира
    bgm = np.load(O + 'world_bg.npy'); air = np.load(O + 'world_air.npy'); B = cv2.resize(((bgm > 0) & (air > 0)).astype(np.uint8), (WW, HH), interpolation=0).astype(np.float32); B1 = cv2.GaussianBlur(B, (0, 0), 1.0)[..., None]
    lit = 255 * (np.clip(col / 255, 0, 1) ** .62) * 1.12; w = np.clip((yy - surf[None] + 6) / 14, 0, 1)[..., None]; col2 = col * (1 - w) + (col * .35 + lit * .65) * w
    cave = col2 * 1.05 + reg * .10; body = col2 * (1 - dark) + (rock + col2 * .35) * dark; out = body * (1 - B1) + cave * B1
    sk2 = sky * .86; o = out * al + sk2 * (1 - al); o = np.clip(o, 0, 255)
    bl = cv2.GaussianBlur(o, (0, 0), .8); o = np.clip(o + (o - bl) * .7, 0, 255).astype(np.uint8); return o
def bgair():
    """маски пещер и воздуха из мира (node)"""
    R_ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); v = open(R_ + '/v.txt').read().strip()   # метка нужна, чтобы places.js и мы получили одну и ту же копию world.js
    js = "import * as W from '%s/js/world.js?v=%s'; import '%s/js/places.js?v=%s'; import fs from 'fs'; W.gen(); fs.writeFileSync('%sworld_bg.bin', Buffer.from(W.BG)); fs.writeFileSync('%sworld_t.bin', Buffer.from(W.T));" % (R_, v, R_, v, O, O); open('/tmp/bgair.mjs', 'w').write(js); r = subprocess.run(['node', '/tmp/bgair.mjs'], capture_output=True, text=True); print(r.stderr[-300:])
    g = np.frombuffer(open(O + 'world_bg.bin', 'rb').read(), np.uint8).reshape(H, W); t = np.frombuffer(open(O + 'world_t.bin', 'rb').read(), np.uint8).reshape(H, W); np.save(O + 'world_bg.npy', g); np.save(O + 'world_air.npy', ((t != 1) & (t != 4)).astype(np.uint8))
if __name__ == '__main__' and sys.argv[1:2] == ['map']:
    from PIL import Image
    if not os.path.exists(O + 'world_bg.npy') or '-n' in sys.argv: bgair()
    o = build(); cv2.imwrite(O + 'world.png', o[..., ::-1]); im = Image.fromarray(o)
    im.save('../c/world.webp', quality=86, method=6); print(os.path.getsize('../c/world.webp') // 1024, 'КБ')
