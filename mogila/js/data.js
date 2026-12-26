// Числа и списки
import { Shot } from './actors.js?v=2612260520';
// задник: [слой, параллакс x (или доля экрана для луны, минус), параллакс y, смещение y, дрейф]
export const SKY = {
  tomb: { base: 178, bg: 0x2a1020, tint: 0xd8c4d4, wall: 0xf0e0f8, cave: 0xa898c4, w: ['ash', 9], l: [['sky', 0, 0, -20], ['moon', -.52, .02, -6], ['cloud', .03, .03, -14, 3], ['far', .07, .06, -34], ['mid', .14, .10, -34], ['hill', .30, .20, -34], ['near', .55, .36, -30]] },
};
const BGL = (m, my, o = {}) => [['sky', 0, 0, -20], ['moon', m, .02, my], ['cloud', .03, .03, -14, 3], ['far', .07, .06, -34], ['mid', .14, .10, -34], ['hill', .30, .20, -34], ['near', .55, .36, -30]];
Object.assign(SKY, {
  bamboo: { base: 176, bg: 0x0a1a1c, tint: 0xd4e4dc, wall: 0xe0f0f0, cave: 0x90b8b8, w: ['fly', 6], l: BGL(-.30, -6), lazy: 1 }, snow: { base: 140, bg: 0x1c2c50, tint: 0xe0e8f8, wall: 0xe0e8ff, cave: 0x98b0d8, w: ['snow', 26], l: BGL(-.66, -6), lazy: 1 },
  city: { base: 179, bg: 0x180e20, tint: 0xf0d8d4, wall: 0xf0e0e0, cave: 0xb09ca0, w: ['petal', 6], l: BGL(-.58, 60), lazy: 1 }, canyon: { base: 172, bg: 0x2c101e, tint: 0xffe8dc, wall: 0xffe8e0, cave: 0xc09098, w: ['mleaf', 6], l: BGL(-.34, 10), lazy: 1 },
  gate: { base: 84, bg: 0x7068ac, tint: 0xffffff, wall: 0xe8e4ff, cave: 0xc8c0e0, w: ['gold', 7], l: [['sky', 0, 0, -20], ['moon', -.44, .01, 0], ['cloud', .03, .02, -14, 3], ['far', .07, .03, -34], ['mid', .14, .055, -34], ['hill', .30, .09, -34], ['near', .55, .14, -26]], lazy: 1 }, abyss: { base: 292, bg: 0x070418, tint: 0xe0d4ff, wall: 0xf0e8ff, cave: 0x9480d0, w: ['purp', 12], l: BGL(-.20, -10), lazy: 1 } });
SKY.ash = { base: 284, bg: 0x140a0a, tint: 0xffe8d8, wall: 0xf4dcd0, cave: 0xb08878, w: ['ash', 16], l: [['sky', 0, .01, -20], ['moon', -.40, .02, 2], ['cloud', .03, .02, -14, 3], ['far', .07, .035, -34], ['mid', .14, .06, -34], ['hill', .30, .10, -34], ['near', .55, .15, -26]], lazy: 1 };
/* дно под холмом: roof висит сверху и не уезжает на высоком экране */ SKY.deep = { base: 292, bg: 0x030208, tint: 0xf0e8ff, wall: 0xe0d8ff, cave: 0x9480d0, w: ['purp', 7], l: [['sky', 0, 0, -20], ['moon', -.265, 0, 4], ['cloud', .03, .02, 40, 4], ['roof', .08, 0, 0], ['mid', .16, .06, -34], ['hill', .30, .10, -34], ['near', .55, .14, -20]], lazy: 1 };
SKY.sea = { base: 178, bg: 0x0a1830, tint: 0xd8e8f4, wall: 0xe4f0fc, cave: 0x8cb0cc, w: ['rain', 26], l: BGL(-.50, -6), lazy: 1 };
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
sw_yin|Меч Ина|4|ice|nine|«Меня вели за руку. Остановиться я уже не мог.»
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
hv_roll|Перекличка|4|flame|pillars|«Хан. Рим. Сон Ги. Маленький Чо. Не перебивай, нас ещё много.»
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
/** этих клинков нет в Зове: их только находят */
WEAPONS.hv_roll.x = WEAPONS.sw_yin.x = 1;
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
fly|Полёт на клинке|move|Держи прыжок в воздухе: встанешь на клинок и полетишь. Сил хватает на несколько секунд, на земле они возвращаются|Вершина маяка в Драконьем море|8
tide|Гнев прилива|art|Три волны одна за другой уносят всех, кто не успел отойти|Риф под Драконьим морем, левый ход из затонувшего храма|6
dragon|Голос дракона|art|Золотой дракон из ци проносится сквозь врагов|Его отдаёт только тот, у кого он есть|9
forge|Дыхание горна|law|Заряженный удар пускает огонь по земле, а лава жжёт вдвое слабее|Под кладбищем клинков в Пепельной горе|6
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
salt|Соль трёх морей|8|def|5|-5% урона по тебе|Трюм разбитого корабля в Драконьем море
pearl|Жемчуг бури|16|as|6|+6% к скорости удара|Затонувший храм, правый ход
coalt|Угольный чай|10|atk|7|+7% к силе|На верхних балках над второй печью Пепельной горы
slag|Слеза плавильщика|12|hp|10|+10% к здоровью|Ниша над озером в Пепельной горе: дойти можно, когда лава остынет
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
const wash = (g, m) => { const h = g.hero, X = h.x, Y = h.y; for (let i = 0; i < 3; i++) g.time.delayedCall(i * 170, () => { if (m.dead || m.off) return; const x = X + (i - 1) * 46 * m.dir, y = floorAt(x, Y - 60, Y + 200, Y - 60, false) ?? Y; g.fx.warn(x, y, 40, .55); g.time.delayedCall(550, () => { if (m.dead || m.off) return; g.fx.pillar('ice', x, y + 2); g.fx.splashw(x, y); if (Math.abs(h.x - x) < 28 && h.y > y - 130 && h.y - h.h < y + 6) h.hurt(m.atk * .9, { dir: Math.sign(h.x - x) || 1 }); }); }); };
Object.assign(MOBS, {
  drowned: { n: 'Утопленник', hp: 1.8, atk: 1.35, spd: 60, po: 50, hv: 1, bl: 'soul', a: [{ c: 'atk', at: 3, r: 116, tl: .88, box: [0, -128, 120, 130], lu: 170, hv: 1, dm: 1.4, quake: 1, rec: .85 }, { c: 'atk2', at: 3, r: 116, tl: .68, box: [0, -132, 120, 134], lu: 150 }], stand: 84 },
  diver: { n: 'Ныряльщица глубин', hp: 1.0, atk: 1.15, spd: 140, po: 18, cd: .85, bl: 'soul', a: [{ c: 'atk', at: 3, r: 140, tl: .42, box: [10, -82, 134, 40], lu: 230 }, { c: 'atk2', at: 4, r: 220, min: 90, tl: .60, box: [0, -124, 118, 126], lu: 430, dm: 1.3, rec: .6, w: .7 }], stand: 104 },
  tide: { n: 'Жрец прилива', hp: 1.2, atk: 1.2, spd: 72, po: 30, keep: 190, see: 340, cd: 1.7, bl: 'soul', a: [{ c: 'atk2', at: 4, r: 340, tl: .85, pj: wash, rec: .8, w: 1.1 }, { c: 'atk', at: 3, r: 340, min: 120, tl: .60, pj: arrow('ice', 300) }] } });
