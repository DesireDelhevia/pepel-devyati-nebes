// Процедурные модели: люди, звери, духи, големы, пауки и змей-имуги.
import { THREE, toon } from './gfx.js';

const E = new THREE.Euler(), Q = new THREE.Quaternion(), M = new THREE.Matrix4(), P0 = new THREE.Vector3(), S0 = new THREE.Vector3(), c1 = new THREE.Color(), c2 = new THREE.Color();
// кусок геометрии с цветом. o: p позиция, r поворот, s масштаб, c2 цвет снизу, fx: >0 свечение, <0 перламутр
export function part(geo, col, o = {}) {
  let g = geo.index ? geo.toNonIndexed() : geo.clone(); for (const k of Object.keys(g.attributes)) if (k !== 'position' && k !== 'normal') g.deleteAttribute(k);
  const s = o.s ?? 1; M.compose(P0.set(...(o.p ?? [0, 0, 0])), Q.setFromEuler(E.set(...(o.r ?? [0, 0, 0]))), Array.isArray(s) ? S0.set(...s) : S0.setScalar(s));
  if (o.c2) g.computeBoundingBox(); const bb = g.boundingBox, n = g.attributes.position.count, col3 = new Float32Array(n * 3), fx = new Float32Array(n).fill(o.fx ?? 0);
  c1.set(col); if (o.c2) c2.set(o.c2);
  for (let i = 0; i < n; i++) { let r = c1.r, gg = c1.g, b = c1.b; if (o.c2) { const t = (g.attributes.position.getY(i) - bb.min.y) / (bb.max.y - bb.min.y || 1); r = c2.r + (r - c2.r) * t; gg = c2.g + (gg - c2.g) * t; b = c2.b + (b - c2.b) * t; } col3[i * 3] = r; col3[i * 3 + 1] = gg; col3[i * 3 + 2] = b; }
  g.applyMatrix4(M); if (o.flat) g.computeVertexNormals();
  g.setAttribute('color', new THREE.BufferAttribute(col3, 3)); g.setAttribute('fx', new THREE.BufferAttribute(fx, 1)); return g;
}
export function merge(list) {
  let n = 0; for (const g of list) n += g.attributes.position.count; const out = new THREE.BufferGeometry();
  for (const [k, sz] of [['position', 3], ['normal', 3], ['color', 3], ['fx', 1]]) { const a = new Float32Array(n * sz); let o = 0; for (const g of list) { a.set(g.attributes[k].array, o); o += g.attributes[k].array.length; } out.setAttribute(k, new THREE.BufferAttribute(a, sz)); }
  return out;
}
const box = (x, y, z) => new THREE.BoxGeometry(x, y, z), cap = (r, l) => new THREE.CapsuleGeometry(r, l, 3, 9), sph = (r, a = 14, b = 10) => new THREE.SphereGeometry(r, a, b), cone = (r, h, n = 8) => new THREE.ConeGeometry(r, h, n), cyl = (a, b, h, n = 12, o = false, ts = 0, tl = Math.PI * 2) => new THREE.CylinderGeometry(a, b, h, n, 1, o, ts, tl), ico = (r, d = 0) => new THREE.IcosahedronGeometry(r, d), tor = (r, t, a = Math.PI * 2, n = 18) => new THREE.TorusGeometry(r, t, 6, n, a);
const lathe = (pts, n = 14) => new THREE.LatheGeometry(pts.map(p => new THREE.Vector2(p[0], p[1])), n);

