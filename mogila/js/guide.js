// Дорога: путь к цели по настоящему миру с учётом того, что герой умеет, искра-проводник и подсказки «что сейчас можно»
import { asks } from './soul.js?v=2612260828'; import * as WD from './world.js?v=2612260828'; import * as ST from './state.js?v=2612260828'; import { WEAPONS, TOMES } from './data.js?v=2612260828'; import { sfx } from './audio.js?v=2612260828'; import { FERRY } from './ashw.js?v=2612260828'; import { calls } from './ash.js?v=2612260828'; import { waits, NINE } from './nine.js?v=2612260828';
const { W, H, TS, AIR, SOL, ONE, SLO, BRK, WAT, ROOF, THO, LAV, DOR, get } = WD, abs = Math.abs;
const hard = t => t === SOL || t === BRK || t === SLO || t === DOR, flo = t => hard(t) || t === ONE || t === ROOF;
let F = null, fk = '';
/** полы по столбцам: где герой может стоять. Строка = ряд, на котором ступни */
export function floors() {
  const k = Object.keys(ST.S.secrets).length + '_' + ST.has('shadow') + '_' + (ST.S.ash?.v || 0); if (F && fk === k) return F; fk = k; F = new Array(W); const T = WD.T, no = t => hard(t) || t === THO && !ST.has('shadow');
  for (let x = 0; x < W; x++) { const L = []; for (let y = 5; y < H - 1; y++) { const t = T[y * W + x]; if (!flo(t)) continue; const u = T[(y - 1) * W + x]; if (u === LAV || hard(u) || no(T[(y - 2) * W + x]) || no(T[(y - 3) * W + x]) || no(T[(y - 4) * W + x]) || t === ONE && u === ONE) continue; L.push(y); } F[x] = L; } return F;
}
/** пол под точкой: ближайший к ступням */
export function foot(x, y) { floors(); let b = null, d = 9; for (let k = 0; k < 4 && b === null; k++) for (const s of k ? [-k, k] : [0]) for (const f of F[Math.max(0, Math.min(W - 1, x + s))]) { const q = f >= y ? f - y : (y - f) * 2; if (q < d) { d = q; b = [x + s, f]; } } if (b) return b; for (const f of F[x] || []) if (f >= y) return [x, f]; return null; }
/** что герой умеет: ab = { dj двойной прыжок, wl по стене, sh сквозь терновник } */
export const able = () => ({ dj: ST.has('double'), wl: ST.has('wall'), sh: ST.has('shadow') });
/** куда можно попасть из клетки: to(X, Y, цена, способ) ; способы: 0 идти, 1 прыжок, 2 упасть, 3 сквозь доски, 4 по стене */
export function edges(x, y, { dj, wl, sh }, to) {
  const T = WD.T, bad = (x, y) => { const t = T[y * W + x]; return hard(t) || t === LAV || t === THO && !sh; }, wet = T[(y - 2) * W + x] === WAT || T[(y - 1) * W + x] === WAT;
  for (const d of [-1, 1]) { const X = x + d; if (X < 2 || X > W - 3) continue; let low = null; for (const f of F[X]) { const v = f - y; if (v >= -2 && v <= 3) { if (v < -1 && !(T[f * W + X] === SLO && T[y * W + x] === SLO && WD.gy(X) < (f + 1) * TS + 4 && WD.gy(X) > (f - 2) * TS)) { to(X, f, 5, 1); continue; } to(X, f, 1 + abs(v) * .2, 0); /* этот пол и примет: глубже в том же столбце только сквозь доски */ if (v >= -1) { low = null; break; } } else if (v > 3) { low = f; break; } }
    if (low !== null) { let ok = 1; for (let q = y - 4; q < low && ok; q++) if (bad(X, q) || q >= y && flo(T[q * W + X])) ok = 0; if (ok) to(X, low, 2 + (low - y) * .35, 2); } }
  const u = T[y * W + x]; if (u === ONE || u === ROOF) for (const f of F[x]) if (f > y) { let ok = 1; for (let q = y + 1; q < f && ok; q++) if (bad(x, q)) ok = 0; if (ok) to(x, f, 3 + (f - y) * .35, 3); break; }
  const U = wet ? dj ? 14 : 10 : dj ? 8 : 4, R = dj ? 12 : 7; let cl = 0; while (cl < U && !bad(x, y - 5 - cl)) cl++;                       // cl: на сколько есть куда прыгать вверх
  for (let dx = -R; dx <= R; dx++) { const X = x + dx; if (X < 2 || X > W - 3) continue; for (const f of F[X]) { const up = y - f; if (up > U) continue; if (up < -5) break; if (up <= 0 && abs(dx) < 2 || up > cl || abs(dx) > (dj ? 13 : 7.4) - Math.max(0, up) * (dj ? .7 : .85)) continue; const t = Math.min(y, f), sg = Math.sign(dx); let ok = 1; for (let q = x; ok; q += sg) { if (bad(q, t - 1) || bad(q, t - 2) || bad(q, t - 3) || bad(q, t - 4)) ok = 0; if (q === X) break; } if (ok) for (let q = t; q < f && ok; q++) if (bad(X, q) || flo(T[q * W + X])) ok = 0; /* доски и крыши ловят того, кто падает сверху */ if (ok) to(X, f, 4 + abs(dx) * 1.1 + Math.max(0, up) * 1.5, 1); } }
  if (x > 1580 && x < 1706) for (const [a, b, c, d] of FERRY) { if (abs(x - a) < 2 && abs(y - b) < 2) to(c, d, 14, 5); if (abs(x - c) < 2 && abs(y - d) < 2) to(a, b, 14, 5); }
  if (wl) for (const d of [-1, 1]) for (let o = 1; o <= 3; o++) { const cx = x + d * (o - 1); if (bad(cx, y - 2)) break; let r = 3; while (r <= U + 1 && !bad(cx, y - r) && !hard(T[(y - r) * W + cx + d])) r++; if (r > U + 1 || bad(cx, y - r)) continue; let q = y - r; while (q > 6 && y - q < 70 && hard(T[q * W + cx + d]) && !bad(cx, q - 4)) q--; if (y - q < 5 || hard(T[q * W + cx + d])) continue; for (let X = cx + d, k = 0; k < 3; k++, X += d) { let no = 0; for (const f of F[X] || []) if (f >= q - 1 && f <= q + 3) { if (bad(X, f - 2)) { no = 1; break; } to(X, f, 14 + (y - f) * 2.6, 4); } if (no || bad(X, q) || bad(X, q - 1)) break; } break; }
}
/** путь от a до b (тайлы). Возвращает { p: [[x, y, как], …], ok }; как: w идти, j прыжок, f упасть, d сквозь доски, c по стене */
export function route(a, b, lim = 60000) {
  floors(); const s = foot(Math.round(a[0]), Math.round(a[1])), e = foot(Math.round(b[0]), Math.round(b[1])); if (!s || !e) return null; const ab = able();
  const g = new Float32Array(W * H).fill(1e9), cm = new Int32Array(W * H).fill(-1), how = new Uint8Array(W * H), done = new Uint8Array(W * H), Q = [], id = (x, y) => y * W + x, [ex, ey] = e, hh = (x, y) => abs(x - ex) + abs(y - ey) * .35;
  const push = (f, i) => { let n = Q.length; Q.push([f, i]); while (n) { const p = n - 1 >> 1; if (Q[p][0] <= Q[n][0]) break; [Q[p], Q[n]] = [Q[n], Q[p]]; n = p; } }, pop = () => { const r = Q[0], l = Q.pop(); if (Q.length) { Q[0] = l; let n = 0; for (; ;) { let m = n, a = 2 * n + 1; if (a < Q.length && Q[a][0] < Q[m][0]) m = a; if (a + 1 < Q.length && Q[a + 1][0] < Q[m][0]) m = a + 1; if (m === n) break; [Q[m], Q[n]] = [Q[n], Q[m]]; n = m; } } return r; };
  const S = id(...s); g[S] = 0; push(hh(...s), S); let best = S, bh = hh(...s), end = -1, n = 0; const E = 'wjfdcb';
  while (Q.length && n < lim) {
    const [, i] = pop(); if (done[i]) continue; done[i] = 1; n++; const x = i % W, y = (i - x) / W, c = g[i], h = hh(x, y); if (h < bh) { bh = h; best = i; } if (abs(x - ex) <= 1 && abs(y - ey) <= 2) { end = i; break; }
    edges(x, y, ab, (X, Y, k, q) => { const j = id(X, Y), v = c + k; if (v < g[j]) { g[j] = v; cm[j] = i; how[j] = q; push(v + hh(X, Y), j); } });
  }
  let i = end >= 0 ? end : best; const p = []; while (i >= 0 && p.length < 9000) { const x = i % W; p.push([x, (i - x) / W, E[how[i]]]); i = cm[i]; } p.reverse(); return { p, ok: end >= 0, n };
}
const HOW = { j: '▲ прыжок', d: '▼ сквозь доски', f: '▼ вниз', c: '▲ по стене', b: 'жди бадью' };
export class Guide {
  constructor(g) { this.g = g; this.on = 0; this.P = null; this.i = 0; this.x = 0; this.y = 0; this.t = 0; this.cd = 0; this.up = 0; this.mut = {}; this.qt = 0; }
  /** куда сейчас идти, в тайлах */
  aim() { const u = this.g.ui, q = u?.cur(); if (!q || q.k === 'none' || q.k === 'realm') return null; if (q.sec && !ST.S.secrets[q.sec]) { const s = WD.secrets.find(s => s.id === q.sec); return { x: s.wx - s.dir * 2, y: s.y, q }; } const p = u.qpos(q); if (!p) return null; const x = p[0]; return { x, y: p[1] ?? Math.floor(WD.gy(x) / TS), q }; }
  me() { const h = this.g.hero; return [Math.floor(h.x / TS), Math.round(h.y / TS)]; }
  /** включить: say 1 = сказать «иди за искрой». Вернёт false, если пешком не дойти */
  go(say) { const a = this.aim(); if (!a) return false; const r = route(this.me(), [a.x, a.y]); if (!r) return false; this.P = r.p; this.ok = r.ok; this.tq = a.q; this.i = 0; this.cd = 2; if (!this.on) { const h = this.g.hero; this.x = h.x; this.y = h.y - 60; this.a = 0; this.mkI(); if (say !== 0) sfx('glim'); } this.on = 1; this.life = say ? 1e9 : 26; if (say && !this.sd) { this.sd = 1; setTimeout(() => this.g.vox?.say(r.ok ? 'Иди за искрой. Я полечу впереди.' : 'Дальше не вижу. Доведу, докуда смогу.', 1), 500); } return r.ok; }
  off() { if (!this.on) return; this.on = 0; this.P = null; const g = this.g; g.lights = g.lights.filter(l => l !== this.L); for (const i of this.I || []) i.destroy(); this.I = null; }
  mkI() { const g = this.g, m = (s, c, a, d) => g.add.image(0, 0, 'glow').setScale(s).setTint(c).setBlendMode(1).setAlpha(a).setDepth(d); this.I = [m(.62, 0xff5a30, .34, 48), m(.20, 0xffb070, .95, 48.1), m(.085, 0xffffff, 1, 48.2)]; this.L = { x: 0, y: 0, L: { r: 95, c: 0xff9050 } }; g.lights.push(this.L); }
  /** словами: куда и далеко ли. null, если искра не ведёт */
  word() { if (!this.on || !this.P) return null; const P = this.P, i = this.i, n = P.length - i; for (let k = i + 1; k < Math.min(P.length, i + 7); k++) if (P[k][2] !== 'w') { const p = P[k], o = P[k - 1]; if (p[2] === 'j' && p[1] >= o[1] - 1) continue; return HOW[p[2]]; } if (n < 7) return 'здесь'; return `${P[Math.min(P.length - 1, i + 6)][0] >= P[i][0] ? '►' : '◄'} ${Math.round(n / 3)} м`; }
  update(dt) {
    const g = this.g, h = g.hero, S = ST.S; this.up += dt; this.auto(dt); if (!this.on) return; const P = this.P, q = g.ui.cur(); this.life -= dt; if (g.tr || h.st === 'dead' || q !== this.tq || this.life <= 0) return this.off(); this.cd -= dt;
    const [mx, my] = this.me(); let b = this.i, bd = 1e9; for (let k = Math.max(0, this.i - 12); k < Math.min(P.length, this.i + 46); k++) { const d = abs(P[k][0] - mx) + abs(P[k][1] - my) * 1.3 - k * .002; if (d < bd) { bd = d; b = k; } } if (bd < 7) this.i = b; if (bd > 9 && h.gr && this.cd <= 0) { this.cd = 1.6; const a = this.aim(), r = a && route([mx, my], [a.x, a.y]); if (r) { this.P = r.p; this.ok = r.ok; this.i = 0; } return; }
    let k = this.i, s = 0; while (k < P.length - 1 && s < (h.st === 'ride' ? 16 : 8)) { k++; s += abs(P[k][0] - P[k - 1][0]) + abs(P[k][1] - P[k - 1][1]); if (P[k][2] !== 'w' && k > this.i + 1) break; }
    if (P.length - this.i < 4) { this.end = (this.end || 0) + dt; if (this.end > 2.2 && this.life < 1e8) { this.end = 0; return this.off(); } if (this.end > 5) { this.end = 0; if (!this.ok) g.ui.toast('Дальше пешком не пройти. Открой карту и перенесись к каменному мечу'); return this.off(); } } else this.end = 0;
    const tx = P[k][0] * TS + 8, ty = P[k][1] * TS - 54 + Math.sin(this.up * 2.6) * 6, e = 1 - Math.exp(-dt * 4.2); const ox = this.x; this.x += (tx - this.x) * e; this.y += (ty - this.y) * e; const cb = h.cbT > 0 ? .25 : 1; this.a += (cb - this.a) * Math.min(1, dt * 3); const f = .86 + .14 * Math.sin(this.up * 9); this.I.forEach((m, i) => m.setPosition(this.x, this.y).setAlpha([.34, .95, 1][i] * this.a * f)); this.L.x = this.x; this.L.y = this.y;
    if (Math.random() < dt * (14 + abs(this.x - ox) * 6)) g.fx.ember(this.x + (Math.random() - .5) * 6, this.y + (Math.random() - .5) * 6, Math.random() < .5 ? 0xff7a40 : 0xffc080);
  }
  /** сама показывает дорогу: в начале игры, в новом задании и если долго стоишь без дела */
  auto(dt) {
    const S = ST.S, g = this.g, h = g.hero; if (g.ui.paused || g.tr || S.opt.spark === 0 || h.st === 'dead') return; if (this.lq !== S.q) { this.lq = S.q; this.qt = 0; this.w = S.q < 7 ? 2.5 : 5; this.fr = 1; } this.qt += dt; this.idl = Math.abs(h.vx) < 6 && h.gr ? (this.idl || 0) + dt : 0; if (this.on || h.cbT > 0 || (this.w -= dt) > 0) return; const early = S.q < 3; if (!early && !this.fr && this.idl < 8 || !h.gr) return; this.fr = 0; this.w = early ? 12 : 240; this.go();
  }
  /** перенос поближе: каменный меч, от которого до цели заметно короче */
  near(p) { const a = p || this.aim(); if (!a) return null; const S = ST.S, [mx, my] = this.me(), c = (x, y) => abs(x - a.x) + abs(y - a.y) * 2.2; let b = null, d = c(mx, my) - 36; for (const q of WD.places) if (S.shr[q.id] && c(q.x, q.y) < d) { d = c(q.x, q.y); b = q; } return b; }
  // ── что сейчас можно ──
  advice() {
    const S = ST.S, g = this.g, M = this.mut, t = this.up, ok = (k, v = 0) => !(M[k] && M[k].t > t && M[k].v >= v), T = Object.values(S.tomes).length && Object.keys(S.tomes).find(k => !S.tomes[k].l), E = Object.keys(S.elix).find(k => S.elix[k] === 0), w = S.eq[S.sl], o = S.w[w], c = ST.wcost(w);
    if (this.g.dew?.L.size && ok('dew')) return { k: 'dew', t: 'Роса на клинках: вытри', tab: 'quest', sel: { qv: 'f', nn: 'dew', nf: null } };
    if (g.region === 'city' && !S.vo?.wen && S.trk !== 'm:1' && !g.under() && !g.mkt?.inz(g.hero.x) && g.sun.ph('city') === 'n' && ok('mkt')) return { k: 'mkt', t: 'Открыт ночной рынок', trk: 'm:1' };
    if (ST.canRise()?.ok && ok('rise')) return { k: 'rise', t: 'Прорыв готов', tab: 'hero' }; if (T && ok('tome')) return { k: 'tome', t: `Прочти: ${TOMES[T].n}`, tab: 'tomes', sel: { t: T } }; if (E && ok('elix')) return { k: 'elix', t: 'Выпей эликсир', tab: 'elix', sel: { e: E } };
    { const a = asks().find(id => S.eq.includes(id) && S.trk !== 'w:' + id && ok('ask' + id)); if (a) return { k: 'ask' + a, t: `Просьба: ${WEAPONS[a].n}`, tab: 'blades', sel: { w: a, f: '', mem: 1 } }; }
    for (const id of S.eq) if (id && S.w[id]?.n > 0 && S.w[id].s < 5 && ok('wake' + id, S.w[id].s)) return { k: 'wake' + id, v: S.w[id].s, t: `Пробуди: ${WEAPONS[id].n}`, tab: 'blades', sel: { w: id, f: '' } };
    { const r = waits(); if (r && ok('rid')) return { k: 'rid', t: `Загадка ждёт: ${NINE[r].g}`, tab: 'quest', sel: { qv: 'f', nn: r, nf: null } }; }
    if (calls() && !S.ash.q && ok('ash')) return { k: 'ash', t: 'Кузнец Гу хочет поговорить', tab: 'todo' }; if (S.tears >= 10 && ok('call', Math.floor(S.tears / 30))) return { k: 'call', v: Math.floor(S.tears / 30), t: `Зов: хватит на ${Math.floor(S.tears / 10)}`, tab: 'call' }; if (o && o.l < ST.wmax() && o.l < S.lvl && S.silver >= c.silver * 3 && S.ore >= c.ore * 3 && ok('up', o.l)) return { k: 'up', v: o.l, t: `Закали: ${WEAPONS[w].n}`, tab: 'blades', sel: { w, f: '' } };
    const D = Object.keys(S.tomes).find(k => S.tomes[k].l > 0 && S.tomes[k].l < 10 && S.pages >= ST.tcost(S.tomes[k].l)); if (D && ok('deep', S.pages >> 4)) return { k: 'deep', v: S.pages >> 4, t: 'Углуби трактат', tab: 'tomes', sel: { t: D } }; return null;
  }
  /** подсказку увидели или нажали: молчим о ней десять минут */
  hush(a, s = 600) { this.mut[a.k] = { t: this.up + s, v: a.v || 0 }; }
}
export const lost = () => { const S = ST.S; return S.q <= 1 && S.lvl >= 3 && !S.told; };
