// Состояние игрока: сохранение, характеристики, предметы, гача, задания.
import * as D from './data.js';
import { TOMES, ELIXIRS, SECRETS } from './lore.js';
const KEY = 'pepel-save-v1';
export const rnd = (a, b) => a + Math.random() * (b - a), pick = a => a[Math.floor(Math.random() * a.length)], clamp = (v, a, b) => Math.max(a, Math.min(b, v));
export const dayKey = (d = new Date()) => `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`;
export const bus = { h: {}, on(e, f) { (this.h[e] ??= []).push(f); }, emit(e, ...a) { for (const f of this.h[e] ?? []) f(...a); } };
export function num(n) { n = Math.round(n); if (n < 1e4) return n.toLocaleString('ru-RU'); const u = ['', 'К', 'М', 'Б', 'Т', 'Кв', 'Кн']; let i = 0; while (n >= 1000 && i < u.length - 1) { n /= 1000; i++; } return (n < 10 ? n.toFixed(2) : n < 100 ? n.toFixed(1) : Math.round(n)).toString().replace('.', ',') + u[i]; }
export const plural = (n, a, b, c) => { n = Math.abs(n) % 100; const k = n % 10; return n > 10 && n < 20 ? c : k === 1 ? a : k > 1 && k < 5 ? b : c; };

const fresh = () => ({ v: 1, name: 'Безымянный', started: false, lvl: 1, xp: 0, realm: 0, cycle: 0, seals: 0, silver: 0, tears: 480, ore: 0, scrolls: 3, hearts: 0, honor: 0, points: 0, mer: {}, skills: { crescent: 1 }, bar: ['crescent', null, null, null], bag: [], eq: {}, uid: 1,
  echoes: {}, party: [null, null], pity5: 0, pity4: 0, pulls: 0, zone: 0, unlocked: 0, bossDown: {}, kills: {}, tower: 0, cnt: {}, ach: {}, daily: null, story: {}, log: [], auto: false, salvage: 0, autoSell: true, rank: 100, login: null, streak: 0, last: Date.now(), saved: 0, play: 0, years: 0, tomes: {}, elix: {}, sec: {}, sparks: 0, herbs: 0, pills: { ci: 0, d: '' }, rage: 0, forms: {}, notes: {}, chests: {}, herbT: {}, q: 0, qn: 0, tut: {}, opt: { q: -1, vol: .7, mus: .5, shake: true, num: true } });
export let S = fresh();
export function setSave(o) { const f = fresh(); S = { ...f, ...o, opt: { ...f.opt, ...(o?.opt ?? {}) } }; if (!Array.isArray(S.bar) || S.bar.length !== 4) S.bar = f.bar; for (const k of ['tomes', 'elix', 'sec', 'forms', 'notes', 'chests', 'herbT', 'tut']) S[k] ??= {}; if ((S.bossDown['4'] ?? 0) > S.cycle) S.unlocked = Math.max(S.unlocked, 5); stats(); }
export function load() { try { const t = localStorage.getItem(KEY); if (t) { setSave(JSON.parse(t)); return true; } } catch { } stats(); return false; }
let cloud = null, cloudBusy = false, cloudAt = 0;
export function save(force) { S.saved = S.last = Date.now(); const t = JSON.stringify(S); try { localStorage.setItem(KEY, t); } catch { } if (cloud && !cloudBusy && (force || Date.now() - cloudAt > 45e3)) { cloudBusy = true; cloudAt = Date.now(); cloud.set({ data: t, saved: S.saved }).catch(() => { }).finally(() => { cloudBusy = false; }); } }
export function reset() { S = fresh(); stats(); save(true); }
export const exportSave = () => btoa(unescape(encodeURIComponent(JSON.stringify(S))));
export function importSave(t) { try { const o = JSON.parse(decodeURIComponent(escape(atob(t.trim())))); if (o.v !== 1 || !(o.lvl >= 1)) return false; setSave(o); save(true); return true; } catch { return false; } }
// личное облачное сохранение на странице Claude: подключается, если доступно
export async function initCloud(onNewer) { try { const c = window.claude; if (!c?.use) return; const [db, user] = await Promise.all([c.use('db'), c.use('user')]); if (!db || !user) return; const id = await user.id(); if (!id) return; const doc = db.doc(`data/users/${id}/save`); const s = await doc.get(); if (s.metadata?.fromCache && !s.exists) return; cloud = doc; if (s.exists) { const d = s.data(); if (d?.data && d.saved > (S.saved || 0) + 5000) onNewer(JSON.parse(d.data)); } } catch { } }

