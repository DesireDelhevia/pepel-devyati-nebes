// Имя, пароль и путь в облаке (Supabase, таблицы и функции: server/mogila.sql). Пароль никуда не уходит:
// из имени и пароля прямо в телефоне считается ключ, пускают по нему. Главная копия пути всегда в телефоне, облако догоняет
import { SB } from './conf.js?v=2612251807'; import * as ST from './state.js?v=2612251807';
const Q = new URLSearchParams(location.search), LOC = Q.has('dev') && /^http:\/\/(localhost|127\.0\.0\.1):\d+$/.test(Q.get('sb') || '') ? Q.get('sb') : '', U = LOC || (/^(localhost|127\.)/.test(location.hostname) ? '' : SB.url);   // на своём компьютере облако выключено: проверки не должны писать в настоящую базу
/** есть ли куда сохранять */
export const able = !!U && !!globalThis.crypto?.subtle;
const te = new TextEncoder(), hex = b => [...new Uint8Array(b)].map(v => v.toString(16).padStart(2, '0')).join('');
export const rnd = n => hex(crypto.getRandomValues(new Uint8Array(n)));
/** k: net нет связи, no не пускает, wait много промахов, busy перегружено, name имя занято, mine имя уже твоё, two разошлись, bad прочее */
export class Err extends Error { constructor(k, m) { super(m || k); this.k = k; } }
export async function rpc(f, a = {}, o = {}) {
  const c = new AbortController(), t = setTimeout(() => c.abort(), o.ms || 9000); let r, j = null;
  try { r = await fetch(`${U}/rest/v1/rpc/${f}`, { method: 'POST', headers: { apikey: SB.key || 'dev', 'Content-Type': 'application/json' }, body: JSON.stringify(a), signal: c.signal, keepalive: !!o.keep }); if (r.ok) j = await r.json(); } catch (e) { if (o.keep && e.name !== 'AbortError') { clearTimeout(t); return rpc(f, a, { ...o, keep: 0 }); } throw new Err('net', e.message); } finally { clearTimeout(t); }
  if (!r.ok) throw new Err(r.status === 429 || r.status >= 500 ? 'busy' : 'bad', `${f} ${r.status}`); if (j?.e) { const e = new Err(j.e); e.j = j; throw e; } return j;
}
export const norm = s => String(s).normalize('NFKC').trim().toLowerCase().replace(/ё/g, 'е').replace(/\s+/g, ' ');
/** имя и пароль → ключ. Долго считать нарочно: подобрать чужой пароль перебором станет дорого */
async function derive(name, pass) { const m = await crypto.subtle.importKey('raw', te.encode(String(pass).normalize('NFKC')), 'PBKDF2', false, ['deriveBits']); return hex(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: te.encode('mogila|' + norm(name)), iterations: 400000 }, m, 256)); }