function blade(len, w, curve = 0, th = .03) { // клинок вдоль +Y
  const g = new THREE.BufferGeometry(), seg = 8, v = []; const P = i => { const t = i / seg, x = curve * t * t, ww = w * (t > .82 ? (1 - t) / .18 : 1); return [x, t * len, ww]; };
  for (let i = 0; i < seg; i++) { const [x, y, a] = P(i), [X, Y, A] = P(i + 1); for (const z of [1, -1]) { const q = [[x - a / 2, y, 0], [x, y, z * th], [x + a / 2, y, 0]], q2 = [[X - A / 2, Y, 0], [X, Y, z * th * (A / w)], [X + A / 2, Y, 0]]; for (let k = 0; k < 2; k++) { const f = z > 0 ? [q[k], q[k + 1], q2[k + 1], q[k], q2[k + 1], q2[k]] : [q[k], q2[k + 1], q[k + 1], q[k], q2[k], q2[k + 1]]; for (const p of f) v.push(...p); } } }
  g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.computeVertexNormals(); return g;
}
const WEAPON = {
  cleaver: () => [part(cyl(.025, .025, .3), '#4a3429', { p: [0, .02, 0] }), part(blade(.75, .17, .06), '#8f8a88', { p: [0, .16, 0], c2: '#5c5554' })],
  sabre: () => [part(cyl(.025, .03, .28), '#3a2723'), part(cyl(.07, .07, .025), '#c9a65a', { p: [0, .14, 0] }), part(blade(1.05, .085, .16), '#e6e2dc', { p: [0, .15, 0], c2: '#a59a95' })],
  sword: () => [part(cyl(.025, .03, .3), '#3a2723'), part(box(.2, .04, .06), '#c9a65a', { p: [0, .15, 0] }), part(blade(1.1, .09), '#ece8e4', { p: [0, .16, 0], c2: '#a9a2a0' })],
  // меч героя: язык колокола — длинный тёмный клинок с тяжёлым навершием и перламутровой кромкой
  tongue: t => [part(cyl(.028, .032, .36), '#2a1a1c'), part(sph(.075, 10, 8), '#c9713a', { p: [0, -.22, 0] }), part(tor(.1, .022), '#d9a05a', { p: [0, .19, 0], r: [Math.PI / 2, 0, 0] }), part(blade(1.35 + t * .02, .15, .05, .035), '#3a3036', { p: [0, .2, 0], c2: '#5a4a52' }), part(blade(1.38 + t * .02, .05, .05, .045), '#ffffff', { p: [.07, .19, 0], fx: -1 })],
  starblade: () => [part(cyl(.025, .03, .34), '#2a1a22'), part(cone(.12, .2, 5), '#ffd3ea', { p: [0, .2, 0], r: [Math.PI, 0, 0], fx: -1 }), part(blade(1.45, .16, -.1, .04), '#ffffff', { p: [0, .22, 0], fx: -1 })],
  spear: () => [part(cyl(.022, .022, 2.1), '#5a3a2c', { p: [0, .3, 0] }), part(blade(.42, .1), '#dfe3e6', { p: [0, 1.32, 0], c2: '#9aa3ab' }), part(cone(.07, .2, 6), '#d2452f', { p: [0, 1.28, 0] })],
  glaive: () => [part(cyl(.028, .028, 2.1), '#2c3a50', { p: [0, .3, 0] }), part(blade(.85, .22, .22, .04), '#f3f7f9', { p: [0, 1.3, 0], c2: '#8fb4cc' }), part(tor(.07, .025), '#dfe9f0', { p: [0, 1.28, 0], r: [Math.PI / 2, 0, 0] })],
  staff: () => [part(cyl(.022, .026, 1.75), '#6a4a34', { p: [0, .3, 0] }), part(tor(.14, .022), '#d9a94f', { p: [0, 1.28, 0] }), part(ico(.07), '#bff6ff', { p: [0, 1.28, 0], fx: 1 })],
  bow: () => [part(tor(.62, .025, Math.PI * .95, 20), '#5a3a2a', { r: [0, 0, -Math.PI * .475], p: [-.35, 0, 0] }), part(cyl(.006, .006, 1.2, 4), '#efe6d8', { p: [-.3, 0, 0] })],
  fan: () => [...Array(7)].map((_, i) => part(box(.075, .46, .012), i % 2 ? '#f3e2c8' : '#d2452f', { p: [Math.sin((i - 3) * .26) * .27, Math.cos((i - 3) * .26) * .27, 0], r: [0, 0, -(i - 3) * .26] })),
  hammer: () => [part(cyl(.03, .03, 1), '#5a3c2c', { p: [0, .3, 0] }), part(cyl(.17, .17, .42, 8), '#7d7672', { p: [0, .8, 0], r: [0, 0, Math.PI / 2], c2: '#4f4846', flat: 1 }), part(tor(.175, .02), '#c9a65a', { p: [.18, .8, 0], r: [0, Math.PI / 2, 0] }), part(tor(.175, .02), '#c9a65a', { p: [-.18, .8, 0], r: [0, Math.PI / 2, 0] })],
  bellhammer: () => [part(cyl(.035, .035, 1.2), '#4a3028', { p: [0, .35, 0] }), part(lathe([[.0, .42], [.1, .4], [.2, .3], [.24, 0], [.3, -.16]], 16), '#8a6a4a', { p: [0, .98, 0], c2: '#4a3a34' }), part(tor(.29, .03), '#c9713a', { p: [0, .84, 0], r: [Math.PI / 2, 0, 0] })],
  dual: () => WEAPON.sabre().map(g => g.scale(.75, .75, .75)),
  claws: () => [-1, 0, 1].map(i => part(blade(.55, .06, .12), '#ffe0b0', { p: [i * .07, .04, 0], fx: .15 })),
  none: () => [],
};

