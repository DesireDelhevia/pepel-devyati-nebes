// Числа и списки
import { Shot } from './actors.js?v=12250239';
// задник: [слой, параллакс x (или доля экрана для луны, минус), параллакс y, смещение y, дрейф]
export const SKY = {
  tomb: { base: 178, bg: 0x2a1020, tint: 0xd8c4d4, wall: 0xf0e0f8, cave: 0xa898c4, w: ['ash', 9], l: [['sky', 0, 0, -20], ['moon', -.52, .02, -6], ['cloud', .03, .03, -14, 3], ['far', .07, .06, -34], ['mid', .14, .10, -34], ['hill', .30, .20, -34], ['near', .55, .36, -30]] },
};
const BGL = (m, my, o = {}) => [['sky', 0, 0, -20], ['moon', m, .02, my], ['cloud', .03, .03, -14, 3], ['far', .07, .06, -34], ['mid', .14, .10, -34], ['hill', .30, .20, -34], ['near', .55, .36, -30]];
Object.assign(SKY, {
  bamboo: { base: 176, bg: 0x0a1a1c, tint: 0xd4e4dc, wall: 0xe0f0f0, cave: 0x90b8b8, w: ['fly', 6], l: BGL(-.30, -6), lazy: 1 }, snow: { base: 140, bg: 0x1c2c50, tint: 0xe0e8f8, wall: 0xe0e8ff, cave: 0x98b0d8, w: ['snow', 26], l: BGL(-.66, -6), lazy: 1 },
  city: { base: 179, bg: 0x180e20, tint: 0xf0d8d4, wall: 0xf0e0e0, cave: 0xb09ca0, w: ['petal', 6], l: BGL(-.58, 60), lazy: 1 }, canyon: { base: 172, bg: 0x2c101e, tint: 0xffe8dc, wall: 0xffe8e0, cave: 0xc09098, w: ['mleaf', 6], l: BGL(-.34, 10), lazy: 1 },
  gate: { base: 84, bg: 0x7068ac, tint: 0xffffff, wall: 0xe8e4ff, cave: 0xc8c0e0, w: ['gold', 7], l: [['sky', 0, 0, -20], ['moon', -.44, .01, 0], ['cloud', .03, .02, -14, 3], ['far', .07, .03, -34], ['mid', .14, .055, -34], ['hill', .30, .09, -34], ['near', .55, .14, -26]], lazy: 1 }, abyss: { base: 292, bg: 0x070418, tint: 0xe0d4ff, wall: 0xf0e8ff, cave: 0x9480d0, w: ['purp', 12], l: BGL(-.20, -10), lazy: 1 } });