for (const k of ['icewisp', 'rider']) MOBS[k] = MOBS.monk;
/** кочегар швыряет угли дугой, меховщик дышит огнём, плавленый встаёт второй раз */
const coals = (g, m) => { const h = g.hero, D = Math.max(-330, Math.min(330, h.x - m.x)); for (let i = 0; i < 3; i++) g.time.delayedCall(i * 90, () => { if (m.dead || m.off) return; const T = .72 + i * .07; new Shot(g, { x: m.x + m.dir * 26, y: m.y - 76, vx: (D - m.dir * 26 + (i - 1) * 46) / T, vy: -330 * T + (h.y - m.y) / T * .6 - 60, g_: 860, own: 'm', dm: m.atk * .7, at: 'fx_flame', clip: 'orb', r: 8, life: 2.2, col: 0xff8a30, gs: .6 }); }); };
const flamer = (g, m) => { for (let i = 0; i < 11; i++) g.time.delayedCall(i * 48, () => { if (m.dead || m.off || m.st === 'hurt') return; new Shot(g, { x: m.x + m.dir * 66, y: m.y - 56, vx: m.dir * (230 + Math.random() * 90), vy: (Math.random() - .5) * 70 - 10, own: 'm', dm: m.atk * .5, at: 'fx_flame', clip: 'orb', r: 13, life: .46, col: 0xff7a20, gs: 1, ghost: 1 }); }); };
Object.assign(MOBS, {
  stoker: { n: 'Кочегар', lz: 'm_ash', hp: 1.7, atk: 1.35, spd: 80, po: 44, hv: 1, a: [{ c: 'atk', at: 3, r: 108, tl: .74, box: [0, -122, 112, 124], lu: 180, hv: 1, dm: 1.3, rec: .7 }, { c: 'atk2', at: 3, r: 330, min: 130, tl: .82, pj: coals, rec: .8, w: 1.1 }], stand: 82 },
  bellow: { n: 'Меховщик', lz: 'm_ash', hp: 1.35, atk: 1.15, spd: 72, po: 36, cd: 1.2, a: [{ c: 'atk', at: 3, r: 168, tl: .66, pj: flamer, sn: 'cast', rec: 1.1 }, { c: 'atk2', at: 4, r: 96, tl: .62, box: [0, -120, 104, 122], lu: 130, dm: 1.1, w: .7 }], stand: 128 },
  melted: { n: 'Плавленый', lz: 'm_ash', hp: 1.45, atk: 1.3, spd: 64, po: 48, hv: 1, bl: 'soul', re: 1, a: [{ c: 'atk', at: 3, r: 104, tl: .80, box: [0, -122, 110, 124], lu: 190, hv: 1, dm: 1.35, rec: .75 }, { c: 'atk2', at: 3, r: 104, tl: .62, box: [0, -128, 106, 130], lu: 160 }], stand: 80 } });