function faceParts(L) {
  const skin = L.skin, f = [part(sph(.215, 16, 12), skin, { s: [.92, 1.06, .95] })], ec = L.eyes ?? '#1d1416', gl = L.eyes ? .55 : 0;
  if (L.mask) f.push(part(sph(.222, 14, 10), L.mask, { s: [.88, 1.0, .9], p: [0, -.01, .035], fx: L.nacre ? -1 : 0 }));
  for (const s of [-1, 1]) { f.push(part(box(.058, L.eyes ? .026 : .05, .02), ec, { p: [s * .078, .005, .196], r: [0, s * .3, L.mask ? s * -.25 : s * .08], fx: gl })); if (!L.mask) f.push(part(box(.075, .016, .02), L.hair, { p: [s * .08, .062, .195], r: [0, s * .3, s * (L.female ? .05 : .2)] })); }
  if (L.female && !L.mask) f.push(part(box(.045, .014, .01), '#b8443c', { p: [0, -.095, .197] }));
  return f;
}
function hairParts(L) {
  const h = L.hair, a = [], st = L.style ?? 'long', dark = '#' + c1.set(h).multiplyScalar(.55).getHexString();
  if (st !== 'bald' && st !== 'hood') {
    a.push(part(sph(.243, 16, 10), h, { s: [.95, 1.05, 1], p: [0, .03, -.03], r: [-.42, 0, 0], c2: dark }));
    a.pop(); a.push(part(new THREE.SphereGeometry(.246, 16, 10, 0, Math.PI * 2, 0, 1.62), h, { s: [.96, 1.06, 1], p: [0, .02, -.02], r: [-.5, 0, 0], c2: dark }));
    if (st !== 'helm') for (let i = -2; i <= 2; i++) a.push(part(cone(.052, .2, 5), h, { p: [i * .072, .115 - Math.abs(i) * .012, .19 - Math.abs(i) * .03], r: [Math.PI + .28, 0, i * .16] }));
    for (const s of [-1, 1]) a.push(part(cone(.05, .36, 5), h, { p: [s * .2, -.06, .08], r: [Math.PI, 0, s * -.06], c2: dark }));
  }
  if (st === 'topknot') a.push(part(sph(.09, 10, 8), h, { p: [0, .29, -.03] }), part(tor(.06, .02), L.trim, { p: [0, .235, -.03], r: [Math.PI / 2, 0, 0] }));
  if (st === 'spiky') for (let i = 0; i < 9; i++) { const t = i / 9 * 6.28; a.push(part(cone(.075, .3, 5), h, { p: [Math.sin(t) * .15, .2 + Math.cos(t * 2) * .02, Math.cos(t) * .13 - .06], r: [Math.cos(t) * .8 - .5, 0, -Math.sin(t) * .8] })); }
  if (st === 'crown') { a.push(part(sph(.1, 10, 8), h, { p: [-.1, .25, -.06] }), part(sph(.1, 10, 8), h, { p: [.1, .25, -.06] }), part(sph(.12, 10, 8), h, { p: [0, .31, -.08] })); for (const s of [-1, 1]) a.push(part(cone(.018, .3, 4), L.trim, { p: [s * .2, .32, -.05], r: [0, 0, s * -1.1], fx: .15 }), part(sph(.032, 6, 5), '#d2452f', { p: [s * .3, .37, -.05] })); }
  if (st === 'helm') a.push(part(new THREE.SphereGeometry(.262, 14, 8, 0, 6.3, 0, 1.5), L.helm, { p: [0, .03, -.01] }), part(cyl(.26, .33, .1, 14, true), L.helm, { p: [0, .02, -.03], c2: '#2a2a30' }), part(cone(.03, .24, 6), L.trim, { p: [0, .37, 0] }), part(cone(.07, .16, 6), '#d2452f', { p: [0, .46, 0], r: [Math.PI, 0, 0] }), part(box(.05, .12, .03), L.trim, { p: [0, .14, .25] }));
  if (st === 'hood') a.push(part(new THREE.SphereGeometry(.285, 14, 10, 0, 6.3, 0, 2), L.hood, { p: [0, .01, -.05], r: [-.55, 0, 0] }), part(cone(.17, .34, 8), L.hood, { p: [0, .16, -.24], r: [-1.1, 0, 0] }));
  if (L.hat === 'straw') a.push(part(cone(.46, .22, 18), '#c9a868', { p: [0, .22, 0], c2: '#8f7244' }));
  if (L.hat === 'gat') a.push(part(cyl(.44, .44, .018, 22), '#1f1a1c', { p: [0, .2, 0] }), part(cyl(.14, .17, .24, 14), '#1f1a1c', { p: [0, .31, 0] }));
  if (L.hat === 'abbot') a.push(part(cone(.24, .5, 6), L.robe2, { p: [0, .38, -.02], c2: L.trim, flat: 1 }), part(sph(.05, 8, 6), '#bff6ff', { p: [0, .66, -.02], fx: 1 }));
  if (L.band) a.push(part(tor(.222, .022), L.band, { p: [0, .08, -.005], r: [Math.PI / 2 - .12, 0, 0] }), part(box(.05, .3, .012), L.band, { p: [.05, -.04, -.26], r: [.35, 0, .15] }));
  if (L.beard) a.push(part(cone(.11, .34, 7), L.hair, { p: [0, -.24, .12], r: [Math.PI - .1, 0, 0] }));
  if (L.horns) for (const s of [-1, 1]) { a.push(part(cone(.05, .3, 6), L.horns, { p: [s * .17, .24, .04], r: [-.1, 0, s * -.7], fx: L.nacre ? -1 : .05 }), part(cone(.035, .24, 6), L.horns, { p: [s * .29, .42, .02], r: [-.2, 0, s * -.12], fx: L.nacre ? -1 : .05 })); }
  // кристалл звезды у виска героя: растёт с пределом
  if (L.shard) for (let i = 0; i < 1 + Math.min(5, L.shard); i++) a.push(part(cone(.028 + .004 * L.shard, .16 + L.shard * .035 - i * .02, 5), '#ffffff', { p: [.19 - i * .012, .12 + i * .045, .06 - i * .06], r: [-.2 - i * .3, 0, -1.05 + i * .13], fx: -1 }));
  return a;
}

