from terr import *; from pack import savep, OUT
def plank(P, kind):
    o = np.zeros((16, 64, 4), np.uint8); x = np.arange(64)[None]; y = np.arange(16)[:, None]; t = fbm(64, 16, 16, 6, 5, 3); v = np.clip(.88 - y * .085 + (t - .5) * .5, 0, 1); v = np.where((x % 32 < 1) | (y == 7), .05, v); v = np.where((x % 32 == 1) & (y < 7), .95, v); m = np.broadcast_to(y < 8, (16, 64)); C = rampd(np.broadcast_to(v, (16, 64)), P, .3); o[m, :3] = C[m]; o[m, 3] = 255
    b = (y >= 8) & (y < 12) & ((x % 32 > 3) & (x % 32 < 7)); o[np.broadcast_to(b, (16, 64))] = (*P[1], 255); return o
import sys
for k in (sys.argv[1].split(',') if len(sys.argv) > 1 else BIO):
    T = biome(k); A = np.zeros((176, 512, 4), np.uint8); A[:128, :128] = T['fill']; A[:128, 128:256] = T['wall']; A[:128, 256:280] = T['side']; w = {'gate': 'marb', 'snow': 'wood', 'abyss': 'stone', 'city': 'wood'}.get(k, 'wood')
    if w not in RAMP: ext('marb', '#4a4468 #746c94 #a49cbc #d0c8d8 #f0eaea #ffffff')
    A[:16, 288:352] = plank(RAMP[w], w); A[128:176, :256] = T['top']; A[128:168, 256:512] = T['ceil']; savep(f'{OUT}/t_{k}.png', A)
if len(sys.argv) > 1: sys.exit()
import land0
L = land0.layers()
for k, v in L.items(): savep(f'{OUT}/l_tomb_{k}.png', v)
os.system(f'du -ch {OUT}/t_* | tail -1; du -ch {OUT}/l_* | tail -1')
