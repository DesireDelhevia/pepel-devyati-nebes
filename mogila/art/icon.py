# Иконка: луна и Безымянный клинок
from comic import *
def icon(n):
    im = grad([(0, '#12081e'), (.35, '#3c1430'), (.7, '#9a3238'), (1, '#d8623c')], n, n); k = n / 128; r = int(44 * k); M = moon(r, pal('#8e2c34 #b83c3a #e06a4a #f49a62 #ffc890 #ffeec8'), 9, hexc('#e8784e')); glowb(im, n * .5, n * .44, n * .62, '#a03420', .6); over(im, M, int(n * .5) - M.shape[1] // 2, int(n * .43) - M.shape[0] // 2)
    s, w, h = sw('sw_none', 112 * k, -104); s = rim(s, '#ffb070', (1, -1), 2 if n > 100 else 1); over(im, s, int(n * .545 - w / 2), int(n * .47 - h / 2)); X = np.arange(n); top = n * .845 - n * .05 * np.exp(-((X - n * .5) / (n * .26)) ** 2) + np.sin(X * .2 / k) * k; soil(im, top, '#0a0510 #150a18 #281020 #6a2830 #e07048', 5); embers(im, int(26 * k), ['#ff8a4a', '#ffc070', '#ff5030'], 4, (0, 0, n, int(n * .8))); return im
os.makedirs(OUT + '/../i', exist_ok=True); L = []
for sz, n in ((180, 90), (192, 96), (512, 128)):
    im = icon(n)[..., :3]; o = cv2.resize(im, (sz, sz), interpolation=cv2.INTER_NEAREST); cv2.imwrite(f'{OUT}/../i/icon-{sz}.png', o[..., ::-1], [cv2.IMWRITE_PNG_COMPRESSION, 9]); L.append(cv2.resize(o, (512, 512), interpolation=0))
cv2.imwrite('/tmp/m.png', np.hstack(L)[..., ::-1])