export const VOICE = ['', 'Немой', 'Шепчущий', 'Поющий', 'Говорящий'], CLS = { sw: 'меч', hv: 'тяжёлый', sp: 'копьё', du: 'парные' }, ELN = { steel: 'сталь', blood: 'кровь', flame: 'пламя', ice: 'лёд', dark: 'тень', gold: 'гром', jade: 'нефрит' }, RC = ['', '#9aa6b4', '#5cb0f0', '#c07cf4', '#ffb83c'];
const RA = [0, 10, 14, 20, 29], CM = { sw: 1, hv: 1.12, sp: 1, du: 1 };
export const WEAPONS = {};
for (const l of `sw_iron|Меч сторожа|1|steel|wave|Им сто лет срезали траву вокруг чужих могил.
sw_reed|Тростник|1|jade|fan|Гнётся, но помнит каждый ветер, который его гнул.
sw_rust|Ржавая клятва|1|blood|drain|Хозяин поклялся вернуться. Ржавчина честнее хозяина.
sw_crane|Белый журавль|2|steel|rush|Мастер бил им один раз в жизни. Второго не понадобилось.
sw_river|Речная сталь|2|ice|wave|Его закаляли в реке, пока река не согласилась.
sw_ash|Пепельный закат|2|flame|burst|Горел вместе с домом. Дом не жалеет, меч тоже.
sw_snake|Нефритовая змея|3|jade|storm|Кусает руку, которая врёт. Держи крепче.
sw_thunder|Девятый гром|3|gold|pillars|Восемь раз небо промахнулось. На девятый попало в меч.
sw_dawn|Рассвет|4|gold|rain|«Я видел, чем кончаются все ночи. Хочешь, расскажу?»
sw_none|Безымянный|4|blood|burst|«Имя мне сломали вместе с остриём. Осталась привычка.»
hv_cleaver|Мясницкий тесак|1|steel|pillars|Ни одного подвига. Зато сотни сытых вечеров.
hv_club|Дубина ночного сторожа|1|steel|burst|Аргумент, который понимали даже волки.
hv_axe|Топор лесоруба|1|blood|pillars|Лес простил его. Люди нет.
hv_scythe|Серп старой жницы|2|jade|storm|Срезал рис, потом колосья повыше.
hv_tiger|Тигриная пасть|2|flame|leap|Зубья настоящие. Тигр был против.
hv_moon|Лунный тесак|3|ice|pillars|На нём вырезано письмо. Адресат так и не прочёл.
hv_bell|Колокол-молот|3|gold|burst|Звонил по чужим мастерам, пока не позвонил по своему.
hv_reaper|Жница двух лун|3|dark|drain|Одна луна забирает, вторая возвращает. Не всем.
hv_dragon|Драконья кость|4|flame|leap|«Не говори мне про размер. Я помню себя целиком.»
hv_abyss|Дно бездны|4|dark|pillars|«Я смотрю на тебя. Нет, моргать я не умею.»
sp_ash|Ясеневое копьё|1|steel|rush|Копьё пехотинца. Пехотинцев было много.
sp_fork|Рыбацкая острога|1|ice|fan|Пахнет рекой. Враги пахнут так же, но позже.
sp_hook|Багор|1|blood|drain|Тянул из воды лодки и тех, кто с них упал.
sp_ember|Уголёк|2|flame|fan|Не гаснет даже в дождь. Особенно в дождь.
sp_guard|Страж ворот|2|gold|pillars|Сорок лет стоял у ворот. Ворот давно нет, он стоит.
sp_moon|Лунный крюк|2|ice|freeze|Им ловили отражения в пруду.
sp_lotus|Чёрный лотос|3|dark|rain|Раскрывается, когда рядом кто-то лжёт.
sp_storm|Погонщик бури|3|gold|rush|Буря шла за ним сама. Скучала.
sp_dragon|Язык дракона|4|flame|wave|«Я говорил с тремя императорами. Ты четвёртый, кто слушает.»
sp_heaven|Гвоздь неба|4|ice|rain|«Мной прибивали небо, чтобы не упало. Не трогай шляпку.»
du_knives|Кухонные ножи|1|steel|fan|Повар дрался лучше генералов. И кормил лучше.
du_sickle|Серпы жнеца|1|jade|storm|Два серпа, одно поле, ни одного свидетеля.
du_short|Два брата|1|steel|rush|Ковали как один меч. Поссорились в печи.
du_fang|Волчьи клыки|2|blood|drain|Волк отдал их сам. Почти.
du_fans|Алые веера|2|flame|fan|Танец длился минуту. Дворец горел неделю.
du_chak|Кольца ветра|2|steel|storm|Возвращаются всегда. Хозяин нет.
du_needle|Иглы дождя|3|ice|freeze|Тише капли, холоднее утра.
du_night|Ночные клыки|3|dark|rush|Их видели дважды. Оба раза последними.
du_phoenix|Крылья феникса|4|flame|storm|«Сгореть не страшно. Страшно, когда не ждут обратно.»
du_mirror|Левый и Правый|4|dark|rain|«Он врёт.» — «Нет, это он врёт.»`.split('\n')) { const [id, n, r, el, art, t] = l.split('|'), c = id.slice(0, 2); WEAPONS[id] = { id, n, r: +r, el, art, t, c, atk: Math.round(RA[r] * CM[c]) }; }
// трактаты: k — искусство, шаг или закон; где — подсказка
export const TOMES = {};
for (const l of `breath|Дыхание могилы|law|Удары возвращают ци на треть быстрее, на отдыхе раны закрываются сами|Стена с трещинами в склепе, где ты проснулся|3
double|Шаг ветра|move|Второй прыжок прямо в воздухе|Пещера за водопадом в бамбуковом море|4
wall|Хождение по стене|move|Держись за стену и отталкивайся от неё|Колодец под снежным монастырём|5
shadow|Рывок сквозь тень|move|Рывок проходит сквозь врагов и чёрный терновник|Подвал театра в Городе Фонарей|6
water|Шаг по воде|move|Ты бежишь по воде, как по камню|Затопленный склад у реки|5
pillars|Шаги под землёй|art|Столбы ци бьют из земли один за другим|Старая шахта в алом каньоне|4
rain|Дождь клинков|art|Клинки из могилы падают на врагов|Архив над воротами Союза|6
burst|Крик могилы|art|Взрыв ци вокруг, сбивает с ног|Подземелье под полем клинков|3
freeze|Тишина льда|art|Останавливает врагов на месте|Библиотека подо льдом, глубоко под колодцем монастыря. Щель без уступов|5
rush|Рывок смерти|art|Пронзает всех на пути|Тайник лесной заставы|4
fan|Веер игл|art|Иглы ци веером|Гнездо убийц в бамбуке, за чёрным терновником|3
drain|Глоток крови|art|Бьёт и возвращает здоровье|Красная пещера каньона, за чёрным терновником|5
leap|Падение звезды|art|Взлёт и удар с неба|Утёс над морем облаков|5
storm|Круг тысячи лезвий|art|Вихрь, в котором можно идти|Крыша самой высокой башни города|6
wave|Волна клинка|art|Серп ци летит сквозь врагов|Дар старой Мо|2
iron|Железные кости|law|Урон по тебе меньше на 12%|Кузница замёрзших мастеров|4
eye|Глаз сокола|law|Шанс крита выше на 12%|Гнездо на скале каньона|4
blood|Кровь помнит|law|Каждый удар лечит на 2,5% от силы|Третье дно бездны|5
count|Счёт до четырёх|law|Последний удар серии сильнее на половину|Дупло над бамбуковым мостом|3
last|Последняя страница|law|Облик Демона длится дольше и бьёт сильнее|Трон в небесных вратах|9`.split('\n')) { const [id, n, k, d, w, y] = l.split('|'); TOMES[id] = { id, n, k, d, w, y: +y }; }
export const ELIX = {};
for (const l of `tear|Слеза клинка|4|hp|6|+6% к здоровью|Подземелье под полем клинков
dew|Роса бамбука|5|as|4|+4% к скорости удара|Дупло у водопада
root|Корень тысячи лет|8|hp|8|+8% к здоровью|Норы под бамбуком
lotus|Ледяной лотос|8|crit|4|+4% к шансу крита|Замёрзший пруд
boar|Кровь старого вепря|7|atk|6|+6% к силе|Логово в снегах
gall|Медвежья желчь|7|def|4|-4% урона по тебе|Пещера медведя
moonp|Пыльца луны|10|en|10|+10% к набору ци|Крыши Города Фонарей
wine|Вино мёртвых|9|atk|8|+8% к силе|Трюм затонувшей лодки
venom|Яд, который лечит|11|crit|5|+5% к шансу крита|Змеиная яма каньона
coal|Уголь звезды|12|atk|10|+10% к силе|Кратер в каньоне
peach|Персик небес|18|hp|14|+14% к здоровью|Сад над облаками
heart|Сердце бездны|20|atk|14|+14% к силе|Дно бездны`.split('\n')) { const [id, n, y, s, v, d, w] = l.split('|'); ELIX[id] = { id, n, y: +y, s, v: +v, d, w }; }
export const REALM = ['Сторож', 'Пробуждённый', 'Голос клинка', 'Железная воля', 'Тень демона', 'Сердце бури', 'Владыка могилы', 'Чёрное солнце', 'Небесный Демон'], RYEAR = [0, 12, 30, 60, 100, 150, 210, 280, 360];
// серии ударов: at — кадр удара, nx — с какого кадра можно продолжать, box — [x,y,w,h] от ступней
export const CHAIN = {
  sw: [{ c: 'sw_a1', at: 2, nx: 4, fx: 'sw1', box: [-6, -96, 84, 98], dm: 1, mv: 150, push: 60 }, { c: 'sw_a2', at: 1, nx: 3, fx: 'sw2', box: [-6, -100, 84, 100], dm: 1.05, mv: 130, push: 60 }, { c: 'sw_a3', at: 2, nx: 4, fx: 'sw3', box: [6, -82, 112, 44], dm: 1.3, mv: 330, push: 130 }, { c: 'sw_a4', at: 3, nx: 6, fx: 'sw4', box: [-14, -116, 104, 118], dm: 2.0, mv: 180, push: 230, big: 1, launch: 170, sp: 1.1 }],
  hv: [{ c: 'hv_a1', at: 2, nx: 5, fx: 'hv1', box: [-10, -130, 120, 134], dm: 1.9, mv: 170, push: 170, big: 1, sn: 'heavy' }, { c: 'hv_a2', at: 2, nx: 5, fx: 'hv2', box: [-20, -136, 130, 138], dm: 2.0, mv: 170, push: 120, big: 1, launch: 250, sn: 'heavy' }, { c: 'hv_a3', at: [0, 4], nx: 7, fx: 'hv3', box: [-98, -84, 196, 84], dm: 1.5, mv: 210, push: 190, big: 1, sn: 'heavy' }],
  sp: [{ c: 'sp_a1', at: 2, nx: 4, fx: 'sp1', box: [8, -84, 138, 42], dm: 1.05, mv: 190, push: 80 }, { c: 'sp_a2', at: 2, nx: 4, fx: 'sp2', box: [8, -100, 138, 54], dm: 1.1, mv: 150, push: 80 }, { c: 'sp_a3', at: 2, nx: 5, fx: 'sp3', box: [-20, -130, 134, 132], dm: 1.4, mv: 110, push: 90, launch: 190 }, { c: 'sp_a4', at: 3, nx: 6, fx: 'sp4', box: [-10, -140, 128, 142], dm: 2.1, mv: 200, push: 220, big: 1 }],
  du: [{ c: 'du_a1', at: 2, nx: 3, fx: 'du1', box: [-4, -92, 74, 94], dm: .78, mv: 150, push: 40 }, { c: 'du_a2', at: 1, nx: 2, fx: 'du2', box: [-4, -96, 78, 96], dm: .82, mv: 130, push: 40 }, { c: 'du_a3', at: 2, nx: 4, fx: 'du3', box: [-4, -110, 90, 112], dm: 1.25, mv: 240, push: 90 }, { c: 'du_a4', at: [0, 4], nx: 6, fx: 'du4', box: [-66, -80, 132, 80], dm: .9, mv: 120, push: 130, big: 1 }],
  air: [{ c: 'air', at: 1, nx: 3, fx: 'air', box: [-10, -100, 90, 112], dm: 1.05, push: 50, pd: 14 }],
  up: { sw: { c: 'sw_a2', at: 1, nx: 3, fx: 'sw2', box: [-10, -120, 84, 122], dm: 1.1, launch: 400, push: 20, pd: 24 }, hv: { c: 'hv_a2', at: 2, nx: 5, fx: 'hv2', box: [-20, -146, 130, 148], dm: 1.9, launch: 430, push: 20, big: 1, sn: 'heavy' }, sp: { c: 'sp_a3', at: 2, nx: 5, fx: 'sp3', box: [-20, -140, 130, 142], dm: 1.3, launch: 410, push: 20, pd: 24 }, du: { c: 'du_a3', at: 2, nx: 4, fx: 'du3', box: [-10, -120, 84, 122], dm: 1.1, launch: 390, push: 20, pd: 24 } },
  heavy: { sw: { c: 'sw_a4', at: 3, nx: 6, fx: 'sw4', box: [-14, -120, 116, 122], dm: 1.7, mv: 320, push: 280, big: 1, launch: 200, sn: 'heavy' }, hv: { c: 'hv_a1', at: 2, nx: 5, fx: 'hv1', box: [-14, -134, 134, 138], dm: 2.3, mv: 260, push: 300, big: 1, launch: 220, sn: 'heavy' }, sp: { c: 'sp_a1', at: 2, nx: 4, fx: 'sp1', box: [4, -92, 156, 62], dm: 1.9, mv: 560, push: 300, big: 1, sn: 'heavy' }, du: { c: 'du_a3', at: 2, nx: 4, fx: 'du3', box: [-10, -114, 110, 116], dm: 1.6, mv: 480, push: 220, big: 1, sn: 'heavy' } },
};
const arrow = (el, sp = 330, up = 0) => (g, m) => { const h = g.hero, dx = h.x - m.x, dy = (h.y - 44) - (m.y - 50), d = Math.hypot(dx, dy) || 1; new Shot(g, { x: m.x + m.dir * 26, y: m.y - 50, vx: dx / d * sp, vy: dy / d * sp + up, own: 'm', dm: m.atk, at: 'fx_' + el, clip: 'orb', r: 7, life: 2.2, col: 0xffffff, gs: .6 }); };
// враги: a — удары {c клип, at кадр, r дальность, tl замах (с), box}
export const MOBS = {
  collector: { n: 'Собиратель клинков', hp: 1, atk: 1, spd: 86, po: 18, a: [{ c: 'atk', at: 2, r: 74, tl: .52, box: [0, -90, 74, 92], lu: 130 }] },
  husk: { n: 'Восставший мастер', hp: 1.15, atk: 1.1, spd: 58, po: 26, bl: 'soul', a: [{ c: 'atk', at: 2, r: 80, tl: .62, box: [0, -90, 78, 92], lu: 110 }, { c: 'atk2', at: 2, r: 150, min: 70, tl: .70, box: [0, -78, 104, 40], lu: 420, w: .6 }] },
  soldier: { n: 'Латник Союза', hp: 1.5, atk: 1.2, spd: 74, po: 34, a: [{ c: 'atk', at: 3, r: 134, tl: .55, box: [10, -80, 128, 38], lu: 150 }, { c: 'atk2', at: 4, r: 110, tl: .80, box: [0, -120, 112, 122], lu: 160, hv: 1, dm: 1.6, w: .5, rec: .7 }], stand: 100 },
  fox: { n: 'Тень бамбука', hp: .85, atk: 1.05, spd: 150, po: 14, cd: .8, a: [{ c: 'atk', at: 2, r: 66, tl: .34, box: [0, -88, 66, 90], lu: 160 }, { c: 'atk2', at: 3, r: 170, min: 60, tl: .46, box: [0, -100, 84, 102], lu: 480, dm: 1.2 }] },
  archer: { n: 'Лучник зарослей', hp: .8, atk: 1.1, spd: 90, po: 12, keep: 210, see: 330, cd: 1.6, a: [{ c: 'atk', at: 4, r: 340, tl: .85, pj: arrow('jade', 360), sn: 'bow' }] },
  monk: { n: 'Безмолвный монах', hp: 1.9, atk: 1.25, spd: 80, po: 46, hv: 1, a: [{ c: 'atk', at: 3, r: 124, tl: .50, box: [4, -84, 118, 44], lu: 170 }, { c: 'atk2', at: 4, r: 112, tl: .85, box: [0, -120, 118, 122], lu: 150, hv: 1, dm: 1.7, quake: 1, rec: .8, w: .6 }], stand: 90 },
  mask: { n: 'Танцовщица масок', hp: 1.1, atk: 1.15, spd: 128, po: 18, cd: .9, a: [{ c: 'atk', at: 2, r: 70, tl: .38, box: [0, -92, 72, 94], lu: 150 }, { c: 'atk2', at: 3, r: 260, min: 90, tl: .55, pj: (g, m) => { for (const a of [-.16, 0, .16]) new Shot(g, { x: m.x + m.dir * 24, y: m.y - 50, vx: m.dir * 340 * Math.cos(a), vy: 340 * Math.sin(a), own: 'm', dm: m.atk * .8, at: 'fx_gold', clip: 'orb', r: 8, life: 1.3, col: 0xffc040, gs: .6 }); } }] },
  pirate: { n: 'Речной разбойник', hp: 1.8, atk: 1.5, spd: 84, po: 44, hv: 1, a: [{ c: 'atk', at: 3, r: 96, tl: .78, box: [0, -110, 100, 112], lu: 190, hv: 1, dm: 1.3, rec: .7 }, { c: 'atk2', at: 3, r: 96, tl: .62, box: [0, -120, 100, 122], lu: 170 }], stand: 70 },
  deserter: { n: 'Дезертир алого знамени', hp: 2.2, atk: 1.6, spd: 82, po: 52, hv: 1, a: [{ c: 'atk', at: 3, r: 112, tl: .82, box: [0, -126, 116, 128], lu: 200, hv: 1, dm: 1.4, quake: 1, rec: .75 }, { c: 'atk2', at: 3, r: 112, tl: .64, box: [0, -130, 116, 132], lu: 180 }], stand: 84 },
};
for (const k of ['icewisp', 'rider']) MOBS[k] = MOBS.monk;
export const NPCS = { gu: { n: 'Кузнец Гу', k: 'gu' }, ran: { n: 'Со Ран', k: 'ran' }, mouse: { n: 'Мышь', k: 'mouse' }, elder: { n: 'Старая Мо', k: 'elder' } };

