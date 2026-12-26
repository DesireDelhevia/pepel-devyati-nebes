// Кадры манхвы в бою: взгляд перед обликом демона, взгляды друг против друга, силуэты на решающем ударе
import * as ST from './state.js?v=2612260531'; import { sfx } from './audio.js?v=2612260531'; import * as PG from './page.js?v=2612260531';
const $ = s => document.querySelector(s), IM = {}, FILL = 1;
/** цвет взгляда: им светятся глаза и кромка кадра */
const C = { demon: '#ff4a10', hero: '#e02818', wander: '#e09030', shade: '#8a50f0', ink: '#c8c8d0', warlord: '#ff4020', saint: '#ffc040', frostman: '#48a8f0', reaper: '#30e080', icelord: '#50e0ff', fox: '#ff7028', emperor: '#ffb028', dragon: '#ff8018', void: '#9a50ff', tiger: '#ff9828', spider: '#ff2848', thunder: '#ffe060', smith: '#ff8028', rainy: '#48a0ff', crane: '#ff3020', mute: '#ffb030', clay: '#30e0e0', faces: '#ffb830', venom: '#38e070', scribe: '#a0b0e0', star: '#5090ff', tenth: '#5088ff', melt: '#ff7a20', teach: '#a060ff',
  b_ba: '#ff3018', b_rain: '#4888e0', b_abbot: '#d0e0ff', b_actor: '#a040f0', b_general: '#ff3818', b_yin: '#70b8ff', b_lung: '#ffa020', b_melt: '#ff8018', b_boy: '#e0a060', b_old: '#c0c8e0', b_sol: '#60a0f0', b_thi: '#40d080', b_poe: '#b080f0', b_ron: '#ff8828', b_but: '#ff3018', b_god: '#9a48ff' };