export function humanoid(L) {
  const mat = toon(), g = new THREE.Group(), body = new THREE.Group(); g.add(body);
  const mk = (parts, parent, x = 0, y = 0, z = 0) => { const o = new THREE.Group(); o.position.set(x, y, z); if (parts.length) { const m = new THREE.Mesh(merge(parts), mat); m.castShadow = true; m.receiveShadow = true; o.add(m); } parent.add(o); return o; };
  const f = L.female, W = f ? .9 : 1, r2 = L.robe2, T = L.trim;
  const leg = s => [part(cap(.085, .5), L.pants, { p: [0, -.36, 0] }), part(cyl(.1, .085, .3, 9), r2, { p: [0, -.58, 0] }), part(box(.13, .1, .27), '#241b1c', { p: [0, -.78, .05] })];
  const legL = mk(leg(-1), g, -.11, .83, 0), legR = mk(leg(1), g, .11, .83, 0);
  body.position.y = .83;
  const tp = [part(lathe([[.165 * W, 0], [.185 * W, .1], [.235 * W, .34], [.25 * W, .48], [.17, .58], [.075, .63], [.07, .7]]), L.robe, { s: [1, 1, .74] }),
    part(cyl(.195 * W, .2 * W, .13, 14), T, { p: [0, .07, 0], s: [1, 1, .8] }), part(box(.035, .48, .03), T, { p: [-.075, .38, .165], r: [-.12, 0, .3] }), part(box(.035, .48, .03), T, { p: [.075, .38, .16], r: [-.12, 0, -.3] }), part(cyl(.062, .07, .12, 9), L.skin, { p: [0, .68, 0] })];
  if (L.armor) tp.push(part(lathe([[.2, .12], [.25, .3], [.27, .46], [.2, .55]]), L.armor, { s: [1.02, 1, .8], c2: r2 }), ...[-1, 1].flatMap(s => [0, 1, 2].map(i => part(box(.2 - i * .02, .09, .22), L.armor, { p: [s * (.28 + i * .035), .55 - i * .085, 0], r: [0, 0, s * -.45] }))));
  if (L.beads) for (let i = 0; i < 12; i++) tp.push(part(sph(.032, 7, 5), '#6a2a1c', { p: [Math.sin(i / 12 * 6.28) * .17, .5 - Math.cos(i / 12 * 6.28) * -.1, .02 + Math.cos(i / 12 * 6.28) * .17] }));
  if (L.pauldron) tp.push(part(new THREE.SphereGeometry(.17, 12, 7, 0, 6.3, 0, 1.5), '#3a3036', { p: [-.29, .5, 0], r: [0, 0, .55] }), part(tor(.165, .018), '#ffffff', { p: [-.29, .5, 0], r: [Math.PI / 2, .55, 0], fx: -1 }), part(lathe([[0, .1], [.03, .095], [.045, .05], [.05, 0], [.065, -.03]], 10), '#d9a05a', { p: [.17, -.06, .13], s: 1.25 }));
  const torso = mk(tp, body);
  const flap = (st, len, ln, bot = .4) => { const h = .66 * (L.skirt ?? 1); return [part(new THREE.CylinderGeometry(.185 * W, bot, h, 12, 1, true, st, len), L.robe, { p: [0, -h / 2, 0], c2: r2, s: [1, 1, .82] }), part(new THREE.CylinderGeometry(bot * .985, bot * 1.012, .05, 12, 1, true, st, len), T, { p: [0, -h, 0], s: [1, 1, .82] })]; };
  const skF = mk(flap(-1.25, 2.5), body, 0, .06, 0), skB = mk(flap(1.35, 3.6, 1, .44), body, 0, .06, 0);
  const sleeve = s => [part(cap(.085, .2), L.robe, { p: [0, -.12, 0] }), part(cyl(.08, L.wide ?? (f || L.weapon === 'staff' ? .19 : .125), .3, 10, true), L.robe, { p: [0, -.34, .02], c2: r2 }), part(cyl((L.wide ?? (f || L.weapon === 'staff' ? .19 : .125)), (L.wide ?? (f || L.weapon === 'staff' ? .195 : .13)), .035, 10, true), T, { p: [0, -.49, .02] }), part(sph(.062, 8, 6), L.skin, { p: [0, -.54, .02] })];
  const armL = mk(sleeve(-1), torso, -.27 * W, .52, 0), armR = mk(sleeve(1), torso, .27 * W, .52, 0);
  const wg = L.weapon && L.weapon !== 'none' ? WEAPON[L.weapon](L.shard ?? 0) : []; const wpn = mk(wg, armR, 0, -.55, .03);
  let wpnL = null; if (L.weapon === 'dual' || L.weapon === 'claws') wpnL = mk(WEAPON[L.weapon](), armL, 0, -.55, .03);
  const head = mk([...faceParts(L), ...hairParts(L)], torso, 0, .87, .01);
  // хвост волос и плащ — цепочки, которые отстают при беге
  const chain = []; const link = (parent, parts, y, z, w) => { const o = mk(parts, parent, 0, y, z); o.userData.w = w; chain.push(o); return o; };
  if (L.style === 'long' || L.style === 'pony' || L.style === 'crown') { const pony = L.style === 'pony', dk = '#' + c1.set(L.hair).multiplyScalar(.6).getHexString(); if (pony) head.add(new THREE.Object3D());
    const a = link(head, [part(new THREE.SphereGeometry(.2, 10, 6), L.hair, { s: pony ? [.45, .9, .45] : [1.05, 1.1, .5], p: [0, -.14, 0] })], pony ? .16 : .02, pony ? -.24 : -.16, .55), b = link(a, [part(cone(pony ? .1 : .21, .52, 8), L.hair, { p: [0, -.22, 0], r: [Math.PI, 0, 0], s: [1, 1, .5], c2: L.hair })], -.2, 0, .8); link(b, [part(cone(pony ? .07 : .13, .42, 7), dk, { p: [0, -.18, 0], r: [Math.PI, 0, 0], s: [1, 1, .5] })], -.3, 0, 1); }
  if (L.cape) { const cg = (w1, w2, h, cA, cB, tr) => { const g0 = new THREE.CylinderGeometry(w1, w2, h, 10, 1, true, Math.PI * .66, Math.PI * .68); return [part(g0, cA, { p: [0, -h / 2, .12], c2: cB }), ...(tr ? [part(new THREE.CylinderGeometry(w2, w2 * 1.02, .045, 10, 1, true, Math.PI * .66, Math.PI * .68), T, { p: [0, -h, .12], fx: L.nacre ? -1 : 0 })] : [])]; };
    const dk = '#' + c1.set(L.cape).multiplyScalar(.6).getHexString(), a = link(torso, cg(.28, .38, .5, L.cape, L.cape), .56, -.06, .35), b = link(a, cg(.38, .46, .45, L.cape, dk), -.5, 0, .3); link(b, cg(.46, .52, .4, dk, dk, 1), -.45, 0, .3); }
  const sc = L.scale ?? 1; g.scale.setScalar(sc);
  const A = { phase: Math.random() * 6, sm: {}, sp: 0, hit: 0, dead: 0 };
  const long = ['spear', 'staff', 'glaive', 'hammer', 'bellhammer'].includes(L.weapon);
  const poses = { ty: 0, tx: 0, tz: 0, rx: 0, rz: 0, ry: 0, lx: 0, lz: 0, wx: 0, wz: 0, hop: 0, spin: 0 };
  const m = { g, mat, height: 2.15 * sc, kind: 'human', head, torso, wpn, armR, L, A,
    setSpeed: v => { A.sp = v; }, play(name, dur) { A.act = name; A.at = 0; A.ad = dur; },
    update(dt, t) {
      A.phase += dt * (4 + A.sp * 7.5); const run = Math.min(1, A.sp), s = Math.sin(A.phase), c = Math.cos(A.phase), br = Math.sin(t * 2.1 + A.phase * .01);
      const p = { ...poses };
      p.rx = -.12 + br * .03; p.lx = -.08 - br * .03; p.rz = .16; p.lz = -.16; p.wx = long ? Math.PI * .94 : 2.05; if (long) { p.rx = -.75; p.rz = .1; p.wx = .85; } if (L.weapon === 'bow') { p.wx = 1.5; }
      if (run > .05) { p.tx = .24 * run; p.lx = s * .85 * run; p.rx = long ? -.75 : -s * .55 * run + .25 * run; p.rz = .28; p.lz = -.24; p.ty = s * .12 * run; if (!long) p.wx = 2.35; }
      p.tx += L.hunch ?? 0;
      let K = 22;
      if (A.act) { A.at += dt; const k = Math.min(1, A.at / A.ad), sw = k < .28 ? k / .28 : 1, go = k < .28 ? 0 : Math.min(1, (k - .28) / .3), e = 1 - Math.pow(1 - go, 3); K = 34;
        switch (A.act) {
          case 'a1': p.ty = .95 * sw - 2.0 * e; p.rx = -1.5; p.rz = .5 * (1 - e); p.wx = Math.PI; p.lx = .5; p.lz = -.5; p.tx = .15; break;
          case 'a2': p.ty = -1.05 * sw + 2.0 * e; p.rx = -1.45; p.rz = -.6 + e * .9; p.wx = Math.PI; p.lx = .3; p.lz = -.7; p.tx = .12; break;
          case 'a3': p.rx = -2.9 * sw + 2.35 * e; p.wx = Math.PI - .5 * (1 - e); p.tx = -.25 * sw + .65 * e; p.lx = p.rx * .8; p.hop = Math.sin(k * Math.PI) * .35; break;
          case 'spin': p.spin = k * Math.PI * 4; p.rx = -1.5; p.rz = .9; p.wx = Math.PI; p.lx = -1.2; p.lz = -1; break;
          case 'cast': p.lx = -2.6 * Math.sin(Math.min(1, k * 2.2) * 1.57); p.rx = -1.2 * sw; p.tx = -.12 + e * .3; p.lz = -.25; p.hop = Math.sin(k * 3.14) * .12; break;
          case 'throw': p.ty = .9 * sw - 1.5 * e; p.rx = -1.9 * sw + .6 * e; p.wx = 2.4; p.lx = -.6; break;
          case 'bow': p.ty = -.9; p.lx = -1.2; p.rx = -1.45; p.rz = .4 - e * .4; p.wx = 1.5; break;
          case 'slam': p.rx = -3.0 * sw + 2.6 * e; p.lx = p.rx; p.wx = Math.PI - .3; p.tx = -.35 * sw + .95 * e; p.hop = k < .28 ? sw * .3 : .3 * (1 - e); break;
          case 'dash': p.tx = .75; p.rx = .9; p.lx = .7; p.rz = .4; p.wx = 2.7; K = 40; break;
          case 'roar': p.tx = -.3; p.rx = -.5; p.lx = -.5; p.rz = 1.1; p.lz = -1.1; break;
          case 'bow_down': p.tx = .9 * Math.sin(k * 3.14); p.rx = .3; p.lx = -.9; break;
        }
        if (k >= 1) A.act = null; }
      A.hit = Math.max(0, A.hit - dt * 5); if (A.hit) { p.tx -= A.hit * .5; p.ty += A.hit * .3; }
      const kk = 1 - Math.exp(-dt * K), S = A.sm; for (const q in p) S[q] = q === 'spin' ? p[q] : (S[q] ?? p[q]) + (p[q] - (S[q] ?? p[q])) * kk;
      torso.rotation.set(S.tx, S.ty, S.tz); body.rotation.y = S.spin; armR.rotation.set(S.rx, S.ry, S.rz); armL.rotation.set(S.lx, 0, S.lz); wpn.rotation.set(S.wx, 0, S.wz); if (wpnL) wpnL.rotation.set(S.wx, 0, 0);
      head.rotation.set(-S.tx * .6, -S.ty * .55, 0);
      body.position.y = .83 + Math.abs(c) * .07 * run + br * .008 + S.hop; legL.rotation.x = -s * .95 * run - (A.act && !run ? .25 : 0); legR.rotation.x = s * .95 * run + (A.act && !run ? .3 : 0); legL.position.y = legR.position.y = .83 + S.hop;
      skF.rotation.x = -Math.abs(s) * .42 * run - .03; skB.rotation.x = Math.abs(s) * .3 * run + .25 * run + (A.act ? .12 : 0);
      for (const o of chain) o.rotation.x = (o.rotation.x || 0) + ((.05 + run * .62 * o.userData.w + Math.sin(t * 2.6 + o.id) * .05 - S.tx * .4 * o.userData.w) - (o.rotation.x || 0)) * Math.min(1, dt * 9);
    } };
  return m;
}

