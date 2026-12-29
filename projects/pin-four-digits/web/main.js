import * as THREE from './lib/three.module.js';
import * as T from './toon.js';
import * as P from './paint.js';
import { SHOTS, TOTAL, shotAt, camAt, dofAt, LIGHTS, lightFor, actorsAt, worldAt, fxAt } from './story.js';

const W = 1080, H = 1920;
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.NoToneMapping;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.08, 1500);
const rx = (a) => a * Math.PI / 180;

// ---------- materials ----------
const grad = (() => { const d = new Uint8Array([90, 90, 90, 255, 255, 255, 255, 255]); const t = new THREE.DataTexture(d, 2, 1); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t; })();
const toon = (opts) => new THREE.MeshToonMaterial({ gradientMap: grad, ...opts });
const texM = (c, rx_ = 1, ry_ = 1, color = '#ffffff') => toon({ map: P.tex(c, rx_, ry_), color });
const M = {
  plank: texM(P.planks(1), 1, 6), beam: texM(P.beam(2), 1, 2), beamDark: texM(P.beam(3, [28, 36, 30]), 1, 2),
  rot: texM(P.rotten(4), 1, 1), rotB: texM(P.rotten(14), 1, 1),
  stone: texM(P.stone(4), 1, 1), stoneMoss: texM(P.mossy(P.stone(4), 5, 1.2), 1, 1),
  grass: texM(P.grass(6), 40, 40), dirt: texM(P.dirt(7), 6, 30), plaster: texM(P.plaster(8), 1, 1), plaster2: texM(P.plaster(18, 28), 1, 1),
  roof: texM(P.roof(9), 2, 2), marble: texM(P.marble(10), 1, 1), marbleTop: toon({ color: '#ece2cf' }),
  trunk: toon({ color: '#6a4a32' }), cypress: toon({ color: '#3f6b36' }), pine: toon({ color: '#5c8a3c' }), bush: toon({ color: '#6c9a42' }),
  hill: toon({ color: '#7aa64c' }), hillFar: toon({ color: '#86ad60' }), mount: toon({ color: '#8fa7b8' }), snow: toon({ color: '#f4f6fa' }),
  iron: toon({ color: '#5c5a57' }), bronze: toon({ color: '#b08a4a' }), wood: toon({ color: '#7a5434' }), door: toon({ color: '#5a3a24' }),
  window: toon({ color: '#2b2430' }), red: toon({ color: '#b8282b' }),
};
M.banner = new THREE.MeshToonMaterial({ gradientMap: grad, map: P.tex(P.banner()), alphaTest: 0.5, side: THREE.DoubleSide });
// helmet
const helmetIn = P.tex(P.helmetInside()); helmetIn.wrapS = helmetIn.wrapT = THREE.ClampToEdgeWrapping;
M.helmIn = new THREE.MeshToonMaterial({ gradientMap: grad, map: helmetIn, side: THREE.BackSide });
M.helmOut = toon({ color: '#8f8a7e' });

// ---------- ink / normal-depth contract ----------
const NOINK = 'noink'; // userData flag: never outlined (cards, fx, water handled specially)
const ndMat = new THREE.ShaderMaterial({
  vertexShader: `varying vec3 vN; varying float vD; void main(){ vN = normalize(normalMatrix*normal); vec4 mv = modelViewMatrix*vec4(position,1.); vD = -mv.z; gl_Position = projectionMatrix*mv; }`,
  fragmentShader: `varying vec3 vN; varying float vD; void main(){ vec3 n = normalize(vN); if(!gl_FrontFacing) n = -n; gl_FragColor = vec4(n*.5+.5, vD); }`,
  side: THREE.DoubleSide,
});
const cardNd = (map) => new THREE.ShaderMaterial({
  uniforms: { map: { value: map } },
  vertexShader: `varying vec2 vUv; varying float vD; void main(){ vUv=uv; vec4 mv = modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`,
  fragmentShader: `uniform sampler2D map; varying vec2 vUv; varying float vD; void main(){ if(texture2D(map,vUv).a<.5) discard; gl_FragColor=vec4(0.,0.,0.,vD); }`,
  side: THREE.DoubleSide,
});
const waterNd = new THREE.ShaderMaterial({
  vertexShader: `varying float vD; void main(){ vec4 mv = modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`,
  fragmentShader: `varying float vD; void main(){ gl_FragColor=vec4(.5,1.,.5,vD); }`,
});

// ---------- helpers ----------
const add = (geo, mat, x = 0, y = 0, z = 0, parent = scene, opts = {}) => {
  const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = opts.cast ?? true; m.receiveShadow = true; parent.add(m); return m;
};
const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
const uvScale = (geo, su, sv) => { const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * su, uv.getY(i) * sv); return geo; };
/** box with world-scaled UVs per face (texel density 1 tile per `t` metres) */
const tbox = (w, h, d, t = 2) => {
  const g = box(w, h, d), uv = g.attributes.uv;
  const dims = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]];
  for (let f = 0; f < 6; f++) for (let k = 0; k < 4; k++) { const i = f * 4 + k; uv.setXY(i, uv.getX(i) * dims[f][0] / t, uv.getY(i) * dims[f][1] / t); }
  return g;
};

// ---------- sky ----------
const skyU = { top: { value: new THREE.Color() }, hor: { value: new THREE.Color() }, sunDir: { value: new THREE.Vector3() }, sunCol: { value: new THREE.Color() }, sunSize: { value: 0 } };
const sky = new THREE.Mesh(new THREE.SphereGeometry(1200, 32, 16), new THREE.ShaderMaterial({
  uniforms: skyU, side: THREE.BackSide, depthWrite: false, fog: false,
  vertexShader: `varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform vec3 top, hor, sunDir, sunCol; uniform float sunSize; varying vec3 vP;
    void main(){ float h = clamp(vP.y,0.,1.); vec3 c = mix(hor, top, pow(h, .55)); if(vP.y<0.) c = hor;
      float s = dot(normalize(vP), normalize(sunDir)); c += sunCol * (smoothstep(1.-sunSize, 1.-sunSize*.6, s) + .35*pow(max(s,0.), 24.)*step(.001,sunSize));
      gl_FragColor = vec4(c,1.); }`,
}));
sky.userData.sky = true; scene.add(sky);

// ---------- lights ----------
const hemi = new THREE.HemisphereLight('#ffffff', '#ffffff', 1); scene.add(hemi);
const sun = new THREE.DirectionalLight('#ffffff', 2); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.03; sun.shadow.radius = 2;
scene.add(sun); scene.add(sun.target);
scene.fog = new THREE.Fog('#ffffff', 40, 600);

