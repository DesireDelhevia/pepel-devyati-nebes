// Ночной рынок в Городе Фонарей: открыт, пока темно. Загадки на фонарях, театр теней, лапша, маски и люди. Драться здесь нельзя
import { TS, gy } from './world.js?v=2612260901'; import { ATL, clamp } from './game.js?v=2612260901'; import * as ST from './state.js?v=2612260901'; import { pin } from './fx.js?v=2612260901'; import { sfx, retune } from './audio.js?v=2612260901'; import { ic } from './menu.js?v=2612260901'; import { SKINS } from './wear.js?v=2612260901'; import { Kino, SW, SH, SY } from './kino.js?v=2612260901';
const R = (a, b) => a + Math.random() * (b - a), pick = L => L[Math.floor(Math.random() * L.length)];
/** от и до, в тайлах; за ночь пять фонарей; облик за пятнадцать разгадок */
export const MA = 1516, MB = 1600, NIGHT = 5, SKN = 15, RACK = 1556.5, THE = 1574;
/** загадка | разгадка | три ложных | что скажет Вэнь */
export const RID = `Всю ночь меня никто не звал, а утром я на каждом мече.|Роса|Ржавчина,Кровь,Ворона|Роса. Сторожу такое не загадывают, неловко. Но ты ответил честно.
Сплю в тесном доме без окон. Выйду, и все отступают.|Меч|Медведь,Монах,Горный дух|Меч в ножнах. Хорошо, когда он крепко спит.
Иду за тобой весь день и не устаю. У одного огня нас двое, у двух огней трое.|Тень|Эхо,Пёс,Сборщик податей|Тень. Посмотри вниз: на моём рынке у тебя их девять.
Сломать меня можно одним словом.|Тишина|Лёд,Чашка,Дверь|Тишина. В Снежном монастыре за неё держатся сорок лет.
Чем больше от меня берут, тем больше я становлюсь.|Яма|Река,Слава,Казна|Яма. Могильщик ответил бы быстрее, но он на работе.
Я твоё с рождения, а другие берут меня чаще, чем ты.|Имя|Меч,Дом,Шарф|Имя. Береги его. Кое-кому на холме пришлось своё забыть.
Накорми меня, и я оживу. Напои, и умру.|Огонь|Конь,Бамбук,Кузнец|Огонь. Дэ Хо триста лет назад говорил так же про свою печь.
Без рук открываю двери, без голоса пою в бамбуке.|Ветер|Вор,Журавль,Дождь|Ветер. Ночью он ещё и фонари считает.
Сижу на тёплом, никому не служу, а кормят меня все.|Кот|Настоятель,Воевода,Огонь|Кот. Хотя воеводу я бы тоже засчитал.
Каждую ночь убиваю и нищего, и князя, а утром возвращаю обоих.|Сон|Мороз,Вино,Наёмник|Сон. Плохо, когда он забывает вернуть.
Скажи горе тайну, и я повторю её дважды.|Эхо|Ворон,Колокол,Сосед|Эхо. Оно не сплетник, оно просто старательное.
Пью из моря, пою бамбук и хожу без ног.|Туча|Река,Журавль,Лодка|Туча. Госпожа Дождя водит их, как гусей.
Надень меня, и тебя перестанут узнавать. Сними, и сам себя не узнаешь.|Маска|Шлем,Корона,Саван|Маска. На востоке города живёт тот, кто давно не снимал свою.
Расту головой вниз и боюсь весны.|Сосулька|Корень,Летучая мышь,Борода|Сосулька. В монастыре их считают вместо чёток.
Съела все мечи в доме и ни разу не подавилась.|Ржавчина|Мышь,Зима,Пыль|Ржавчина. Один сторож с тряпкой, и она сидит голодная.
Была травой, стала песней. Живу, пока в меня дышат.|Флейта|Циновка,Свеча,Шляпа|Флейта. Бамбук об этом мечтает всю жизнь.
Точишь меня: худею. Не точишь: глупею.|Клинок|Ученик,Камень,Язык|Клинок. С учениками, кстати, то же самое.
Кто меня видел, молчит. Кто рассказывает, меня не видел.|Смерть|Дракон,Клад,Горный дух|Смерть. Ты первый, кто ответил и покраснел.
Несу слова за тысячу ли и ни одного не прочёл.|Гонец|Мудрец,Свиток,Река|Гонец. Говорят, один до сих пор скачет. Каждую полночь, по дороге мимо холма.
Сорок лет молчу, потому что у меня вынули язык.|Колокол|Предатель,Монах,Змея|Колокол. Его язык где-то лежит и тоже молчит.
Десять тысяч детей, и все спят стоя, головой в землю.|Могила Клинков|Бамбуковая роща,Рисовое поле,Пчелиный улей|Могила Клинков. Мать у них строгая: холм.
Всегда впереди, а догнать нельзя.|Завтра|Гонец,Враг,Луна|Завтра. Я его один раз почти догнал. Уснул.
Открыт, а не войти. Полон, а не тяжёлый. Прочтёшь, и станет твоим.|Трактат|Кувшин,Колодец,Сундук|Трактат. Мой единственный съели мыши. Очень сильные теперь мыши.
Чем дальше уходишь, тем больше нас позади.|Следы|Друзья,Враги,Годы|Следы. Метель собирает их и никому не отдаёт.
Её дают один раз, а держат всю жизнь.|Клятва|Монета,Чаша,Шляпа|Клятва. Девятеро однажды дали одну. Сдержали или нет, спорят до сих пор.
Родился без отца, вырос за вечер, к утру его знает весь город.|Слух|Туман,Бродяга,Принц|Слух. В деревне под холмом есть мальчишка, он их продаёт поштучно.
Шесть раз умирал и шесть раз вернулся на ту же работу.|Сторож|Феникс,Петух,Кузнец|Дед вписал эту загадку последней. Разгадку не вписал. Сказал: «Узнаешь, когда он сам ответит».`.split('\n').map(l => { const [q, a, w, n] = l.split('|'); return { q, a, w: w.split(','), n }; });
const HI = [['wen', 'Заходи, не бойся. Ночью тут не дерутся, тут торгуются. Я Вэнь, это мои фонари, и в каждом по загадке.'], ['hero', 'А если не отгадаю?'], ['wen', 'Фонарь погаснет, и до завтра он тебя не простит. А отгадаешь, улетит. Небо любит отгаданное.'], ['blade', 'Его прадед загадал мне загадку. Триста лет назад. Я до сих пор думаю.']];
const WEN = ['Загадка это вопрос, который не умеет врать.', 'Видишь огоньки над крышами? Каждый кто-то отгадал. Самые яркие отгадали дети.', 'За ночь пять фонарей, не больше. Голова тоже светильник: перегреешь, погаснет.', 'Раньше рынок держали девять семей. Осталось четыре. Остальные ушли в театр. То есть разорились.'];
const ZHU0 = [['zhu', 'Сапоги вытер? Меч убрал? Тогда садись.'], ['hero', 'А что есть?'], ['zhu', 'Лапша. Ещё есть лапша. Для особых гостей есть лапша.'], ['blade', 'Бери вторую.']];
const ZHU = ['Ешь, пока горячо. Остывшее уже не лечит, а воспитывает.', 'Мой дед кормил войско генерала. Генерал просил добавки. Так и не дождался, бедный.', 'Пираты платят, монахи молчат, маски едят через маску. А ты кто такой будешь, такой голодный?', 'В бульоне секрет. Какой, не скажу. Но он ещё плавает.', 'Приходил тут один, синий весь. Попросил миску в дорогу. Я налила, а он сквозь неё смотрит.'];
const BL = ['Опиши вкус. Медленно.', 'Горячо? Хорошо горячо или плохо горячо? Рассказывай.', 'Я помню лапшу. Помню, что она была. Всё, больше не дразни.', 'Не хлюпай. Хотя нет, хлюпай. Громче.'];
const PUP0 = [['pup', 'Тс-с. Куклы не любят, когда топают.'], ['hero', 'О чём сегодня?'], ['pup', 'О том же, о чём и вчера. Люди другого не заказывают: пир, предательство и кто виноват.'], ['blade', 'О. Про меня.']];
const D = ['herod', 'sw_idle'], m = k => ['mobs', k], N9 = [['soldier', .94], ['monk', .87], ['mask', .80], ['fox', .73], ['pirate', .66], ['archer', .59], ['gu', .52], ['ran', .45], ['elder', .38]];
const row = (ck, x0, o = {}) => Object.fromEntries(N9.map(([k, x], i) => ['p' + i, { k: m(k + '_' + (['gu', 'ran', 'elder'].includes(k) ? ck === 'walk' ? 'idle' : 'idle' : ck)), d: -1, s: i % 2 ? .46 : .52, tn: i % 2 ? 0x8a4a20 : 0, x: x0 ? 1.08 + i * .07 : undefined, to: x, v: 56, y: i % 2 ? .06 : 0, ...o }]));
/** пьесы. Первая про то, что знают все; третья про того, кого не посчитали */
export const PLAY = [
  { id: 'feast', n: 'Пир девяти мастеров', L: [
    { bg: 'hill', c: 'Жил на горе Небесный Демон. Когда он просыпался, солнце ждало, пока он потянется.', P: { d: { k: D, x: .48, y: .36, s: .44 } } },
    { bg: 'hall', c: 'Было у него девять учеников. Каждому он дал по мечу и по горе забот.', P: { d: { k: D, x: .17, y: 0, jump: 1, s: .70 }, ...row('walk', 1) } },
    { bg: 'hall', c: 'Шли годы. Мечи становились легче, заботы тяжелее. И на трёхсотом пиру девятеро встали разом.', P: { d: { k: D }, ...row('idle') } },
    { bg: 'hall', c: 'Девять клинков, один удар. Так рассказывают.', fx: ['red', .5], P: { d: { k: ['herod', 'hurt'], once: 1 }, ...row('atk', 0, { once: 1 }) } },
    { bg: 'hall', c: 'Он упал, и гора вздохнула вместе с ним.', P: { d: { k: ['herod', 'die'], once: 1 }, ...row('idle') } },
    { bg: 'grave', c: 'Гора осела холмом. В холм воткнули мечи, чтобы он не встал. А чтобы мечи не скучали, поставили при них сторожа. Конец.', P: { h: { k: ['hero', 'sw_walk'], x: .30, to: .50, y: .315, s: .44, v: 9 } } }],
    end: [['blade', 'Рога маленькие. И упал я красивее.'], ['hero', 'А остальное правда?'], ['blade', 'Пир был. Вино было хорошее. Остальное ему рассказали люди, которых там не было.']] },
  { id: 'order', n: 'Последний приказ', L: [
    { bg: 'hill', c: 'В последний вечер Небесный Демон написал одно слово, сложил лист и позвал гонца.', P: { d: { k: D, x: .48, y: .36, s: .44, d: -1 }, c: { k: ['k_courier', 'sw_walk'], x: -.08, to: .20, y: .06, s: .48, v: 20 } } },
    { bg: 'road', c: 'Гонец скакал два дня и две ночи. На третью ночь дорога стала короче.', P: { s: { k: ['steed', 'run'], x: -.2, to: .52, s: .46, v: 40 }, c: { k: ['k_courier', 'ride'], x: -.2, to: .52, y: .135, jump: 1, s: .46, v: 40 } } },
    { bg: 'road', c: 'Кто пустил стрелу, спорят до сих пор. Конь не спорил. Конь побежал дальше.', fx: ['arrow', .8], P: { s: { k: ['steed', 'run'], to: 1.3, s: .46, v: 62, w: 1.2 }, c: { k: ['k_courier', 'die'], to: .52, y: 0, s: .46, once: 1, w: .9 } } },
    { bg: 'field', c: 'А в красном каньоне генерал ждал приказа. Ждал сегодня. Ждал завтра. Войско состарилось и ушло, а он стоял.', P: { g: { k: m('soldier_idle'), x: .5, s: .60, d: -1 }, a: { k: m('soldier_walk'), x: .64, to: 1.2, s: .44, v: 13, tn: 0x8a4a20 }, b: { k: m('archer_walk'), x: .75, to: 1.2, s: .44, v: 13, tn: 0x8a4a20 }, e: { k: m('deserter_walk'), x: .86, to: 1.2, s: .44, v: 13, tn: 0x8a4a20 } } },
    { bg: 'road', c: 'Говорят, в полночь гонец всё ещё скачет. Спешит. Не знает, что уже можно не спешить.', P: { s: { k: ['steed', 'run'], x: -.2, to: 1.3, jump: 1, s: .46, v: 34, a: .5 }, c: { k: ['k_courier', 'ride'], x: -.2, to: 1.3, y: .135, jump: 1, s: .46, v: 34, a: .5 } } }],
    end: () => ST.S.gon ? [['hero', 'Он доехал.'], ['pup', 'Кто?'], ['hero', 'Гонец. Недавно. Ночью.'], ['pup', '…Тогда мне нужен новый конец. Спасибо, сторож. Старый был слишком длинный.']] : [['pup', 'Конца у этой пьесы нет. Я всё жду, что кто-нибудь его увидит.'], ['blade', 'Его звали Чон. Слышишь, сторож? В полночь. На коне.']] },
  { id: 'tenth', n: 'Десятая чаша', L: [
    { bg: 'hall', c: 'На том пиру считали гостей. Девять мастеров и хозяин, выходит десять. Мальчика с чайником не посчитали.', P: { d: { k: D, x: .13, s: .70 }, ...row('idle', 0, {}), t: { k: m('mouse_idle'), x: .19, to: .28, s: .56, v: 9 } } },
    { bg: 'hall', c: 'Он разливал чай и знал, кому с мёдом, а кому покрепче. Дети всегда знают про взрослых больше, чем им говорят.', P: { d: { k: D }, ...row('idle'), t: { k: m('mouse_work'), to: .30 } } },
    { bg: 'hall', c: 'Когда девятеро встали, мальчик тоже встал. Меча у него не было. У него был чайник.', fx: ['flash', 2.2], P: { d: { k: D }, ...row('atk', 0, { once: 1 }), t: { k: m('mouse_idle'), to: .24, v: 60, d: 1 } } },
    { bg: 'none', c: 'Что он сделал, куклы не знают. Моему прадеду рассказали об этом шёпотом и не до конца.', P: { t: { k: m('mouse_idle'), x: .5, y: .10, jump: 1, s: .8 } } },
    { bg: 'grave', c: 'Но на холме с той поры стоит десятая чаша. Её никто не приносил. И каждое утро она полная.', P: { t: { k: m('mouse_idle'), x: .50, y: .315, jump: 1, s: .46, a: .5 } } }],
    end: [['hero', 'Полная чего?'], ['pup', 'Росы, чего же ещё.'], ['blade', '…'], ['hero', 'Ты молчишь.'], ['blade', 'Я считаю до десяти.']] }];