export const NPCS = { gu: { n: 'Кузнец Гу', k: 'gu', wd: 1 }, ran: { n: 'Со Ран', k: 'ran' }, mouse: { n: 'Мышь', k: 'mouse' }, elder: { n: 'Старая Мо', k: 'elder' }, yue: { n: 'Портниха Юэ', k: 'yue' }, ho: { n: 'Лодочник Хо', k: 'ho' }, lin: { n: 'Лин', k: 'lin' } };
if (NY()) SKY.tomb.w = ['snow', 20];
/** девять лисьих огней: где искать */
export const FOXF = { step: 'Ступени, что висят в воздухе над холмом', roof: 'Верхняя крыша в деревне', gorge: 'Дно ущелья под мостом в бамбуке', poet: 'Край бамбука, за плитой Поэта', monk: 'Самая высокая крыша монастыря', canal: 'Дно второго канала в Городе Фонарей', red: 'Дно первого ущелья в алом каньоне', isle: 'Предпоследний остров над облаками', abyss: 'Первое дно Бездны, у дальней стены' };

// ══ ВЛАДЫКИ ══
import { floorAt, NY } from './world.js?v=2612260520';
const fy = (x, y) => floorAt(x, y - 60, y + 200, y - 60, false) ?? y, later = (g, m, t, f) => g.time.delayedCall(t * 1000, () => { if (!m.dead && !m.off) f(); });
const strikeAt = (g, m, x, y, w, h, k, hv) => { const p = g.hero; if (Math.abs(p.x - x) < w / 2 + 8 && p.y > y - h && p.y - p.h < y + 6) p.hurt(m.atk * k, { dir: Math.sign(p.x - x) || 1, heavy: hv }); };
/** столбы под ногами героя */
const pillars = (n, gap, el, k = .9) => (g, m) => { for (let i = 0; i < n; i++) later(g, m, i * gap, () => { const x = g.hero.x + g.hero.vx * .25, y = fy(x, g.hero.y); g.fx.warn(x, y, 46, .62); later(g, m, .62, () => { g.fx.pillar(el, x, y + 2); g.shake(3); strikeAt(g, m, x, y, 46, 170, k); sfx2('boom'); }); }); };
const row = (n, gap, el, k = .9) => (g, m) => { const d = m.dir, X = m.x, Y = m.y; for (let i = 0; i < n; i++) later(g, m, .1 + i * gap, () => { const x = X + d * (90 + i * 52), y = fy(x, Y); g.fx.warn(x, y, 44, .34); later(g, m, .34, () => { g.fx.pillar(el, x, y + 2); strikeAt(g, m, x, y, 46, 160, k); sfx2('boom'); }); }); };
const rainS = (n, el, k = .7) => (g, m) => { for (let i = 0; i < n; i++) later(g, m, i * .11, () => { const x = g.hero.x + (Math.random() - .5) * 340, y = fy(x, g.hero.y); g.fx.warn(x, y, 20, .5); later(g, m, .5, () => { g.fx.clip('fx_' + el, 'plu', x, y + 4, { z: 63 }); g.fx.lamp(x, y - 20, 90, 0xffffff, .6, .2); strikeAt(g, m, x, y, 26, 110, k); }); }); };
const waveS = (el, sp = 330, k = 1, up = 0) => (g, m) => new Shot(g, { x: m.x + m.dir * 40, y: m.y - 46, vx: m.dir * sp, vy: up, own: 'm', dm: m.atk * k, at: 'fx_' + el, clip: 'wave', r: 26, life: 1.9, col: 0xffffff, gs: 1.8, ghost: 1 });
const swords = (n, el, sp = 300) => (g, m) => { for (let i = 0; i < n; i++) later(g, m, i * .14, () => { const h = g.hero, a = -2.4 + 1.7 * i / Math.max(1, n - 1), x = m.x + Math.cos(a) * 70, y = m.y - 90 + Math.sin(a) * 50; const s = new Shot(g, { x, y, vx: 0, vy: 0, own: 'm', dm: m.atk * .7, at: 'fx_' + el, clip: 'orb', r: 9, life: 2.6, col: 0x90c8ff, gs: .8, ghost: 1 }); later(g, m, .5, () => { if (s.dead) return; const dx = h.x - s.x, dy = h.y - 40 - s.y, d = Math.hypot(dx, dy) || 1; s.vx = dx / d * sp; s.vy = dy / d * sp; }); }); };
const blink = (g, m) => { const h = g.hero; g.fx.boom(m.D.el, m.x, m.y - 50, .5); let x = h.x - h.dir * 74; if (m.pen) x = Math.max(m.pen[0], Math.min(m.pen[1], x)); m.x = x; m.y = fy(x, h.y); m.dir = Math.sign(h.x - x) || 1; g.fx.boom(m.D.el, m.x, m.y - 50, .5); };
export const BP = { pillars, row, rainS, waveS, swords, blink, strikeAt };
const minions = (kind, n) => (g, m) => { for (let i = 0; i < n; i++) { const x = m.x + (i % 2 ? 1 : -1) * (90 + i * 20); g.fx.pillar('dark', x, fy(x, m.y)); g.summon(kind, x, m.y, m.lv); } };
let sfx2 = () => { }; import('./audio.js?v=2612260520').then(a => { sfx2 = a.sfx; });
const B = (id, o) => { MOBS['B_' + id] = { id, at: 'b_' + id, boss: 1, hv: 1, hp: 15, atk: 1.25, w: 34, h: 104, po: 130, see: 900, cd: .7, bl: 'blood_', ...o }; };
B('ba', { n: 'Плавильщик Ба', ti: 'печь Союза', el: 'flame', sc: 1.5, spd: 74, h: 124, w: 46, stand: 110, p2: 'Печь только разогрелась!', a: [{ c: 'atk', at: 3, r: 180, tl: .95, box: [0, -180, 186, 184], lu: 120, hv: 1, dm: 1.4, quake: 1, rec: .8, pj: (g, m) => { if (m.ph) row(4, .11, 'flame')(g, m); } }, { c: 'atk2', at: 3, r: 160, tl: .75, box: [-20, -190, 186, 192], lu: 110, dm: 1.1, rec: .55 }, { c: 'atk3', at: 2, r: 130, tl: .70, box: [-150, -120, 300, 122], tt: .30, dm: 1.1, rec: .8, w: .8 }, { c: 'leap', at: 1, r: 420, min: 150, tl: .55, jump: 620, dm: 1.5, w: 1.2 }, { c: 'cast', at: 2, r: 500, min: 60, tl: .8, pj: pillars(4, .42, 'flame'), rec: 1.5, w: .8 }] });
B('rain', { n: 'Госпожа Дождя', ti: 'та, что не промокла', el: 'ice', spd: 126, h: 86, w: 26, stand: 120, atk: 1.15, p2: 'Слышишь? Дождь пошёл вверх.', a: [{ c: 'atk', at: 3, r: 170, tl: .48, box: [10, -90, 160, 44], lu: 260 }, { c: 'atk2', at: 3, r: 170, tl: .30, box: [10, -110, 160, 54], lu: 200, w: .8 }, { c: 'atk3', at: 3, r: 150, tl: .60, box: [-20, -150, 160, 152], lu: 130 }, { c: 'dash', at: 1, r: 420, min: 140, tl: .50, box: [-20, -80, 90, 76], lu: 900, tt: .28, dm: 1.2, w: 1.3 }, { c: 'cast', at: 2, r: 500, tl: .7, pj: (g, m) => rainS(m.ph ? 20 : 12, 'ice')(g, m), rec: 1.3, w: .9 }, { c: 'palm', at: 2, r: 440, min: 100, tl: .5, pj: waveS('ice', 360, .9), w: .8 }] });
B('abbot', { n: 'Настоятель Безмолвия', ti: 'сорок лет без слова', el: 'gold', sc: 1.5, spd: 62, h: 128, w: 46, stand: 120, hp: 18, atk: 1.35, p2: '…', a: [{ c: 'atk', at: 3, r: 185, tl: 1.0, box: [0, -186, 190, 190], lu: 130, hv: 1, dm: 1.5, quake: 1, rec: .8, pj: (g, m) => row(m.ph ? 6 : 3, .12, 'gold')(g, m) }, { c: 'atk2', at: 3, r: 165, tl: .78, box: [-20, -196, 190, 198], lu: 110, rec: .6 }, { c: 'palm', at: 2, r: 480, min: 110, tl: .75, pj: waveS('gold', 300, 1.2), w: 1.1 }, { c: 'cast', at: 2, r: 520, tl: .9, pj: (g, m) => { g.fx.ring(m.x, m.y - 4, 'gold', 1, 'gring'); for (const d of [-1, 1]) for (let i = 1; i < 7; i++) later(g, m, i * .13, () => { const x = m.x + d * i * 62, y = fy(x, m.y); g.fx.clip('fx_gold', 'gring', x, y - 2, { z: 48, s: .5 }); g.fx.dust(x, y, 1); strikeAt(g, m, x, y, 56, 34, .9, 1); }); }, rec: 1.2 }, { c: 'leap', at: 1, r: 460, min: 170, tl: .6, jump: 640, dm: 1.6, after: (g, m) => m.ph && row(4, .1, 'gold')(g, m) }] });
B('actor', { n: 'Актёр Ста Лиц', ti: 'сегодня в роли тебя', el: 'dark', spd: 140, h: 88, w: 26, stand: 60, atk: 1.2, p2: 'Второй акт! Зал полон призраков!', a: [{ c: 'atk', at: 2, r: 90, tl: .36, box: [0, -100, 92, 102], lu: 200 }, { c: 'atk2', at: 1, r: 96, tl: .26, box: [0, -104, 96, 104], lu: 190 }, { c: 'atk3', at: 2, r: 260, min: 60, tl: .5, box: [0, -116, 104, 118], lu: 620, dm: 1.2 }, { c: 'atk4', at: 2, r: 110, tl: .5, box: [-90, -90, 180, 90], tt: .3, dm: .9 }, { c: 'dash', at: 1, r: 520, min: 150, tl: .28, pj: blink, w: 1.4, rec: .12 }, { c: 'cast', at: 2, r: 520, tl: .6, pj: (g, m) => { for (let i = 0; i < (m.ph ? 9 : 5); i++) { const a = -2.7 + 2.2 * i / (m.ph ? 8 : 4); new Shot(g, { x: m.x, y: m.y - 60, vx: Math.cos(a) * 240, vy: Math.sin(a) * 240, g_: 260, own: 'm', dm: m.atk * .7, at: 'fx_dark', clip: 'orb', r: 9, life: 2.4, col: 0xb070ff }); } }, w: .9 }, { c: 'palm', at: 2, r: 600, tl: .6, hp: .5, pj: minions('mask', 2), w: .35, rec: 1 }] });
B('general', { n: 'Генерал без войска', ti: 'ждёт приказа триста лет', el: 'blood', sc: 1.4, spd: 104, h: 122, w: 40, stand: 150, hp: 19, atk: 1.4, p2: 'Конница! Ко мне!', a: [{ c: 'atk', at: 3, r: 235, tl: .60, box: [10, -110, 226, 56], lu: 240, dm: 1.1 }, { c: 'atk3', at: 3, r: 210, tl: .72, box: [-30, -210, 220, 212], lu: 160, dm: 1.2 }, { c: 'atk4', at: 4, r: 220, tl: .95, box: [-10, -220, 222, 222], lu: 220, hv: 1, dm: 1.6, quake: 1, pj: (g, m) => m.ph && row(5, .1, 'blood')(g, m) }, { c: 'dash', at: 1, r: 560, min: 180, tl: .65, box: [-30, -110, 130, 106], lu: 1150, tt: .36, dm: 1.4, hv: 1, w: 1.4, rec: .8 }, { c: 'cast', at: 2, r: 600, tl: .8, pj: (g, m) => { for (let i = 0; i < (m.ph ? 4 : 2); i++) later(g, m, i * .5, () => { const d = i % 2 ? 1 : -1, y = fy(g.hero.x, g.hero.y); new Shot(g, { x: g.hero.x - d * 380, y: y - 40, vx: d * 430, vy: 0, own: 'm', dm: m.atk, at: 'fx_blood', clip: 'wave', r: 26, life: 1.9, col: 0xff4040, gs: 1.8, ghost: 1 }); }); }, w: .8, rec: 1.2 }] });
B('yin', { n: 'Праведный Меч Ин', ti: 'глава Союза Девяти Врат', el: 'ice', spd: 146, h: 90, w: 26, stand: 70, hp: 22, atk: 1.45, p2: 'Девять врат, девять клинков. Встречай последний.', a: [{ c: 'atk', at: 2, r: 110, tl: .34, box: [-4, -110, 112, 112], lu: 210 }, { c: 'atk2', at: 1, r: 110, tl: .24, box: [-4, -116, 112, 116], lu: 180 }, { c: 'atk3', at: 2, r: 300, min: 70, tl: .42, box: [0, -90, 140, 48], lu: 760, dm: 1.2 }, { c: 'atk4', at: 3, r: 150, tl: .62, box: [-20, -130, 140, 134], lu: 240, hv: 1, dm: 1.5, pj: (g, m) => m.ph && row(5, .09, 'ice')(g, m) }, { c: 'cast', at: 2, r: 620, tl: .6, pj: (g, m) => swords(m.ph ? 9 : 5, 'ice', 380)(g, m), rec: 1.1, w: 1.1 }, { c: 'palm', at: 2, r: 620, tl: .55, hp: .5, pj: (g, m) => rainS(18, 'gold')(g, m), rec: 1 }, { c: 'dash', at: 1, r: 520, min: 170, tl: .25, pj: blink, rec: .10, w: 1.1 }] });
B('melt', { n: 'Тысячеголосый', ti: 'три тысячи клинков, одно горло', el: 'flame', sc: 1.6, spd: 68, h: 138, w: 50, stand: 128, hp: 21, atk: 1.4, p2: 'Нас много. Нас МНОГО.', a: [{ c: 'atk', at: 3, r: 226, tl: 1.0, box: [0, -210, 232, 214], lu: 130, hv: 1, dm: 1.45, quake: 1, rec: .85, pj: (g, m) => row(m.ph ? 6 : 3, .11, 'flame')(g, m) }, { c: 'atk2', at: 3, r: 200, tl: .72, box: [-20, -220, 224, 222], lu: 120, dm: 1.1, rec: .6 }, { c: 'atk3', at: 2, r: 160, tl: .76, box: [-180, -130, 360, 132], tt: .30, dm: 1.1, rec: .8, w: .8 }, { c: 'leap', at: 1, r: 480, min: 180, tl: .6, jump: 640, dm: 1.5, w: 1.1, after: (g, m) => { if (m.ph) for (const d of [-1, 1]) { const o = m.dir; m.dir = d; row(3, .1, 'flame')(g, m); m.dir = o; } } }, { c: 'cast', at: 2, r: 600, tl: .85, pj: (g, m) => g.ash.rain(m), rec: 2.0, w: 1.2 }, { c: 'palm', at: 2, r: 480, min: 110, tl: .7, pj: (g, m) => g.ash.breath(m), rec: 1.1, w: 1.1 }] });
B('god', { n: 'Небесный Демон', ti: 'то, что от него осталось', el: 'dark', bl: 'soul', sc: 1.4, spd: 128, h: 122, w: 36, stand: 88, hp: 27, atk: 1.5, po: 170, cd: .75, p2: 'Девять держали меня. Теперь девять держу я.', a: [{ c: 'atk', at: 2, r: 158, tl: .42, box: [-6, -150, 160, 152], lu: 230 }, { c: 'atk2', at: 1, r: 158, tl: .30, box: [-6, -156, 160, 156], lu: 200 }, { c: 'atk3', at: 2, r: 360, min: 90, tl: .50, box: [0, -120, 190, 64], lu: 820, dm: 1.2 }, { c: 'atk4', at: 3, r: 200, tl: .74, box: [-24, -176, 194, 180], lu: 240, hv: 1, dm: 1.5, quake: 1, pj: (g, m) => row(m.ph ? 6 : 3, .1, 'dark')(g, m) }, { c: 'dash', at: 1, r: 620, min: 190, tl: .28, pj: blink, rec: .12, w: .9 }, { c: 'pull', at: 5, r: 900, tl: .86, pre: (g, m) => g.deep.pick9(m), pj: (g, m) => g.deep.pull(m), rec: .9, w: 2.6 }, { c: 'cast', at: 2, r: 700, tl: .8, hp: .8, pj: (g, m) => g.deep.vac(m), rec: 1.9, w: .9 }] });
B('demon', { n: 'Сердечный демон', ti: 'ты, но без сомнений', el: 'blood', spd: 150, h: 80, w: 24, stand: 60, hp: 10, atk: 1.1, po: 80, p2: 'Я сильнее. Я ведь не боюсь за других.', a: [{ c: 'atk', at: 2, r: 100, tl: .36, box: [-4, -100, 98, 102], lu: 200 }, { c: 'atk2', at: 1, r: 100, tl: .26, box: [-4, -106, 98, 106], lu: 180 }, { c: 'atk3', at: 2, r: 260, min: 60, tl: .44, box: [0, -84, 126, 46], lu: 640, dm: 1.2 }, { c: 'atk4', at: 3, r: 130, tl: .60, box: [-20, -124, 124, 126], lu: 200, hv: 1, dm: 1.5 }, { c: 'cast', at: 2, r: 520, tl: .65, pj: pillars(3, .35, 'blood', .8), rec: 1.1 }, { c: 'palm', at: 2, r: 480, min: 90, tl: .5, pj: waveS('blood', 380, 1), w: .8 }] });