// ---------- world ----------
const DECK = 0;
const world = new THREE.Group(); scene.add(world);
const cv = (w, h, fn) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); fn(g, w, h); return c; };
const R0 = P.rng(7);
const brick = (base = [178, 74, 52], seed = 1) => cv(256, 256, (g) => { const r = P.rng(seed); g.fillStyle = '#e4d7c4'; g.fillRect(0, 0, 256, 256);
  for (let y = 0; y < 16; y++) for (let x = -1; x < 5; x++) { const v = (r() - 0.5) * 26, ox = (y % 2) * 32; g.fillStyle = `rgb(${base[0] + v},${base[1] + v * 0.6},${base[2] + v * 0.5})`; g.fillRect(x * 64 + ox + 3, y * 16 + 3, 58, 11); } });
const slabs = () => cv(256, 256, (g) => { g.fillStyle = '#d9d3c6'; g.fillRect(0, 0, 256, 256); const r = P.rng(3); for (let y = 0; y < 2; y++) for (let x = 0; x < 2; x++) { const v = (r() - 0.5) * 14; g.fillStyle = `rgb(${222 + v},${216 + v},${204 + v})`; g.fillRect(x * 128 + 4, y * 128 + 4, 120, 120); } });
const asphalt = () => cv(256, 256, (g) => { g.fillStyle = '#6b6f78'; g.fillRect(0, 0, 256, 256); const r = P.rng(9); for (let i = 0; i < 500; i++) { g.fillStyle = r() < 0.5 ? '#61656e' : '#757983'; g.fillRect(r() * 256, r() * 256, 3, 3); } });
const checker = (a, b, n = 8) => cv(256, 256, (g) => { for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { g.fillStyle = (x + y) % 2 ? a : b; g.fillRect(x * 256 / n, y * 256 / n, 256 / n, 256 / n); } g.strokeStyle = '#00000022'; g.lineWidth = 2; for (let i = 0; i <= n; i++) { g.beginPath(); g.moveTo(i * 256 / n, 0); g.lineTo(i * 256 / n, 256); g.moveTo(0, i * 256 / n); g.lineTo(256, i * 256 / n); g.stroke(); } });
const tiles = (col, line) => cv(256, 256, (g) => { g.fillStyle = col; g.fillRect(0, 0, 256, 256); g.strokeStyle = line; g.lineWidth = 4; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * 64, 0); g.lineTo(i * 64, 256); g.stroke(); } for (let i = 0; i <= 8; i++) { g.beginPath(); g.moveTo(0, i * 32); g.lineTo(256, i * 32); g.stroke(); } });
const stripes = (a, b) => cv(256, 256, (g) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? a : b; g.fillRect(i * 32, 0, 32, 256); } });
const signTex = (txt, bg, fg, w = 1024, h = 192, size = 120, border = '#e9c46a') => cv(w, h, (g) => { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.strokeStyle = border; g.lineWidth = 14; g.strokeRect(14, 14, w - 28, h - 28);
  g.font = `900 ${size}px "Arial Black", Arial`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = fg; g.fillText(txt, w / 2, h / 2 + 6); });
