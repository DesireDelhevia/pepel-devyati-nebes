// Звук: один лист звуков, музыка по землям. iPhone включает звук после первого касания
let ac = null, sg, mg, buf = null, tab = {}, mt = null, cur = null, want = null, vol = { vol: .8, mus: .5 }; const cache = {}; const last = {};
const VAR = { step: 3, swing: 3, hit: 3, hoof: 3, caw: 2 }, SOFT = { caw: 1, flap: 1, purr: 1, meow: 1, squeak: 1, crane: 1, splash: 1 }; const get = u => fetch(VU(u));
export function unlock() {
  if (ac) { if (ac.state !== 'running') ac.resume(); return; } const C = window.AudioContext || window.webkitAudioContext; if (!C) return; try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch { } ac = new C(); sg = ac.createGain(); mg = ac.createGain(); const cp = ac.createDynamicsCompressor(); cp.threshold.value = -14; cp.ratio.value = 5; sg.connect(cp); mg.connect(cp); cp.connect(ac.destination); setVol(vol); ac.resume();
  Promise.all([get('s/sfx.json').then(r => r.json()), get('s/sfx.flac').then(r => r.arrayBuffer()).then(b => new Promise((o, x) => ac.decodeAudioData(b, o, x)))]).then(([j, b]) => { tab = j; buf = b; }).catch(e => console.warn('звук', e)); get('s/music.json').then(r => r.json()).then(j => { mt = j; if (want) music(want); });
  document.addEventListener('visibilitychange', () => { if (document.hidden) ac.suspend(); else ac.resume(); });
}
export function setVol(o) { vol = o; if (sg) { sg.gain.value = o.vol; mg.gain.value = o.mus * .75; } }
export function sfx(k, a) {
  if (!ac || !buf || vol.vol <= 0) return; let n = k, r = 1, g = 1; if (k === 'swing') { if (a === 'hv') n = 'heavy'; r = a === 'hv' ? 1.1 : a === 'du' ? 1.25 : a === 'm' ? .82 : 1; if (a === 'm') g = .6; } if (k === 'type') { n = 'type' + (a === 'blade' ? 1 : a === 'mouse' || a === 'ran' ? 2 : 0); } if (k === 'reveal') n = 'reveal' + a; if (k === 'rune') n = 'rune' + Math.min(8, a); if (k === 'boom' && a < 1) g = a + .2; if (k === 'hoof') g = Math.max(.05, a || 1); if (SOFT[k] && a > 0 && a <= 1) g = a; if (VAR[n]) n += Math.floor(Math.random() * VAR[n]);
  const s = tab[n]; if (!s) return; const t = ac.currentTime; if (last[k] && t - last[k] < .035) return; last[k] = t; const b = ac.createBufferSource(); b.buffer = buf; b.playbackRate.value = r * (k === 'rune' || k === 'level' || k === 'ui' ? 1 : .94 + Math.random() * .12); const q = ac.createGain(); q.gain.value = g; b.connect(q); q.connect(sg); b.start(t, s[0], s[1]);
}
export function music(k) {
  want = k; if (!ac || !mt || cur?.k === k || !mt[k]) return; const go = b => { if (want !== k || cur?.k === k) return; const t = ac.currentTime; if (cur) { const o = cur; o.g.gain.cancelScheduledValues(t); o.g.gain.setValueAtTime(o.g.gain.value, t); o.g.gain.linearRampToValueAtTime(0, t + 1.6); o.s.stop(t + 1.7); } const s = ac.createBufferSource(), g = ac.createGain(); s.buffer = b; s.loop = true; s.loopStart = .1; s.loopEnd = .1 + mt[k]; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(1, t + (k === 'boss' ? .3 : 2)); s.connect(g); g.connect(mg); s.start(t, 0); cur = { k, s, g }; };
  if (cache[k]) return go(cache[k]); get(`s/${k}.mp3`).then(r => r.arrayBuffer()).then(b => new Promise((o, x) => ac.decodeAudioData(b, o, x))).then(b => { const ks = Object.keys(cache); if (ks.length > 2) delete cache[ks.find(q => q !== cur?.k && q !== 'boss') || ks[0]]; cache[k] = b; go(b); }).catch(e => console.warn('музыка', e));
}