// ─── Характеристики ─────────────────────────────────────────────────────
export let ST = {};
export const worldBonus = () => S.cycle * 60;                                       // уровни врагов растут с каждым Кругом
export const zoneLv = z => { const [a, b] = D.ZONES[z].lv; return [a + worldBonus(), b + worldBonus()]; };
export function itemMain(it) { const sl = D.SLOTS.find(s => s.id === it.slot); return sl.base * D.G(it.il) * D.RAR[it.r].mul * it.roll * (1 + it.plus * .07 + Math.max(0, it.plus - 10) * .05); }
export function itemScore(it) { const sl = D.SLOTS.find(s => s.id === it.slot); let m = itemMain(it) / D.G(it.il) * D.G(it.il) * (sl.main === 'atk' ? 10 : sl.main === 'def' ? 5 : 1); let a = 0; for (const [k, v] of it.aff) a += v / D.AFFIX[k].max; return Math.round(m * (1 + a * .09 + (it.ins ? .12 : 0) + (it.set ? .06 : 0))); }
export function stats() {
  const l = S.lvl, g = D.G(l + S.cycle * 60), t = { atk: 5 * g, hp: 105 * g, def: 4 * g, atkP: 0, hpP: 0, defP: 0, crit: 5, critD: 50, haste: 0, leech: 0, skill: 0, boss: 0, gold: 0, luck: 0, ins: {}, sets: {}, give: {} };
  for (const s of D.SLOTS) { const it = S.eq[s.id]; if (!it) continue; t[s.main] += itemMain(it); for (const [k, v] of it.aff) t[k] += v; if (it.ins) t.ins[it.ins] = 1; if (it.set) t.sets[it.set] = (t.sets[it.set] ?? 0) + 1; }
  for (const k in t.sets) { const q = D.SETS[k]; if (t.sets[k] >= 2) for (const a in q.two) t[a] += q.two[a]; if (t.sets[k] >= 4) for (const a in q.four) t[a] += q.four[a]; }
  for (const m of D.MERIDIANS) t[m.id] += (S.mer[m.id] ?? 0) * m.per;
  for (const e of D.ECHOES) { const o = S.echoes[e.id]; if (o) for (const k in e.bonus) t[k] += e.bonus[k] * (1 + (o.st - 1) * .4); }
  for (const e of ELIXIRS) { const q = S.elix[e.id]; if (q > 0) for (const k in e.give) t[k] += e.give[k] * q; } for (const m of TOMES) if (S.tomes[m.id] >= 2) for (const k in m.give ?? {}) t.give[k] = 1; if (t.give.reg) t.boss += 25;
  let rb = 0; for (let i = 0; i <= S.realm; i++) rb = D.REALMS[i].bonus; const mul = (1 + rb) * (1 + S.seals * .08) * (1 + (S.years ?? 0) / 100);
  t.atk *= (1 + t.atkP / 100) * mul; t.hp *= (1 + t.hpP / 100) * mul; t.def *= (1 + t.defP / 100) * mul; t.crit = Math.min(75, t.crit); t.haste = Math.min(80, t.haste); t.leech = Math.min(12, t.leech);
  t.power = Math.round((t.atk * 9 * (1 + t.crit / 100 * t.critD / 100) * (1 + t.haste / 120) * (1 + t.skill / 260) + t.hp * .9 + t.def * 8)); ST = t; bus.emit('stats'); return t;
}
export const enemyPower = lv => Math.round((14 * 9 + 190 * .9 + 11 * 8) * D.G(lv) * 1.25 * D.W(lv));