export function beast(L) {
  const mat = toon(), g = new THREE.Group(), mk = (p, par, x, y, z) => { const o = new THREE.Group(); o.position.set(x, y, z); const m = new THREE.Mesh(merge(p), mat); m.castShadow = true; o.add(m); par.add(o); return o; };
  const f = L.fur, f2 = L.fur2; const body = mk([part(cap(.24, .62), f, { r: [Math.PI / 2, 0, 0], s: [1, 1, 1.08], c2: f2 }), part(sph(.29, 12, 9), f, { p: [0, .05, .33] }), ...[...Array(6)].map((_, i) => part(cone(.09, .3, 5), f2, { p: [0, .27 - i * .012, .42 - i * .16], r: [-.75, 0, 0] }))], g, 0, .78, 0);
  const head = mk([part(sph(.2, 12, 9), f, { s: [1, .95, 1.05] }), part(box(.17, .13, .27), f2, { p: [0, -.05, .24] }), part(box(.08, .05, .05), '#1c1416', { p: [0, 0, .385] }), ...[-1, 1].flatMap(s => [part(cone(.075, .22, 5), f, { p: [s * .12, .21, -.03], r: [-.2, 0, s * -.25] }), part(box(.06, .03, .03), L.eyes, { p: [s * .1, .05, .175], fx: 1.1 }), part(cone(.018, .09, 4), '#fff5e6', { p: [s * .06, -.14, .33], r: [Math.PI, 0, 0] })])], body, 0, .2, .62);
  const legs = [[-.16, .3], [.16, .3], [-.16, -.32], [.16, -.32]].map(([x, z]) => mk([part(cap(.065, .3), f, { p: [0, -.22, 0] }), part(cap(.05, .24), f2, { p: [0, -.52, .02] }), part(box(.11, .07, .17), f2, { p: [0, -.7, .05] })], body, x, -.02, z));
  const tail = mk([part(cone(.09, .6, 6), f2, { p: [0, -.02, -.28], r: [-Math.PI / 2, 0, 0], c2: f })], body, 0, .12, -.52);
  g.scale.setScalar(L.scale ?? 1); const A = { phase: Math.random() * 6, sp: 0, hit: 0 };
  return { g, mat, height: 1.5 * (L.scale ?? 1), kind: 'beast', A, setSpeed: v => { A.sp = v; }, play(n, d) { A.act = n; A.at = 0; A.ad = d; }, update(dt, t) {
    A.phase += dt * (3 + A.sp * 11); const r = Math.min(1, A.sp), s = Math.sin(A.phase); legs[0].rotation.x = s * .9 * r; legs[1].rotation.x = Math.sin(A.phase + .5) * .9 * r; legs[2].rotation.x = -s * .9 * r; legs[3].rotation.x = -Math.sin(A.phase + .5) * .9 * r;
    let bx = Math.cos(A.phase) * .1 * r, by = .78 + Math.abs(s) * .08 * r, bz = 0, hx = -.1 + Math.sin(t * 2) * .05; if (A.act) { A.at += dt; const k = Math.min(1, A.at / A.ad); bz = k < .35 ? -k * .7 : Math.sin((k - .35) / .65 * 3.14) * .5; by += Math.sin(k * 3.14) * .3; hx = k < .35 ? -.5 : .35; bx = -.2 + k * .35; if (k >= 1) A.act = null; }
    A.hit = Math.max(0, A.hit - dt * 5); body.rotation.x = bx - A.hit * .3; body.position.set(0, by, bz); head.rotation.x = hx; tail.rotation.set(.35 + Math.sin(t * 3) * .1, Math.sin(t * 5) * .3, 0); } };
}