const basic = (c) => { const t = P.tex(c); t.colorSpace = THREE.SRGBColorSpace; return new THREE.MeshBasicMaterial({ map: t }); };
const MP = {
  brickR: texM(brick([186, 72, 48], 1), 1, 1), brickY: texM(brick([206, 160, 92], 2), 1, 1), brickB: texM(brick([150, 92, 70], 3), 1, 1),
  slab: texM(slabs(), 1, 1), asph: texM(asphalt(), 1, 1), stoneL: toon({ color: '#efe4cc' }), stoneD: toon({ color: '#d8c8a6' }),
  frame: toon({ color: '#ffffff' }), glass: toon({ color: '#7fb6e0' }), glassDark: toon({ color: '#2b3550' }), steel: toon({ color: '#9aa4ae' }), steelD: toon({ color: '#4a525c' }),
  red: toon({ color: '#e0302c' }), redD: toon({ color: '#b5221f' }), black: toon({ color: '#26242c' }), gold: toon({ color: '#e9c46a' }), white: toon({ color: '#f6f4ee' }),
  leaf: toon({ color: '#5fd53a' }), leafD: toon({ color: '#47b52a' }), trunk: toon({ color: '#7a4f2e' }), green: toon({ color: '#2f8f5b' }), teal: toon({ color: '#2fb3a5' }),
  floorK: texM(checker('#2f55c8', '#f3f1ea'), 1, 1), wallK: texM(tiles('#9fd3a2', '#7fb884'), 1, 1), wallY: texM(stripes('#f6e7a8', '#f0db8a'), 1, 1),
  cloth: texM(checker('#e0302c', '#ffffff', 6), 1, 1), wood: toon({ color: '#a8703f' }), woodD: toon({ color: '#7a4f2e' }), cream: toon({ color: '#f3ead6' }), pink: toon({ color: '#f29bb0' }),
  ocean: null,
};
const wrapRep = (m, rx_, ry_) => { m.map.wrapS = m.map.wrapT = THREE.RepeatWrapping; return m; };
// ---------------- STREET (origin) ----------------
const street = new THREE.Group(); world.add(street);
add(tbox(400, 0.2, 400, 6), MP.asph, 0, -0.1, 30, street, { cast: false });
add(tbox(120, 0.18, 4.4, 1.6), MP.slab, 0, 0.09, 0.7, street, { cast: false });            // near pavement
add(tbox(120, 0.18, 4.0, 1.6), MP.slab, 0, 0.09, 13.0, street, { cast: false });           // far pavement
for (const z of [2.95, 10.95]) add(box(120, 0.22, 0.18), MP.stoneD, 0, 0.11, z, street, { cast: false });  // kerbs
for (let x = -60; x < 60; x += 4) add(box(2, 0.012, 0.16), MP.white, x, 0.006, 7, street, { cast: false }); // lane dashes
// bank
const bank = new THREE.Group(); street.add(bank);
add(tbox(14, 8.4, 8, 2.4), MP.stoneL, 0, 4.2, -5.5, bank);
add(tbox(14.6, 0.6, 8.6, 2), MP.stoneD, 0, 0.3, -5.5, bank);                    // plinth
add(tbox(15, 0.7, 8.8, 2), MP.stoneD, 0, 8.6, -5.5, bank);                      // cornice
add(tbox(14.6, 0.35, 8.4, 2), MP.stoneD, 0, 3.7, -5.4, bank);                   // string course
for (const x of [-6.4, -4.9, -2.1, 5.4, 6.4]) { if (x === -4.9) continue; add(new THREE.CylinderGeometry(0.32, 0.36, 7.8, 14), MP.stoneD, x, 4.3, -1.3, bank); }
const bankSign = add(new THREE.PlaneGeometry(7.2, 1.35), basic(signTex('CITY BANK', '#1f3f7a', '#ffffff', 1024, 192, 128)), 0, 7.35, -1.43, bank, { cast: false });
// door
add(tbox(2.2, 3.6, 0.3, 2), MP.woodD, -4.0, 2.4, -1.45, bank); add(box(1.9, 3.3, 0.1), toon({ color: '#5a3424' }), -4.0, 2.25, -1.3, bank);
for (const s of [-1, 1]) add(new THREE.SphereGeometry(0.08, 8, 8), MP.gold, -4.0 + s * 0.18, 2.1, -1.22, bank);
// windows
const win = (x, y, w, h, parent, z = -1.45) => { add(box(w + 0.3, h + 0.3, 0.12), MP.frame, x, y, z, parent); add(box(w, h, 0.08), MP.glass, x, y, z + 0.05, parent, { cast: false }); add(box(0.08, h, 0.1), MP.frame, x, y, z + 0.08, parent); add(box(w, 0.08, 0.1), MP.frame, x, y + h * 0.15, z + 0.08, parent); };
for (const x of [-4.0, 0, 4.4]) win(x, 5.8, 1.5, 2.1, bank);
win(4.4, 2.4, 1.5, 2.3, bank);
// --- the cash machine (ATM) in the wall ---
const ATM = new THREE.Vector3(0.6, 0, -1.4);
const atm = new THREE.Group(); atm.position.copy(ATM); bank.add(atm);
add(tbox(1.7, 2.7, 0.35, 1), MP.steelD, 0, 1.45, 0, atm);
add(tbox(1.45, 2.4, 0.2, 1), MP.steel, 0, 1.42, 0.12, atm);
add(box(1.6, 0.12, 0.45), MP.steelD, 0, 2.5, 0.12, atm);                     // hood
const atmSign = add(new THREE.PlaneGeometry(1.4, 0.32), basic(signTex('CASH', '#e0302c', '#ffffff', 512, 120, 84, '#ffffff')), 0, 3.1, 0.19, atm, { cast: false });
const scrC = document.createElement('canvas'); scrC.width = 512; scrC.height = 340; const scrT = new THREE.CanvasTexture(scrC); scrT.colorSpace = THREE.SRGBColorSpace;
const screen = add(new THREE.PlaneGeometry(0.98, 0.65), new THREE.MeshBasicMaterial({ map: scrT }), 0, 2.02, 0.225, atm, { cast: false });
add(box(1.08, 0.75, 0.04), MP.black, 0, 2.02, 0.2, atm, { cast: false });
const padC = document.createElement('canvas'); padC.width = 384; padC.height = 384; const padT = new THREE.CanvasTexture(padC); padT.colorSpace = THREE.SRGBColorSpace;
const shelf = add(box(1.2, 0.08, 0.5), MP.steelD, 0, 1.36, 0.38, atm); shelf.rotation.x = 0.35;
const pad = add(new THREE.PlaneGeometry(0.66, 0.66), new THREE.MeshBasicMaterial({ map: padT }), -0.12, 1.42, 0.43, atm, { cast: false }); pad.rotation.x = -Math.PI / 2 + 0.35 + 0.6;
const slot = add(box(0.42, 0.06, 0.06), MP.black, 0.36, 1.62, 0.25, atm, { cast: false });
add(box(0.36, 0.1, 0.06), toon({ color: '#ffd84a' }), 0.36, 1.71, 0.25, atm, { cast: false });
add(box(0.8, 0.1, 0.08), MP.black, 0, 0.95, 0.25, atm, { cast: false }); // cash slot
// card prop (3D)
const cardC = cv(600, 380, (g) => { const p = new T.Pen(g); g.translate(0, -310); T.fxCard(p); });
const cardMesh = add(new THREE.PlaneGeometry(0.34, 0.215), new THREE.MeshBasicMaterial({ map: P.tex(cardC), side: THREE.DoubleSide, transparent: true }), 0, 0, 0, scene, { cast: false });
cardMesh.visible = false; cardMesh.userData.ndSkip = true;
// opening banner + ribbon
const banner = add(new THREE.PlaneGeometry(4.6, 0.95), basic(signTex('NOW OPEN!', '#ffd84a', '#e0302c', 1024, 210, 140, '#e0302c')), 0.6, 4.55, -1.0, bank, { cast: false });
const ribbon = add(box(4.6, 0.16, 0.05), MP.red, 0.6, 1.25, 0.4, bank, { cast: false });
const bow = add(new THREE.SphereGeometry(0.22, 12, 8), MP.red, 0.6, 1.25, 0.45, bank); bow.scale.set(1.6, 1, 0.6);
// neighbours: brick terraces
const terrace = (x0, x1, z, face = 1, seed = 1) => { const r = P.rng(seed); let x = x0;
  while (x < x1) { const w = 4.5 + r() * 2.5, h = 7 + r() * 4, mats = [MP.brickR, MP.brickY, MP.brickB], m = mats[Math.floor(r() * 3)];
    const g = new THREE.Group(); g.position.set(x + w / 2, 0, z); g.rotation.y = face > 0 ? 0 : Math.PI; street.add(g);
    add(tbox(w, h, 7, 2.2), m, 0, h / 2, -3.5, g); add(tbox(w + 0.3, 0.4, 7.4, 2), MP.stoneL, 0, h + 0.2, -3.5, g);
    for (let fl = 0; fl < Math.floor((h - 3.4) / 2.6) + 1; fl++) for (const s of [-1, 1]) win(s * w * 0.24, 4.4 + fl * 2.6, 0.9, 1.4, g, 0.03);
    const doorCol = ['#e0302c', '#2f6fd0', '#2fa39a', '#ffd84a', '#7b5ac9'][Math.floor(r() * 5)];
    add(box(1.1, 2.3, 0.12), toon({ color: doorCol }), -w * 0.22, 1.15, 0.05, g); add(box(1.4, 0.18, 0.25), MP.white, -w * 0.22, 2.4, 0.1, g);
    win(w * 0.18, 1.7, 1.5, 1.6, g, 0.03);
    // chimney stack
    add(tbox(1.0, 1.2, 0.8, 1), m, w * 0.3, h + 0.8, -2, g); for (const s of [-1, 1]) add(new THREE.CylinderGeometry(0.12, 0.14, 0.5, 8), toon({ color: '#c8704a' }), w * 0.3 + s * 0.25, h + 1.6, -2, g);
    x += w + 0.05; } };
terrace(-40, -7.1, -1.4, 1, 3); terrace(7.1, 44, -1.4, 1, 5); terrace(-44, 44, 15.2, -1, 8);
// lamp posts, phone box, trees, newsstand board
const lamps = [];
for (const x of [-10, 9.5, 22]) { const g = new THREE.Group(); g.position.set(x, 0.18, 2.45); street.add(g); add(new THREE.CylinderGeometry(0.08, 0.12, 4.6, 8), MP.black, 0, 2.3, 0, g); add(new THREE.CylinderGeometry(0.28, 0.2, 0.25, 8), MP.black, 0, 4.7, 0, g);
  const head = add(new THREE.SphereGeometry(0.3, 12, 10), new THREE.MeshBasicMaterial({ color: '#fff3c0' }), 0, 4.45, 0, g, { cast: false }); lamps.push(head); }
