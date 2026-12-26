// Цельный мир: тайлы 16 px, профили склонов, пещеры, тайники, места. Детерминирован
export const TS = 16, W = 3320, H = 330;
/** с 20 декабря по 14 января в деревне Новый год */
export const NY = () => { const d = new Date(), m = d.getMonth(), q = d.getDate(); return m === 11 && q >= 20 || m === 0 && q <= 14; };
export const T = new Uint8Array(W * H), HL = new Uint8Array(W * H), HR = new Uint8Array(W * H), BG = new Uint8Array(W * H);
export const AIR = 0, SOL = 1, ONE = 2, SLO = 3, BRK = 4, WAT = 5, SPK = 6, LAV = 6, ROOF = 7, THO = 8, DOR = 9; export const ghost = { v: 0 };   // ghost: герой сейчас проходит сквозь терновник
export const ents = [], places = [], secrets = [];
export const REG = [
  { id: 'snow', n: 'Снежный монастырь', a: 30, b: 560, lv: [18, 30], y: 150 },
  { id: 'bamboo', n: 'Бамбуковое море', a: 560, b: 1060, lv: [6, 18], y: 176 },
  { id: 'tomb', n: 'Могила Клинков', a: 1060, b: 1500, lv: [1, 7], y: 178 },
  { id: 'city', n: 'Город Фонарей', a: 1500, b: 1980, lv: [28, 42], y: 178 },
  { id: 'canyon', n: 'Алый каньон', a: 1980, b: 2490, lv: [40, 56], y: 170 },
  { id: 'gate', n: 'Небесные врата', a: 1130, b: 1720, lv: [58, 75], y: 60, sky: 1 },
  { id: 'abyss', n: 'Бездна', a: 1060, b: 1500, lv: [10, 80], y: 270, deep: 1 },
  { id: 'sea', n: 'Драконье море', a: 2520, b: 3290, lv: [14, 90], y: 178, deep: 1 },
  { id: 'ash', n: 'Пепельная гора', a: 1494, b: 1975, lv: [12, 90], y: 284, deep: 1 },
  { id: 'deep', n: 'Дно', a: 1996, b: 2134, lv: [20, 90], y: 292, deep: 1, hid: 1 }];
/** бадьи и всё, что ездит с героем на спине: { x, y, w } середина и верх в px */
export const movers = [];
const BIDX = Object.fromEntries(REG.map((r, i) => [r.id, i]));
let sd = 7; export const rnd = () => { sd = (sd * 16807) % 2147483647; return sd / 2147483647; }; export const seed = s => { sd = (s % 2147483646) + 1; }; const R = (a, b) => a + rnd() * (b - a), RI = (a, b) => Math.floor(R(a, b + 1)), pick = a => a[Math.floor(rnd() * a.length)];
const I = (x, y) => y * W + x;
export const surf = new Float32Array(W + 1), SA = new Float32Array(W), SB = new Float32Array(W), SP = new Uint8Array(W);   // высота поверхности в px на границах тайлов
export function regAt(x, y) { const tx = x / TS, ty = y / TS; if (tx >= 2520) return BIDX.sea; if (tx >= 1493 && tx < 1976 && (ty > 214 || ty > 188 && tx >= 1498 && tx < 1507)) return BIDX.ash; if (ty < 112 && tx > 1080 && tx < 1760) return BIDX.gate; if (ty > 238 && tx > 1040 && tx < 1520) return BIDX.abyss; if (ty > 246 && tx > 1996 && tx < 2134) return BIDX.deep; for (let i = 0; i < 5; i++) if (tx < REG[i].b) return i; return 4; }
export function set(x, y, t, hl = 0, hr = 0) { if (x < 0 || y < 0 || x >= W || y >= H) return; const i = I(x, y); T[i] = t; HL[i] = hl; HR[i] = hr; }
export const get = (x, y) => x < 0 || x >= W || y >= H ? SOL : y < 0 ? AIR : T[I(x, y)];
export function solid(px, py) { const x = Math.floor(px / TS), y = Math.floor(py / TS), t = get(x, y); if (t === SOL || t === BRK || t === DOR || t === THO && !ghost.v) return true; if (t === SLO) { const i = I(x, y), f = (px - x * TS) / TS; if (steep(x, y)) return py >= SA[x] + (SB[x] - SA[x]) * f; return py >= (y + 1) * TS - (HL[i] + (HR[i] - HL[i]) * f); } return false; }
/** крутой склон: столбец круче тайла считаем по точной линии, иначе ноги цепляются за обрезки тайлов */
const steep = (x, y) => SP[x] && y * TS < Math.max(SA[x], SB[x]) && (y + 1) * TS > Math.min(SA[x], SB[x]);
/** первый пол по столбцу px в диапазоне y0..y1; ps — считать тонкие площадки, если ступни были выше */
function floorT(px, y0, y1, feet, thru) {
  const x = Math.floor(px / TS); let y = Math.floor(y0 / TS); const ye = Math.floor(y1 / TS);
  for (; y <= ye; y++) { const t = get(x, y), top = y * TS; if (t === SOL || t === BRK) { if (top >= y0 - 1 && top <= y1) { const u = get(x, y - 1); if (u !== SOL && u !== BRK) return top; } else if (top < y0 - 1) continue; } else if (t === SLO) { const i = I(x, y), f = (px - x * TS) / TS, st = steep(x, y), s = st ? SA[x] + (SB[x] - SA[x]) * f : top + TS - (HL[i] + (HR[i] - HL[i]) * f); if (s >= y0 - 1 && s <= y1 && (!st || s < top + TS)) return s; } else if ((t === ONE || t === ROOF) && !thru) { if (top >= y0 - 1 && top <= y1 && feet <= top + 3) return top; } } return null; }