export function wisp(L) {
  const mat = toon(), g = new THREE.Group(), core = new THREE.Group(); g.add(core); const mk = (p, x, y, z, par = core) => { const o = new THREE.Group(); o.position.set(x, y, z); const m = new THREE.Mesh(merge(p), mat); m.castShadow = true; o.add(m); par.add(o); return o; };
  mk([part(sph(.27, 14, 10), L.mask, { s: [.95, 1.2, .55], p: [0, .07, .13], fx: L.nacre ? -1 : 0 }), ...[-1, 1].flatMap(s => [part(box(.1, .035, .03), '#1c1416', { p: [s * .11, .13, .275], r: [0, s * .3, s * -.3] }), part(box(.018, .16, .02), L.glow, { p: [s * .11, 0, .275], fx: 1 })]), part(sph(.05, 8, 6), '#1c1416', { p: [0, -.12, .27], s: [1, 1.4, .4] }), part(new THREE.SphereGeometry(.34, 14, 8, 0, 6.3, 0, 1.75), L.cloth, { p: [0, .06, -.07], r: [-1.05, 0, 0] })], 0, 0, 0);
  const tails = [...Array(5)].map((_, i) => { const a = (i - 2) * .55; return mk([part(cone(.13, .95, 5), L.cloth, { p: [0, -.42, 0], r: [Math.PI, 0, 0], s: [1, 1, .45], c2: L.cloth2 })], Math.sin(a) * .2, -.08, -Math.cos(a) * .12 - .03); });
  const lan = mk([part(sph(.13, 10, 8), L.glow, { fx: 1.1, s: [1, 1.2, 1] }), part(cyl(.08, .08, .03), '#2a1f20', { p: [0, .16, 0] }), part(cyl(.08, .08, .03), '#2a1f20', { p: [0, -.16, 0] })], .55, -.1, .2);
  const A = { sp: 0, hit: 0, ph: Math.random() * 9 }; g.scale.setScalar(L.scale ?? 1.1);
  return { g, mat, height: 2 * (L.scale ?? 1.1), kind: 'wisp', A, setSpeed: v => { A.sp = v; }, play(n, d) { A.act = n; A.at = 0; A.ad = d; }, update(dt, t) { t += A.ph; core.position.y = 1.35 + Math.sin(t * 1.8) * .13; let k = 0; if (A.act) { A.at += dt; k = Math.min(1, A.at / A.ad); if (k >= 1) A.act = null; } A.hit = Math.max(0, A.hit - dt * 5); core.rotation.x = A.sp * .35 - Math.sin(k * 3.14) * .5 - A.hit * .5; core.scale.setScalar(1 + Math.sin(k * 3.14) * .18); tails.forEach((o, i) => { o.rotation.x = .2 + A.sp * .7 + Math.sin(t * 3 + i) * .16; o.rotation.z = Math.sin(t * 2.3 + i * 1.7) * .16; }); lan.position.set(Math.cos(t * 1.5) * .6, -.05 + Math.sin(t * 2.2) * .12, Math.sin(t * 1.5) * .6); } };
}