/** цвет разреза по стихии владыки */
export const hex = el => ({ blood: 0xc01020, flame: 0xe85010, ice: 0x2a80d0, dark: 0x7030d0, gold: 0xd89018, jade: 0x18a058, steel: 0x5078c0 })[el] || 0xc01020;
export const on = () => ST.S.opt.cut !== 0;
/** подгрузить заранее: без картинки кадра просто не будет, бой не ждёт */
export function pre(id) { if (!C[id] || IM[id]) return; const i = IM[id] = new Image(); i.src = VU(`c/g_${id}.webp`); i.decode().then(() => { i.ok = 1; }).catch(() => { delete IM[id]; }); }
export const img = id => IM[id]?.ok ? IM[id] : null;
/** чьи глаза у героя сейчас */
export const own = dem => { const s = ST.S.skin; return s && C[s] ? s : dem ? 'demon' : 'hero'; };
let tm = 0, lines = '';
/** полосы скорости: рисуются один раз */
export function streaks() { if (lines) return lines; const c = document.createElement('canvas'); c.width = 720; c.height = 324; const x = c.getContext('2d'); for (let i = 0; i < 150; i++) { const w = 60 + Math.random() * 420, y = Math.floor(Math.random() * 324); x.fillStyle = `rgba(255,255,255,${(.05 + Math.random() * .22).toFixed(2)})`; x.fillRect(Math.floor(Math.random() * 720 - 100), y, w, Math.random() < .2 ? 2 : 1); } return lines = c.toDataURL(); }
export const strip = (id, cl, y) => `<div class="st ${cl}" style="--c:${C[id]};top:${y}%"><i style="background-image:url(${VU(`c/g_${id}.webp`)})"></i>${id === 'b_lung' || id === 'b_melt' ? '<u style="left:50%"></u>' : '<u style="left:calc(50% - var(--p)*131)"></u><u style="left:calc(50% + var(--p)*131)"></u>'}</div>`;
function show(h, T) { let e = $('#gz'); if (!e) { e = document.createElement('div'); e.id = 'gz'; $('#app').insertBefore(e, $('#ui')); } e.className = ''; e.style.setProperty('--t', T + 's'); e.innerHTML = `<b class="dk"></b><b class="ln" style="background-image:url(${streaks()})"></b>${h}`; e.hidden = false; clearTimeout(tm); tm = setTimeout(() => { e.hidden = true; e.innerHTML = ''; }, T * 1000 + 60); }
/** один взгляд через весь экран. o: t слова, T длительность, y высота в процентах */
export function gaze(g, id, o = {}) { if (!on() || !IM[id]?.ok) { pre(id); return 0; } const T = o.T || .62; show(strip(id, 'one', o.y ?? 24) + (o.t ? `<p class="say" style="--c:${C[id]}">${o.t}</p>` : ''), T); g.hold = T * .84; sfx('gaze'); return T; }
/** показать в гардеробе: поверх окна, мир и так стоит */
export function peek(g, id) { const go = () => { if (!g.dr || !IM[id]?.ok) return; show(strip(id, 'one', 26), 1.3); $('#gz').className = 'up'; sfx('gaze'); }; if (IM[id]?.ok) return go(); pre(id); IM[id]?.decode().then(() => setTimeout(go, 0)).catch(() => { }); }
/** взгляды перед боем: сверху владыка, снизу герой, между ними имя */
export function versus(g, id, n, ti) { const me = own(0); if (!on() || !IM[id]?.ok || !IM[me]?.ok) { pre(id); pre(me); return 0; } const T = 1.5; show(strip(id, 'up', 5) + strip(me, 'dn', 58) + `<p class="vs" style="--c:${C[id]}"><b>${n}</b><small>${ti || ''}</small></p>`, T); g.hold = T * .86; sfx('gaze'); return T; }
// ── решающий удар: мир гаснет, остаются силуэты и разрез ──
function tex(g) { if (g.textures.exists('cutl')) return; const S = 512, t = g.textures.createCanvas('cutl', S, S), x = t.getContext(), I = x.createImageData(S, S), n = 150, L = Array.from({ length: n }, () => [Math.random() < .52, 60 + Math.random() * 130]); for (let j = 0; j < S; j++) for (let i = 0; i < S; i++) { const dx = i - S / 2, dy = j - S / 2, d = Math.hypot(dx, dy), a = (Math.atan2(dy, dx) / 6.2832 + .5) * n, q = L[Math.floor(a) % n], e = Math.abs(a % 1 - .5) * 2; if (q[0] && d > q[1] && e < .3 + (d - q[1]) / 190) I.data[(j * S + i) * 4 + 3] = 255; I.data[(j * S + i) * 4] = I.data[(j * S + i) * 4 + 1] = I.data[(j * S + i) * 4 + 2] = 255; } x.putImageData(I, 0, 0); t.refresh(); }
export function impact(g, m, col = 0xc01020) {
  if (!on() || !ST.S.opt.shake || g.imp) return; tex(g); const h = g.hero, { w, h: H } = g.view, x = Math.round((h.x + m.x) / 2 - g.cam.scrollX), y = Math.round(m.y - 50 - g.cam.scrollY), add = (k, d) => g.add.image(0, 0, k).setScrollFactor(0).setDepth(d);
  const bg = add('px', 69).setOrigin(0).setDisplaySize(w, H), ln = add('cutl', 69.1).setPosition(x, y).setScale(Math.max(w, H) / 300), sl = add('px', 73).setOrigin(.5).setPosition(x, y).setAngle(-h.dir * 24).setDisplaySize(w * 1.5, 2).setVisible(false);
  const S = [[h.sp, 71], [h.wp, 72], [h.w2, 70.5], ...(m.c?.im ? m.c.im.map(s => [s, 70]) : [[m.sp, 70]])].filter(q => q[0]?.visible).map(([s, d]) => { const q = { s, d: s.depth, a: s.alpha }; s.setDepth(d).setAlpha(1); return q; });
  g.imp = { t: 0, tick(dt) { this.t += dt; const t = this.t, k = t < .08 ? 0 : t < .17 ? 1 : 2, P = [[0xffffff, 0x000000, 0x0a0608], [col, 0x080206, 0xffffff], [0x080408, col, 0xffffff]][k]; bg.setTint(P[0]); ln.setTint(k === 1 ? 0xffffff : k ? col : 0x000000).setAlpha(k === 1 ? .8 : 1); for (const q of S) q.s.setTint(k === 2 ? 0xffffff : 0x000000).setTintMode(FILL); if (k === 1 && !this.sn) { this.sn = 1; PG.mom('sil', 1, 1); } sl.setVisible(k === 2).setTint(0xffffff).setDisplaySize(w * 1.5, Math.max(1, 9 * (1 - (t - .17) / .15))); if (t > .32) { for (const q of S) q.s.setDepth(q.d).setAlpha(q.a).setTintMode(0).clearTint(); bg.destroy(); ln.destroy(); sl.destroy(); g.imp = null; $('#app').classList.remove('imp'); } } }; sfx('slash'); g.lt.setVisible(false); $('#app').classList.add('imp'); g.imp.tick(0);
}