// ── аккаунт на этом телефоне ──
const AK = 'mogila-acc', DK = 'mogila-dev', rd = k => { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } }, wr = (k, v) => { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, JSON.stringify(v)); } catch { } };
export let acc = able ? rd(AK) : null;
export const dev = rd(DK) || (() => { const d = globalThis.crypto?.getRandomValues ? rnd(6) : String(Math.random()).slice(2, 14); wr(DK, d); return d; })();
/** t: когда путь последний раз ушёл в облако, e: что мешает */
export const st = { t: acc?.t || 0, e: '' }; let busy = 0, last = '', off = 0;   // off: путь подменён, до перезапуска ничего не отправлять
/** что видно на доске и при выборе пути */
export const card = () => { const S = ST.S; return { l: S.lvl, r: S.realm, s: S.skin || '', w: S.eq[S.sl], m: Math.round((S.pt || 0) / 60), q: S.q, b: Object.keys(S.boss || {}).length }; };
/** путь изменился: при следующем случае отправить */
export const dirty = () => { if (acc && !acc.d && !off) { acc.d = 1; wr(AK, acc); } };
/** два пути, этот телефон и облако, разошлись: решает игрок (окно ставит acc.js) */
export const on = { two: null, no: null };
export async function push(o = {}) {
  if (!acc || busy || off || !ST.S?.intro && !o.force) return false; const s = ST.pack(); if (s === last && !o.force) return true; busy = 1;
  try { const j = await rpc('mg_put', { p_name: acc.n, p_key: acc.k, p_v: acc.v + 1, p_x: dev, p_save: s, p_card: card() }, { keep: o.keep && s.length < 50000 }); acc.v = j.v; acc.d = 0; acc.t = st.t = Date.now(); st.e = ''; last = s; wr(AK, acc); return true; }
  catch (e) { st.e = e.k || 'bad'; if (e.k === 'two') on.two?.(e.j); else if (e.k === 'no') { on.no?.(); on.no = null; } return false; } finally { busy = 0; }
}
/** раз в несколько секунд из игры: изменённый путь уходит в облако не чаще раза в 75 секунд, после отказа реже */
let nx = 0; export function tick() { if (!acc || !acc.d || Date.now() < nx || document.hidden) return; nx = Date.now() + 75000; push().then(ok => { if (!ok) nx = Date.now() + 120000; }); }
/** взять путь из облака: здешний остаётся запасным. После этого нужен перезапуск страницы */
export function take(R) { try { localStorage.setItem('mogila-old', ST.pack()); } catch { } if (!ST.unpack(R.save)) return false; off = 1; acc.v = R.v; acc.d = 0; acc.t = R.t; wr(AK, acc); return true; }
/** оставить здешний путь: он станет новее облачного */
export const mine = R => { acc.v = R.v; acc.d = 1; wr(AK, acc); return push({ force: 1 }); };
/** что в облаке: ok здесь самое новое, new взяли новее с другого телефона (нужен перезапуск), two разошлись, no не пускает, wait нет связи */
export async function check() {
  if (!acc) return 'ok'; let j; try { j = await rpc('mg_in', { p_name: acc.n, p_key: acc.k, p_v: acc.v }); } catch (e) { st.e = e.k; return e.k === 'no' ? 'no' : 'wait'; }
  st.e = ''; if (!j.save) return 'ok'; if (j.x === dev) { acc.v = j.v; wr(AK, acc); return 'ok'; } if (!acc.d) return take(j) ? 'new' : 'ok'; on.two?.(j); return 'two';
}
let pl = null, plT = 0; export async function players(f) { if (!f && pl && Date.now() - plT < 45000) return pl; const L = await rpc('mg_who'); pl = L.map(p => ({ id: String(p.id), t: +p.t || 0, n: String(p.n || '').slice(0, 20), l: +p.c?.l || 1, r: +p.c?.r || 0, m: +p.c?.m || 0 })); plT = Date.now(); return pl; }
const enter = (n, k, j) => { acc = { n, k, id: j.id, v: j.v, d: 0, t: Date.now() }; st.t = acc.t; st.e = ''; last = ''; wr(AK, acc); };
/** завести имя: здешний путь уходит в облако */
export async function create(name, pass) { const k = await derive(name, pass), j = await rpc('mg_new', { p_name: name, p_key: k, p_x: dev, p_save: ST.pack(), p_card: card() }); enter(j.name, k, j); ST.S.name = j.name; ST.save(); return j; }
/** войти: вернёт путь из облака, решать, какой оставить, будет игрок */
export async function login(name, pass) { const k = await derive(name, pass); return { ...await rpc('mg_in', { p_name: name, p_key: k, p_v: 0 }), k }; }
export async function accept(L, cloud) { enter(L.name, L.k, L); if (cloud) return take(L); ST.S.name = L.name; ST.save(); return mine(L); }
export async function rename(name, pass) { const k = await derive(name, pass), j = await rpc('mg_name', { p_name: acc.n, p_key: acc.k, p_name2: name, p_key2: k }); acc.n = j.name; acc.k = k; wr(AK, acc); ST.S.name = j.name; ST.save(); return j; }
/** выйти: путь уже в облаке, на телефоне начнётся чистый */
export async function leave(f) { if (!f && !await push({ force: 1 })) return false; try { localStorage.setItem('mogila-old', ST.pack()); } catch { } off = 1; acc = null; wr(AK, null); ST.reset(); return true; }
/** ключ больше не подходит (пароль сменили с другого телефона): забыть вход, путь остаётся здесь */
export const forget = () => { acc = null; wr(AK, null); };