export function golem(L) {
  const mat = toon(), g = new THREE.Group(), mk = (p, par, x, y, z) => { const o = new THREE.Group(); o.position.set(x, y, z); const m = new THREE.Mesh(merge(p), mat); m.castShadow = true; m.receiveShadow = true; o.add(m); par.add(o); return o; }, R = L.rock, R2 = L.rock2, n = L.nacre ? -1 : 0;
  const body = mk([part(ico(.52, 1), R, { s: [1.15, 1, .85], flat: 1, c2: '#2c2a30' }), part(ico(.3), R2, { p: [-.45, .38, 0], flat: 1, fx: n }), part(ico(.34), R2, { p: [.48, .35, -.05], flat: 1, fx: n }), part(ico(.16), L.core, { p: [0, .05, .4], fx: 1.2 }), part(cone(.12, .5, 5), R2, { p: [.25, .6, -.25], r: [-.5, 0, -.4], fx: n }), part(cone(.1, .4, 5), R2, { p: [-.2, .6, -.28], r: [-.6, 0, .3], fx: n })], g, 0, 1.25, 0);
  const head = mk([part(ico(.24), R, { flat: 1 }), part(box(.09, .04, .04), L.core, { p: [-.08, .02, .19], fx: 1.3 }), part(box(.09, .04, .04), L.core, { p: [.08, .02, .19], fx: 1.3 })], body, 0, .58, .18);
  const arm = s => mk([part(ico(.2), R, { p: [0, -.2, 0], s: [1, 1.5, 1], flat: 1 }), part(ico(.3), R2, { p: [0, -.72, .05], flat: 1, fx: n * .7 })], body, s * .72, .25, 0), aL = arm(-1), aR = arm(1), leg = s => mk([part(ico(.22), R, { p: [0, -.25, 0], s: [1, 1.3, 1], flat: 1 }), part(ico(.24), R, { p: [0, -.6, .05], s: [1, .7, 1.3], flat: 1 })], g, s * .3, .78, 0), lL = leg(-1), lR = leg(1);
  g.scale.setScalar(L.scale ?? 1); const A = { sp: 0, hit: 0, phase: Math.random() * 6, a: 0 };
  return { g, mat, height: 2.4 * (L.scale ?? 1), kind: 'golem', A, setSpeed: v => { A.sp = v; }, play(nm, d) { A.act = nm; A.at = 0; A.ad = d; }, update(dt, t) { A.phase += dt * (1.5 + A.sp * 5.5); const s = Math.sin(A.phase), r = Math.min(1, A.sp); lL.rotation.x = s * .6 * r; lR.rotation.x = -s * .6 * r; let ax = s * .5 * r, tx = .1; if (A.act) { A.at += dt; const k = Math.min(1, A.at / A.ad); ax = k < .55 ? -2.9 * Math.min(1, k / .4) : -2.9 + 3.3 * Math.min(1, (k - .55) / .12); tx = k < .55 ? -.25 : .45; if (k >= 1) A.act = null; } A.hit = Math.max(0, A.hit - dt * 5); A.a += (ax - A.a) * Math.min(1, dt * 24); aL.rotation.x = A.act ? A.a : -A.a; aR.rotation.x = A.a; body.rotation.x += (tx - body.rotation.x) * Math.min(1, dt * 12); body.rotation.z = s * .07 * r; body.position.y = 1.25 + Math.sin(t * 1.6) * .03 + Math.abs(s) * .06 * r; } };
}

export function spider(L) {
  const mat = toon(), g = new THREE.Group(), mk = (p, par, x, y, z) => { const o = new THREE.Group(); o.position.set(x, y, z); const m = new THREE.Mesh(merge(p), mat); m.castShadow = true; o.add(m); par.add(o); return o; };
  const b = mk([part(sph(.42, 14, 10), L.body, { p: [0, .12, -.5], s: [1, .85, 1.15] }), ...[0, 1, 2].map(i => part(box(.34 - i * .07, .05, .09), L.body2, { p: [0, .47 - i * .03, -.35 - i * .2], r: [-.15 - i * .3, 0, 0] })), part(sph(.25, 12, 8), L.body, { p: [0, 0, .08] }), ...[-1, 1].flatMap(s => [part(sph(.045, 6, 5), L.eyes, { p: [s * .08, .1, .3], fx: 1.2 }), part(sph(.03, 6, 5), L.eyes, { p: [s * .16, .13, .24], fx: 1.2 }), part(cone(.04, .2, 5), L.body2, { p: [s * .08, -.12, .32], r: [Math.PI - .3, 0, 0] })])], g, 0, .62, 0);
  const legs = []; for (const s of [-1, 1]) for (let i = 0; i < 4; i++) { const o = mk([part(cap(.035, .5), L.legs, { p: [s * .25, .18, 0], r: [0, 0, s * -.95] }), part(cone(.04, .85, 5), L.legs, { p: [s * .66, -.05, 0], r: [Math.PI, 0, s * .33], c2: L.body2 })], b, s * .12, 0, .2 - i * .14); o.userData = { s, i, y: s * (.75 - i * .5) }; legs.push(o); }
  const A = { sp: 0, hit: 0, phase: Math.random() * 6 }; g.scale.setScalar(L.scale ?? 1);
  return { g, mat, height: 1.3 * (L.scale ?? 1), kind: 'spider', A, setSpeed: v => { A.sp = v; }, play(n, d) { A.act = n; A.at = 0; A.ad = d; }, update(dt, t) { A.phase += dt * (1 + A.sp * 15); const r = Math.min(1, A.sp + .1); for (const o of legs) { const u = o.userData, ph = A.phase + (u.i + (u.s > 0 ? 1 : 0)) % 2 * 3.14; o.rotation.y = -u.y + Math.sin(ph) * .32 * r; o.rotation.z = Math.max(0, Math.cos(ph)) * .3 * r * u.s; } let z = 0, x = 0; if (A.act) { A.at += dt; const k = Math.min(1, A.at / A.ad); z = k < .4 ? -k * .8 : Math.sin((k - .4) / .6 * 3.14) * .5; x = k < .4 ? -.35 : .2; if (k >= 1) A.act = null; } A.hit = Math.max(0, A.hit - dt * 5); b.position.set(0, .62 + Math.sin(t * 3) * .03, z); b.rotation.x = x - A.hit * .3; } };
}