// ══ ПРОШЛЫЕ СТОРОЖА ══ g — клинок в награду, y — лет силы, w — где искать, say — встреча, end — слова после, m — воспоминание, v — картина
export const PAST = {
  boy: { n: 'Мальчишка', t: 'Имена', g: 'sw_reed', y: 3, tears: 10, v: 'v1', w: 'Маленькая плита на склоне, между холмом и деревней', m: 'Он прожил здесь одну зиму и дал каждому клинку имя. До Безымянного не успел.', say: [['boy', 'Ты большой. Я думал, мы останемся маленькими.'], ['hero', 'Кто «мы»?'], ['blade', 'Не спрашивай. Я потом расскажу.'], ['boy', 'Драться не буду, мама не велела. На, это мой меч. Он из тростника, зато я точил.']] },
  but: { n: 'Мясник', t: 'Суп для меча', g: 'hv_axe', y: 6, tears: 15, v: 'v6', w: 'Глубокая шахта под склепом, где ты проснулся. Падай и держись левой стены', m: 'Он боялся крови. Потому и ушёл туда, где она давно высохла.', say: [['but', 'Худой ты. Тебя тут не кормят?'], ['blade', 'Он варил мне суп. Мечу. Суп.'], ['but', 'И ты ел.'], ['blade', '…Я не хотел обидеть.'], ['but', 'Ну, иди сюда. Проверим, крепкая ли рука.']], end: [['but', 'Тесак тяжёлый, а рука должна быть лёгкая. Запомнил? Иди поешь.']] },
  poe: { n: 'Поэт', t: 'Каждому по строке', g: 'sw_crane', y: 6, tears: 15, v: 'v5', w: 'Дальний запад бамбука, за поляной Госпожи Дождя', m: 'Каждому клинку он сочинил по строке. Вышла самая длинная поэма, которую никто не читал.', say: [['poe', 'Дай рифму к слову «кровь».'], ['hero', 'Любовь?'], ['poe', 'Вот за это и бьют.']], end: [['poe', 'Последняя строка мне не далась. Допиши сам, почерк у нас один.']] },
  old: { n: 'Старик', t: 'Роса до рассвета', g: 'sp_guard', y: 6, tears: 15, v: 'v2', w: 'Западный край мира, за двором Настоятеля', m: 'Семьдесят зим он вставал до солнца, чтобы роса не успела стать льдом.', say: [['old', 'Спина болит? Заболит. У меня болела.'], ['hero', 'Вы сторож?'], ['old', 'Был. Держи оружие ниже, учишь тебя, учишь…']], end: [['old', 'Уже лучше. Через семьдесят лет будет совсем хорошо.']] },
  thi: { n: 'Вор', t: 'Принёс обратно', g: 'du_fang', y: 6, tears: 15, v: 'v4', w: 'Подвалы Города Фонарей, глубже склада', m: 'Он пришёл украсть один клинок. Утром принёс обратно: тот плакал всю ночь. И остался на сорок лет.', say: [['thi', 'Карманы проверь.'], ['hero', '…Пусто.'], ['thi', 'Вот именно.']], end: [['thi', 'Держи своё. И чужое держи, мне теперь не надо.']] },
  sol: { n: 'Солдат', t: 'Перекличка', g: 'sp_moon', y: 6, tears: 15, v: 'v3', w: 'Восточный край мира, за полем Генерала', m: 'Он ушёл с войны сторожить тихое место. А тут лежал весь его полк. Каждый вечер он называл их по именам.', say: [['sol', 'Стой. Пароль.'], ['hero', 'Не знаю.'], ['sol', 'Правильный ответ. К бою.']], end: [['sol', 'Пост сдал.'], ['hero', '…Пост принял.']] } };
