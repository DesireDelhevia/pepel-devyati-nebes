// Отчёт об игре для автора: ошибки, подвисания, где застряли, чем кончилось. Читает только он, выключается в «Ещё».
// Здесь же страховка: сбой в одном кадре больше не останавливает игру
import * as C from './cloud.js?v=2612251807'; import * as ST from './state.js?v=2612251807';
const $ = s => document.querySelector(s), T0 = Date.now(), KEY = 'mogila-rep', V = String(window.VER || '');
let g = null, last = 0, live = 0, dirty = 0, sent = 0, prev = null;
const R = { v: /^\d+$/.test(V) ? V : 'dev', id: '', t0: T0, s: 0, ev: [], er: [], fb: [], f: [0, 0, 0, 0, 0, 0], wf: [] };
const yes = () => C.able && ST.S?.opt?.rep !== 0, at = () => Math.round((Date.now() - T0) / 1000);
const cut = (s, n) => String(s ?? '').slice(0, n);
/** где и в чём сейчас герой */
const where = () => { const h = g?.hero, u = g?.ui; return h ? `${g.region} ${Math.round(h.x / 16)},${Math.round(h.y / 16)} ${h.st}/${h.ck || ''}${u?.menu?.on ? ' окно ' + u.menu.tab : u?.tl ? ' разговор' : u?.paused ? ' пауза' : ''}${g.tr ? ' эхо' : ''}` : 'запуск'; };
function phone() {
  const u = navigator.userAgent, i = u.match(/(iPhone|iPad).*? OS ([\d_]+)/), a = u.match(/Android ([\d.]+)(?:; ([^;)]+?)(?: Build|\)|;))?/), b = u.match(/(YaBrowser|SamsungBrowser|OPR|EdgA?|CriOS|FxiOS|Firefox|Chrome)\/([\d]+)/), s = u.match(/Version\/([\d.]+).*Safari/);
  return `${i ? `${i[1]} iOS ${i[2].replace(/_/g, '.')}` : a ? `Android ${a[1]} ${a[2] || ''}` : (u.match(/\(([^;)]+)/) || [])[1] || '?'}, ${b ? b[1] + ' ' + b[2] : s ? 'Safari ' + s[1] : /AppleWebKit/.test(u) ? 'встроенный браузер' : '?'}${navigator.standalone || matchMedia('(display-mode:standalone),(display-mode:fullscreen)').matches ? ', с экрана Домой' : ''}`.trim();
}
/** событие: не больше двух сотен, старые уходят */
export function ev(k, ...a) { R.ev.push([at(), k, ...a]); if (R.ev.length > 200) R.ev.splice(20, 1); dirty = 1; }
/** ошибка: одинаковые складываются в одну */
export function err(e, w = '') {
  const m = cut(e?.message || e, 220), s = cut(String(e?.stack || '').split('\n').filter(l => /\.js/.test(l)).slice(0, 5).map(l => l.trim().replace(/^at /, '').replace(/https?:\/\/[^ )]*\/(js|lib)\//g, '').replace(/\?v=\w+/g, '')).join(' < '), 420), k = w + m; let q = R.er.find(q => q.w + q.m === k);
  if (q) { q.n++; q.t2 = at(); } else if (R.er.length < 25) { R.er.push(q = { m, s, w, n: 1, t: at(), t2: at(), p: where() }); note(); setTimeout(() => flush(), 2500); } dirty = 1; return q;
}
/** слова игрока */
export async function say(t) { R.fb.push({ t: at(), m: cut(t, 600), p: where(), fps: g?.sys?.game?.loop?.actualFps | 0 }); dirty = 1; for (let i = 0; i < 30 && going; i++) await new Promise(r => setTimeout(r, 150)); return flush(2); }

// ── страховка ──
let bad = 0; const dead = {};
/** часть мира сломалась: записать, а если ломается без конца, выключить её до перезапуска */
export function part(n, e) { err(e, n + ': '); dead[n] = (dead[n] || 0) + 1; return dead[n] > 90; }
function crash(e) {
  bad++; err(e, 'кадр: '); if (bad === 3 || bad === 40) heal(); if (bad === 150) import('./acc.js?v=2612251807').then(A => { try { g.keep(); } catch { } A.fell(); });
}
/** картинка без источника валит рисование: спрятать все такие */
function heal() { try { for (const o of g.children.list) if (o.frame && !o.frame.source || o.texture && !o.texture.manager) { o.setTexture('px'); o.setVisible(false); } } catch { } }
function guard() {
  const rf = g.sys.game.loop.raf, cb = rf.callback; let pf = 0; rf.callback = t => { live = performance.now(); if (g.ui?.live && !g.ui.paused && !document.hidden && !g.cine) { if (pf) frame(live - pf); pf = live; } else pf = 0; try { cb(t); bad = 0; } catch (e) { crash(e); } };
  const cv = g.sys.game.canvas; cv.addEventListener('webglcontextlost', () => { ev('экран потерян'); lost = Date.now(); }); cv.addEventListener('webglcontextrestored', () => { ev('экран вернулся'); lost = 0; });
}
let lost = 0, stop = 0, hung = 0;
/** раз в секунду, вне кадров: стоит ли игра, не забыта ли пауза */
function watch() {
  if (document.hidden) { live = performance.now(); return; } const u = g.ui;
  if (live && performance.now() - live > 6000 && !stop) { stop = 1; err(new Error('кадры встали'), lost ? 'экран: ' : ''); if (lost) { try { g.keep(); } catch { } location.reload(); } } else if (performance.now() - live < 2000) stop = 0;
  const wait = u?.paused && !u.tl && !u.menu?.on && !g.cine && !$('#acc') && !$('#boot') && ['#found', '#card', '#comic', '#cine'].every(q => $(q)?.hidden !== false); if (wait) { if (++hung === 20) { err(new Error('пауза без окна')); u.pause(0); } } else hung = 0;
}

// ── что происходит: смотрим раз в полсекунды, игру не трогаем ──
let tk = 0, was = {}, sx = 0, sT = 0, fell = 0, fight = 0;
function frame(ms) { if (ms > 1500) return; const f = R.f; f[0]++; if (ms > 34) f[1]++; if (ms > 50) f[2]++; if (ms > 100) f[3]++; if (ms > 250) { f[4]++; if (R.wf.length < 12) R.wf.push([at(), Math.round(ms), where()]); } f[5] += ms; }
export function tick(dt) {
  R.s += dt; if ((tk += dt) < .5) return; const d = tk; tk = 0; const h = g.hero, S = ST.S, u = g.ui, n = { lvl: S.lvl, q: S.q, realm: S.realm, reg: g.region, boss: Object.keys(S.boss || {}).length, w: S.got, sec: Object.keys(S.secrets || {}).length, past: Object.keys(S.past || {}).length, skin: S.skin || '', pet: S.pet || '', tut: S.tut || 0, duel: S.meet?.duel || 0, he: S.meet?.he || 0, sold: S.meet?.sold || 0 };
  for (const k in n) if (was[k] !== undefined && was[k] !== n[k]) ev(k, n[k]); was = n;
  if (h.st === 'dead') { if (!fell) { fell = 1; R.dd = (R.dd || 0) + 1; ev('смерть', h.by || '?', where()); } } else fell = 0;
  const run = [...g.runs].find(r => r.st === 'on'); if (!!run !== !!fight) { fight = run ? run.id || (run.M ? 'мечник' : 'бой') : 0; if (run) ev('бой', fight); }
  // упёрся: стик зажат, герой свободен и стоит на месте
  if (Math.abs(u.jx) > .6 && h.st === 'free' && Math.abs(h.x - sx) < 6) { sT += d; if (sT > 7) { sT = -60; ev('упёрся', where()); } } else { sx = h.x; if (sT > 0) sT = 0; }
  if ((last += d) > 20) { last = 0; note(); } if (Date.now() - sent > (dirty ? 24e4 : 6e5)) flush();
}

// ── отправка ──
function sum() { const S = ST.S, h = g?.hero; return { ...R, f: R.f.map(Math.round), s: Math.round(R.s), n: C.acc?.n || '', d: C.dev, u: phone(), sc: `${screen.width}×${screen.height}@${devicePixelRatio}${innerHeight > innerWidth ? ' стоя' : ''}`, g: gpu, fps: R.f[0] ? Math.round(1000 * R.f[0] / Math.max(1, R.f[5])) : 0, dd: R.dd || 0, now: { lvl: S?.lvl, realm: S?.realm, q: S?.q, pt: Math.round((S?.pt || 0) / 60), k: S?.kills, w: Object.keys(S?.w || {}).length, reg: g?.region, p: where(), t: Date.now(), eq: S?.eq?.[S.sl], skin: S?.skin || '' }, o: S?.opt }; }
let gpu = ''; const note = () => { try { localStorage.setItem(KEY, JSON.stringify({ r: sum(), end: document.hidden ? 1 : 0, sent: dirty ? 0 : 1 })); } catch { } };
let going = 0;
export async function flush(f, keep) {
  if (!(f === 2 ? C.able : yes()) || going || !f && !dirty && Date.now() - sent < 6e5) return false; going = 1; const o = sum(); dirty = 0;
  try { await C.rpc('mg_rep', { p_id: R.id, p_name: o.n, p_r: o }, { keep }); sent = Date.now(); note(); return true; } catch { dirty = 1; sent = Date.now() - 18e4; return false; } finally { going = 0; }
}
/** прошлая игра оборвалась без прощания: досказать за неё */
async function past() { if (!prev?.r?.id || prev.r.id === R.id) return; const o = prev.r; if (!prev.end) o.cr = 1; if (prev.end && prev.sent) return; try { await C.rpc('mg_rep', { p_id: o.id, p_name: o.n, p_r: o }); } catch { } }

export function init(G) {
  g = G; window.__T = { R, ev, err, flush, sum }; guard(); setInterval(watch, 1000); if (!C.able) return; R.id = C.rnd(16); try { prev = JSON.parse(localStorage.getItem(KEY)); } catch { }
  try { const gl = g.sys.game.renderer.gl, x = gl?.getExtension('WEBGL_debug_renderer_info'); gpu = cut(x ? gl.getParameter(x.UNMASKED_RENDERER_WEBGL) : gl?.getParameter(gl.RENDERER), 60); } catch { }
  addEventListener('error', e => { if (e.message) err(e.error || { message: e.message, stack: `${e.filename}:${e.lineno}` }, bad ? '' : 'вне кадра: '); }); addEventListener('unhandledrejection', e => { const r = e.reason; if (r?.name === 'AbortError' || r instanceof C.Err) return; err(r || 'отказ без причины', 'обещание: '); });
  document.addEventListener('visibilitychange', () => { ev(document.hidden ? 'свернул' : 'вернулся'); note(); if (document.hidden) flush(1, 1); }); addEventListener('pagehide', () => { try { localStorage.setItem(KEY, JSON.stringify({ r: sum(), end: 1, sent: dirty ? 0 : 1 })); } catch { } });
  if (yes()) setTimeout(() => past().then(() => flush(1)), 6000);
}