// ─── Опыт и пределы ─────────────────────────────────────────────────────
export const levelCap = () => S.realm >= 8 ? 999 : (S.realm + 1) * 10;
export function addXp(v) { const cap = levelCap(); if (S.lvl >= cap) { S.xp = Math.min(S.xp + v, D.xpNeed(S.lvl)); return 0; } S.xp += v; let up = 0; while (S.xp >= D.xpNeed(S.lvl) && S.lvl < cap) { S.xp -= D.xpNeed(S.lvl); S.lvl++; S.points += 2; up++; } if (up) { for (const k of D.SKILLS) if (k.lvl + 14 <= S.lvl && !S.skills[k.id]) learn(k.id); stats(); bus.emit('level', S.lvl, up); } return up; }
export function canBreak() { if (S.realm >= 8) return null; const c = D.realmCost(S.realm); const sp = S.sparks > 0, level = sp ? c.level - 4 : c.level, hearts = sp ? 0 : c.hearts, silver = sp ? Math.round(c.silver * .4) : c.silver; return { level, hearts, silver, spark: sp, ok: S.lvl >= level && S.hearts >= hearts && S.silver >= silver }; }
export function breakthrough() { const c = canBreak(); if (!c?.ok) return false; S.hearts -= c.hearts; S.silver -= c.silver; if (c.spark) S.sparks--; S.realm++; S.points += 5; S.tears += 160; stats(); bus.emit('realm', S.realm); save(true); return true; }
export const canRebirth = () => S.realm >= 8 && S.lvl >= 90 && S.bossDown['5'] > S.cycle;
export function rebirth() { if (!canRebirth()) return false; S.cycle++; S.seals += 3 + Math.floor(S.tower / 20); S.lvl = 1; S.xp = 0; S.realm = 0; S.unlocked = 0; S.zone = 0; S.tears += 1600; S.chests = {}; stats(); bus.emit('rebirth'); save(true); return true; }

export function learn(id) { if (S.skills[id]) return false; const k = D.SKILLS.find(q => q.id === id); S.skills[id] = 1; const i = S.bar.indexOf(null); if (i >= 0) S.bar[i] = id; bus.emit('skill', k); return true; }
// ─── Трактаты, эликсиры, пилюли ─────────────────────────────────────────
export function findTome(id) { if (S.tomes[id]) return false; S.tomes[id] = 1; return true; }
export function studyTome(id) { if (S.tomes[id] !== 1) return false; const t = TOMES.find(q => q.id === id); S.tomes[id] = 2; if (t.art) { if (!learn(t.art)) { S.skills[t.art] += 2; } } stats(); save(true); bus.emit('ev', 'study', id); return true; }
export function findElix(id) { if (S.elix[id] !== undefined) return false; S.elix[id] = 0; return true; }
export function drinkElix(id, q) { if (S.elix[id] !== 0) return 0; const e = ELIXIRS.find(z => z.id === id), y = Math.round(e.yrs * q); S.elix[id] = q; S.years += y; stats(); save(true); bus.emit('ev', 'elix', id); return y; }
// сила владык: первая победа щедрая, повторные ограничены шестью в день
export function bossYears(first) { if (S.pills.bd !== dayKey()) { S.pills.bd = dayKey(); S.pills.b = 0; } let n = first ? 5 : 1; if (!first && ++S.pills.b > 6) n = 0; S.years += n; if (n) stats(); return n; }
export const pillCost = () => ({ herbs: 3 + Math.floor((S.pills.ci ?? 0) / 4), silver: Math.round(140 * D.G(S.lvl)) }), pillLeft = () => S.pills.d === dayKey() ? Math.max(0, 5 - S.pills.n) : 5;
export function brewCi() { const c = pillCost(); if (S.herbs < c.herbs || S.silver < c.silver || pillLeft() < 1) return false; S.herbs -= c.herbs; S.silver -= c.silver; if (S.pills.d !== dayKey()) { S.pills.d = dayKey(); S.pills.n = 0; } S.pills.n++; S.pills.ci = (S.pills.ci ?? 0) + 1; S.years += 1; stats(); save(true); bus.emit('ev', 'brew'); return true; }
export function brewRage() { if (S.herbs < 2) return false; S.herbs -= 2; S.rage = Date.now() + 10 * 6e4; bus.emit('ev', 'brew'); return true; }
export const raging = () => (S.rage ?? 0) > Date.now();
export function setForm(id, i) { if ((S.skills[id] ?? 0) < 5) return false; S.forms[id] = i; save(true); bus.emit('ev', 'form'); return true; }
export const form = (id, i) => ST.give?.last && S.forms[id] !== undefined || S.forms[id] === i;
export const secretsIn = z => SECRETS.filter(q => q.z === z);

