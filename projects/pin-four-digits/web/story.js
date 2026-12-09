// "Why Your PIN Is Only Four Digits" — shot plan anchored to the narration's words (timing.js).
import { WORDS, DUR } from './timing.js';
import { M, clamp, lerp, lerp3, ramp, camFromKeys, idle, blinkAt, q } from './motion.js';
export const FPS = 30, TOTAL = Math.round(DUR * FPS);
const G = 0.18, KX = 300, GX = -300, GY = 20; // pavement height, kitchen x, globe centre
const norm = (w) => w.toLowerCase().replace(/[^a-z0-9']/g, '');
const NW = WORDS.map((w) => norm(w.w));
const find = (txt, occ = 0) => { const t = txt.split(/\s+/).map(norm); let n = 0; for (let i = 0; i <= NW.length - t.length; i++) if (t.every((x, k) => NW[i + k] === x)) { if (n++ === occ) return i; } throw new Error('phrase not found: ' + txt); };
const ws = (txt, occ = 0) => Math.round(WORDS[find(txt, occ)].s * FPS);                       // frame of first word
const we = (txt, occ = 0) => { const i = find(txt, occ) + txt.split(/\s+/).length - 1; return Math.round(WORDS[i].e * FPS); }; // frame after last word
const LEAD = 2; // picture changes 2 frames before the word
const DEF = [
  ['hook1', 0, 'day'], ['hook2', 'because one man\'s', 'day'], ['london', 'It\'s London', 'day'], ['inventor', 'An inventor', 'day'], ['how', 'But how', 'day'],
  ['answer', 'His answer', 'day'], ['kitchen', 'So he tests', 'kitchen'], ['count', 'One. Two.', 'kitchen'], ['tapout', 'And that\'s where', 'kitchen'],
  ['toomany', 'Six, she tells', 'kitchen'], ['crazy', 'And here\'s the', 'kitchen'], ['argue', 'He didn\'t argue', 'kitchen'], ['june', 'That June', 'day'],
  ['copy', 'Other banks', 'space'], ['billions', 'Today, billions', 'space'], ['wait', 'But wait', 'dusk'], ['safe', 'So why is', 'dusk'],
  ['see', 'You see', 'night'], ['tries', 'The machine gives', 'night'], ['lockout', 'The length', 'night'], ['twelve', 'In fact', 'day'], ['dont', 'They just don\'t', 'day'],
  ['four', 'Because one woman', 'kitchen'], ['cta', 'Follow for more', 'day'],
];
export const SHOTS = DEF.map(([id, w, light], i) => ({ id, light, a: i === 0 ? 0 : ws(w) - LEAD }));
SHOTS.forEach((s, i) => { s.b = i < SHOTS.length - 1 ? SHOTS[i + 1].a - 1 : TOTAL - 1; s.n = s.b - s.a + 1; });
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
const SH = Object.fromEntries(SHOTS.map((s) => [s.id, s]));
const u = (S, f) => clamp((f - S.a) / S.n); // 0..1 through the shot

// ---------- lights ----------
export const LIGHTS = {
  day: { az: 112, el: 52, sky: '#cfe2ff', ground: '#9a9488', hemi: 1.2, sun: '#fff4e0', sunI: 2.4, fog: '#bcd8f5', fogNear: 60, fogFar: 520, skyTop: '#2f7be0', skyHor: '#a8d2f5', sat: 1.18, vig: 0.18, shadowExt: 14 },
  kitchen: { az: 100, el: 62, sky: '#fff2dc', ground: '#b0a090', hemi: 1.35, sun: '#fff0d4', sunI: 2.0, fog: '#f6e7c8', fogNear: 60, fogFar: 400, skyTop: '#2f7be0', skyHor: '#a8d2f5', sat: 1.15, vig: 0.2, shadowExt: 8 },
  dusk: { az: 75, el: 20, sky: '#d9a8c8', ground: '#7a6070', hemi: 1.1, sun: '#ffb08a', sunI: 2.3, fog: '#f0a8b8', fogNear: 50, fogFar: 420, skyTop: '#7a5bb0', skyHor: '#ff9eb0', sat: 1.15, gain: '#fff0f0', vig: 0.24, shadowExt: 14 },
  night: { az: 120, el: 40, sky: '#4a5aa8', ground: '#202a50', hemi: 0.75, sun: '#9fb4ff', sunI: 1.1, fog: '#1d2a5c', fogNear: 30, fogFar: 260, skyTop: '#0c1438', skyHor: '#26357a', sat: 1.1, gain: '#d8e0ff', vig: 0.34, shadowExt: 10, lamps: 1 },
  space: { az: 140, el: 30, sky: '#b8c4ff', ground: '#30285a', hemi: 1.1, sun: '#ffffff', sunI: 2.4, fog: '#0b1238', fogNear: 400, fogFar: 900, skyTop: '#0b1238', skyHor: '#3b2d7a', sat: 1.12, vig: 0.3, shadowExt: 12 },
};
export const lightFor = (S, f) => ({ ...LIGHTS[S.light] });

// ---------- cameras ----------
const ATMS = [0.6, 2.02, -1.17]; // screen centre
const CAMS = {
  hook1: (S) => [{ f: S.a, pos: [0.62, 1.95, 0.15], look: [0.6, 1.88, -1.2], fov: 46 }, { f: S.a + S.n * 0.6, pos: [0.64, 1.93, 0.45], look: [0.6, 1.85, -1.2], fov: 46 }, { f: S.b, pos: [0.7, 1.9, 1.1], look: [0.6, 1.8, -1.2], fov: 48, ease: 'easeIn' }],
  hook2: (S) => [{ f: S.a, pos: [0.85, 1.9, 4.6], look: [0.8, 1.85, -0.4], fov: 44, roll: -3 }, { f: S.b, pos: [0.82, 1.9, 4.0], look: [0.8, 1.9, -0.4], fov: 42, roll: -1 }],
  london: (S) => [{ f: S.a, pos: [-5, 15, 21], look: [0, 4, 0], fov: 50 }, { f: S.b, pos: [-2.5, 3.6, 10.5], look: [-0.5, 2.6, -1], fov: 46 }],
  inventor: (S) => [{ f: S.a, pos: [-1.0, 1.9, 4.0], look: [0.9, 1.7, -0.8], fov: 44 }, { f: S.b, pos: [2.8, 1.95, 3.6], look: [1.0, 1.75, -0.8], fov: 42, path: [[0.9, 2.0, 4.3]] }],
  how: (S) => [{ f: S.a, pos: [2.2, 2.05, 2.2], look: [1.75, 2.0, -0.4], fov: 40, roll: 2 }, { f: S.b, pos: [2.1, 2.05, 1.8], look: [1.75, 2.0, -0.4], fov: 38, roll: 4 }],
  answer: (S) => { const k = ws('Six digits long') - 6; return [{ f: S.a, pos: [2.0, 2.0, 2.0], look: [1.6, 1.95, -0.4], fov: 40 }, { f: k, pos: [1.6, 2.0, 1.6], look: [1.2, 1.95, -0.6], fov: 40 }, { f: k + 16, pos: [0.65, 2.0, 0.55], look: ATMS, fov: 42, ease: 'easeOut' }, { f: S.b, pos: [0.64, 2.0, 0.35], look: ATMS, fov: 40 }]; },
  kitchen: (S) => [{ f: S.a, pos: [KX + 0.2, 2.4, 5.4], look: [KX, 1.8, -0.6], fov: 46 }, { f: S.b, pos: [KX + 0.1, 2.3, 4.6], look: [KX, 1.85, -0.6], fov: 44 }],
  count: (S) => [{ f: S.a, pos: [KX - 0.3, 2.15, 3.4], look: [KX - 0.6, 2.15, -0.9], fov: 44 }, { f: S.b, pos: [KX - 0.45, 2.15, 2.9], look: [KX - 0.65, 2.2, -0.9], fov: 42 }],
  tapout: (S) => [{ f: S.a, pos: [KX - 0.2, 2.1, 3.2], look: [KX - 0.5, 2.15, -0.9], fov: 44 }, { f: S.b, pos: [KX - 0.4, 2.1, 2.6], look: [KX - 0.55, 2.15, -0.9], fov: 42, roll: -3 }],
  toomany: (S) => [{ f: S.a, pos: [KX - 0.2, 2.05, 2.6], look: [KX - 0.55, 2.1, -0.9], fov: 42 }, { f: S.b, pos: [KX - 0.3, 2.05, 2.2], look: [KX - 0.6, 2.1, -0.9], fov: 40 }],
  crazy: (S) => [{ f: S.a, pos: [KX + 1.5, 2.05, 2.0], look: [KX + 0.8, 1.98, -0.9], fov: 40, roll: 3 }, { f: S.b, pos: [KX + 1.3, 2.05, 1.7], look: [KX + 0.8, 1.98, -0.9], fov: 38, roll: 4 }],
  argue: (S) => [{ f: S.a, pos: [KX + 1.0, 2.0, 2.4], look: [KX + 0.7, 1.75, -0.9], fov: 42 }, { f: S.b, pos: [KX + 0.6, 2.2, 3.4], look: [KX + 0.2, 1.8, -0.9], fov: 46 }],
  june: (S) => [{ f: S.a, pos: [0.5, 2.8, 10.5], look: [0.7, 2.5, -1], fov: 50 }, { f: S.b, pos: [0.7, 2.5, 8.6], look: [0.7, 2.4, -1], fov: 48 }],
  copy: (S) => [{ f: S.a, pos: [GX, GY + 7, 13], look: [GX, GY + 2.5, 0], fov: 40 }, { f: S.b, pos: [GX + 3, GY + 6, 17], look: [GX, GY + 1.5, 0], fov: 42 }],
  billions: (S) => [{ f: S.a, pos: [GX + 3, GY + 6, 17], look: [GX, GY + 1.5, 0], fov: 42 }, { f: S.b, pos: [GX - 2, GY + 3, 26], look: [GX, GY, 0], fov: 44 }],
  wait: (S) => [{ f: S.a, pos: [1.6, 1.95, 3.6], look: [0.7, 1.9, -0.8], fov: 44, roll: -2 }, { f: S.b, pos: [1.4, 1.95, 3.1], look: [0.7, 1.95, -0.8], fov: 42, roll: -3 }],
  safe: (S) => [{ f: S.a, pos: [0.6, 2.0, 2.0], look: [0.35, 2.0, -0.45], fov: 40 }, { f: S.b, pos: [0.55, 2.0, 1.65], look: [0.35, 2.0, -0.45], fov: 38, roll: 3 }],
  see: (S) => [{ f: S.a, pos: [1.4, 2.0, 1.8], look: [0.6, 1.8, -1.2], fov: 42 }, { f: S.b, pos: [1.0, 1.95, 0.9], look: [0.62, 1.82, -1.2], fov: 42 }],
  tries: (S) => [{ f: S.a, pos: [1.0, 1.95, 0.9], look: [0.65, 1.82, -1.2], fov: 44 }, { f: S.b, pos: [1.15, 1.9, 0.65], look: [0.8, 1.78, -1.2], fov: 42 }],
  lockout: (S) => [{ f: S.a, pos: [1.0, 1.95, 2.6], look: [0.4, 1.9, -0.6], fov: 42 }, { f: S.b, pos: [1.5, 2.1, 3.6], look: [0.4, 1.8, -0.6], fov: 44, roll: -3 }],
  twelve: (S) => { const k = ws('twelve digits') - 8; return [{ f: S.a, pos: [-1.0, 1.9, 3.2], look: [-1.5, 1.7, -0.2], fov: 44 }, { f: k, pos: [-1.2, 1.7, 2.4], look: [-1.5, 1.55, -0.1], fov: 42 }, { f: S.b, pos: [-1.35, 1.35, 1.5], look: [-1.5, 1.15, 0.0], fov: 40, ease: 'easeOut' }]; },
  dont: (S) => [{ f: S.a, pos: [-1.1, 2.0, 2.6], look: [-1.5, 1.95, -0.3], fov: 42, roll: -3 }, { f: S.b, pos: [-1.2, 2.0, 2.2], look: [-1.5, 1.95, -0.3], fov: 40, roll: -2 }],
  four: (S) => [{ f: S.a, pos: [KX + 0.3, 2.3, 4.6], look: [KX - 0.2, 1.85, -0.9], fov: 46 }, { f: S.a + S.n * 0.6, pos: [KX - 0.3, 2.05, 2.7], look: [KX - 0.6, 1.9, -0.9], fov: 42 }, { f: S.b, pos: [KX - 0.5, 2.0, 2.1], look: [KX - 0.68, 1.95, -0.9], fov: 38, roll: 3 }],
  cta: (S) => [{ f: S.a, pos: [0.6, 2.0, 5.0], look: [0.6, 1.8, -1], fov: 46 }, { f: S.a + S.n * 0.55, pos: [0.6, 2.0, 3.4], look: [0.6, 1.9, -1], fov: 44 }, { f: S.b, pos: [0.6, 2.0, 1.1], look: ATMS, fov: 42, ease: 'easeIn' }],
};
const KICKS = () => [{ f: ws('swallows'), a: 0.04 }, { f: ws('taps out') + 2, a: 0.03 }, { f: ws('changed'), a: 0.03 }, { f: SH.wait.a + 2, a: 0.03 }];
let _kicks = null;
export const camAt = (f) => {
  const S = shotAt(f), c = camFromKeys(CAMS[S.id](S), f, { kicks: (_kicks ||= KICKS()) });
  // white flash on place/time jumps; short whips between neighbouring shots
  const flashAt = ['london', 'kitchen', 'june', 'copy', 'wait', 'twelve', 'four'].map((id) => SH[id].a);
  c.flash = 0; for (const a of flashAt) if (f >= a && f < a + 6) c.flash = 0.85 * (1 - (f - a) / 6);
  const d = f - S.a; if (!flashAt.includes(S.a) && S.id !== 'hook1' && d < 5) { const k = 1 - d / 5; c.look = [c.look[0] + k * k * 0.9, c.look[1], c.look[2]]; } // whip-in settle
  const set = S.light === 'kitchen' ? 'k' : S.light === 'space' ? 'g' : 's';
  c.shadowAt = set === 'k' ? [KX, 1, -0.5] : set === 'g' ? [GX, GY, 0] : [0.6, 1, -0.5];
  return c;
};
// ---------- lens ----------
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
const FOCUS = { hook1: ATMS, hook2: [0.75, 1.9, -0.5], london: null, inventor: [1.7, 1.9, -0.4], how: [1.75, 2.0, -0.4], answer: [1.6, 2.0, -0.4], kitchen: null, count: [KX - 0.7, 2.0, -0.9], tapout: [KX - 0.7, 2.0, -0.9],
  toomany: [KX - 0.7, 2.0, -0.9], crazy: [KX + 0.8, 2.0, -0.9], argue: [KX + 0.8, 1.9, -0.8], june: null, copy: null, billions: null, wait: [0.3, 1.9, -0.45], safe: [0.35, 2.0, -0.45], see: ATMS, tries: ATMS,
  lockout: [0.35, 1.9, -0.45], twelve: [-1.5, 1.6, 0.0], dont: [-1.5, 1.95, -0.3], four: [KX - 0.7, 2.0, -0.9], cta: ATMS };
export const dofAt = (f) => { const S = shotAt(f), C = camAt(f), F = FOCUS[S.id]; if (!F) return { focus: 20, cinf: 0 }; return { focus: dist(C.pos, F), cinf: ['hook1', 'see', 'tries'].includes(S.id) ? 6 : 10 }; };

// ---------- world state ----------
const keyAt = (f, seq, a, step) => { const i = Math.floor((f - a) / step); return i >= 0 && i < seq.length && (f - a) % step < step * 0.7 ? seq[i] : ''; };
export const worldAt = (f) => {
  const S = shotAt(f), W = { screen: { mode: 'welcome' }, key: '', busX: -60, lampsOn: S.light === 'night' };
  switch (S.id) {
    case 'hook1': { const a = ws('your bank'), b = ws('four digits'); const n = Math.min(4, Math.max(0, Math.floor((f - a) / ((b - a) / 4)) + 1)); W.screen = { mode: 'pin', total: 4, n: f < a ? 0 : n }; W.key = f >= a && f < b + 4 ? keyAt(f, ['1', '9', '6', '7'], a, (b - a) / 4) : ''; break; }
    case 'hook2': W.screen = { mode: 'pin', total: 6, n: 4, q: 1 }; break;
    case 'london': W.busX = lerp(-45, 40, u(S, f) * 1.4); break;
    case 'inventor': W.screen = { mode: 'welcome' }; break;
    case 'how': W.screen = { mode: 'pin', total: 6, n: 0, q: 1 }; break;
    case 'answer': { const a = ws('Six digits long'); W.screen = { mode: 'pin', total: 6, n: f < a ? 0 : Math.min(6, Math.floor((f - a) / 4) + 1) }; W.key = f >= a ? keyAt(f, ['1', '9', '6', '7', '0', '6'], a, 4) : ''; break; }
    case 'june': { const cut = ws('opens'); W.opening = f < cut ? 'ribbon' : 'banner'; W.screen = { mode: 'pin', total: 4, n: f > ws('four-digit') ? 4 : 0 }; break; }
    case 'copy': { const a = ws('Other banks'), b = ws('Then whole'); W.globeRot = -Math.PI / 2 + 0.25 + u(S, f) * 0.9;
      W.pins = (i) => { const t0 = i === 0 ? a - 4 : i < 6 ? a + 6 + i * 3 : b + (i - 6) * 1.2; return M.back(clamp((f - t0) / 8)); }; break; }
    case 'billions': W.globeRot = -Math.PI / 2 + 1.15 + u(S, f) * 1.4; W.pins = () => 1; break;
    case 'wait': W.screen = { mode: 'pin', total: 4, n: Math.floor(f / 3) % 5 }; W.key = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0'][Math.floor(f / 3) % 10]; break;
    case 'safe': W.screen = { mode: 'pin', total: 4, n: 2 }; break;
    case 'see': W.screen = { mode: 'pin', total: 4, n: Math.min(4, Math.floor(u(S, f) * 6)) }; W.key = ['8', '8', '8', '8', '', ''][Math.floor(u(S, f) * 6)] || ''; W.card = { x: 0.96, y: 1.62, z: -1.0, rx: -Math.PI / 2 + 0.25, s: 1 }; break;
    case 'tries': { const a = ws('three tries'), sw = ws('swallows'); const left = f < a ? 3 : f < a + 6 ? 2 : f < a + 12 ? 1 : 0;
      W.screen = f < a ? { mode: 'pin', total: 4, n: 4 } : f < sw + 6 ? { mode: 'wrong', left } : { mode: 'retained' };
      const k = M.easeIn(clamp((f - sw) / 9)); W.card = k < 1 ? { x: 0.96, y: 1.62, z: -1.0 - k * 0.25, rx: -Math.PI / 2 + 0.25, s: 1 } : null; break; }
    case 'lockout': W.screen = { mode: 'retained' }; break;
    case 'cta': W.screen = { mode: 'follow' }; break;
    case 'four': W.cupLift = f > ws('decided') ? 0.18 * M.smooth(ramp(f, ws('decided'), ws('decided') + 10)) : 0; break;
  }
  return W;
};

// ---------- actors (2D cards) ----------
const R = (T, who, o, pos, extra = {}) => ({ key: who + JSON.stringify(o), draw: (p) => T.romanFront(p, who, o), x: pos[0], y: pos[1], z: pos[2], ground: pos[1], ...extra });
const live = (f, seed, o = {}) => { const I = idle(f, seed); return { seed, blink: blinkAt(f, seed), bob: q(I.bob, 3), tilt: q(I.tilt, 1), headTilt: q(I.headTilt + (o.headTilt || 0), 1), ...o, headTilt: q(I.headTilt + (o.headTilt || 0), 1) }; };
const POS = { inv: [1.75, G, -0.4], wifeS: [-0.2, G, -0.4], invK: [KX + 0.8, 0, -0.9], wifeK: [KX - 0.7, 0, -0.9], thief: [0.3, G, -0.45], banker: [-1.5, G, -0.3] };
export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [], tint = S.light === 'dusk' ? '#ffe0ea' : S.light === 'night' ? '#c8d2ff' : '#ffffff';
  const P_ = (who, o, pos, extra = {}) => out.push(R(T, who, live(f, o.seed ?? 3, o), pos, { tint, ...extra }));
  const talkBob = (o) => o;
  switch (S.id) {
    case 'hook2': P_('wife', { seed: 5, expr: f > ws('remember') ? 'stubborn' : 'nervous', L: 'cheek', R: 'hang', look: 0.3 }, [0.3, G, 0.0]); P_('inventor', { seed: 4, expr: 'nervous', L: 'temple', swirl: q(f * 0.3 % 6.28, 1), look: -0.5 }, [1.35, G, -0.25]); break;
    case 'london': for (let i = 0; i < 4; i++) { const w = (f * 0.03 + i * 0.25) % 1; P_(['custA', 'custB', 'custC', 'custD'][i], { seed: 20 + i, expr: 'smile', facing: i % 2 ? 1 : -1, step: q((f / 16 + i * 0.3) % 1, 1) }, [-12 + i * 5.5 + (i % 2 ? -1 : 1) * f * 0.03, G, 0.2 + (i % 2) * 1.6]); } P_('inventor', { seed: 4, expr: 'grin' }, POS.inv); break;
    case 'inventor': P_('inventor', { seed: 4, expr: 'grin', L: 'point', look: -0.6 }, POS.inv); break;
    case 'how': P_('inventor', { seed: 4, expr: f > S.a + 12 ? 'nervous' : 'neutral', L: 'temple', swirl: q(f * 0.3 % 6.28, 1), look: -0.4 }, POS.inv); break;
    case 'answer': P_('inventor', { seed: 4, expr: 'grin', R: 'up', look: -0.3, headTilt: 4 * Math.sin(f * 0.4) }, POS.inv); break;
    case 'kitchen': case 'count': case 'tapout': case 'toomany': case 'crazy': case 'argue': case 'four': {
      const sid = S.id; let we_ = 'neutral', wL = 'hang', wR = 'hang', ie = 'smile', iL = 'hang', iR = 'hang';
      if (sid === 'kitchen') { we_ = 'smile'; ie = 'grin'; iL = 'lift'; }
      if (sid === 'count') { we_ = f > ws('Three') ? 'nervous' : 'neutral'; wL = 'temple'; ie = 'grin'; }
      if (sid === 'tapout') { we_ = 'dazed'; wL = 'temple'; wR = 'cheek'; ie = 'shock'; }
      if (sid === 'toomany') { we_ = 'stubborn'; wL = 'hip'; wR = 'hip'; ie = 'nervous'; iL = 'cheek'; }
      if (sid === 'crazy') { we_ = 'stern'; ie = f > S.a + S.n * 0.6 ? 'grin' : 'shock'; }
      if (sid === 'argue') { we_ = f > ws('changed') ? 'grin' : 'stern'; ie = 'grin'; iL = 'lift'; iR = 'lift'; }
      if (sid === 'four') { we_ = f > ws('decided') ? 'smile' : 'stubborn'; wL = 'cross'; wR = 'cross'; ie = 'grin'; }
      P_('wife', { seed: 5, expr: we_, L: wL, R: wR, swirl: q(f * 0.3 % 6.28, 1), look: 0.2 }, POS.wifeK);
      P_('inventor', { seed: 4, expr: ie, L: iL, R: iR, look: -0.3 }, POS.invK); break; }
    case 'june': { P_('banker', { seed: 9, expr: 'grin', R: f < ws('opens') ? 'reach' : 'up' }, [-0.6, G, 0.6]); P_('inventor', { seed: 4, expr: 'grin', L: 'wave', wv: f * 0.4 }, [2.0, G, 0.4]);
      ['custA', 'custB', 'custC', 'custD'].forEach((k, i) => P_(k, { seed: 30 + i, expr: i % 2 ? 'laugh' : 'grin', L: i === 1 ? 'wave' : 'hang', wv: f * 0.5 }, [-1.2 + i * 1.0, G, 1.8 + (i % 2) * 0.7])); break; }
    case 'wait': case 'safe': P_('thief', { seed: 11, expr: S.id === 'safe' ? 'nervous' : 'grin', L: S.id === 'safe' ? 'temple' : 'belly', R: S.id === 'safe' ? 'hang' : 'belly', swirl: q(f * 0.3 % 6.28, 1), look: 0.4 }, POS.thief); break;
    case 'tries': P_('thief', { seed: 11, expr: f > ws('swallows') ? 'shock' : 'nervous', L: 'cheek', R: 'cheek' }, [-0.55, G, -0.2]); break;
    case 'lockout': { const k = M.smooth(ramp(f, ws('lockout'), S.b)); P_('thief', { seed: 11, expr: f > ws('lockout') ? 'pained' : 'shock', L: 'hang', R: 'hang', step: k > 0 ? q((f / 14) % 1, 1) : 0, facing: k > 0 ? -1 : 0 }, [0.3 - k * 1.6, G, -0.45]); break; }
    case 'twelve': P_('banker', { seed: 9, expr: 'smile', L: 'shield', R: 'shield' }, POS.banker); break;
    case 'dont': P_('banker', { seed: 9, expr: f > S.a + 8 ? 'grin' : 'smile', L: 'up', R: 'up', headTilt: 6 }, POS.banker); break;
    case 'cta': P_('inventor', { seed: 4, expr: 'grin', L: 'wave', wv: f * 0.45 }, [2.0, G, -0.3]); P_('wife', { seed: 5, expr: 'smile', R: 'wave', wv: f * 0.4 + 1 }, [-0.8, G, -0.3]); break;
  }
  return out;
};

// ---------- 2D effects ----------
const FX = (key, draw, pos, s, extra = {}) => ({ key, draw, x: pos[0], y: pos[1], z: pos[2], s, blob: false, shadow: false, order: 5, ...extra });
const pop = (f, a, d = 8) => q(M.back(clamp((f - a) / d)), 2);
export const fxAt = (f, T) => {
  const S = shotAt(f), out = [];
  const num = (n, pos, a, col, cross = 0, s = 0.42) => { const k = pop(f, a); if (k > 0.01) out.push(FX('n' + n + col + k + cross, (p) => T.fxNum(p, n, col, cross, k), pos, s)); };
  switch (S.id) {
    case 'hook2': num(6, [0.3, 2.75, 0.2], ws('six?') - 2, '#ffd84a', q(clamp((f - ws('six?') - 4) / 6))); break;
    case 'inventor': { const t = q((f % 40) / 40); out.push(FX('sp' + t, (p) => T.fxSpark(p, t), [0.6, 1.7, -0.7], 1.1)); break; }
    case 'how': { const k = pop(f, ws('know')); if (k > 0) out.push(FX('q' + k, (p) => { p.g.translate(300, 520); p.g.scale(k, k); p.g.translate(-300, -520); T.fxQ(p); }, [2.35, 2.35, -0.2], 0.32, { roll: q(0.15 * Math.sin(f * 0.2), 2) })); break; }
    case 'count': { ['One.', 'Two.', 'Three.', 'Four.'].forEach((w, i) => num(i + 1, [KX - 1.45 + i * 0.5, 2.55 + (i % 2) * 0.15, -0.6], ws(w) - 2, ['#ffd84a', '#5fd53a', '#4fb3ff', '#ff8a3d'][i], 0, 0.3)); break; }
    case 'tapout': { [1, 2, 3, 4].forEach((n, i) => num(n, [KX - 1.45 + i * 0.5, 2.55 + (i % 2) * 0.15, -0.6], S.a - 20, ['#ffd84a', '#5fd53a', '#4fb3ff', '#ff8a3d'][i], 0, 0.3));
      const a = ws('taps'); const k = pop(f, S.a + 2); if (f < a + 2) { if (k > 0) out.push(FX('n5' + k, (p) => T.fxNum(p, 5, '#c084fc', 0, k * (1 + 0.04 * Math.sin(f)), 0), [KX + 0.55, 2.6, -0.5], 0.3)); }
      else if (f < a + 18) { const t = q((f - a - 2) / 16); out.push(FX('dust' + t, (p) => T.fxDust(p, t, '#e9d5ff'), [KX + 0.55, 2.5, -0.5], 0.55)); }
      out.push(FX('sweat', (p) => T.fxSweat(p), [KX - 0.25, 2.35 - ((f % 20) / 20) * 0.15, -0.6], 0.12)); break; }
    case 'toomany': num(6, [KX - 0.1, 2.5, -0.6], S.a + 2, '#ffd84a', q(clamp((f - ws('too many')) / 6)), 0.36); break;
    case 'argue': { const rip = q(M.easeOut(clamp((f - ws('changed') + 2) / 8))); out.push(FX('bp' + rip, (p) => T.fxBlueprint(p, rip), [KX + 0.75, 0.95, -0.5], 0.46, { order: 6 }));
      if (f > ws('system')) { const k = pop(f, ws('system')); out.push(FX('heart' + k, (p) => { p.g.translate(300, 520); p.g.scale(k, k); p.g.translate(-300, -520); T.fxHeart(p); }, [KX - 0.55, 2.9, -0.6], 0.25)); } break; }
    case 'kitchen': out.push(FX('bp0', (p) => T.fxBlueprint(p, 0), [KX + 0.75, 0.95, -0.5], 0.46, { order: 6 })); break;
    case 'june': { if (f > ws('opens')) for (let i = 0; i < 10; i++) { const t = ((f - ws('opens')) * 0.02 + i * 0.1) % 1, cols = ['#ffd84a', '#e0302c', '#4fb3ff', '#5fd53a'];
        out.push(FX('conf' + i % 4, (p) => p.poly([[260, 460], [340, 460], [340, 540], [260, 540]], cols[i % 4], 10), [-3 + i * 0.8, 4.5 - t * 4, 0.4 + (i % 3) * 0.3], 0.12, { roll: q(t * 9 + i, 1) })); } break; }
    case 'billions': for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283 + f * 0.02, r_ = 7 + (i % 3); out.push(FX('card' + (i % 3), (p) => T.fxCard(p, ['#2f6fd0', '#e0302c', '#2fa39a'][i % 3]), [GX + Math.cos(a) * r_, GY + Math.sin(i * 1.7) * 3 + 0.5, Math.sin(a) * r_], 1.0, { roll: q(Math.sin(f * 0.05 + i), 2) })); } break;
    case 'wait': { const a = ws('ten thousand'), v = f < a ? String(Math.floor((f * 373) % 10000)).padStart(4, '0') : '10,000'; out.push(FX('ctr' + v, (p) => T.fxCounter(p, v), [0.95, 2.75, -0.2], 0.4, { order: 6 })); break; }
    case 'safe': { const k = pop(f, ws('safe?') - 6); if (k > 0) for (const [dx, s] of [[-0.35, 0.22], [0.4, 0.3]]) out.push(FX('q' + k + s, (p) => { p.g.translate(300, 520); p.g.scale(k, k); p.g.translate(-300, -520); T.fxQ(p); }, [0.3 + dx, 2.75, -0.3], s, { roll: q(0.2 * Math.sin(f * 0.2 + dx * 5), 2) })); break; }
    case 'tries': { const a = ws('three tries'); for (let i = 0; i < 3; i++) { const k = pop(f, a + i * 6, 5); if (k > 0 && f < ws('swallows') + 10) out.push(FX('x' + k + i, (p) => { p.g.translate(300, 500); p.g.scale(k, k); p.g.translate(-300, -500); T.fxX(p); }, [0.25 + i * 0.32, 2.55, -0.9], 0.14)); } break; }
    case 'twelve': { out.push(FX('book', (p) => T.fxBook(p), [-1.5, 0.72, 0.05], 0.6, { order: 6 })); break; }
    case 'four': { const t = q((f % 30) / 30); out.push(FX('steam' + t, (p) => T.fxSteam(p, t), [KX + 0.55, 1.2 + (f > ws('decided') ? 0.18 : 0), 0.35], 0.28)); break; }
  }
  return out;
};