const G_ = (id, o) => B(id, { hp: 8.5, atk: 1.1, po: 90, w: 24, h: 80, bl: 'soul', gh: 1, ...o });
G_('boy', { n: 'Мальчишка', ti: '', el: 'ice', h: 60, a: [] });
G_('old', { n: 'Старик', ti: 'сторожил семьдесят лет', el: 'ice', spd: 84, h: 82, stand: 120, p2: 'Вот теперь спина размялась.', a: [{ c: 'atk', at: 3, r: 170, tl: .5, box: [10, -90, 160, 44], lu: 230 }, { c: 'atk2', at: 3, r: 170, tl: .34, box: [10, -110, 160, 54], lu: 190, w: .8 }, { c: 'atk3', at: 3, r: 150, tl: .62, box: [-20, -150, 160, 152], lu: 130 }, { c: 'atk4', at: 4, r: 160, tl: .85, box: [-10, -160, 164, 162], lu: 170, hv: 1, dm: 1.4, quake: 1 }, { c: 'cast', at: 2, r: 520, min: 60, tl: .75, pj: (g, m) => rainS(m.ph ? 14 : 8, 'ice')(g, m), rec: 1.3, w: .8 }] });
G_('sol', { n: 'Солдат', ti: 'сдал пост последним', el: 'steel', spd: 112, h: 86, w: 28, stand: 60, hp: 10, po: 120, p2: 'Полк! Держать строй!', a: [{ c: 'atk', at: 2, r: 104, tl: .42, box: [-4, -106, 104, 108], lu: 210 }, { c: 'atk2', at: 1, r: 104, tl: .32, box: [-4, -110, 104, 110], lu: 180 }, { c: 'atk4', at: 3, r: 140, tl: .7, box: [-20, -130, 134, 134], lu: 230, hv: 1, dm: 1.5, pj: (g, m) => m.ph && row(4, .1, 'steel')(g, m) }, { c: 'dash', at: 1, r: 480, min: 150, tl: .6, box: [-20, -96, 100, 92], lu: 940, tt: .3, dm: 1.3, hv: 1, w: 1.3, rec: .8 }, { c: 'cast', at: 2, r: 520, tl: .8, hp: .5, pj: (g, m) => { for (let i = 0; i < 3; i++) later(g, m, i * .4, () => { const d = i % 2 ? 1 : -1, y = fy(g.hero.x, g.hero.y); new Shot(g, { x: g.hero.x - d * 330, y: y - 40, vx: d * 400, vy: 0, own: 'm', dm: m.atk * .8, at: 'fx_steel', clip: 'wave', r: 24, life: 1.7, col: 0xc0e0ff, gs: 1.6, ghost: 1 }); }); }, rec: 1.2, w: .8 }] });
G_('thi', { n: 'Вор', ti: 'украл и вернул', el: 'dark', spd: 156, stand: 52, hp: 7.5, po: 70, p2: 'А теперь глаза проверь.', a: [{ c: 'atk', at: 2, r: 88, tl: .32, box: [0, -98, 90, 100], lu: 200 }, { c: 'atk2', at: 1, r: 92, tl: .24, box: [0, -100, 92, 100], lu: 190 }, { c: 'atk3', at: 2, r: 260, min: 60, tl: .44, box: [0, -112, 100, 114], lu: 620, dm: 1.2 }, { c: 'dash', at: 1, r: 520, min: 140, tl: .26, pj: blink, w: 1.5, rec: .10 }, { c: 'palm', at: 2, r: 420, min: 90, tl: .4, pj: (g, m) => { for (const a of m.ph ? [-.3, -.15, 0, .15, .3] : [-.16, 0, .16]) new Shot(g, { x: m.x + m.dir * 24, y: m.y - 50, vx: m.dir * 380 * Math.cos(a), vy: 380 * Math.sin(a), own: 'm', dm: m.atk * .7, at: 'fx_dark', clip: 'orb', r: 8, life: 1.3, col: 0xa080ff, gs: .6 }); }, w: .9 }] });
G_('poe', { n: 'Поэт', ti: 'писал клинкам', el: 'ice', spd: 136, stand: 64, p2: 'Строфа вторая. Быстрее.', a: [{ c: 'atk', at: 2, r: 106, tl: .36, box: [-4, -106, 106, 108], lu: 210 }, { c: 'atk2', at: 1, r: 106, tl: .26, box: [-4, -110, 106, 110], lu: 180 }, { c: 'atk3', at: 2, r: 280, min: 70, tl: .44, box: [0, -88, 132, 48], lu: 700, dm: 1.2 }, { c: 'cast', at: 2, r: 600, tl: .6, pj: (g, m) => swords(m.ph ? 7 : 4, 'ice', 360)(g, m), rec: 1.1, w: 1.1 }, { c: 'palm', at: 2, r: 480, min: 90, tl: .48, pj: waveS('ice', 370, .9), w: .9 }] });
B('ron', { n: 'Мечник без имени', ti: 'до первой крови', el: 'jade', spd: 140, h: 82, w: 24, stand: 66, hp: 9.5, atk: 1.05, po: 90, p2: 'Вот теперь интересно.', a: [{ c: 'atk', at: 2, r: 104, tl: .38, box: [-4, -104, 106, 106], lu: 210 }, { c: 'atk2', at: 1, r: 104, tl: .27, box: [-4, -110, 106, 110], lu: 180 }, { c: 'atk3', at: 2, r: 280, min: 70, tl: .46, box: [0, -88, 130, 46], lu: 720, dm: 1.2 }, { c: 'atk4', at: 3, r: 140, tl: .68, box: [-20, -124, 130, 128], lu: 220, hv: 1, dm: 1.4 }, { c: 'dash', at: 1, r: 460, min: 170, tl: .30, pj: blink, rec: .14, w: .7 }, { c: 'cast', at: 2, r: 520, min: 120, tl: .64, hp: .8, pj: waveS('jade', 380, .9), rec: .9 }] });
G_('but', { n: 'Мясник', ti: 'добрейший человек', el: 'flame', sc: 1.1, spd: 82, h: 92, w: 32, stand: 80, hp: 10, atk: 1.2, po: 130, p2: 'Во! Аппетит появился!', a: [{ c: 'atk', at: 3, r: 140, tl: .85, box: [0, -140, 142, 144], lu: 140, hv: 1, dm: 1.4, quake: 1, rec: .8, pj: (g, m) => m.ph && row(3, .12, 'flame')(g, m) }, { c: 'atk2', at: 3, r: 130, tl: .66, box: [-20, -150, 142, 152], lu: 130, rec: .6 }, { c: 'atk3', at: 2, r: 116, tl: .66, box: [-120, -100, 240, 102], tt: .3, dm: 1.1, rec: .8, w: .8 }, { c: 'leap', at: 1, r: 400, min: 140, tl: .55, jump: 600, dm: 1.4, w: 1.2 }] });