const phone = new THREE.Group(); phone.position.set(-8.6, 0.18, 0.4); street.add(phone);
add(tbox(1.05, 2.6, 1.05, 1), MP.red, 0, 1.3, 0, phone); add(tbox(1.15, 0.25, 1.15, 1), MP.redD, 0, 2.7, 0, phone); add(new THREE.CylinderGeometry(0.5, 0.58, 0.25, 4), MP.redD, 0, 2.9, 0, phone).rotation.y = Math.PI / 4;
for (const s of [0, 1]) { const p_ = add(box(0.7, 1.4, 0.02), MP.glassDark, 0, 1.4, 0.53, phone, { cast: false }); }
add(new THREE.PlaneGeometry(0.8, 0.16), basic(signTex('TELEPHONE', '#26242c', '#ffffff', 512, 100, 60, '#26242c')), 0, 2.55, 0.535, phone, { cast: false });
const tree = (x, z, s = 1, parent = street) => { const g = new THREE.Group(); g.position.set(x, 0.18, z); parent.add(g); add(new THREE.CylinderGeometry(0.16 * s, 0.22 * s, 2.6 * s, 8), MP.trunk, 0, 1.3 * s, 0, g);
  [[0, 3.4, 0, 1.4], [0.9, 3.0, 0.2, 1.0], [-0.8, 3.1, -0.1, 1.05], [0.2, 4.2, -0.2, 1.0]].forEach(([a, b, c, r], i) => add(new THREE.SphereGeometry(r * s, 14, 10), i % 2 ? MP.leafD : MP.leaf, a * s, b * s, c * s, g)); return g; };
tree(-14, 1.6, 1.15); tree(14.5, 1.6, 1.1); tree(-24, 13.5, 1.2); tree(5, 13.6, 1.1); tree(28, 13.2, 1.25);
const board = new THREE.Group(); board.position.set(-6.4, 0.18, 1.6); board.rotation.y = 0.35; street.add(board);
const boardFace = add(new THREE.PlaneGeometry(1.1, 1.45), basic(cv(300, 400, (g) => { g.fillStyle = '#fbf6e8'; g.fillRect(0, 0, 300, 400); g.strokeStyle = '#26242c'; g.lineWidth = 14; g.strokeRect(7, 7, 286, 386);
  g.fillStyle = '#26242c'; g.font = '900 44px Arial Black, Arial'; g.textAlign = 'center'; g.fillText('EVENING', 150, 80); g.fillText('NEWS', 150, 130); g.fillStyle = '#e0302c'; g.font = '900 96px Arial Black, Arial'; g.fillText('1967', 150, 250); g.fillStyle = '#26242c'; g.font = '900 36px Arial Black, Arial'; g.fillText('LONDON', 150, 330); })), 0, 0.95, 0.06, board, { cast: false });
add(box(1.2, 1.55, 0.08), MP.woodD, 0, 0.95, 0, board); board.rotation.x = -0.12;
// double-decker bus (generic red bus)
const bus = new THREE.Group(); street.add(bus);
add(tbox(8.5, 2.1, 2.5, 1), MP.red, 0, 1.45, 0, bus); add(tbox(8.5, 2.0, 2.5, 1), MP.red, 0, 3.5, 0, bus); add(tbox(8.6, 0.2, 2.55, 1), MP.cream, 0, 2.52, 0, bus);
add(tbox(8.3, 0.2, 2.45, 1), MP.redD, 0, 4.55, 0, bus);
for (const yy of [1.75, 3.6]) for (let i = 0; i < 5; i++) for (const s of [-1, 1]) add(box(1.3, 0.85, 0.04), MP.glassDark, -3.2 + i * 1.6, yy, s * 1.27, bus, { cast: false });
for (const x of [-2.8, 2.6]) for (const s of [-1, 1]) { const w_ = add(new THREE.CylinderGeometry(0.48, 0.48, 0.3, 16), MP.black, x, 0.48, s * 1.15, bus); w_.rotation.x = Math.PI / 2; }
bus.position.set(-30, 0, 9);
// ---------------- KITCHEN (x = 300) ----------------
const KX = 300, kitchen = new THREE.Group(); kitchen.position.set(KX, 0, 0); world.add(kitchen);
const fl = add(new THREE.PlaneGeometry(9, 9), MP.floorK, 0, 0.01, 0, kitchen, { cast: false }); fl.rotation.x = -Math.PI / 2; MP.floorK.map.wrapS = MP.floorK.map.wrapT = THREE.RepeatWrapping; MP.floorK.map.repeat.set(3, 3);
add(tbox(9, 4.6, 0.3, 1.2), MP.wallY, 0, 2.3, -3.2, kitchen); add(tbox(0.3, 4.6, 9, 1.2), MP.wallK, -4.4, 2.3, 0, kitchen); add(tbox(0.3, 4.6, 9, 1.2), MP.wallY, 4.4, 2.3, 0, kitchen);
add(tbox(9, 1.3, 0.34, 1), MP.wallK, 0, 0.65, -3.15, kitchen);                       // tiled dado
add(box(9, 0.12, 0.4), MP.white, 0, 1.32, -3.1, kitchen);
// window with a London view
const viewC = cv(512, 384, (g) => { const gr = g.createLinearGradient(0, 0, 0, 384); gr.addColorStop(0, '#3f86d9'); gr.addColorStop(1, '#a8d2f5'); g.fillStyle = gr; g.fillRect(0, 0, 512, 384);
  const r = P.rng(4); for (let i = 0; i < 9; i++) { const x = i * 60 - 10, h = 120 + r() * 120; g.fillStyle = ['#c26a4a', '#d9a066', '#a65a44'][i % 3]; g.fillRect(x, 384 - h, 58, h); g.fillStyle = '#26242c'; g.fillRect(x, 384 - h, 58, 8); g.fillStyle = '#fff3c0'; for (let k = 0; k < 3; k++) g.fillRect(x + 12 + (k % 2) * 22, 384 - h + 30 + k * 34, 12, 16); }
  g.fillStyle = '#fff'; for (const [x, y] of [[90, 70], [330, 50]]) { g.beginPath(); g.arc(x, y, 26, 0, 7); g.arc(x + 30, y - 10, 30, 0, 7); g.arc(x + 62, y, 24, 0, 7); g.fill(); } });