// Имуги — корейский змей, который ещё не стал драконом. Тело-цепочка тянется за головой.
export function imugi() {
  const mat = toon(), g = new THREE.Group(), segs = []; const mk = p => { const m = new THREE.Mesh(merge(p), mat); m.castShadow = true; g.add(m); return m; };
  const head = mk([part(sph(.95, 16, 12), '#2f6a72', { s: [.9, .8, 1.25], c2: '#d6c79a' }), part(box(1.0, .45, 1.2), '#3b7f86', { p: [0, -.08, 1.05], c2: '#d6c79a' }), part(box(.86, .2, 1.05), '#6a2a2c', { p: [0, -.42, .95] }), ...[-1, 1].flatMap(s => [part(sph(.17, 10, 8), '#fff2b0', { p: [s * .62, .3, .6], fx: 1.4 }), part(cone(.17, 1.7, 7), '#e9e0c8', { p: [s * .45, .95, -.55], r: [-.95, 0, s * -.35] }), part(cone(.1, .8, 6), '#e9e0c8', { p: [s * .78, .75, -.15], r: [-.7, 0, s * -.9] }), part(cone(.035, 2.0, 5), '#ffd98a', { p: [s * .75, -.1, 1.6], r: [1.0, s * .5, s * -1.0], fx: .4 }), ...[0, 1, 2].map(i => part(cone(.06, .28, 5), '#fff8e6', { p: [s * .38, -.36, 1.5 - i * .28], r: [Math.PI, 0, 0] })), part(cone(.3, .9, 5), '#c9573a', { p: [s * .7, .1, -.6], r: [-1.9, 0, s * -.6], s: [1, 1, .35] })])]);
  const Nn = 46, GAP = 3.4; for (let i = 0; i < Nn; i++) { const k = i / Nn, r = .8 * (1 - Math.pow(k, 2.2) * .82) * (i === 0 ? .92 : 1); segs.push(mk([part(sph(r, 12, 9), i % 2 ? '#2f6a72' : '#275a63', { s: [1, .95, 1.05], c2: '#d6c79a' }), part(cone(r * .55, r * (i % 2 ? 1.05 : 1.4), 4), i % 2 ? '#e0793f' : '#c9573a', { p: [0, r * 1.0, -.1], r: [-.75, 0, 0], s: [.28, 1, 1.2] }), ...[-1, 1].map(s => part(cone(r * .22, r * .5, 4), '#7fc2b8', { p: [s * r * .9, .1, 0], r: [-.4, 0, s * -1.5], fx: .25 }))])); }
  const orb = mk([part(ico(.34, 2), '#ffffff', { fx: -1 })]); const trail = []; const A = { sp: 0, hit: 0, ph: 0 }, v = new THREE.Vector3(), w = new THREE.Vector3();
  return { g, mat, height: 4.5, kind: 'imugi', A, segs, head, setSpeed() { }, play(n, d) { A.act = n; A.at = 0; A.ad = d; }, update(dt, t, act) {
    if (!act) return; A.ph += dt; let k = 0; if (A.act) { A.at += dt; k = Math.min(1, A.at / A.ad); if (k >= 1) A.act = null; } A.hit = Math.max(0, A.hit - dt * 5);
    const hy = 3.0 + Math.sin(A.ph * 1.3) * .5 + Math.sin(k * 3.14) * 1.8; v.set(act.x, hy, act.z); g.position.set(0, 0, 0); g.rotation.set(0, 0, 0); head.position.copy(v); head.scale.setScalar(1.35); head.rotation.set(.18 - Math.sin(k * 3.14) * .5 + Math.sin(A.ph * 1.3) * .08, act.yaw, Math.sin(A.ph) * .08);
    if (!trail.length || trail[0].distanceTo(v) > .16) { trail.unshift(v.clone()); if (trail.length > 260) trail.pop(); } while (trail.length < 260) { const l = trail[trail.length - 1]; trail.push(l.clone().add(w.set(-Math.sin(act.yaw) * .16, -.012, -Math.cos(act.yaw) * .16))); }
    for (let i = 0; i < Nn; i++) { const p = trail[Math.min(259, Math.round((i + 1) * GAP))], q = trail[Math.max(0, Math.round(i * GAP))], s = segs[i], dy = Math.sin(A.ph * 2.2 - i * .23) * .55 - i * .048; s.position.set(p.x + Math.cos(act.yaw) * Math.sin(A.ph * 1.7 - i * .22) * .35, Math.max(.35, p.y + dy), p.z); s.rotation.set(0, Math.atan2(q.x - p.x, q.z - p.z), 0); }
    orb.position.set(v.x + Math.sin(A.ph * 1.9) * 1.6, hy + 1.6 + Math.sin(A.ph * 2.4) * .3, v.z + Math.cos(A.ph * 1.9) * 1.6); orb.rotation.y = t; } };
}

export const HERO_LOOK = r => ({ skin: '#e2bfa6', hair: '#ece7e6', robe: '#2f2a35', robe2: '#17131b', trim: '#c84a30', pants: '#1c181f', weapon: 'tongue', style: 'long', eyes: '#7fe8d6', shard: 1 + r, pauldron: 1, cape: r >= 2 ? '#3a303c' : undefined, nacre: r >= 4 ? 1 : 0, scale: 1.06 });
export const build = (kind, look) => ({ human: humanoid, beast, wisp, golem, spider, imugi })[kind](look);
export const bases = { box, cap, sph, cone, cyl, ico, tor, lathe, blade };