// ─── Предметы ───────────────────────────────────────────────────────────
export function rollRarity(q = 0) { const L = 1 + (ST.luck ?? 0) / 100 + q; const r = Math.random(); if (r < .0022 * L) return 4; if (r < .018 * L) return 3; if (r < .10 * L) return 2; if (r < .38 * L) return 1; return 0; }
export function makeItem(il, r, zone, slot) { il = Math.max(1, Math.min(il, S.lvl + S.cycle * 60 + 4));
  const sl = slot ? D.SLOTS.find(s => s.id === slot) : pick(D.SLOTS), R = D.RAR[r], set = r >= 2 && Math.random() < (r >= 3 ? .75 : .45) ? D.SET_BY_ZONE[zone ?? Math.floor(Math.random() * 6)] : null; const pool = Object.keys(D.AFFIX), aff = [];
  for (let i = 0; i < R.aff; i++) { const k = pool.splice(Math.floor(Math.random() * pool.length), 1)[0], a = D.AFFIX[k]; aff.push([k, Math.round(rnd(a.min, a.max) * (r === 4 ? 1.3 : 1) * 10) / 10]); }
  return { id: S.uid++, slot: sl.id, name: pick(sl.names) + (set ? ' ' + D.SET_ADJ[set] : ''), il: Math.max(1, Math.round(il)), r, roll: Math.round(rnd(.9, 1.12) * 100) / 100, aff, ins: r >= 3 ? pick(Object.keys(D.INSIGHT)) : null, set, plus: 0, lock: r === 4 };
}
export const BAG = 90;
export const salvageOre = it => Math.round((2 + it.r * it.r * 4 + it.plus * 2) * (1 + it.il * .03)), sellPrice = it => Math.round(6 * D.G(it.il) * (1 + it.r * 1.2));
export function addItem(it) { if (it.r >= 3) count('legend'); const cur = S.eq[it.slot], better = !cur || itemScore(it) > itemScore(cur); if (!cur) { S.eq[it.slot] = it; stats(); bus.emit('equip', it); return 'eq'; } if (!better && it.r < S.salvage) { salvage(it); return 'salv'; } if (S.bag.length >= BAG) { const w = S.bag.filter(b => !b.lock).sort((a, b) => a.r - b.r || itemScore(a) - itemScore(b))[0]; if (!w || w.r > it.r) { salvage(it); return 'salv'; } salvage(w); } S.bag.push(it); return better ? 'up' : 'bag'; }
export function salvage(it) { S.ore += salvageOre(it); S.silver += sellPrice(it); const i = S.bag.indexOf(it); if (i >= 0) S.bag.splice(i, 1); }
export function equip(it) { const i = S.bag.indexOf(it); if (i < 0) return; const old = S.eq[it.slot]; S.bag.splice(i, 1); if (old) S.bag.push(old); S.eq[it.slot] = it; stats(); bus.emit('equip', it); }
export function equipBest() { let n = 0; for (const s of D.SLOTS) { const c = S.bag.filter(b => b.slot === s.id).sort((a, b) => itemScore(b) - itemScore(a))[0]; if (c && (!S.eq[s.id] || itemScore(c) > itemScore(S.eq[s.id]))) { equip(c); n++; } } return n; }
export const upCost = it => ({ ore: Math.round((3 + it.plus * 3 + it.plus * it.plus * .5) * (1 + it.r * .35) * (1 + it.il * .015)), silver: Math.round(26 * D.G(it.il) * (1 + it.plus * .6)), chance: it.plus < 6 ? 1 : Math.max(.22, 1 - (it.plus - 5) * .085) });
export function upgrade(it) { const c = upCost(it); if (it.plus >= 25 || S.ore < c.ore || S.silver < c.silver) return null; S.ore -= c.ore; S.silver -= c.silver; count('forge'); bus.emit('ev', 'forge'); const ok = Math.random() < c.chance + (it.fail ?? 0); if (ok) { it.plus++; it.fail = 0; } else it.fail = (it.fail ?? 0) + .06; stats(); return ok; }
export const rerollCost = it => ({ ore: Math.round(12 * (1 + it.r) * (1 + it.il * .02)), silver: Math.round(90 * D.G(it.il)) });
export function reroll(it, i) { const c = rerollCost(it); if (S.ore < c.ore || S.silver < c.silver) return false; S.ore -= c.ore; S.silver -= c.silver; const used = it.aff.map(a => a[0]), k = pick(Object.keys(D.AFFIX).filter(q => !used.includes(q) || q === used[i])), a = D.AFFIX[k]; it.aff[i] = [k, Math.round(rnd(a.min, a.max) * (it.r === 4 ? 1.3 : 1) * 10) / 10]; stats(); return true; }
// перековка подтягивает уровень любимой вещи к уровню героя
export const reforgeCost = it => { const to = S.lvl + S.cycle * 60; return { to, ore: Math.round((to - it.il) * 5 * (1 + it.r * .5)), silver: Math.round(60 * D.G(to)) }; };
export function reforge(it) { const c = reforgeCost(it); if (c.to <= it.il || S.ore < c.ore || S.silver < c.silver) return false; S.ore -= c.ore; S.silver -= c.silver; it.il = c.to; stats(); return true; }