add(new THREE.PlaneGeometry(2.4, 1.7), new THREE.MeshBasicMaterial({ map: P.tex(viewC) }), 1.6, 2.6, -3.03, kitchen, { cast: false });
add(box(2.7, 0.15, 0.2), MP.white, 1.6, 3.5, -3.0, kitchen); add(box(2.7, 0.15, 0.3), MP.white, 1.6, 1.7, -3.0, kitchen); for (const s of [-1, 0, 1]) add(box(0.12, 1.8, 0.2), MP.white, 1.6 + s * 1.3, 2.6, -3.0, kitchen);
add(box(0.06, 1.7, 0.18), MP.white, 1.6, 2.6, -2.98, kitchen); add(box(2.4, 0.06, 0.18), MP.white, 1.6, 2.6, -2.98, kitchen);
// curtains
for (const s of [-1, 1]) add(tbox(0.55, 2.1, 0.12, 0.5), MP.cloth, 1.6 + s * 1.55, 2.55, -2.9, kitchen);
// calendar + clock
add(new THREE.PlaneGeometry(0.9, 1.15), basic(cv(300, 380, (g) => { g.fillStyle = '#fff'; g.fillRect(0, 0, 300, 380); g.fillStyle = '#e0302c'; g.fillRect(0, 0, 300, 110); g.fillStyle = '#fff'; g.font = '900 60px Arial Black, Arial'; g.textAlign = 'center'; g.fillText('JUNE', 150, 80);
  g.fillStyle = '#26242c'; g.font = '900 120px Arial Black, Arial'; g.fillText('1967', 150, 270); g.strokeStyle = '#26242c'; g.lineWidth = 12; g.strokeRect(6, 6, 288, 368); })), -1.7, 2.75, -3.03, kitchen, { cast: false });
const clockC = cv(256, 256, (g) => { g.fillStyle = '#fff'; g.beginPath(); g.arc(128, 128, 120, 0, 7); g.fill(); g.lineWidth = 14; g.strokeStyle = '#e0302c'; g.stroke(); g.fillStyle = '#26242c'; for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; g.fillRect(128 + Math.cos(a) * 92 - 5, 128 + Math.sin(a) * 92 - 5, 10, 10); }
  g.lineWidth = 10; g.strokeStyle = '#26242c'; g.lineCap = 'round'; g.beginPath(); g.moveTo(128, 128); g.lineTo(128, 60); g.moveTo(128, 128); g.lineTo(175, 150); g.stroke(); });
add(new THREE.CircleGeometry(0.42, 32), new THREE.MeshBasicMaterial({ map: P.tex(clockC) }), -0.2, 3.65, -3.03, kitchen, { cast: false });
// table + cloth + tea set
const TBL = new THREE.Vector3(KX, 0, 0.2);
add(tbox(2.4, 0.12, 1.3, 1), MP.cloth, 0, 1.02, 0.2, kitchen); add(tbox(2.5, 0.35, 1.4, 1), MP.cloth, 0, 0.88, 0.2, kitchen);
for (const sx of [-1, 1]) for (const sz of [-1, 1]) add(new THREE.CylinderGeometry(0.06, 0.06, 0.9, 8), MP.woodD, sx * 1.05, 0.45, 0.2 + sz * 0.5, kitchen);
const cupMat = toon({ color: '#ffffff' });
const cups = [[-0.55, 0.35], [0.55, 0.3]].map(([x, z]) => { const g = new THREE.Group(); g.position.set(x, 1.08, z); kitchen.add(g); add(new THREE.CylinderGeometry(0.13, 0.1, 0.17, 14), cupMat, 0, 0.085, 0, g); add(new THREE.CylinderGeometry(0.2, 0.2, 0.02, 16), cupMat, 0, 0, 0, g); const h = add(new THREE.TorusGeometry(0.06, 0.02, 6, 12), cupMat, 0.15, 0.09, 0, g); return g; });
const pot = new THREE.Group(); pot.position.set(0, 1.08, -0.05); kitchen.add(pot); add(new THREE.SphereGeometry(0.26, 16, 12), MP.pink, 0, 0.22, 0, pot); add(new THREE.CylinderGeometry(0.03, 0.05, 0.3, 8), MP.pink, 0.3, 0.28, 0, pot).rotation.z = -0.9; add(new THREE.SphereGeometry(0.06, 8, 8), MP.white, 0, 0.5, 0, pot);
// chairs
for (const s of [-1, 1]) { const g = new THREE.Group(); g.position.set(s * 1.75, 0, 0.0); kitchen.add(g); add(tbox(0.7, 0.1, 0.7, 1), MP.wood, 0, 0.6, 0, g); add(tbox(0.1, 1.0, 0.7, 1), MP.wood, s * 0.32, 1.1, 0, g); for (const a of [-1, 1]) for (const b of [-1, 1]) add(box(0.07, 0.6, 0.07), MP.woodD, a * 0.28, 0.3, b * 0.28, g); }
// counter + cabinets + fridge + pendant
add(tbox(1.1, 1.15, 5.6, 1), MP.teal, -3.75, 0.58, -0.2, kitchen); add(tbox(1.2, 0.1, 5.7, 1), MP.white, -3.75, 1.2, -0.2, kitchen);
for (let i = 0; i < 4; i++) add(box(0.04, 0.9, 1.2), toon({ color: '#28a093' }), -3.18, 0.6, -2.2 + i * 1.35, kitchen);
add(tbox(0.8, 0.9, 5.6, 1), MP.teal, -3.95, 3.0, -0.2, kitchen);
const fridge = add(new THREE.CapsuleGeometry(0.6, 1.6, 6, 14), toon({ color: '#f6efe0' }), 3.5, 1.4, -2.2, kitchen); fridge.scale.set(1, 1, 0.8);
add(box(0.06, 0.6, 0.06), MP.steel, 2.95, 1.6, -1.75, kitchen);
add(new THREE.CylinderGeometry(0.01, 0.01, 1.2, 4), MP.black, 0, 4.0, 0.2, kitchen); add(new THREE.ConeGeometry(0.45, 0.4, 16, 1, true), MP.red, 0, 3.3, 0.2, kitchen);
const bulb = add(new THREE.SphereGeometry(0.12, 10, 8), new THREE.MeshBasicMaterial({ color: '#fff3c0' }), 0, 3.12, 0.2, kitchen, { cast: false });
// jars shelf
add(box(1.8, 0.08, 0.35), MP.wood, 3.3, 2.75, -2.9, kitchen); [['#e0302c', 2.75], ['#ffd84a', 3.2], ['#2f6fd0', 3.65], ['#2fa39a', 4.05]].forEach(([c, x]) => add(new THREE.CylinderGeometry(0.14, 0.14, 0.34, 12), toon({ color: c }), x - 0.2, 2.96, -2.85, kitchen));
// ---------------- GLOBE (x = -300) ----------------
const GX = -300, GY = 20, GR = 5;
const LAND = [ // rough continents as lon/lat polygons
  [[-165, 65], [-140, 70], [-95, 72], [-70, 62], [-55, 50], [-75, 35], [-82, 25], [-97, 18], [-105, 22], [-118, 33], [-125, 48], [-140, 58]],
  [[-80, 10], [-60, 8], [-35, -6], [-40, -22], [-58, -38], [-70, -54], [-75, -40], [-80, -5]],
  [[-10, 36], [10, 37], [32, 31], [43, 12], [51, 11], [40, -15], [35, -33], [20, -35], [12, -18], [8, 4], [-8, 5], [-17, 15], [-17, 25]],
  [[-10, 43], [-9, 52], [-3, 58], [5, 62], [20, 70], [40, 68], [70, 74], [110, 76], [140, 72], [170, 66], [160, 58], [140, 45], [125, 40], [122, 30], [108, 20], [100, 8], [95, 16], [88, 22], [78, 8], [72, 20], [60, 25], [48, 30], [36, 36], [28, 41], [15, 45], [3, 43]],
  [[114, -22], [125, -14], [137, -12], [146, -18], [153, -28], [148, -38], [138, -35], [130, -32], [116, -34]],
  [[-8, 50], [-5, 58], [1, 58], [2, 51]], [[-52, 82], [-20, 82], [-22, 70], [-45, 60], [-55, 70]],
];
const globeC = cv(1024, 512, (g) => { g.fillStyle = '#2f7fd6'; g.fillRect(0, 0, 1024, 512); g.fillStyle = '#3d8ee0'; for (let y = 0; y < 512; y += 24) g.fillRect(0, y, 1024, 3);
  for (const poly of LAND) { g.beginPath(); poly.forEach(([lo, la], i) => { const x = (lo + 180) / 360 * 1024, y = (90 - la) / 180 * 512; i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.closePath(); g.fillStyle = '#5fd53a'; g.fill(); g.lineWidth = 6; g.strokeStyle = '#26242c'; g.stroke(); }
  g.fillStyle = '#f4f6fa'; g.fillRect(0, 0, 1024, 26); g.fillRect(0, 486, 1024, 26); });
const globe = new THREE.Group(); globe.position.set(GX, GY, 0); world.add(globe);
const gTex = P.tex(globeC); const globeMesh = add(new THREE.SphereGeometry(GR, 48, 32), toon({ map: gTex }), 0, 0, 0, globe, { cast: false });
const ll2v = (lo, la, r = GR) => { const phi = (90 - la) * Math.PI / 180, th = (lo + 180) * Math.PI / 180; return new THREE.Vector3(-r * Math.sin(phi) * Math.cos(th), r * Math.cos(phi), r * Math.sin(phi) * Math.sin(th)); };
const PIN_SITES = [[-0.1, 51.6], [2.3, 48.9], [13.4, 52.5], [-3.7, 40.4], [12.5, 41.9], [18, 59.3], [-74, 40.7], [-87.6, 41.9], [-118, 34], [-99, 19.4], [-46.6, -23.5], [-58.4, -34.6], [139.7, 35.7], [116.4, 39.9], [121.5, 31.2], [77.2, 28.6], [72.8, 19], [151.2, -33.9], [144.9, -37.8], [28, -26.2], [31.2, 30], [3.4, 6.5], [37.6, 55.7], [-79.4, 43.7], [-123, 49.3], [103.8, 1.3], [55.3, 25.2], [-70.6, -33.4], [18.4, -33.9], [100.5, 13.7], [126.9, 37.5], [-95.4, 29.8], [-80.2, 25.8], [4.9, 52.4], [10.7, 59.9], [24.9, 60.2], [36.8, -1.3], [46.7, 24.7], [90.4, 23.8], [174.8, -36.8]];
const pins = PIN_SITES.map(([lo, la], i) => { const g = new THREE.Group(); const v = ll2v(lo, la); g.position.copy(v); g.lookAt(v.clone().multiplyScalar(2)); globe.add(g);
  const st = add(new THREE.CylinderGeometry(0.03, 0.03, 0.5, 6), MP.white, 0, 0, 0.25, g); st.rotation.x = Math.PI / 2; add(new THREE.SphereGeometry(0.14, 10, 8), i === 0 ? MP.red : MP.gold, 0, 0, 0.55, g); g.scale.setScalar(0.0001); return g; });
// globe "space" backdrop: stars
{ const n = 500, pos = new Float32Array(n * 3), r = P.rng(5); for (let i = 0; i < n; i++) { const a = r() * 6.283, b = (r() - 0.5) * 3, d = 120; pos.set([GX + Math.cos(a) * d, GY + b * 50, Math.sin(a) * d], i * 3); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); const st = new THREE.Points(geo, new THREE.PointsMaterial({ color: '#ffffff', size: 2.2, sizeAttenuation: false, fog: false })); st.userData.ndSkip = true; world.add(st); }
// clouds: painted billboards far away (no fog, no ink)
const clouds = [];
{ const r = P.rng(90);
  for (let i = 0; i < 12; i++) {
    const c = document.createElement('canvas'); c.width = 600; c.height = 400; const pen = new T.Pen(c.getContext('2d')); pen.ol = 0;
    pen.g.translate(300, 200); pen.g.scale(1.4, 1.2); pen.g.translate(-300, -200); T.fxCloud(pen, i + 1);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 0.667), new THREE.MeshBasicMaterial({ map: P.tex(c), transparent: true, fog: false, depthWrite: false }));
    const a = -Math.PI / 2 + (r() - 0.5) * 2.6, d = 420 + r() * 200; m.position.set(Math.cos(a) * d, 90 + r() * 120, Math.sin(a) * d); m.scale.setScalar(90 + r() * 80);
    m.userData.ndSkip = true; m.renderOrder = -1; scene.add(m); clouds.push(m);
  } }

