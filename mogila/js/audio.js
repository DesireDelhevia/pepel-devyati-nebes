// Звук: один лист звуков, музыка по землям. iPhone включает звук после первого касания
let ac = null, sg, mg, buf = null, tab = {}, mt = null, cur = null, want = null, vol = { vol: .8, mus: .5 }; const cache = {}; const last = {};
const VAR = { step: 3, swing: 3, hit: 3, hoof: 3, caw: 2 }, SOFT = { caw: 1, flap: 1, purr: 1, meow: 1, squeak: 1, crane: 1, splash: 1 }; const get = u => fetch(VU(u));
export function unlock() {
  if (ac) { if (ac.state !== 'running') ac.resume(); return; } const C = window.AudioContext || window.webkitAudioContext; if (!C) return; setMix(vol.mix); ac = new C(); sg = ac.createGain(); mg = ac.createGain(); const cp = ac.createDynamicsCompressor(); cp.threshold.value = -14; cp.ratio.value = 5; sg.connect(cp); mg.connect(cp); cp.connect(ac.destination); setVol(vol); ac.resume();
  Promise.all([get('s/sfx.json').then(r => r.json()), get('s/sfx.flac').then(r => r.arrayBuffer()).then(b => new Promise((o, x) => ac.decodeAudioData(b, o, x)))]).then(([j, b]) => { tab = j; buf = b; }).catch(e => console.warn('звук', e)); get('s/music.json').then(r => r.json()).then(j => { mt = j; if (base) music(base); });
  document.addEventListener('visibilitychange', () => { if (document.hidden) ac.suspend(); else ac.resume(); });
}
/** своя музыка из другого приложения не обрывается; звук игры тогда слушается переключателя «без звука» */
export function setMix(v) { try { if (navigator.audioSession) navigator.audioSession.type = v ? 'ambient' : 'playback'; } catch { } }
export function setVol(o) { vol = o; if (sg) { sg.gain.value = o.vol; mg.gain.value = o.mus * .75; } }
export function sfx(k, a) {
  if (!ac || !buf || vol.vol <= 0) return; let n = k, r = 1, g = 1; if (k === 'swing') { if (a === 'hv') n = 'heavy'; r = a === 'hv' ? 1.1 : a === 'du' ? 1.25 : a === 'm' ? .82 : 1; if (a === 'm') g = .6; } if (k === 'type') { n = 'type' + (a === 'blade' ? 1 : a === 'mouse' || a === 'ran' ? 2 : 0); } if (k === 'reveal') n = 'reveal' + a; if (k === 'rune') n = 'rune' + Math.min(8, a); if (k === 'boom' && a < 1) g = a + .2; if (k === 'hoof') g = Math.max(.05, a || 1); if (SOFT[k] && a > 0 && a <= 1) g = a; if (VAR[n]) n += Math.floor(Math.random() * VAR[n]);
  const s = tab[n]; if (!s) return; const t = ac.currentTime; if (last[k] && t - last[k] < .035) return; last[k] = t; const b = ac.createBufferSource(); b.buffer = buf; b.playbackRate.value = r * (k === 'rune' || k === 'level' || k === 'ui' ? 1 : .94 + Math.random() * .12); const q = ac.createGain(); q.gain.value = g; b.connect(q); q.connect(sg); b.start(t, s[0], s[1]);
}
let by = k => k, base = null;
/** какая мелодия звучит вместо мелодии земли: ночь, рынок. f(земля) → имя */
export function tuneBy(f) { by = f; }
/** земля та же, а час другой: перевыбрать, если сейчас играет именно земля */
export const retune = k => { if (base === k) music(k); };
export function music(k0) {
  base = k0; let k = by(k0); if (mt && !mt[k]) k = k0; want = k; if (!ac || !mt || cur?.k === k || !mt[k]) return; const go = b => { if (want !== k || cur?.k === k) return; const t = ac.currentTime; if (cur) { const o = cur; o.g.gain.cancelScheduledValues(t); o.g.gain.setValueAtTime(o.g.gain.value, t); o.g.gain.linearRampToValueAtTime(0, t + 1.6); o.s.stop(t + 1.7); } const s = ac.createBufferSource(), g = ac.createGain(); s.buffer = b; s.loop = true; s.loopStart = .1; s.loopEnd = .1 + mt[k]; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(1, t + (k === 'boss' ? .3 : 2)); s.connect(g); g.connect(mg); s.start(t, 0); cur = { k, s, g }; };
  if (cache[k]) return go(cache[k]); get(`s/${k}.mp3`).then(r => r.arrayBuffer()).then(b => new Promise((o, x) => ac.decodeAudioData(b, o, x))).then(b => { const ks = Object.keys(cache); if (ks.length > 2) delete cache[ks.find(q => q !== cur?.k && q !== 'boss') || ks[0]]; cache[k] = b; go(b); }).catch(e => console.warn('музыка', e));
}
// ── шум погоды: считается на месте, без файлов. k = rain | wind, v 0..1 ──
const AM = {}; let nb = null, cb = null;
/** сверчки: два голоса, короткие трели, считаются один раз */
function crick() { const r = ac.sampleRate, n = r * 5, b = ac.createBuffer(1, n, r), d = b.getChannelData(0); for (const [f, t0, st, m, a] of [[4180, .1, .92, 3, .5], [3720, .55, 1.31, 4, .32], [4620, .3, 2.4, 2, .22]]) for (let t = t0; t < 4.7; t += st * (1 + .06 * Math.sin(t * 9))) for (let k = 0; k < m; k++) { const s = Math.floor((t + k * .052) * r), L = Math.floor(.034 * r); for (let i = 0; i < L && s + i < n; i++) d[s + i] += Math.sin(6.2832 * f * i / r) * Math.sin(Math.PI * i / L) * a; } return b; }
export function amb(k, v) {
  if (!ac || ac.state !== 'running') return; let q = AM[k]; const t = ac.currentTime; if (!q) { if (v < .02) return; if (!nb) { const n = ac.sampleRate * 3, d = (nb = ac.createBuffer(1, n, ac.sampleRate)).getChannelData(0); let b = 0; for (let i = 0; i < n; i++) { const w = Math.random() * 2 - 1; b = b * .86 + w * .14; d[i] = w * .5 + b * 1.4; } for (let i = 0; i < 2000; i++) { const u = i / 2000; d[i] = d[i] * u + d[n - 2000 + i] * (1 - u); } }
    const s = ac.createBufferSource(), g = ac.createGain(), f = ac.createBiquadFilter(), f2 = ac.createBiquadFilter(); s.buffer = k === 'crick' ? cb ||= crick() : nb; s.loop = true; if (k !== 'crick') s.loopEnd = 3 - 2000 / ac.sampleRate; g.gain.value = 0; if (k === 'crick') { f.type = 'highpass'; f.frequency.value = 2400; f2.type = 'lowpass'; f2.frequency.value = 6000; } else if (k === 'rain') { f.type = 'highpass'; f.frequency.value = 700; f2.type = 'lowpass'; f2.frequency.value = 6800; } else { f.type = 'bandpass'; f.frequency.value = 380; f.Q.value = .8; f2.type = 'lowpass'; f2.frequency.value = 1200; } s.connect(f); f.connect(f2); f2.connect(g); g.connect(sg); s.start(); q = AM[k] = { s, g, f, v: 0, w: 0 }; }
  if (Math.abs(v - q.v) > .015 || v === 0 && q.v) { q.v = v; q.g.gain.setTargetAtTime(v * (k === 'crick' ? .055 : k === 'rain' ? .20 : .34), t, .5); } if (k === 'wind' && t > q.w) { q.w = t + .8 + Math.random() * 1.6; q.f.frequency.setTargetAtTime(240 + Math.random() * 420, t, .9); } if (v === 0) { const o = q; delete AM[k]; o.s.stop(t + 3); }
}
