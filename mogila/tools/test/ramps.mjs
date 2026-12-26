globalThis.VU = x => x; globalThis.document = { querySelector: () => null, createElement: () => ({ getContext: () => ({}) }), addEventListener() { } }; globalThis.window = globalThis; globalThis.localStorage = { getItem: () => null, setItem() { } };
import fs from 'fs';
const R = fs.readFileSync(new URL('../../js/', import.meta.url).pathname + 'ramps.js', 'utf8'); const m = {}; for (const q of R.matchAll(/(\w+): ?\[/g)) m[q[1]] = 1;
const W = fs.readFileSync(new URL('../../js/', import.meta.url).pathname + 'wear.js', 'utf8'); const i = W.indexOf('export const SKINS'), j = W.indexOf('\n};', i) > 0 ? W.indexOf('\n};', i) : W.indexOf('};', i); const blk = W.slice(i, j + 3);
for (const q of blk.matchAll(/^\s*(\w+): ?\{[^\n]*?ch: ?\{([^}]*)\}/gm)) { for (const c of q[2].matchAll(/(\w+): ?'(\w+)'/g)) if (!m[c[2]]) console.log('нет палитры', q[1], c[1], c[2]); }
console.log(Object.keys(m).length, 'палитр;', [...blk.matchAll(/ch: ?\{/g)].length, 'обликов');