// ---------- cards ----------
const CW = 1200, CH = 2000, CM = 2.25; // canvas px, card height in metres (design 600x1000 -> 2.25 m)
const cardGeo = new THREE.PlaneGeometry(CM * 0.6, CM); cardGeo.translate(0, CM / 2 - CM * 0.025, 0);
const blobTex0 = 0;
const blobTex = P.tex(P.radial('20,14,30', 0.6));
class Card {
  constructor(scale = 1) {
    [this.c, this.g] = (() => { const c = document.createElement('canvas'); c.width = CW; c.height = CH; return [c, c.getContext('2d')]; })();
    this.t = new THREE.CanvasTexture(this.c); this.t.colorSpace = THREE.SRGBColorSpace; this.t.anisotropy = 4;
    this.mat = new THREE.MeshBasicMaterial({ map: this.t, transparent: true, alphaTest: 0.02, side: THREE.DoubleSide, fog: true });
    this.mesh = new THREE.Mesh(cardGeo, this.mat); this.mesh.userData.nd = cardNd(this.t); this.mesh.castShadow = true;
    this.mesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: this.t, alphaTest: 0.5 });
    this.blob = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false, fog: true }));
    this.blob.rotation.x = -Math.PI / 2; this.blob.userData.ndSkip = true; this.blob.renderOrder = 1;
    scene.add(this.mesh); scene.add(this.blob); this.key = ''; this.mesh.visible = this.blob.visible = false;
  }
  draw(key, fn) {
    if (key === this.key) return; this.key = key;
    const g = this.g; g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, CW, CH); g.setTransform(CW / 600, 0, 0, CH / 1000, 0, 0);
    const p = new T.Pen(g); fn(p); this.t.needsUpdate = true;
  }
}
const cards = []; const getCard = (i) => cards[i] || (cards[i] = new Card());

