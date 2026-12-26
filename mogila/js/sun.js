// Время суток: закат, ночь, рассвет. Небо у каждой земли своё, меняется светило, загораются звёзды и огни, на рассвете выпадает роса
import * as WD from './world.js?v=2612260901'; import * as ST from './state.js?v=2612260901'; import { SKY } from './data.js?v=2612260901'; import { sfx, amb, retune } from './audio.js?v=2612260901';
const { TS } = WD, R = (a, b) => a + Math.random() * (b - a), cl = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, sm = (a, b, v) => { const t = cl((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const ch = (c, s) => c >> s & 255, mix = (a, b, k) => [16, 8, 0].reduce((o, s) => o | Math.round(ch(a, s) + (ch(b, s) - ch(a, s)) * k) << s, 0);
/** земли под открытым небом. У Небесных врат всегда закат, под землёй часов нет */
export const OUT = { tomb: 1, bamboo: 1, snow: 1, city: 1, canyon: 1, sea: 1 };
/** секунд в игровом часе; ночь NA..NB, рассвет NB..DB */
export const HOUR = 60, NA = 20.4, NB = 5, DB = 7.6;
/** краски неба и дали по светлоте: [доля, цвет]. warm: тёплые окна и фонари остаются как были */
const P = (...a) => a, G = {
  n: {
    tomb: { m: P([0, 0x05060f], [.16, 0x141a38], [.34, 0x2c3a72], [.56, 0x5c74b4], [.8, 0xa4bce8], [1, 0xe4eeff]), am: 0x7480c0 },
    bamboo: { m: P([0, 0x020a10], [.18, 0x0a2230], [.36, 0x1a4456], [.58, 0x3c7c88], [.8, 0x8cc8c4], [1, 0xe0fff4]), am: 0x6c8cb4 },
    snow: { m: P([0, 0x040818], [.16, 0x101c44], [.34, 0x24407c], [.58, 0x5484c0], [.8, 0xa4d0f0], [1, 0xf0fbff]), am: 0x7c90cc, warm: 1 },
    city: { m: P([0, 0x06050f], [.16, 0x181636], [.34, 0x322e64], [.58, 0x625ca0], [.8, 0xa8a4dc], [1, 0xeceaff]), am: 0x7c78b8, warm: 1 },
    canyon: { m: P([0, 0x070612], [.16, 0x1c1838], [.34, 0x3a3266], [.58, 0x7260a0], [.8, 0xbcaadc], [1, 0xf0eaff]), am: 0x8078b8 },
    sea: { m: P([0, 0x02060e], [.18, 0x0a1a34], [.36, 0x183a60], [.58, 0x3c7098], [.8, 0x90c0d8], [1, 0xecfaff]), am: 0x6c88bc, warm: 1 } },
  d: {
    tomb: { m: P([0, 0x1c1828], [.16, 0x453a58], [.34, 0x8a6684], [.56, 0xd49a94], [.8, 0xffd2a8], [1, 0xfff4dc]), am: 0xe4d4ec },
    bamboo: { m: P([0, 0x101c1c], [.18, 0x2a4a44], [.36, 0x5c8670], [.58, 0xa4c49c], [.8, 0xf0e4b0], [1, 0xfffbe0]), am: 0xecf0dc },
    snow: { m: P([0, 0x1c2040], [.16, 0x3c4678], [.34, 0x7c78b0], [.58, 0xd4a0b8], [.8, 0xffd4c4], [1, 0xfffaf0]), am: 0xf0e0f0, warm: 1 },
    city: { m: P([0, 0x1a1426], [.16, 0x44304c], [.34, 0x8c5870], [.58, 0xdc9488], [.8, 0xffcc9c], [1, 0xfff2d4]), am: 0xf0dce0, warm: 1 },
    canyon: { m: P([0, 0x201420], [.16, 0x543040], [.34, 0xa05c5c], [.58, 0xe8a078], [.8, 0xffd898], [1, 0xfff6d8]), am: 0xf8e4dc },
    sea: { m: P([0, 0x101a28], [.18, 0x2c4458], [.36, 0x5c7c8c], [.58, 0xb0b0a8], [.8, 0xf8d8b0], [1, 0xfff8e4]), am: 0xe8e8f0, warm: 1 } } };
const lum = (r, g, b) => (r * .30 + g * .59 + b * .11) / 255;
/** новый цвет вместо старого */
function shade(g, r, gg, b, lay) {
  const l = lum(r, gg, b), M = g.m, mx = Math.max(r, gg, b), mn = Math.min(r, gg, b); if (g.warm && lay !== 'sky' && lay !== 'cloud' && lay !== 'moon' && mx > 190 && r >= gg && gg > b && (mx - mn) / mx > .30 && gg / r > .52) return [r, gg, b];
  const t = lay === 'moon' ? cl(l * .55 + .5) : Math.pow(l, .82); let i = 0; while (i < M.length - 2 && t > M[i + 1][0]) i++; const [a, A] = M[i], [z, Z] = M[i + 1], c = mix(A, Z, cl((t - a) / (z - a))); /* чуть своего оттенка, чтобы слои не слиплись */ const k = lay === 'moon' ? 0 : .10; return [16, 8, 0].map((s, j) => Math.round(ch(c, s) * (1 - k) + [r, gg, b][j] * k * (l > .01 ? lum(ch(c, 16), ch(c, 8), ch(c, 0)) / l : 1))).map(v => cl(v, 0, 255));
}
const CT = (() => { const T = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ c >>> 1 : c >>> 1; T[n] = c >>> 0; } return T; })();
/** картинка с палитрой: меняем только палитру, сами точки не трогаем */
async function repaint(u, f) {
  const b = new Uint8Array(await (await fetch(u)).arrayBuffer()), D = new DataView(b.buffer); let p = 8; while (p < b.length - 8) { const n = D.getUint32(p); if (b[p + 4] === 80 && b[p + 5] === 76 && b[p + 6] === 84) { for (let i = p + 8; i < p + 8 + n; i += 3) { const c = f(b[i], b[i + 1], b[i + 2]); b[i] = c[0]; b[i + 1] = c[1]; b[i + 2] = c[2]; } let c = 0xffffffff; for (let i = p + 4; i < p + 8 + n; i++) c = CT[(c ^ b[i]) & 255] ^ c >>> 8; D.setUint32(p + 8 + n, (c ^ 0xffffffff) >>> 0); break; } p += n + 12; }
  const im = new Image(), src = URL.createObjectURL(new Blob([b], { type: 'image/png' })); await new Promise((ok, no) => { im.onload = ok; im.onerror = no; im.src = src; }); URL.revokeObjectURL(src); return im;
}
export class Sun {
  constructor(g) { this.g = g; const S = ST.S; if (!(S.hr >= 0)) S.hr = S.intro ? 18.4 : 16; this.on = {}; this.k = 0; this.dk = 0; this.f = this.ph(); this.slow = 0; this.sp = 1; this.tk = 0; this.t = 0; }
  get h() { return ST.S.hr; }
  /** какая сейчас часть суток: n ночь, d рассвет, '' день и закат */
  ph(id = this.g.region) { const h = ST.S.hr; return id && !OUT[id] ? '' : h >= NA || h < NB ? 'n' : h < DB ? 'd' : ''; }
  get night() { return this.ph() === 'n' && !!OUT[this.g.region]; }
  /** только что сменилась часть суток: небо переходит медленно */
  get flip() { const h = ST.S.hr; return this.t > 3 && [NA, NB, DB].some(x => (h - x + 24) % 24 < .4); }
  /** сколько игровых часов до часа h */
  till(h) { return (h - ST.S.hr + 24) % 24; }
  key(id, l, p) { return `l_${id}_${l}${p ? '@' + p : ''}`; }
  /** готово ли небо земли на эту часть суток; если нет, рисуем заранее */
  ready(id, p) {
    if (!p) return true; const g = this.g, q = id + p; if (this.on[q] === 1) return true; if (this.on[q]) return this.on[q] === 'bad'; const L = SKY[id].l, C = G[p][id]; this.on[q] = 'wait';
    Promise.all(L.map(async l => { const im = await repaint(VU(`a/l_${id}_${l[0]}.png`), (r, a, b) => shade(C, r, a, b, l[0])); const k = this.key(id, l[0], p); if (!g.textures.exists(k)) g.textures.addImage(k, im); })).then(() => { this.on[q] = 1; }).catch(e => { console.warn('небо', q, e?.message || e); this.on[q] = 'bad'; }); return false;
  }
  /** лишние небеса из памяти: остаются только нынешнее и соседнее по времени */
  free() { const g = this.g, use = new Set([g.sky, g.old].filter(Boolean).map(s => s.id + (s.ph || ''))); for (const q of Object.keys(this.on)) if (this.on[q] === 1 && !use.has(q)) { const id = q.slice(0, -1), p = q.slice(-1); if (id === g.region) continue; for (const l of SKY[id].l) { const k = this.key(id, l[0], p); if (g.textures.exists(k)) g.textures.remove(k); } delete this.on[q]; } }
  /** свет ночи и рассвета: множитель на землю */
  get am() { const id = g_(this.g), a = G.n[id]?.am ?? 0xffffff, b = G.d[id]?.am ?? 0xffffff; return this.k > 0 ? mix(mix(0xffffff, b, this.dk), a, this.k) : mix(0xffffff, b, this.dk); }
  /** светило: насколько ниже своего места */
  disc(p) { const h = ST.S.hr; return p === 'n' ? 150 * (h > 12 ? 1 - sm(20.3, 22.6, h) : sm(3.6, 5.2, h)) : p === 'd' ? 150 * (1 - sm(4.8, 7.2, h)) : h > 12 ? 150 * sm(18.4, 20.7, h) : 0; }
  get eye() { return 1 - .28 * this.k; }
  /** что летает в воздухе ночью */
  air(id, w) { return this.k < .55 ? w : { tomb: ['wisp', 5], bamboo: ['fly', 13], city: ['fly', 4], canyon: ['fly', 5] }[id] || w; }
  // ── звёзды и млечный путь: рисуются один раз ──
  mkStars() {
    const g = this.g, W = 1024, H = 320, mk = (k, f) => { const t = g.textures.createCanvas(k, W, H), x = t.getContext(), I = x.createImageData(W, H); const p = (X, Y, c, a) => { X = (X % W + W) % W; if (Y < 0 || Y >= H) return; const o = (Y * W + X) * 4; if (I.data[o + 3] >= a * 255) return; I.data[o] = ch(c, 16); I.data[o + 1] = ch(c, 8); I.data[o + 2] = ch(c, 0); I.data[o + 3] = a * 255; }; f(p); x.putImageData(I, 0, 0); t.refresh(); return g.add.tileSprite(0, 0, g.view.w, H, k).setOrigin(0).setScrollFactor(0).setDepth(.08).setAlpha(0); };
    const C = [0xffffff, 0xcfe0ff, 0xffe6c8, 0xa8c4ff], fall = Y => 1 - Math.max(0, Y - 120) / 220, big = (p, X, Y, c, a) => { p(X, Y, c, a); for (const [i, j] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) p(X + i, Y + j, c, a * .42); };
    this.s1 = mk('stars1', p => { /* млечный путь: полоса пыли наискось */ for (let i = 0; i < 9000; i++) { const X = Math.floor(R(0, W)), u = X / W, m = 96 + 62 * Math.sin(u * 6.283) + 14 * Math.sin(u * 18.8 + 1), d = (Math.random() + Math.random() + Math.random() - 1.5) * 56, Y = Math.floor(m + d), q = 1 - Math.abs(d) / 84; if (Math.random() < q * q) p(X, Y, [0x5a6cb4, 0x7c74c4, 0x4a5a98, 0x9c94d8][i & 3], .10 + .34 * q * Math.random()); } for (let i = 0; i < 420; i++) { const Y = Math.floor(R(0, H)); if (Math.random() < fall(Y)) p(Math.floor(R(0, W)), Y, C[i & 3], R(.25, .8)); } for (let i = 0; i < 16; i++) big(p, Math.floor(R(0, W)), Math.floor(R(4, 170)), C[i & 3], .95); });
    this.s2 = mk('stars2', p => { for (let i = 0; i < 210; i++) { const Y = Math.floor(R(0, H)); if (Math.random() < fall(Y)) p(Math.floor(R(0, W)), Y, C[i & 3], R(.4, 1)); } for (let i = 0; i < 13; i++) big(p, Math.floor(R(0, W)), Math.floor(R(4, 160)), C[i + 1 & 3], 1); });
  }
  stars() { const g = this.g, id = g.sky?.id, a = (OUT[id] ? this.k * this.k : 0) * (1 - .92 * (g.wx?.v || 0)); if (a < .02) { this.s1?.setVisible(false); this.s2?.setVisible(false); return; } if (!this.s1) this.mkStars(); const y = Math.round(-26 + (g.view.h - 322) * .3), x = Math.round(g.cx * .012 + ST.S.hr * 26); for (const [s, q] of [[this.s1, .86], [this.s2, .55 + .45 * Math.sin(this.t * 1.7)]]) { if (s.width !== g.view.w) s.setSize(g.view.w, s.height); s.setVisible(true).setAlpha(a * q); s.tilePositionX = x; s.y = y; } }
  // ── ход времени ──
  update(dt) {
    const g = this.g, S = ST.S; this.t += dt; const child = (S.tut || 0) < 6 || S.q < 3; if (this.lap) this.lapse(dt); else if (!g.tr) { S.hr += dt / HOUR; if (child && S.hr > 19.6 && S.hr < 21) S.hr = 19.6; if (S.hr >= 24) S.hr -= 24; }
    const p = this.ph(), out = OUT[g.region] ? 1 : 0, h = S.hr, n = out * (h > 12 ? sm(19.7, 21.1, h) : 1 - sm(4.5, 5.7, h)), d = out * (h < 12 ? sm(4.7, 5.6, h) * (1 - sm(6.8, 8.2, h)) : 0), e = Math.min(1, dt * (this.lap ? 9 : 1.6)); this.k += (n - this.k) * e; this.dk += (d - this.dk) * e; if (this.k < .004) this.k = 0; if (this.dk < .004) this.dk = 0;
    if (p !== this.f) { this.f = p; this.turn(p); } this.stars(); if ((this.tk -= dt) > 0) return; this.tk = .5; if (S.fed && Date.now() > S.fed) { S.fed = 0; g.hero.refresh(); g.ui?.toast('Лапша переварилась. Сила прежняя'); } /* следующее небо рисуем за час до смены */ if (out && g.sky?.id === g.region) { if (h > 19 && h < NA) this.ready(g.region, 'n'); else if (h > 4 && h < NB) this.ready(g.region, 'd'); else this.free(); } amb('crick', !g.under() && out ? this.k * (1 - .8 * (g.wx?.v || 0)) * ({ snow: 0, sea: 0 }[g.region] ?? 1) : 0);
  }
  /** сменилась часть суток: имя на экране и слово клинка */
  turn(p) {
    if (p === 'n') ST.S.nt = (ST.S.nt || 0) + 1; const g = this.g; retune(g.region); const S = ST.S, V = S.vo ||= {}; if (!OUT[g.region] || g.under() || g.tr || !g.ui?.live || [...g.runs].some(r => r.st === 'on')) return; if (p === '') return; const n = p === 'n';
    g.ui.place(n ? 'Ночь' : 'Рассвет', n ? 'враги видят хуже' : g.region === 'snow' ? 'снег порозовел' : 'мёртвые расходятся'); if (n) { if (V.dusk1) g.time.delayedCall(3200, () => g.vox?.ev('dusk', 500, 1)); else g.time.delayedCall(3200, () => { if (g.vox?.say('Темнеет. Держись фонарей. А в полночь слушай дорогу.', 1)) V.dusk1 = 1; }); } else g.time.delayedCall(3200, () => g.vox?.ev('dawnw', 500, 1));
  }
  /** словами для карты */
  word() { const h = ST.S.hr, p = this.ph('tomb'), to = p === 'n' ? NB : p === 'd' ? DB : NA, m = Math.max(1, Math.round(this.till(to) * HOUR / 60)), w = `${m} ${m % 10 === 1 && m % 100 !== 11 ? 'минута' : m % 10 > 1 && m % 10 < 5 && (m % 100 < 10 || m % 100 > 20) ? 'минуты' : 'минут'}`; return p === 'n' ? `Ночь. До рассвета ${w}` : p === 'd' ? 'Рассвет' : `${h > 17 ? 'Вечер' : 'День'}. До ночи ${w}`; }
  /** посидеть у каменного меча до ночи или до рассвета */
  can() { const g = this.g; return !!OUT[g.region] && !g.under() && !g.tr && !this.lap && ST.S.q >= 3; }
  /** чего ждём: ночи, полуночи (пока гонец не нашёл покоя) или рассвета */
  get next() { const S = ST.S; return this.ph() !== 'n' ? ['Ждать ночи', 21.2] : S.steed && !S.gon && S.hr > 12 && S.hr < 23.3 ? ['Ждать полуночи', 23.45] : ['Ждать рассвета', 5.5]; }
  wait() { const S = ST.S, to = this.next[1]; this.lap = { a: S.hr, d: this.till(to), t: 0, T: 2.8 }; sfx('shrine'); this.ready(this.g.region, to < 12 ? 'd' : 'n'); }
  lapse(dt) { const L = this.lap, S = ST.S, g = this.g; L.t += dt; const u = cl(L.t / L.T), e = u * u * (3 - 2 * u); S.hr = (L.a + L.d * e) % 24; g.hero.calm = Math.max(g.hero.calm || 0, 5); if (u >= 1) { this.lap = null; ST.save(); } }
}
const g_ = g => OUT[g.region] ? g.region : g.sky?.id;