// ══ ЗАСЛУГИ ══ k — ключ, n — что сделать, g — рубежи, v — сколько уже; награда растёт с рубежом
const cnt = (o, f = Boolean) => Object.values(o || {}).filter(f).length;
export const MER = [
  { k: 'kills', n: 'Победи врагов', g: [50, 300, 1000, 5000, 20000], v: S => S.kills },
  { k: 'sec', n: 'Найди тайники', g: [3, 10, 20, 34], v: S => cnt(S.secrets) },
  { k: 'w', n: 'Собери разные клинки', g: [5, 12, 24, 40], v: S => cnt(S.w) },
  { k: 'tome', n: 'Постигни трактаты', g: [3, 8, 14, 20, 23], v: S => cnt(S.tomes, t => t.l > 0) },
  { k: 'elix', n: 'Усвой эликсиры', g: [2, 5, 9, 12, 14], v: S => cnt(S.elix, q => q > 0) },
  { k: 'boss', n: 'Одолей разных владык', g: [1, 3, 6], v: S => ['ba', 'rain', 'abbot', 'actor', 'general', 'yin'].filter(b => S.boss[b]).length },
  { k: 'lord', n: 'Победи владык всего раз', g: [10, 50, 200], v: S => ['ba', 'rain', 'abbot', 'actor', 'general', 'yin'].reduce((a, b) => a + (S.boss[b] || 0), 0) },
  { k: 'god', n: 'Закрой дверь под холмом', g: [1, 5, 20], v: S => S.boss.god || 0 },
  { k: 'rare', n: 'Одолей именных врагов', g: [1, 7, 30, 100], v: S => S.rare || 0 },
  { k: 'lvl', n: 'Достигни уровня', g: [10, 25, 45, 70, 90], v: S => S.lvl },
  { k: 'forge', n: 'Закали один клинок до уровня', g: [10, 25, 50, 90], v: S => Math.max(...Object.values(S.w).map(w => w.l)) },
  { k: 'wake', n: 'Пробуди один клинок, звёзд', g: [1, 3, 5], v: S => Math.max(...Object.values(S.w).map(w => w.s || 0)) },
  { k: 'calls', n: 'Позови клинки у Камня', g: [10, 50, 200, 500], v: S => S.calls },
  { k: 'names', n: 'Узнай истинные имена клинков', g: [1, 5, 15, 42], v: S => cnt(S.w, o => o.v >= 4) },
  { k: 'echo', n: 'Дойди в Эхе Бездны до круга', g: [5, 15, 30, 60, 100], v: S => S.echo || 0 },
  { k: 'past', n: 'Вспомни прошлых сторожей', g: [1, 3, 6], v: S => cnt(S.past) },
  { k: 'shr', n: 'Найди каменные мечи', g: [4, 9, 17, 21], v: S => cnt(S.shr) },
  { k: 'chest', n: 'Открой сундуки', g: [3, 8, 13, 18], v: S => cnt(S.chests) },
  { k: 'lung', n: 'Склони голову Старого Дракона', g: [1, 5, 20], v: S => S.boss.lung || 0 },
  { k: 'fnd', n: 'Подними вещи девятерых и мелочи', g: [3, 12, 25, 45, 68], v: S => cnt(S.fnd) },
  { k: 'rid', n: 'Разгадай загадки', g: [1, 3, 6, 9, 10], v: S => cnt(S.rid) },
  { k: 'skins', n: 'Собери облики', g: [2, 5, 9, 15, 27], v: S => cnt(S.skins) },
  { k: 'pets', n: 'Приручи спутников', g: [1, 3, 5], v: S => cnt(S.pets) },
  { k: 'charm', n: 'Найди легендарные талисманы', g: [1, 5, 20], v: S => S.cf || 0 },
  { k: 'stars', n: 'Поймай упавшие звёзды', g: [1, 5, 20], v: S => S.stars || 0 },
  { k: 'roots', n: 'Собери кровавый корень', g: [6, 18, 36], v: S => S.roots }];
export const MERT = [10, 20, 30, 50, 80];
/** именные враги: по одному на землю, приходят снова через четверть часа */
export const RARE = { hwan: 'Жадный Хван', shade: 'Тётушка Тень', loud: 'Брат Громкий', fan: 'Красный Веер', lian: 'Безрукий Лян', first: 'Первый Латник', falls: 'Тот, кто падает', cap: 'Капитан без корабля', roll: 'Первая Отливка' };