export function floorAt(px, y0, y1, feet, thru) { const f = floorT(px, y0, y1, feet, thru); if (!movers.length || thru) return f; let r = f; for (const m of movers) if (Math.abs(px - m.x) < m.w / 2 && m.y >= y0 - 1 && m.y <= y1 && feet <= m.y + 5 && (r === null || m.y < r)) r = m.y; return r; }
export const water = (px, py) => get(Math.floor(px / TS), Math.floor(py / TS)) === WAT;
// ── помощники ──
const ent = (k, x, y, o = {}) => { const e = { k, x, y, ...o }; ents.push(e); return e; };
function fillSurface(a, b) { for (let x = a; x < b; x++) { const l = surf[x], r = surf[x + 1]; SA[x] = l; SB[x] = r; SP[x] = Math.abs(l - r) > TS && Math.abs(l - r) < 48 ? 1 : 0; const top = Math.floor(Math.min(l, r) / TS), bot = Math.floor((Math.max(l, r) - .01) / TS); for (let y = Math.max(0, top); y < H; y++) { const hl = Math.max(0, Math.min(TS, (y + 1) * TS - l)), hr = Math.max(0, Math.min(TS, (y + 1) * TS - r)); if (hl >= TS && hr >= TS) set(x, y, SOL); else if (hl > 0 || hr > 0) set(x, y, SLO, Math.round(hl), Math.round(hr)); } } }
export const gy = x => surf[Math.max(0, Math.min(W, Math.round(x)))];  // px
const gt = x => Math.floor(gy(x) / TS);
function carve(x, y, r, ry = r) { for (let j = Math.floor(y - ry); j <= y + ry; j++) for (let i = Math.floor(x - r); i <= x + r; i++) if (((i + .5 - x) / r) ** 2 + ((j + .5 - y) / ry) ** 2 <= 1 && i > 1 && i < W - 2 && j < H - 3) { const t = T[I(i, j)]; if (t === SOL || t === SLO || t === BRK) { set(i, j, AIR); BG[I(i, j)] = 1; } } }
function room(x, y, w, h, bg = 1) { for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) { set(i, j, AIR); BG[I(i, j)] = bg; } }
function plat(x, y, w) { for (let i = x; i < x + w; i++) if (get(i, y) === AIR) set(i, y, ONE); }
/** ход по точкам [x,y] с полом: радиус r, пол выравнивается */
function tunnel(P, r = 3.2) { r = Math.max(r, 3.4); for (let k = 0; k < P.length - 1; k++) { const [x0, y0] = P[k], [x1, y1] = P[k + 1], n = Math.ceil(Math.hypot(x1 - x0, y1 - y0) * 2); for (let i = 0; i <= n; i++) { const t = i / n, w = Math.sin((x0 + (x1 - x0) * t) * .7) * .5; carve(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r + w * .6, r + w); } if (Math.abs(y1 - y0) > Math.abs(x1 - x0) * 1.1) { const s = Math.sign(y1 - y0); let side = 1; for (let y = Math.min(y0, y1) + 3; y < Math.max(y0, y1) + r + .4; y += 3) { const x = x0 + (x1 - x0) * ((y - y0) / (y1 - y0)); plat(Math.round(x + (side > 0 ? 0 : -r)), Math.round(y), Math.round(r)); side = -side; } } } }
/** сгладить ступени в 1 тайл на полах пещер */
function slopes(x0, y0, x1, y1) { for (let x = x0; x < x1; x++) for (let y = y0; y < y1; y++) { if (T[I(x, y)] !== AIR || T[I(x, y + 1)] !== SOL) continue; const L = T[I(x - 1, y)] === SOL && T[I(x - 1, y - 1)] === AIR, Rr = T[I(x + 1, y)] === SOL && T[I(x + 1, y - 1)] === AIR; if (L && !Rr) set(x, y, SLO, 16, 0); else if (Rr && !L) set(x, y, SLO, 0, 16); } }
/** тайник: комната за разбиваемой стеной. dir: куда комната от стены */
function secret(id, x, y, dir, w = 13, h = 7, o = {}) { const x0 = dir > 0 ? x : x - w; room(x0, y - h + 1, w, h); const wx = dir > 0 ? x - 1 : x; for (let j = 0; j < 6; j++) { set(wx, y - j, o.thorn ? THO : BRK); BG[I(wx, y - j)] = 1; for (let c = 1; c <= 6; c++) { const q = wx - dir * c; if (get(q, y - j) === SOL || get(q, y - j) === SLO) { set(q, y - j, AIR); BG[I(q, y - j)] = 1; } } } if (o.thorn) ent('thorn', (wx + .5) * TS, (y + 1) * TS, {}); const s = { id, x: x0 + w / 2, y, wx, dir, ...o }; secrets.push(s); ent('secret', (x0 + (dir > 0 ? w - 3.5 : 3.5)) * TS, (y + 1) * TS, { id, ...o }); for (const q of [2, w - 2]) ent('prop', (x0 + q) * TS, (y + 1) * TS, { p: 'candle' }); return s; }
const spawn = (kind, x, y, n = 1, o = {}) => ent('mob', x * TS, y, { kind, n, ...o });
const prop = (p, x, o = {}) => ent('prop', x * TS, gy(x), { p, ...o });
/** ровная площадка */
function flat(a, b, v = null) { const y = v ?? Math.round((surf[a] + surf[b]) / 2 / 8) * 8; for (let x = a; x <= b; x++) surf[x] = y; const e = 6; for (let i = 1; i <= e; i++) { const t = i / (e + 1); if (a - i >= 0) surf[a - i] = surf[a - i] * t + y * (1 - t); if (b + i <= W) surf[b + i] = surf[b + i] * t + y * (1 - t); } return y; }
export function gen() {
  seed(20261224); ents.length = places.length = secrets.length = 0; T.fill(0); BG.fill(0);
  // ── поверхность ──
  const oct = (x, f, s) => Math.sin(x * f + s) * .6 + Math.sin(x * f * 2.13 + s * 1.7) * .28 + Math.sin(x * f * 4.7 + s * 2.3) * .12;
  for (let x = 0; x <= W; x++) { let y;
    if (x < 560) { const t = Math.max(0, Math.min(1, (560 - x) / 430)); y = 176 - 62 * t * t * (3 - 2 * t) + oct(x, .05, 1) * 3.4; if (x < 56) y -= (56 - x) * 1.6; }
    else if (x < 1060) y = 176 + oct(x, .036, 2) * 5 + oct(x, .013, 5) * 4;
    else if (x < 1500) y = 178 + oct(x, .05, 3) * 2.2 - 21 * Math.exp(-(((x - 1262) / 62) ** 2)) * 1;
    else if (x < 1980) y = 179 + oct(x, .02, 1) * .8;
    else if (x < 2520) y = 172 + oct(x, .03, 7) * 3.4 + (x > 2470 ? -(x - 2470) * 1.6 : 0);
    else y = 178 - Math.max(0, 2556 - x) * .95 - Math.max(0, x - 3264) * 1.6;
    surf[x] = y * TS; }
  for (const b of [560, 1060, 1500, 1980]) for (let i = -14; i <= 14; i++) { const t = (i + 14) / 28; surf[b + i] = surf[b - 14] * (1 - t) + surf[b + 14] * t; }
  for (let k = 0; k < 2; k++) for (let x = 1; x < W; x++) { const d = surf[x] - surf[x - 1]; if (Math.abs(d) > 15) surf[x] = surf[x - 1] + Math.sign(d) * 15; }
  for (let x = 0; x <= W; x++) surf[x] = Math.round(surf[x]);
  build();
  for (const r of [[1060, 170, 1500, 232], [560, 150, 1060, 240], [60, 100, 560, 240], [1500, 170, 1980, 240], [1980, 150, 2490, 240], [1050, 238, 1512, 326], [2560, 150, 3270, 300], [1507, 244, 1968, 322]]) slopes(...r);
}
let build = () => { };
export const setBuild = f => { build = f; };
/** найденный тайник после загрузки уже открыт */
export function open(s) { for (let j = 0; j < 7; j++) if (get(s.wx, s.y - j) === BRK) set(s.wx, s.y - j, AIR); }
export const lib = { R, RI, pick, ent, fillSurface, gt, carve, room, plat, tunnel, secret, spawn, prop, flat, I, BIDX };