// ---------- render targets & post ----------
const rtColor = new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType });
const rtNd = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
const rtInk = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType });
const fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), fsGeo = new THREE.PlaneGeometry(2, 2);
const fs = (mat) => { const s = new THREE.Scene(); s.add(new THREE.Mesh(fsGeo, mat)); return s; };
const inkU = { col: { value: rtColor.texture }, nd: { value: rtNd.texture }, res: { value: new THREE.Vector2(W, H) }, px: { value: 1.6 }, fogCol: { value: new THREE.Color() },
  sat: { value: 1.08 }, lift: { value: new THREE.Color(0, 0, 0) }, gain: { value: new THREE.Color(1, 1, 1) }, vig: { value: 0.22 }, flash: { value: 0 } };
const inkScene = fs(new THREE.ShaderMaterial({ uniforms: inkU, vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
  fragmentShader: `uniform sampler2D col, nd; uniform vec2 res; uniform float px, sat, vig, flash; uniform vec3 fogCol, lift, gain; varying vec2 vUv;
  float edgeAt(vec2 uv, float r){
    vec4 c = texture2D(nd, uv); if (dot(c.rgb,c.rgb) < .01) return 0.; float d = c.a; vec3 n = c.rgb*2.-1.;
    float e = 0.; float rr = r * clamp(7./d, .62, 1.25);
    for (int i=0;i<16;i++){ float a = float(i)*.785398 + (i>7 ? .39 : 0.); float k = i>7 ? .5 : 1.;
      vec2 o = vec2(cos(a), sin(a))*rr*k/res; vec4 s = texture2D(nd, uv+o);
      float ds = s.a; bool card = dot(s.rgb,s.rgb) < .01;
      if (card && ds > 0.) continue;            // character cards: never outlined by the world ink
      if (card) ds = 1e4;                        // sky
      vec3 ns = s.rgb*2.-1.;
      e = max(e, smoothstep(.006, .02, (ds - d)/d));                           // depth jump, near side only
      if (!card && abs(ds-d)/d < .06) e = max(e, smoothstep(.88, .72, dot(n, ns)) * .9); // crease
    }
    return e * (1. - smoothstep(140., 520., d)*.8);
  }
  void main(){
    vec3 c = texture2D(col, vUv).rgb;
    float e = edgeAt(vUv, px);
    c = mix(c, vec3(.012,.01,.014), e);
    if (flash < -0.5) c = vec3(e);
    float l = dot(c, vec3(.299,.587,.114)); c = mix(vec3(l), c, sat);
    c = c*gain + lift;
    vec2 q = vUv-.5; c *= 1. - vig*dot(q*vec2(1.,.75), q*vec2(1.,.75))*2.2;
    c = mix(c, vec3(1.), flash);
    gl_FragColor = vec4(c,1.); }` }));
const dofU = { src: { value: rtInk.texture }, nd: { value: rtNd.texture }, res: { value: new THREE.Vector2(W, H) }, focus: { value: 5 }, cinf: { value: 0 }, near: { value: 1 } };
const dofScene = fs(new THREE.ShaderMaterial({ uniforms: dofU, vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
  fragmentShader: `uniform sampler2D src, nd; uniform vec2 res; uniform float focus, cinf, near; varying vec2 vUv;
  float coc(vec2 uv){ float d = texture2D(nd, uv).a; if (d <= 0.) d = 2000.; float k = 1. - focus/d; return k > 0. ? cinf*k : min(-k*cinf*near, cinf*1.4); }
  void main(){
    float c0 = coc(vUv);
    if (cinf < .5 || c0 < .6) { gl_FragColor = linearToOutputTexel(vec4(texture2D(src, vUv).rgb, 1.)); return; }
    vec3 acc = vec3(0.); float wsum = 0.;
    for (int i=0;i<48;i++){ float fi = float(i); float r = sqrt((fi+.5)/48.); float a = fi*2.39996;
      vec2 o = vec2(cos(a), sin(a))*r*c0/res; float cs = coc(vUv+o);
      float w = smoothstep(r*c0-1.5, r*c0+.5, cs + .5);
      acc += texture2D(src, vUv+o).rgb*w; wsum += w; }
    gl_FragColor = linearToOutputTexel(vec4(acc/max(wsum,1e-3), 1.)); }` }));
// final copy with sRGB handled by the renderer output (we render to screen with linear->sRGB in the shader chunk)
dofScene.children[0].material.toneMapped = false;

// ---------- per-frame state ----------
const tmpV = new THREE.Vector3();
function applyLight(L, f) {
  hemi.color.set(L.sky); hemi.groundColor.set(L.ground); hemi.intensity = L.hemi;
  sun.color.set(L.sun); sun.intensity = L.sunI;
  scene.fog.color.set(L.fog); scene.fog.near = L.fogNear; scene.fog.far = L.fogFar;
  skyU.top.value.set(L.skyTop); skyU.hor.value.set(L.skyHor); skyU.sunCol.value.set(L.sunDisc || '#000'); skyU.sunSize.value = L.sunSize || 0;
  inkU.sat.value = L.sat; inkU.gain.value.set(L.gain || '#ffffff'); inkU.lift.value.set(L.lift || '#000000');
}
function placeSun(L, focus) {
  // sun direction from azimuth/elevation in world space
  const az = rx(L.az), el = rx(L.el); tmpV.set(Math.cos(el) * Math.cos(az), Math.sin(el), Math.cos(el) * Math.sin(az));
  skyU.sunDir.value.copy(tmpV);
  sun.position.copy(focus).addScaledVector(tmpV, 80); sun.target.position.copy(focus);
  const ext = L.shadowExt || 30, sc = sun.shadow.camera; sc.left = -ext; sc.right = ext; sc.top = ext; sc.bottom = -ext; sc.near = 1; sc.far = 200; sc.updateProjectionMatrix();
}

