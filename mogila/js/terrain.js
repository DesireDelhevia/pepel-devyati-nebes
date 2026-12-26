// Рисовальщик земли: куски 256×256 по текстурам биома, с кромками и темнотой в глубине
import { TS, W, H, T, HL, HR, BG, SOL, SLO, BRK, ONE, WAT, AIR, SPK, regAt, REG, surf } from './world.js?v=2612260630';
export const CH = 256; const BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5].map(v => (v + .5) / 16);
export const tex = {};   // биом -> {fill,wall,side,top,ceil} по Uint32
export function addBiome(id, img) {
  const c = document.createElement('canvas'); c.width = 512; c.height = 176; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(img, 0, 0); const g = (a, b, w, h) => new Uint32Array(x.getImageData(a, b, w, h).data.buffer.slice(0));
  tex[id] = { fill: g(0, 0, 128, 128), wall: g(128, 0, 128, 128), side: g(256, 0, 24, 128), plank: g(288, 0, 64, 16), top: g(0, 128, 256, 48), ceil: g(256, 128, 256, 40) };
}
// глубина от воздуха (в тайлах, 0..7) считается один раз по запросу для окна
const dist = new Uint8Array(W * H).fill(255); const isS = t => t === SOL || t === BRK;
export function calcDist() { dist.fill(255); const q = new Int32Array(W * H); let h = 0, n = 0; for (let i = 0; i < W * H; i++) if (!isS(T[i])) { dist[i] = 0; } for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * W + x; if (dist[i]) continue; for (const j of [i - 1, i + 1, i - W, i + W]) if (j >= 0 && j < W * H && dist[j] === 255) { dist[j] = 1; q[n++] = j; } } while (h < n) { const i = q[h++], d = dist[i]; if (d >= 8) continue; for (const j of [i - 1, i + 1, i - W, i + W]) if (j >= 0 && j < W * H && dist[j] === 255) { dist[j] = d + 1; q[n++] = j; } } }
const DK = { tomb: [10, 6, 16], bamboo: [5, 10, 12], snow: [9, 14, 28], city: [12, 8, 10], canyon: [18, 6, 10], gate: [30, 24, 52], abyss: [4, 3, 10], sea: [4, 8, 18], ash: [8, 5, 7], deep: [7, 3, 16] };
const dim = (c, k) => 0xff000000 | (c >> 16 & 255) * k << 16 | (c >> 8 & 255) * k << 8 | (c & 255) * k;
/** back: стена пещер, front: земля. Возвращает [есть стена, есть земля] */
export function bake(cx, cy, back, front) {
  const im = new ImageData(CH, CH), D = new Uint32Array(im.data.buffer), ib = new ImageData(CH, CH), Bk = new Uint32Array(ib.data.buffer), X0 = cx * CH, Y0 = cy * CH, n = CH / TS; let any = false, ab = false;
  const col = (x, y) => (x < 0 || x >= W || y < 0 || y >= H) ? SOL : T[y * W + x];
  // поверхность пола для каждого столбца пикселей по тайлам: высота кромки внутри тайла, −1 нет
  for (let ty = -1; ty <= n; ty++) for (let tx = 0; tx < n; tx++) {
    const wx = X0 / TS + tx, wy = Y0 / TS + ty; if (wy < 0 || wy >= H || wx >= W) continue; const i = wy * W + wx, t = T[i], bid = REG[regAt(wx * TS, wy * TS)].id, B = tex[bid] || tex.tomb, dk = DK[bid]; const px0 = tx * TS, py0 = ty * TS;
    const bg = BG[i];
    if (ty >= 0 && ty < n && bg && t !== SOL) { ab = true; for (let x = 0; x < TS; x++) { const gx = X0 + px0 + x, sy = bid === 'gate' ? -1e9 : surf[wx] + (surf[wx + 1] - surf[wx]) * x / TS; for (let y = 0; y < TS; y++) { const gyy = Y0 + py0 + y, d = gyy - sy; if (d < 0) { const c = d >= -20 ? B.top[Math.floor(d + 20) * 256 + (gx & 255)] : 0; if (c >>> 24) Bk[(py0 + y) * CH + px0 + x] = dim(c, .62); continue; } let c = d < 28 ? B.top[Math.floor(d + 20) * 256 + (gx & 255)] : 0; Bk[(py0 + y) * CH + px0 + x] = c >>> 24 ? dim(c, .62) : B.wall[(gyy & 127) * 128 + (gx & 127)]; } } }
    if (t === WAT && ty >= 0 && ty < n) { any = true; continue; }
    if (isS(t) || t === SLO) { any = true; const d0 = dist[i] === 255 ? 9 : dist[i], dl = Math.min(9, wx ? dist[i - 1] : 9), dr = Math.min(9, dist[i + 1] ?? 9), du = Math.min(9, wy ? dist[i - W] : 9), dn = Math.min(9, dist[i + W] ?? 9);
      for (let x = 0; x < TS; x++) { const s = t === SLO ? TS - Math.floor(HL[i] + (HR[i] - HL[i]) * (x + .5) / TS) : 0; for (let y = Math.max(s, -py0); y < TS && py0 + y < CH; y++) { const gx = X0 + px0 + x, gyy = Y0 + py0 + y; let c = B.fill[(gyy & 127) * 128 + (gx & 127)]; const fx = (x - 7.5) / TS, fy = (y - 7.5) / TS; const d = Math.min(9, d0) + (fx < 0 ? (Math.min(9, d0) - dl) * fx : (dr - Math.min(9, d0)) * fx) + (fy < 0 ? (Math.min(9, d0) - du) * fy : (dn - Math.min(9, d0)) * fy); let k = (d - 1.1) / 5.4; if (k > 0) { k = Math.min(.93, Math.floor(Math.pow(Math.min(1, k), .8) * 6 + BAY[(gyy & 3) * 4 + (gx & 3)]) / 6); const r = c & 255, g = c >> 8 & 255, b = c >> 16 & 255; c = 0xff000000 | (b + (dk[2] - b) * k) << 16 | (g + (dk[1] - g) * k) << 8 | (r + (dk[0] - r) * k); } D[(py0 + y) * CH + px0 + x] = c; } }
    }
  }
  const put = (x, y, c) => { if (x >= 0 && y >= 0 && x < CH && y < CH && (c >>> 24)) D[y * CH + x] = c; };
  // боковые кромки, потолки, затем верх
  for (let ty = -2; ty <= n + 1; ty++) for (let tx = -1; tx <= n; tx++) {
    const wx = X0 / TS + tx, wy = Y0 / TS + ty; if (wy < 0 || wy >= H || wx < 0 || wx >= W) continue; const i = wy * W + wx, t = T[i]; if (!isS(t)) continue; const B = tex[REG[regAt(wx * TS, wy * TS)].id] || tex.tomb, px0 = tx * TS, py0 = ty * TS; const L = col(wx - 1, wy), Rr = col(wx + 1, wy), Dn = col(wx, wy + 1);
    if (!isS(L) && L !== SLO) for (let y = 0; y < TS; y++) for (let x = 0; x < 16; x++) put(px0 + x, py0 + y, B.side[((Y0 + py0 + y) & 127) * 24 + x]);
    if (!isS(Rr) && Rr !== SLO) for (let y = 0; y < TS; y++) for (let x = 0; x < 16; x++) put(px0 + 15 - x, py0 + y, B.side[((Y0 + py0 + y + 61) & 127) * 24 + x]);
    if (!isS(Dn) && Dn !== SLO) for (let x = 0; x < TS; x++) for (let r = 0; r < 40; r++) put(px0 + x, py0 + TS - 14 + r, B.ceil[r * 256 + ((X0 + px0 + x) & 255)]);
    if (t === BRK) for (let y = 0; y < TS; y++) for (let x = 0; x < TS; x++) if (((x * 7 + y * 13 + wx * 3) % 23) < 2 || Math.abs(x - 8 + Math.sin((Y0 + py0 + y) * .55) * 3) < 1) put(px0 + x, py0 + y, 0xff0c0610);
  }
  for (let ty = -3; ty <= n + 2; ty++) for (let tx = 0; tx < n; tx++) {
    const wx = X0 / TS + tx, wy = Y0 / TS + ty; if (wy < 0 || wy >= H || wx >= W) continue; const i = wy * W + wx, t = T[i]; const B = tex[REG[regAt(wx * TS, wy * TS)].id] || tex.tomb, px0 = tx * TS, py0 = ty * TS;
    if (t === ONE) { any = true; for (let x = 0; x < TS; x++) for (let y = 0; y < 12; y++) put(px0 + x, py0 + y, B.plank[y * 64 + ((X0 + px0 + x) & 63)]); continue; }
    const up = wy ? T[i - W] : AIR; let sl = t === SLO, fl = isS(t) && !isS(up) && up !== SLO; if (!sl && !fl) continue; if (BG[wy ? i - W : i] && fl === false && !sl) continue;
    const cave = BG[wy ? i - W : i];
    for (let x = 0; x < TS; x++) { const s = sl ? TS - Math.floor(HL[i] + (HR[i] - HL[i]) * (x + .5) / TS) : 0; const gx = (X0 + px0 + x) & 255; for (let r = 0; r < 48; r++) { const c = B.top[r * 256 + gx]; if (c >>> 24) put(px0 + x, py0 + s + r - 20, c); } }
  }
  if (ab) back.getContext('2d').putImageData(ib, 0, 0); if (any) front.getContext('2d').putImageData(im, 0, 0); return [ab, any];
}