for (const L of PLAY[2].L.slice(0, 1)) for (let i = 0; i < 9; i++) Object.assign(L.P['p' + i], { x: N9[i][1], jump: 1 });
/** цель «Ночной рынок» для карты и искры */
export const MKTQ = { k: 'soul', id: 'mkt', t: 'Ночной рынок', how: 'Город Фонарей, сразу за портом. Стоит с темноты до рассвета.', x: 1534, get y() { return Math.floor(gy(1534) / TS); } };
/** сколько загадок разгадано */
export const lans = () => Object.keys(ST.S.lan || {}).length;
const HIDE = { stall: 1, crate: 1 }, FAR = 620;
export class Market {
  constructor(g) { this.g = g; this.a = 0; this.on = 0; this.o = []; this.t = 0; this.F = []; this.ld = 0; this.sky = []; this.tk = 0; this.lt = []; }
  get S() { return ST.S; }
  /** должен ли рынок стоять сейчас */
  get want() { const g = this.g, x = g.hero.x / TS; return g.region === 'city' && g.sun.ph('city') === 'n' && x > MA - 60 && x < MB + 70 && !g.under() && !g.tr; }
  inz(x) { return x > MA * TS && x < MB * TS; }
  /** враги и старые прилавки уступают место */
  no(e) { if (!this.on) return !!this.aw && e.k === 'mob' && this.inz(e.x) && e.y > 160 * TS && (this.af > 0 || Math.abs(e.x - this.g.cx - this.g.view.w / 2) < this.g.view.w / 2 + 60); return this.inz(e.x) && e.y > 160 * TS && (e.k === 'mob' || e.k === 'prop' && (HIDE[e.p] || e.p === 'lantern' && Math.abs(e.x / TS - THE) < 6)); }
  update(dt) {
    const g = this.g, h = g.hero; this.t += dt; if (this.af > 0) this.af -= dt; if (this.aw && (h.x < (MA - 24) * TS || h.x > (MB + 24) * TS)) this.aw = 0; if (this.S.trk === 'm:1' && this.inz(h.x) && h.y > 165 * TS && !g.tr) { this.S.trk = ''; ST.save(); g.ui.goal(); if (g.sun.ph('city') !== 'n') g.ui.toast('Рынок ставят с темнотой. У каменного меча в порту можно подождать ночи'); } const w = this.want; if (!this.ld && !this.on && g.region === 'city' && g.sun.ph('city') === 'n' && Math.abs(h.x / TS - 1558) < 260) { this.ld = 1; for (const k of ['p_mkt', 'town', 'ftown']) g.need(k, () => { }); } if (w && !this.on) { if (!ATL.town || !ATL.p_mkt) { if ((this.lw = (this.lw || 0) + dt) > 12) { this.lw = 0; this.ld = 0; } if (!this.ld) { this.ld = 1; for (const k of ['p_mkt', 'town', 'ftown']) g.need(k, () => { }); } return; } this.open(); } if (!this.on) return;
    this.a = clamp(this.a + (w ? dt / 1.1 : -dt / 1.6), 0, 1); if (!w && this.a <= 0) return this.close(); if (this.lb !== (this.a > .6 && w)) { this.lb = this.a > .6 && w; for (const [q, n] of [[this.wen, 'Мастер Вэнь'], [this.zhu, 'Тётка Чжу'], [this.pup, 'Кукольник']]) if (this.lb) { q.tag = { x: q.x, y: gy(q.x / TS) + (q === this.pup ? 0 : 4) }; g.ui.label(q.tag, n); } else if (q.tag) { g.ui.unlabel(q.tag); q.tag = null; } } if (this.inz(h.x) && h.y > 165 * TS) { h.calm = Math.max(h.calm || 0, 1.2); h.nat = 99; for (const m of g.actors) if (m.mob && !m.boss && !m.dead && !m.off && this.inz(m.x) && m.y > 165 * TS) { g.fx.dust(m.x, m.y, 1.2); m.gone?.(); m.off = 1; } if (!this.S.vo?.mkt && g.vox?.say('Рынок. Ночью здесь не дерутся, только торгуются. Это страшнее.', 1)) (this.S.vo ||= {}).mkt = 1; }
    for (const i of this.o) i.setAlpha((i.a0 ?? 1) * this.a); for (const l of this.lt) l.L.r = l.r0 * this.a; this.folk(dt); this.sheet(dt); this.rise(dt);
  }
  // ── открыть и закрыть ──
  img(at, k, x, y, d, o = {}) { const g = this.g, c = ATL[at].c[k].f[0], i = g.add.image(Math.round(x), Math.round(y), at, k + '_0').setDisplayOrigin(c[4], c[5]).setDepth(d).setAlpha(0); i.a0 = o.a; if (o.t) i.setTint(o.t); if (o.add) i.setBlendMode(1); this.o.push(i); return i; }
  lamp(x, y, r, c = 0xffa050) { const l = { x, y, r0: r, L: { r: 0, c } }; this.lt.push(l); this.g.lights.push(l); }
  use(x, r, use, f, y = gy(x)) { const o = { e: { k: 'mkt', f }, x: x * TS, y, r, use }; this.U.push(o); this.g.things.add(o); return o; }
  open() {
    const g = this.g, S = this.S, P = (k, x, d, o) => this.img('p_mkt', k, x * TS, gy(x) + 1, d, o); this.on = 1; this.a = 0; this.U = []; retune('city'); for (const [i, o] of [...g.live]) if (this.no(g.ents[i])) { o.destroy(); g.live.delete(i); }
    if (this.inz(g.hero.x)) sfx('gong'); P('arch', 1523.5, 10.6); this.lamp(1517 * TS, gy(1517) - 118, 90); this.lamp(1530 * TS, gy(1530) - 118, 90); this.lamp(1523.5 * TS, gy(1523) - 112, 130, 0xffc070); for (const [x, y] of [[1541, 132], [1560.5, 146], [1579.5, 134], [1594, 150]]) { this.img('p_mkt', 'strand', x * TS, gy(x) - y + 66, 10.4); this.lamp(x * TS - 90, gy(x) - y + 30, 80); this.lamp(x * TS + 80, gy(x) - y + 30, 80); }
    P('noodle', 1540, 11); this.lamp(1538 * TS, gy(1540) - 60, 130, 0xffb060); this.pot = 1537.7 * TS; P('rack', RACK, 10.7); P('sugar', 1566, 11.2); P('masks', 1589.5, 11); this.lamp(1589 * TS, gy(1589) - 80, 110); for (const x of [1570.5, 1577.5]) P('bench', x, 12.2); /* театр: экран, куклы, рама */ const X = THE * TS, Y = gy(THE) + 1; { const r = g.add.rectangle(X - SW / 2 - 3, Y - SY - SH - 2, SW + 6, SH + 4, 0xffd890).setOrigin(0).setDepth(10.8).setAlpha(0); this.o.push(r); } P('theafr', THE, 11); this.lamp(X, Y - SY - SH / 2, 150, 0xffd080); this.idle = ['mask_idle', 'monk_atk', 'fox_idle'].map((k, i) => { const im = this.img('mobs', k, X, Y, 10.9, { t: 0x4a1c0e }); im.setTintMode(1).setScale(.62); return { im, k, i, f: 0, ft: 0, u: i * 2 }; });
    this.hang(); const T = (k, c, x, d, o = {}) => { const f = { k, c, x: x * TS, d, dir: o.dir || -1, im: this.img('town', k + '_' + c, x * TS, gy(x), d, { t: o.t }), f: 0, ft: R(0, 90), v: 0, w: R(1, 5), ...o }; this.F.push(f); return f; };
    this.wen = T('wen', 'idle', 1548.6, 20.1, { dir: 1, fix: 1 }); this.zhu = T('zhu', 'idle', 1541, 10.9, { dir: -1, fix: 1 }); this.pup = T('pup', 'work', 1583.4, 20.1, { dir: -1, fix: 1 }); for (const [k, x, d, sp, o] of [['w1', 1532, 20.2, 32], ['w2', 1595, 20.3, 40], ['w3', 1586, 20.4, 26], ['w4', 1564, 20.6, 88], ['w5', 1571, 20.2, 36], ['w4', 1579, 20.5, 80, { t: 0xc8dcff }], ['w1', 1552, 47.2, 30, { t: 0x5a4a70, dy: 7 }], ['w5', 1590, 47.3, 34, { t: 0x5a4a70, dy: 8 }], ['w2', 1526, 47.4, 38, { t: 0x5a4a70, dy: 7 }]]) T(k, 'walk', x, d, { sp, to: x, ...(o || {}) });
    this.lb = 0;
    this.use(1548.6, 10, 'Говорить', () => this.talkW()); this.rk = this.use(RACK + 1.5, 74, 'Загадка на фонаре', () => this.riddle()); this.use(1539.6, 44, 'Лапша', () => this.noodle()); this.use(THE, 78, 'Смотреть театр', () => this.stage()); this.use(1589.5, 40, 'Маски', () => this.masks()); for (let i = 0; i < Math.min(34, 6 + lans()); i++) this.fly(R(0, 1), i);
  }
  close() { const g = this.g; if (this.inz(g.hero.x) && g.sun.ph('city') !== 'n') { /* рассвет: хозяева улицы возвращаются не сразу и не на глазах */ this.af = 20; this.aw = 1; g.hero.calm = Math.max(g.hero.calm || 0, 6); g.vox?.say('Светает. Торговцы ушли. Сейчас вернутся те, кто живёт здесь днём.', 1); } this.on = 0; retune('city'); this.a = 0; for (const i of this.o) i.destroy(); this.o = []; for (const f of this.F) if (f.tag) g.ui.unlabel(f.tag); this.F = []; for (const u of this.U) g.things.delete(u); this.U = []; g.lights = g.lights.filter(l => !this.lt.includes(l)); this.lt = []; this.L = []; this.sky = []; this.up = []; this.idle = null; }
  // ── фонари на стойке: пять на ночь ──
  get N() { const S = this.S, n = S.nt || 0; if (S.lnn?.d !== n) S.lnn = { d: n, L: this.deal(), i: 0, r: [] }; return S.lnn; }
  deal() { const S = this.S, B = S.lbad || [], F = RID.map((_, i) => i).filter(i => !S.lan?.[i] && (i < RID.length - 1 || lans() >= RID.length - 1)); F.sort((a, b) => (B.includes(a) ? 100 : 0) + a - (B.includes(b) ? 100 : 0) - b); return F.slice(0, NIGHT); }
  hang() { const n = this.N, X = RACK * TS, Y = gy(RACK) + 1; for (const l of this.L || []) { this.o = this.o.filter(i => i !== l.im && i !== l.gl); l.im.destroy(); l.gl.destroy(); } this.L = n.L.map((id, i) => { const [ox, oz] = [[-1.40, 1.45], [-.70, 2.55], [.70, 2.55], [1.40, 1.45], [.70, 1.45]][i], r = n.r[i], x = X + ox * 48, y = Y - oz * 48 + 30, im = this.img('p_mkt', (r === 0 ? 'lof' : 'lan') + i % 6, x, y, 10.75), gl = this.g.add.image(x, y - 4, 'glows').setTint([0xff6a40, 0xffd070, 0xff90c0, 0xff9a40, 0xffe060][i]).setBlendMode(1).setDepth(10.74).setAlpha(0); gl.a0 = r === undefined ? .55 : 0; this.o.push(gl); if (r === 1) { im.a0 = 0; im.setVisible(false); } return { im, gl, x, y, i }; }); }
  /** следующий фонарь этой ночи */
  riddle() {
    const g = this.g, S = this.S, n = this.N; if (!S.vo?.wen) { (S.vo ||= {}).wen = 1; return g.ui.talk(HI, () => this.riddle()); } if (lans() >= RID.length) return g.ui.talk([['wen', 'Ты отгадал всё, что придумали три поколения моей семьи. Теперь мне придётся думать самому.']]); if (n.i >= n.L.length) return g.ui.talk([['wen', 'На сегодня всё. Фонарям тоже надо отдохнуть. Приходи завтра, как стемнеет.']]);
    const id = n.L[n.i], q = RID[id], A = [q.a, ...q.w].map(t => [t, Math.random()]).sort((a, b) => a[1] - b[1]).map(([t]) => [t, () => this.answer(id, t === q.a), '']); g.ui.talk([['wen', q.q]], null, 0, A);
  }
  answer(id, ok) {
    const g = this.g, S = this.S, n = this.N, l = this.L[n.i], c = k => g.ui.ic(k); n.r[n.i] = ok ? 1 : 0; n.i++; if (!ok) { { const c = ATL.p_mkt.c['lof' + l.i % 6].f[0]; l.im.setTexture('p_mkt', 'lof' + l.i % 6 + '_0').setDisplayOrigin(c[4], c[5]); } l.gl.a0 = 0; (S.lbad ||= []).push(id); S.lbad = S.lbad.slice(-20); sfx('off'); ST.save(); return g.time.delayedCall(350, () => g.ui.talk([['wen', pick(['Нет. Видишь, погас. Подумай, я загадаю её ещё раз.', 'Красиво, но мимо. Фонарь обиделся.', 'Нет. Многие так отвечают. Все они сейчас стоят в темноте.'])]])); }
    (S.lan ||= {})[id] = 1; const k = lans(); S.tears += 5; S.silk += 2; l.im.setVisible(false); l.gl.a0 = 0; this.fly(0, l.i, l.x, l.y); sfx('secret'); g.fx.ring(l.x, l.y - 8, 'gold', .5); g.ui.dirty = 1; ST.save();
    g.time.delayedCall(700, () => g.ui.talk([['wen', RID[id].n]], () => { g.ui.toast(`Разгадано ${k} из ${RID.length}: ${c('tear')} +5 &nbsp; ${c('silk')} +2`); if (k === 8 && !S.pets?.carp) g.pet.give('carp'); if (k === SKN) { sfx('realm'); g.ui.toast(`Облик «${SKINS.lampman.n}» ждёт в сумке, «Облик»`); } if (k === RID.length) { S.years += 12; S.tears += 60; S.silk += 30; ST.save(); g.hero.refresh(); sfx('realm'); g.fx.pillar('gold', g.hero.x, g.hero.y); g.ui.toast(`Все загадки рынка: ${c('years')} +12 &nbsp; ${c('tear')} +60 &nbsp; ${c('silk')} +30`); } }));
  }
  talkW() { const g = this.g, S = this.S; if (!S.vo?.wen) { (S.vo ||= {}).wen = 1; return g.ui.talk(HI); } const k = lans(); g.ui.talk([['wen', Math.random() < .35 ? k < 8 ? `Ты отгадал ${k}. За восемь отпущу с тобой карпа. Он бумажный, но об этом лучше не упоминать при нём.` : k < SKN ? `Ты отгадал ${k}. За пятнадцать моя семья дарит плащ фонарщика. Дед шил на вырост.` : `Ты отгадал ${k} из ${RID.length}. Дед бы с тобой выпил.` : pick(WEN)]]); }
  // ── лапша ──
  noodle() {
    const g = this.g, S = this.S, pr = 40 + S.lvl * 6, c = k => g.ui.ic(k), eat = () => { if (S.silver < pr) return g.ui.talk([['zhu', 'Пустой кошелёк и пустой живот. Второе я бы простила. Иди заработай.']]); S.silver -= pr; S.fed = Date.now() + 6e5; S.gourd = ST.gmax(); const h = g.hero; h.refresh(true); h.do1('drink'); sfx('drink'); this.zhu.c = 'work'; this.zhu.f = 0; g.time.delayedCall(3000, () => { if (this.zhu) this.zhu.c = 'idle'; }); g.ui.dirty = 1; ST.save(); g.ui.toast(`Сытый: здоровье +10%, удар +5% на десять минут. Тыква полна`); g.time.delayedCall(900, () => g.ui.talk([['zhu', pick(ZHU)], ['blade', pick(BL)]])); };
    const ask = () => g.ui.ask('zhu', `Миска лапши, ${pr} серебра. Согреет, накормит, тыкву долью.`, [['Съесть', eat], ['Потом', () => { }]]); if (!S.vo?.zhu) { (S.vo ||= {}).zhu = 1; return g.ui.talk(ZHU0, ask); } if ((S.fed || 0) > Date.now()) return g.ui.talk([['zhu', 'Ещё одну? Ты ещё от той не остыл. Походи, проголодайся.']]); ask();
  }
  masks() { this.g.ui.talk([['', pick(['Восемь масок смотрят на тебя. Девятое место на полке пустое.', 'Красная маска улыбается. Ты уверен, что минуту назад она не улыбалась.', 'На белой маске нацарапано изнутри: «Не моя». Почерк детский.', 'Синяя маска тёплая. Как будто её только что сняли.'])], ['blade', pick(['Не бери. У тебя уже есть лицо, и мы к нему привыкли.', 'Актёр покупает здесь. Он всегда берёт две.', 'Пойдём. Они запоминают.'])]]); }
  // ── театр ──
  stage() {
    const g = this.g, S = this.S, W = S.ply ||= {}, all = W.feast && W.order, L = PLAY.filter(p => p.id !== 'tenth' || all), go = p => { const run = () => { new Kino(g, p, THE * TS, gy(THE) + 1, done => { if (!done) return; const f = !W[p.id]; W[p.id] = 1; ST.save(); g.ui.talk(typeof p.end === 'function' ? p.end() : p.end, () => { if (f) { S.tears += 8; S.years += 1.5; g.ui.dirty = 1; ST.save(); g.ui.toast(`Пьеса «${p.n}»: ${g.ui.ic('tear')} +8 &nbsp; ${g.ui.ic('years')} +1,5`); if (W.feast && W.order && !W.tenth) g.ui.toast('Кукольник достал третий занавес'); } }); }); }; const need = [...new Set(p.L.flatMap(s => Object.values(s.P || {})).map(q => q.k?.[0]).filter(Boolean))].filter(k => !ATL[k]); if (!need.length) return run(); let n = need.length; for (const k of need) g.need(k, () => { if (!--n && this.on) run(); }); };
    const ask = () => g.ui.ask('pup', all && !W.tenth ? 'Две ты видел. Третью я показываю не всем: за неё однажды выгнали из города моего прадеда.' : 'Что сегодня показать?', [...L.map(p => [`${p.n}${W[p.id] ? '' : ' (новая)'}`, () => go(p)]), ['Потом', () => { }]]); if (!S.vo?.pup) { (S.vo ||= {}).pup = 1; return g.ui.talk(PUP0, ask); } ask();
  }
  /** куклы сами себе репетируют, пока театр ждёт */
  sheet(dt) { const X = THE * TS, Y = gy(THE) + 1 - SY - 8; for (const q of this.idle || []) { q.u += dt; const C = ATL.mobs.c[q.k]; q.ft += dt * 700; while (q.ft >= C.d[q.f]) { q.ft -= C.d[q.f]; q.f = (q.f + 1) % C.f.length; } const x = X + (q.i - 1) * 46 + Math.sin(q.u * .6) * 12; q.im.setTexture('mobs', q.k + '_' + q.f); pin(q.im, C.f[q.f], q.i === 2 ? -1 : 1); q.im.setPosition(Math.round(x), Math.round(Y - Math.abs(Math.sin(q.u * 2.2)) * 2)).setAngle(Math.sin(q.u * 1.7) * 2); } }
  // ── люди ──
  folk(dt) {
    const g = this.g, h = g.hero; if (Math.random() < dt * 9) g.fx.dot(this.pot + R(-9, 9), gy(1537) - 70, R(-5, 5), R(-26, -12), 0xe8e4f0, R(.8, 1.7), -6, 2);
    for (const f of this.F) {
      f.ft += dt * 1000; const C = ATL.town.c[f.k + '_' + f.c]; if (!C) continue; if (f.f >= C.f.length) f.f = 0; while (f.ft >= C.d[f.f]) { f.ft -= C.d[f.f]; f.f = (f.f + 1) % C.f.length; }
      if (!f.fix) { if (f.w > 0) { f.w -= dt; if (f.c !== 'idle') { f.c = 'idle'; f.f = 0; } if (f.w <= 0) { f.to = R(MA + 5, MB - 4); } } else { const d = f.to * TS - f.x; if (Math.abs(d) < 4) { f.w = f.k === 'w4' ? R(.8, 3) : R(2.5, 8); if (Math.random() < .6) f.dir = Math.random() < .5 ? 1 : -1; } else { f.dir = Math.sign(d); f.x += f.dir * f.sp * dt; if (f.c !== 'walk') { f.c = 'walk'; f.f = 0; } } } } else if (f !== this.zhu && Math.abs(h.x - f.x) < 110) f.dir = Math.sign(h.x - f.x) || f.dir; const c = ATL.town.c[f.k + '_' + f.c], q = c.f[f.f % c.f.length]; f.im.setTexture('town', f.k + '_' + f.c + '_' + (f.f % c.f.length)); pin(f.im, q, f.dir); f.im.setPosition(Math.round(f.x), Math.round(gy(f.x / TS) + (f.dy || 0))); if (f.dy) { const k = f.im.a0 ?? 1; f.im.a0 = k + ((Math.abs(h.x - f.x) < 44 ? .28 : 1) - k) * Math.min(1, dt * 6); /* передний ряд не закрывает героя */ }
      if (f.k === 'w5' || f.k === 'wen') { f.li ||= (this.lamp(f.x, 0, 62, 0xffd080), this.lt.at(-1)); f.li.x = f.x + f.dir * 36; f.li.y = gy(f.x / TS) - 66; }
    }
  }
  // ── небесные фонари над крышами ──
  fly(p, i, x, y) { const g = this.g, im = this.g.add.image(0, 0, 'p_mkt', 'skl_0').setDepth(x ? 48 : i % 3 ? 1.6 : 6.4).setAlpha(0), c = ATL.p_mkt.c.skl.f[0]; im.setDisplayOrigin(c[4], c[5]); const gl = g.add.image(0, 0, 'glows').setTint(0xffa040).setBlendMode(1).setDepth(im.depth - .01).setAlpha(0); this.o.push(im, gl); this.sky.push({ im, gl, p, i, x, y, u: R(0, 9), q: x ? 1 : i % 3 ? .35 : .7, sx: R(0, 1), v: R(.010, .020), t: 0 }); if (!x) im.setScale(1); }
  rise(dt) { const g = this.g, { w, h } = g.view; this.sky = this.sky.filter(s => { s.u += dt; s.t += dt; if (s.x) { s.y -= (16 + Math.min(60, s.t * 16)) * dt; s.x += Math.sin(s.u * 1.3) * 9 * dt; s.im.setPosition(Math.round(s.x), Math.round(s.y)); s.gl.setPosition(s.im.x, s.im.y - 8); const a = clamp(4.6 - s.t * .5, 0, 1); s.im.a0 = a; s.gl.a0 = a * .8; if (a <= 0) { s.x = 0; s.p = .75; s.im.setDepth(1.6); s.gl.setDepth(1.59); s.q = .35; s.sx = R(.1, .9); } return true; }
    s.p += s.v * dt * 1.6; if (s.p > 1.05) { s.p = -.05; s.sx = R(0, 1); } const X = g.cx + ((s.sx * (w + 200) - g.cx * s.q * .16) % (w + 200) + w + 200) % (w + 200) - 100 + Math.sin(s.u * .5) * 10, Y = g.cy + h * (.78 - s.p * .92); s.im.setPosition(Math.round(X), Math.round(Y)); s.gl.setPosition(s.im.x, s.im.y - 8); const e = clamp(Math.min(s.p, 1.05 - s.p) * 7, 0, 1); s.im.a0 = e * (s.q < .5 ? .8 : .95); s.gl.a0 = e * .55; return true; }); }
}