const scrG = scrC.getContext('2d'), padG = padC.getContext('2d'); let scrKey = '', padKey = '';
function drawScreen(st) {
  const k = JSON.stringify(st); if (k === scrKey) return; scrKey = k; const g = scrG, W_ = 512, H_ = 340;
  const bg = st.mode === 'wrong' || st.mode === 'retained' ? '#3a0f14' : '#0f3a2a', fg = st.mode === 'wrong' || st.mode === 'retained' ? '#ff6b5c' : '#7dffb0';
  g.fillStyle = bg; g.fillRect(0, 0, W_, H_); g.fillStyle = '#ffffff10'; for (let y = 0; y < H_; y += 6) g.fillRect(0, y, W_, 2);
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = fg; g.shadowColor = fg; g.shadowBlur = 14;
  const T_ = (t, y, s) => { g.font = `900 ${s}px "Arial Black", Arial`; g.fillText(t, W_ / 2, y); };
  if (st.mode === 'pin') { T_(st.title || 'ENTER PIN', 70, 46); const n = st.total, w = n > 4 ? 62 : 80, x0 = W_ / 2 - (n - 1) * (w + 12) / 2;
    for (let i = 0; i < n; i++) { const x = x0 + i * (w + 12); g.lineWidth = 6; g.strokeStyle = fg; g.strokeRect(x - w / 2, 150, w, 90); if (i < st.n) { g.beginPath(); g.arc(x, 195, 18, 0, 7); g.fill(); } else if (st.q) { g.font = '900 60px Arial Black'; g.fillText('?', x, 198); } } }
  else if (st.mode === 'wrong') { T_('WRONG PIN', 90, 58); T_('TRIES LEFT: ' + st.left, 200, 44); for (let i = 0; i < 3; i++) { g.font = '900 54px Arial Black'; g.fillText(i < 3 - st.left ? 'X' : '•', W_ / 2 - 90 + i * 90, 280); } }
  else if (st.mode === 'retained') { T_('CARD', 100, 70); T_('RETAINED', 180, 70); g.font = '900 40px Arial Black'; g.fillText('CALL YOUR BANK', W_ / 2, 270); }
  else if (st.mode === 'follow') { T_('FOLLOW', 110, 84); T_('FOR MORE', 205, 60); g.font = '900 34px Arial Black'; g.fillText('MONEY SECRETS', W_ / 2, 285); }
  else if (st.mode === 'welcome') { T_('WELCOME', 120, 74); g.font = '900 40px Arial Black'; g.fillText('INSERT CARD', W_ / 2, 230); }
  g.shadowBlur = 0; scrT.needsUpdate = true;
}
function drawPad(hi) {
  const k = String(hi); if (k === padKey) return; padKey = k; const g = padG; g.fillStyle = '#4a525c'; g.fillRect(0, 0, 384, 384);
  const keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'X', '0', 'OK'];
  keys.forEach((t, i) => { const x = 28 + (i % 3) * 114, y = 16 + Math.floor(i / 3) * 90, on = hi === t; g.fillStyle = '#1d1d24'; g.fillRect(x + 4, y + 6, 100, 78);
    g.fillStyle = on ? '#ffd84a' : t === 'X' ? '#e0302c' : t === 'OK' ? '#2fbf5a' : '#e9edf2'; g.fillRect(x, y, 100, 76); g.fillStyle = '#1d1d24'; g.font = `900 ${t.length > 1 ? 34 : 46}px Arial Black`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(t, x + 50, y + 40); });
  padT.needsUpdate = true;
}
function worldState(S, f) {
  drawScreen(S.screen || { mode: 'welcome' }); drawPad(S.key ?? '');
  banner.visible = !!S.opening; ribbon.visible = bow.visible = S.opening === 'ribbon';
  bus.position.x = S.busX ?? -60;
  pins.forEach((p, i) => p.scale.setScalar(Math.max(0.0001, S.pins ? S.pins(i) : 0.0001)));
  globe.rotation.y = S.globeRot || 0;
  for (const l of lamps) l.material.color.set(S.lampsOn ? '#ffd66b' : '#f3eee0');
  if (S.card) { cardMesh.visible = true; const c = S.card; cardMesh.position.set(c.x, c.y, c.z); cardMesh.rotation.set(c.rx || 0, c.ry || 0, c.rz || 0); cardMesh.scale.set(c.s || 1, c.s || 1, 1); } else cardMesh.visible = false;
  cups[1].position.y = 1.08 + (S.cupLift || 0);
}

function drawActors(list, cam) {
  cards.forEach((c) => { c.mesh.visible = c.blob.visible = false; });
  list.forEach((a, i) => {
    const c = getCard(i);
    c.draw(a.key, a.draw);
    c.mesh.visible = true; c.mesh.position.set(a.x, a.y, a.z);
    const s = a.s || 1; c.mesh.scale.set(s * (a.flip ? -1 : 1), s, s);
    c.mesh.rotation.set(0, Math.atan2(cam.position.x - a.x, cam.position.z - a.z) + (a.yaw || 0), a.roll || 0);
    c.mat.color.set(a.tint || '#ffffff'); c.mat.opacity = a.alpha ?? 1;
    c.mesh.castShadow = a.shadow !== false;
    c.mesh.renderOrder = a.order || 2;
    if (a.blob !== false && a.y < DECK + 0.5) { c.blob.visible = true; c.blob.position.set(a.x, (a.ground ?? DECK) + 0.02, a.z); c.blob.scale.set(0.95 * s, 0.6 * s, 1); }
  });
}

const swapForNd = (on) => {
  scene.traverse((o) => {
    if (!o.isMesh) return;
    if (on) {
      o.userData.mat0 = o.material;
      if (o.userData.ndSkip) { o.userData.vis0 = o.visible; o.visible = false; return; }
      if (o === sky || o.userData.sky) { o.userData.vis0 = o.visible; o.visible = false; return; }
      o.material = o.userData.nd || ndMat;
    } else {
      o.material = o.userData.mat0; if (o.userData.vis0 !== undefined) { o.visible = o.userData.vis0; delete o.userData.vis0; }
    }
  });
};

window.renderFrame = (f) => {
  const S = shotAt(f), L = lightFor(S, f), C = camAt(f);
  applyLight(L, f);
  camera.position.set(...C.pos); camera.up.set(0, 1, 0); camera.lookAt(...C.look); camera.rotateZ(rx(C.roll || 0));
  camera.fov = C.fov; camera.updateProjectionMatrix(); camera.updateMatrixWorld();
  const W_ = worldAt(f); worldState(W_, f);
  placeSun(L, new THREE.Vector3(...(C.shadowAt || C.look)));
  drawActors([...actorsAt(f, T), ...fxAt(f, T)], camera);
  window.__extra && window.__extra(f);
  sky.position.copy(camera.position);
  for (const c of clouds) c.quaternion.copy(camera.quaternion);
  // pass A: colour
  renderer.setRenderTarget(rtColor); renderer.setClearColor(0x000000, 1); renderer.clear(); renderer.render(scene, camera);
  // pass B: normal + depth
  const fog = scene.fog; scene.fog = null; const sm = renderer.shadowMap.enabled; renderer.shadowMap.enabled = false; renderer.shadowMap.autoUpdate = false;
  swapForNd(true); renderer.setRenderTarget(rtNd); renderer.setClearColor(0x000000, 0); renderer.clear(); renderer.render(scene, camera); swapForNd(false);
  scene.fog = fog; renderer.shadowMap.enabled = sm; renderer.shadowMap.autoUpdate = true;
  if (window.DEBUG_ND) { const dm = new THREE.MeshBasicMaterial({ map: rtNd.texture }); const ds = fs(dm); renderer.setRenderTarget(null); renderer.render(ds, fsCam); return true; }
  // ink + grade
  const D = dofAt(f);
  inkU.px.value = 2.5; inkU.flash.value = window.DEBUG_E ? -1 : (C.flash || 0); inkU.vig.value = L.vig ?? 0.22;
  renderer.setRenderTarget(rtInk); renderer.render(inkScene, fsCam);
  // lens
  dofU.focus.value = D.focus; dofU.cinf.value = D.cinf; dofU.near.value = D.near ?? 1;
  renderer.setRenderTarget(null); renderer.render(dofScene, fsCam);
  return true;
};
window.TOTAL = TOTAL;
window.ready = true;