// ─── Искусства и меридианы ──────────────────────────────────────────────
export function skillUp(id) { const l = S.skills[id] ?? 0, c = D.skillCost(l); if (!l || S.scrolls < c.scrolls || S.silver < c.silver) return false; S.scrolls -= c.scrolls; S.silver -= c.silver; S.skills[id]++; return true; }
export const skillMul = id => 1 + ((S.skills[id] ?? 1) - 1) * .13;
export function merUp(id, n = 1) { const m = D.MERIDIANS.find(q => q.id === id); while (n-- > 0 && S.points > 0 && (S.mer[id] ?? 0) < (m.max ?? 999)) { S.points--; S.mer[id] = (S.mer[id] ?? 0) + 1; } stats(); }
export function merReset() { S.points += Object.values(S.mer).reduce((a, b) => a + b, 0); S.mer = {}; stats(); }

// ─── Призыв ─────────────────────────────────────────────────────────────
export function pull(n) {
  const cost = D.GACHA.cost * n; if (S.tears < cost) return null; S.tears -= cost; const out = [];
  for (let i = 0; i < n; i++) { S.pity5++; S.pity4++; S.pulls++; const p5 = S.pity5 >= D.GACHA.pity5 ? 1 : D.GACHA.five + Math.max(0, S.pity5 - D.GACHA.soft) * .06; let star = 3; if (Math.random() < p5) { star = 5; S.pity5 = 0; } else if (S.pity4 >= D.GACHA.pity4 || Math.random() < D.GACHA.four) { star = 4; S.pity4 = 0; }
    const e = pick(D.ECHOES.filter(q => q.star === star)); let o = S.echoes[e.id], isNew = !o, back = 0; if (isNew) { o = S.echoes[e.id] = { st: 1, sh: 0 }; const f = S.party.indexOf(null); if (f >= 0) S.party[f] = e.id; } else if (o.st >= 6) { back = { 3: 15, 4: 50, 5: 200 }[star]; S.tears += back; } else { o.sh++; if (o.sh >= o.st) { o.sh = 0; o.st++; } } out.push({ e, isNew, st: o.st, back }); }
  stats(); save(true); bus.emit('party'); return out;
}
export const echoMul = id => { const e = D.ECHOES.find(q => q.id === id), o = S.echoes[id]; return ({ 3: .3, 4: .42, 5: .6 }[e.star]) * (1 + (o.st - 1) * .22); };