// ══ ВЛАДЫКИ ══
import { floorAt } from './world.js?v=12250239';
const fy = (x, y) => floorAt(x, y - 60, y + 200, y - 60, false) ?? y, later = (g, m, t, f) => g.time.delayedCall(t * 1000, () => { if (!m.dead && !m.off) f(); });
const strikeAt = (g, m, x, y, w, h, k, hv) => { const p = g.hero; if (Math.abs(p.x - x) < w / 2 + 8 && p.y > y - h && p.y - p.h < y + 6) p.hurt(m.atk * k, { dir: Math.sign(p.x - x) || 1, heavy: hv }); };
/** столбы под ногами героя */
const pillars = (n, gap, el, k = .9) => (g, m) => { for (let i = 0; i < n; i++) later(g, m, i * gap, () => { const x = g.hero.x + g.hero.vx * .25, y = fy(x, g.hero.y); g.fx.warn(x, y, 46, .62); later(g, m, .62, () => { g.fx.pillar(el, x, y + 2); g.shake(3); strikeAt(g, m, x, y, 46, 170, k); sfx2('boom'); }); }); };
const row = (n, gap, el, k = .9) => (g, m) => { const d = m.dir, X = m.x, Y = m.y; for (let i = 0; i < n; i++) later(g, m, .1 + i * gap, () => { const x = X + d * (90 + i * 52), y = fy(x, Y); g.fx.warn(x, y, 44, .34); later(g, m, .34, () => { g.fx.pillar(el, x, y + 2); strikeAt(g, m, x, y, 46, 160, k); sfx2('boom'); }); }); };
const rainS = (n, el, k = .7) => (g, m) => { for (let i = 0; i < n; i++) later(g, m, i * .11, () => { const x = g.hero.x + (Math.random() - .5) * 340, y = fy(x, g.hero.y); g.fx.warn(x, y, 20, .5); later(g, m, .5, () => { g.fx.clip('fx_' + el, 'plu', x, y + 4, { z: 63 }); g.fx.lamp(x, y - 20, 90, 0xffffff, .6, .2); strikeAt(g, m, x, y, 26, 110, k); }); }); };
const waveS = (el, sp = 330, k = 1, up = 0) => (g, m) => new Shot(g, { x: m.x + m.dir * 40, y: m.y - 46, vx: m.dir * sp, vy: up, own: 'm', dm: m.atk * k, at: 'fx_' + el, clip: 'wave', r: 26, life: 1.9, col: 0xffffff, gs: 1.8, ghost: 1 });
const swords = (n, el, sp = 300) => (g, m) => { for (let i = 0; i < n; i++) later(g, m, i * .14, () => { const h = g.hero, a = -2.4 + 1.7 * i / Math.max(1, n - 1), x = m.x + Math.cos(a) * 70, y = m.y - 90 + Math.sin(a) * 50; const s = new Shot(g, { x, y, vx: 0, vy: 0, own: 'm', dm: m.atk * .7, at: 'fx_' + el, clip: 'orb', r: 9, life: 2.6, col: 0x90c8ff, gs: .8, ghost: 1 }); later(g, m, .5, () => { if (s.dead) return; const dx = h.x - s.x, dy = h.y - 40 - s.y, d = Math.hypot(dx, dy) || 1; s.vx = dx / d * sp; s.vy = dy / d * sp; }); }); };
const blink = (g, m) => { const h = g.hero; g.fx.boom(m.D.el, m.x, m.y - 50, .5); let x = h.x - h.dir * 74; if (m.pen) x = Math.max(m.pen[0], Math.min(m.pen[1], x)); m.x = x; m.y = fy(x, h.y); m.dir = Math.sign(h.x - x) || 1; g.fx.boom(m.D.el, m.x, m.y - 50, .5); };
const minions = (kind, n) => (g, m) => { for (let i = 0; i < n; i++) { const x = m.x + (i % 2 ? 1 : -1) * (90 + i * 20); g.fx.pillar('dark', x, fy(x, m.y)); g.summon(kind, x, m.y, m.lv); } };
let sfx2 = () => { }; import('./audio.js?v=12250239').then(a => { sfx2 = a.sfx; });
const B = (id, o) => { MOBS['B_' + id] = { id, at: 'b_' + id, boss: 1, hv: 1, hp: 15, atk: 1.25, w: 34, h: 104, po: 130, see: 900, cd: .7, bl: 'blood_', ...o }; };
B('ba', { n: 'Плавильщик Ба', ti: 'печь Союза', el: 'flame', sc: 1.5, spd: 74, h: 124, w: 46, stand: 110, p2: 'Печь только разогрелась!', a: [{ c: 'atk', at: 3, r: 180, tl: .95, box: [0, -180, 186, 184], lu: 120, hv: 1, dm: 1.4, quake: 1, rec: .8, pj: (g, m) => { if (m.ph) row(4, .11, 'flame')(g, m); } }, { c: 'atk2', at: 3, r: 160, tl: .75, box: [-20, -190, 186, 192], lu: 110, dm: 1.1, rec: .55 }, { c: 'atk3', at: 2, r: 130, tl: .70, box: [-150, -120, 300, 122], tt: .30, dm: 1.1, rec: .8, w: .8 }, { c: 'leap', at: 1, r: 420, min: 150, tl: .55, jump: 620, dm: 1.5, w: 1.2 }, { c: 'cast', at: 2, r: 500, min: 60, tl: .8, pj: pillars(4, .42, 'flame'), rec: 1.5, w: .8 }] });
B('rain', { n: 'Госпожа Дождя', ti: 'та, что не промокла', el: 'ice', spd: 126, h: 86, w: 26, stand: 120, atk: 1.15, p2: 'Слышишь? Дождь пошёл вверх.', a: [{ c: 'atk', at: 3, r: 170, tl: .48, box: [10, -90, 160, 44], lu: 260 }, { c: 'atk2', at: 3, r: 170, tl: .30, box: [10, -110, 160, 54], lu: 200, w: .8 }, { c: 'atk3', at: 3, r: 150, tl: .60, box: [-20, -150, 160, 152], lu: 130 }, { c: 'dash', at: 1, r: 420, min: 140, tl: .50, box: [-20, -80, 90, 76], lu: 900, tt: .28, dm: 1.2, w: 1.3 }, { c: 'cast', at: 2, r: 500, tl: .7, pj: (g, m) => rainS(m.ph ? 20 : 12, 'ice')(g, m), rec: 1.3, w: .9 }, { c: 'palm', at: 2, r: 440, min: 100, tl: .5, pj: waveS('ice', 360, .9), w: .8 }] });
B('abbot', { n: 'Настоятель Безмолвия', ti: 'сорок лет без слова', el: 'gold', sc: 1.5, spd: 62, h: 128, w: 46, stand: 120, hp: 18, atk: 1.35, p2: '…', a: [{ c: 'atk', at: 3, r: 185, tl: 1.0, box: [0, -186, 190, 190], lu: 130, hv: 1, dm: 1.5, quake: 1, rec: .8, pj: (g, m) => row(m.ph ? 6 : 3, .12, 'gold')(g, m) }, { c: 'atk2', at: 3, r: 165, tl: .78, box: [-20, -196, 190, 198], lu: 110, rec: .6 }, { c: 'palm', at: 2, r: 480, min: 110, tl: .75, pj: waveS('gold', 300, 1.2), w: 1.1 }, { c: 'cast', at: 2, r: 520, tl: .9, pj: (g, m) => { g.fx.ring(m.x, m.y - 4, 'gold', 1, 'gring'); for (const d of [-1, 1]) for (let i = 1; i < 7; i++) later(g, m, i * .13, () => { const x = m.x + d * i * 62, y = fy(x, m.y); g.fx.clip('fx_gold', 'gring', x, y - 2, { z: 48, s: .5 }); g.fx.dust(x, y, 1); strikeAt(g, m, x, y, 56, 34, .9, 1); }); }, rec: 1.2 }, { c: 'leap', at: 1, r: 460, min: 170, tl: .6, jump: 640, dm: 1.6, after: (g, m) => m.ph && row(4, .1, 'gold')(g, m) }] });
B('actor', { n: 'Актёр Ста Лиц', ti: 'сегодня в роли тебя', el: 'dark', spd: 140, h: 88, w: 26, stand: 60, atk: 1.2, p2: 'Второй акт! Зал полон призраков!', a: [{ c: 'atk', at: 2, r: 90, tl: .36, box: [0, -100, 92, 102], lu: 200 }, { c: 'atk2', at: 1, r: 96, tl: .26, box: [0, -104, 96, 104], lu: 190 }, { c: 'atk3', at: 2, r: 260, min: 60, tl: .5, box: [0, -116, 104, 118], lu: 620, dm: 1.2 }, { c: 'atk4', at: 2, r: 110, tl: .5, box: [-90, -90, 180, 90], tt: .3, dm: .9 }, { c: 'dash', at: 1, r: 520, min: 150, tl: .28, pj: blink, w: 1.4, rec: .12 }, { c: 'cast', at: 2, r: 520, tl: .6, pj: (g, m) => { for (let i = 0; i < (m.ph ? 9 : 5); i++) { const a = -2.7 + 2.2 * i / (m.ph ? 8 : 4); new Shot(g, { x: m.x, y: m.y - 60, vx: Math.cos(a) * 240, vy: Math.sin(a) * 240, g_: 260, own: 'm', dm: m.atk * .7, at: 'fx_dark', clip: 'orb', r: 9, life: 2.4, col: 0xb070ff }); } }, w: .9 }, { c: 'palm', at: 2, r: 600, tl: .6, hp: .5, pj: minions('mask', 2), w: .35, rec: 1 }] });
B('general', { n: 'Генерал без войска', ti: 'ждёт приказа триста лет', el: 'blood', sc: 1.4, spd: 104, h: 122, w: 40, stand: 150, hp: 19, atk: 1.4, p2: 'Конница! Ко мне!', a: [{ c: 'atk', at: 3, r: 235, tl: .60, box: [10, -110, 226, 56], lu: 240, dm: 1.1 }, { c: 'atk3', at: 3, r: 210, tl: .72, box: [-30, -210, 220, 212], lu: 160, dm: 1.2 }, { c: 'atk4', at: 4, r: 220, tl: .95, box: [-10, -220, 222, 222], lu: 220, hv: 1, dm: 1.6, quake: 1, pj: (g, m) => m.ph && row(5, .1, 'blood')(g, m) }, { c: 'dash', at: 1, r: 560, min: 180, tl: .65, box: [-30, -110, 130, 106], lu: 1150, tt: .36, dm: 1.4, hv: 1, w: 1.4, rec: .8 }, { c: 'cast', at: 2, r: 600, tl: .8, pj: (g, m) => { for (let i = 0; i < (m.ph ? 4 : 2); i++) later(g, m, i * .5, () => { const d = i % 2 ? 1 : -1, y = fy(g.hero.x, g.hero.y); new Shot(g, { x: g.hero.x - d * 380, y: y - 40, vx: d * 430, vy: 0, own: 'm', dm: m.atk, at: 'fx_blood', clip: 'wave', r: 26, life: 1.9, col: 0xff4040, gs: 1.8, ghost: 1 }); }); }, w: .8, rec: 1.2 }] });
B('yin', { n: 'Праведный Меч Ин', ti: 'глава Союза Девяти Врат', el: 'ice', spd: 146, h: 90, w: 26, stand: 70, hp: 22, atk: 1.45, p2: 'Девять врат, девять клинков. Встречай последний.', a: [{ c: 'atk', at: 2, r: 110, tl: .34, box: [-4, -110, 112, 112], lu: 210 }, { c: 'atk2', at: 1, r: 110, tl: .24, box: [-4, -116, 112, 116], lu: 180 }, { c: 'atk3', at: 2, r: 300, min: 70, tl: .42, box: [0, -90, 140, 48], lu: 760, dm: 1.2 }, { c: 'atk4', at: 3, r: 150, tl: .62, box: [-20, -130, 140, 134], lu: 240, hv: 1, dm: 1.5, pj: (g, m) => m.ph && row(5, .09, 'ice')(g, m) }, { c: 'cast', at: 2, r: 620, tl: .6, pj: (g, m) => swords(m.ph ? 9 : 5, 'ice', 380)(g, m), rec: 1.1, w: 1.1 }, { c: 'palm', at: 2, r: 620, tl: .55, hp: .5, pj: (g, m) => rainS(18, 'gold')(g, m), rec: 1 }, { c: 'dash', at: 1, r: 520, min: 170, tl: .25, pj: blink, rec: .10, w: 1.1 }] });
B('demon', { n: 'Сердечный демон', ti: 'ты, но без сомнений', el: 'blood', spd: 150, h: 80, w: 24, stand: 60, hp: 10, atk: 1.1, po: 80, p2: 'Я сильнее. Я ведь не боюсь за других.', a: [{ c: 'atk', at: 2, r: 100, tl: .36, box: [-4, -100, 98, 102], lu: 200 }, { c: 'atk2', at: 1, r: 100, tl: .26, box: [-4, -106, 98, 106], lu: 180 }, { c: 'atk3', at: 2, r: 260, min: 60, tl: .44, box: [0, -84, 126, 46], lu: 640, dm: 1.2 }, { c: 'atk4', at: 3, r: 130, tl: .60, box: [-20, -124, 124, 126], lu: 200, hv: 1, dm: 1.5 }, { c: 'cast', at: 2, r: 520, tl: .65, pj: pillars(3, .35, 'blood', .8), rec: 1.1 }, { c: 'palm', at: 2, r: 480, min: 90, tl: .5, pj: waveS('blood', 380, 1), w: .8 }] });