// ─── Задания, достижения, вход ──────────────────────────────────────────
export function count(id, n = 1) { S.cnt[id] = (S.cnt[id] ?? 0) + n; const d = daily(); if (id in d.p) { const q = D.DAILY.find(q => q.id === id), was = d.p[id]; d.p[id] = Math.min(q.n, was + n); if (was < q.n && d.p[id] >= q.n) bus.emit('toast', `Поручение готово: ${q.text.toLowerCase()}`); } }
export function daily() { const k = dayKey(); if (!S.daily || S.daily.k !== k) S.daily = { k, p: Object.fromEntries(D.DAILY.map(q => [q.id, 0])), got: {}, all: false }; return S.daily; }
export function claimDaily(id) { const d = daily(), q = D.DAILY.find(q => q.id === id); if (d.got[id] || d.p[id] < q.n) return false; d.got[id] = 1; S.tears += q.tears; S.scrolls += 1; return true; }
export function claimAllDaily() { const d = daily(); if (d.all || D.DAILY.some(q => !d.got[q.id])) return false; d.all = true; S.tears += 160; S.hearts += 1; return true; }
export function achNeed(a) { const t = S.ach[a.id] ?? 0; return a.step ? a.step * (t + 1) : Math.round(a.base * Math.pow(a.grow, t)); }
export const achVal = a => a.id === 'tower' ? S.tower : (S.cnt[a.id] ?? 0);
export function claimAch(a) { if (achVal(a) < achNeed(a)) return false; const t = S.ach[a.id] = (S.ach[a.id] ?? 0) + 1; S.tears += a.tears + Math.min(200, t * 10); return true; }
export const readyCount = () => { const d = daily(); return D.DAILY.filter(q => !d.got[q.id] && d.p[q.id] >= q.n).length + D.ACHIEVE.filter(a => achVal(a) >= achNeed(a)).length + (!d.all && D.DAILY.every(q => d.got[q.id]) ? 1 : 0); };
export function login() { const k = dayKey(); if (S.login === k) return null; const y = new Date(); y.setDate(y.getDate() - 1); S.streak = S.login === dayKey(y) ? S.streak + 1 : 1; S.login = k; const t = 80 + Math.min(6, S.streak - 1) * 20; S.tears += t; return { streak: S.streak, tears: t }; }
export function offline() { const h = clamp((Date.now() - (S.last || Date.now())) / 36e5, 0, 12); if (h < .15 || !S.started) return null; const lv = Math.min(S.lvl + S.cycle * 60, zoneLv(S.unlocked)[1]), k = h * 60 * 5, xp = Math.round(D.G(S.lvl) * 10 * k * .5), silver = Math.round(D.G(lv) * 3 * k), ore = Math.round(h * 14); S.silver += silver; S.ore += ore; addXp(xp); return { h, xp, silver, ore }; }

// ─── Рейтинг симулированных игроков ─────────────────────────────────────
const seeded = i => { const s = Math.sin(i * 91.7 + 13.1) * 43758.5453; return s - Math.floor(s); };
export const botName = i => { const r = seeded(i); return r < .3 ? D.BOT_N[Math.floor(seeded(i + 500) * D.BOT_N.length)] + (seeded(i + 41) < .4 ? Math.floor(seeded(i + 77) * 99) : '') : `${D.BOT_A[Math.floor(seeded(i + 900) * D.BOT_A.length)]} ${D.BOT_B[Math.floor(seeded(i + 300) * D.BOT_B.length)]}`; };
export function bot(rank) { const lv = 3 + Math.pow((101 - rank) / 100, 1.5) * 112 + seeded(rank) * 2; return { rank, name: botName(rank), guild: D.GUILDS[Math.floor(seeded(rank + 60) * D.GUILDS.length)], lv, power: enemyPower(lv), seed: rank }; }
