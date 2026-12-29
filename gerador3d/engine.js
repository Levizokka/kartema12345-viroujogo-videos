import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';

const W = 1080, H = 1920;
const gl = new THREE.WebGLRenderer({antialias: true, preserveDrawingBuffer: true});
gl.setSize(W, H); gl.setPixelRatio(1);
gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.PCFSoftShadowMap;
gl.toneMapping = THREE.ACESFilmicToneMapping; gl.toneMappingExposure = 1.05;
gl.outputColorSpace = THREE.SRGBColorSpace;
const out = document.createElement('canvas'); out.width = W; out.height = H;
const ctx = out.getContext('2d');
document.body.appendChild(out);

const scene = new THREE.Scene();
const pm = new THREE.PMREMGenerator(gl);
scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = 0.55;
const cam = new THREE.PerspectiveCamera(30, W / H, 0.1, 200);

const sun = new THREE.DirectionalLight('#fff1dc', 2.4);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = 6; sun.shadow.bias = -0.0004;
Object.assign(sun.shadow.camera, {left: -7, right: 7, top: 8, bottom: -2, near: 1, far: 30});
scene.add(sun, sun.target);
const rim = new THREE.DirectionalLight('#ffd0a0', 1.1); rim.position.set(4, 4, -3); scene.add(rim);
const hemi = new THREE.HemisphereLight('#fff6ea', '#c89a6e', 0.5); scene.add(hemi);

const matCache = {};
function M(c, o = {}) {
  const k = c + JSON.stringify(o);
  if (!o.map && matCache[k]) return matCache[k];
  const m = new THREE.MeshPhysicalMaterial({color: c, roughness: 0.55, clearcoat: 0.25, clearcoatRoughness: 0.5, ...o});
  if (!o.map) matCache[k] = m;
  return m;
}
const BASIC = c => new THREE.MeshBasicMaterial({color: c});
function add(geo, mat, x = 0, y = 0, z = 0, parent) {
  const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true;
  (parent || scene).add(m); return m;
}
const RB = (w, h, d, r = 0.08) => new RoundedBoxGeometry(w, h, d, 4, Math.min(r, w / 2, h / 2, d / 2));
const SPH = (r, a = 32, b = 24, ...rest) => new THREE.SphereGeometry(r, a, b, ...rest);
const CAP = (r, l) => new THREE.CapsuleGeometry(r, l, 8, 20);
const CYL = (a, b, h, n = 32, ...rest) => new THREE.CylinderGeometry(a, b, h, n, ...rest);

function canvasTex(w, h, draw, srgb = true) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8; return t;
}
function rng(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }

function textTex(txt, bg, fg, w = 1024, h = 256, font = 'bold 150px Arial Black, Arial') {
  return canvasTex(w, h, (g) => {
    g.fillStyle = bg; g.fillRect(0, 0, w, h);
    g.fillStyle = fg; g.font = font; g.textAlign = 'center'; g.textBaseline = 'middle';
    let size = parseInt(font.match(/(\d+)px/)[1]);
    while (size > 30) { g.font = font.replace(/\d+px/, size + 'px'); if (g.measureText(txt).width < w * 0.9) break; size -= 6; }
    g.fillText(txt, w / 2, h / 2 + 6);
  });
}

// ---------------- frutas ----------------
const FRUITS = {
  morango: {base: '#e8323f', w: 0.62, h: 0.66, faceZ: 0.5, eyeY: 0.1, shape: 'morango'},
  abacaxi: {base: '#e9a93a', w: 0.56, h: 0.72, faceZ: 0.5, eyeY: 0.08, shape: 'oval'},
  laranja: {base: '#f39a1e', w: 0.62, h: 0.6, faceZ: 0.55, eyeY: 0.08, shape: 'esfera'},
  limao: {base: '#7cc242', w: 0.6, h: 0.56, faceZ: 0.54, eyeY: 0.06, shape: 'esfera'},
  maca: {base: '#d7263d', w: 0.64, h: 0.6, faceZ: 0.56, eyeY: 0.06, shape: 'maca'},
  pera: {base: '#b5cf3b', w: 0.56, h: 0.7, faceZ: 0.5, eyeY: 0.0, shape: 'pera'},
  melancia: {base: '#3d8c3a', w: 0.66, h: 0.62, faceZ: 0.6, eyeY: 0.06, shape: 'esfera'},
  uva: {base: '#7b3fa0', w: 0.58, h: 0.6, faceZ: 0.53, eyeY: 0.06, shape: 'esfera'},
  coco: {base: '#7a5230', w: 0.62, h: 0.6, faceZ: 0.56, eyeY: 0.06, shape: 'esfera'},
  pessego: {base: '#f6a57a', w: 0.62, h: 0.6, faceZ: 0.56, eyeY: 0.06, shape: 'esfera'},
};
const texCache = {};
function fruitTex(kind) {
  if (texCache[kind]) return texCache[kind];
  const f = FRUITS[kind], R = rng(kind.length * 977 + 13);
  const map = canvasTex(1024, 512, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, f.base); gr.addColorStop(1, shade(f.base, -0.25)); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    if (kind === 'morango') { for (let i = 0; i < 520; i++) { const x = R() * w, y = 40 + R() * (h - 60); g.fillStyle = 'rgba(120,10,20,0.45)'; g.beginPath(); g.ellipse(x, y, 9, 12, 0, 0, 7); g.fill(); g.fillStyle = '#f7e27a'; g.beginPath(); g.ellipse(x, y, 4, 6, 0, 0, 7); g.fill(); } }
    if (kind === 'abacaxi') { g.strokeStyle = 'rgba(120,70,10,0.8)'; g.lineWidth = 6; for (let i = -20; i < 40; i++) { g.beginPath(); g.moveTo(i * 48, 0); g.lineTo(i * 48 + h, h); g.stroke(); g.beginPath(); g.moveTo(i * 48, h); g.lineTo(i * 48 + h, 0); g.stroke(); }
      for (let i = -20; i < 40; i++) for (let j = 0; j < 12; j++) { g.fillStyle = 'rgba(90,50,5,0.7)'; g.beginPath(); g.arc(i * 48 + (j % 2) * 24, j * 48 + 24, 5, 0, 7); g.fill(); } }
    if (kind === 'laranja' || kind === 'limao' || kind === 'pessego') { for (let i = 0; i < 3000; i++) { g.fillStyle = `rgba(0,0,0,${0.05 + R() * 0.06})`; g.beginPath(); g.arc(R() * w, R() * h, 1.5 + R() * 2.5, 0, 7); g.fill(); } }
    if (kind === 'melancia') { g.fillStyle = '#1f5a22'; for (let i = 0; i < 14; i++) { g.beginPath(); const x0 = i * w / 14; g.moveTo(x0, 0); for (let y = 0; y <= h; y += 16) g.lineTo(x0 + Math.sin(y * 0.05 + i) * 14 + 22, y); for (let y = h; y >= 0; y -= 16) g.lineTo(x0 + Math.sin(y * 0.05 + i) * 14 - 10, y); g.fill(); } }
    if (kind === 'maca' || kind === 'pera') { for (let i = 0; i < 400; i++) { g.strokeStyle = `rgba(255,240,180,${R() * 0.25})`; g.lineWidth = 2; const x = R() * w; g.beginPath(); g.moveTo(x, R() * h); g.lineTo(x + R() * 4, R() * h); g.stroke(); } for (let i = 0; i < 200; i++) { g.fillStyle = 'rgba(255,240,200,0.5)'; g.beginPath(); g.arc(R() * w, R() * h, 1.5, 0, 7); g.fill(); } }
    if (kind === 'coco') { for (let i = 0; i < 2500; i++) { g.strokeStyle = `rgba(40,20,5,${0.2 + R() * 0.3})`; g.lineWidth = 2; const x = R() * w, y = R() * h; g.beginPath(); g.moveTo(x, y); g.lineTo(x + R() * 10 - 5, y + 14); g.stroke(); } }
    if (kind === 'uva') { for (let i = 0; i < 60; i++) { g.fillStyle = 'rgba(255,255,255,0.08)'; g.beginPath(); g.arc(R() * w, R() * h, 30 + R() * 30, 0, 7); g.fill(); } }
  });
  const bump = canvasTex(512, 256, (g, w, h) => {
    g.fillStyle = '#808080'; g.fillRect(0, 0, w, h);
    const n = kind === 'morango' ? 260 : kind === 'abacaxi' ? 0 : 1500;
    for (let i = 0; i < n; i++) { g.fillStyle = kind === 'morango' ? '#404040' : '#6a6a6a'; g.beginPath(); g.arc(R() * w, R() * h, kind === 'morango' ? 5 : 1.6, 0, 7); g.fill(); }
    if (kind === 'abacaxi') for (let i = -10; i < 20; i++) for (let j = 0; j < 6; j++) { g.fillStyle = '#b0b0b0'; g.beginPath(); g.arc(i * 24 + (j % 2) * 12, j * 24 + 12, 9, 0, 7); g.fill(); }
  }, false);
  return texCache[kind] = {map, bump};
}
function shade(hex, k) { const c = new THREE.Color(hex); const hsl = {}; c.getHSL(hsl); c.setHSL(hsl.h, hsl.s, Math.max(0, Math.min(1, hsl.l + k * hsl.l))); return '#' + c.getHexString(); }

function profile(f, t) {
  const a = Math.PI * t; let rr = Math.sin(a), y = -Math.cos(a);
  if (f.shape === 'morango') { rr = Math.sin(a) * (0.55 + 0.45 * Math.pow(t, 0.7)); if (t > 0.85) rr *= 1 - (t - 0.85) * 1.5; }
  if (f.shape === 'pera') { rr = Math.sin(a) * (t < 0.5 ? 1.0 : 1.0 - (t - 0.5) * 0.9); }
  if (f.shape === 'maca') { if (t > 0.88) y -= (t - 0.88) * 1.2; rr *= 1 + 0.06 * Math.sin(a * 2); }
  return [rr * f.w, y * f.h];
}
function radiusAt(f, y) { let best = 0, bd = 9; for (let i = 0; i <= 200; i++) { const [r, yy] = profile(f, i / 200); const d = Math.abs(yy - y); if (d < bd) { bd = d; best = r; } } return best; }
function fruitGeo(f) {
  const pts = [], n = 40;
  for (let i = 0; i <= n; i++) {
    const t = i / n, a = Math.PI * t; let rr = Math.sin(a), y = -Math.cos(a);
    if (f.shape === 'morango') { rr = Math.sin(a) * (0.55 + 0.45 * Math.pow(t, 0.7)); if (t > 0.85) rr *= 1 - (t - 0.85) * 1.5; }
    if (f.shape === 'pera') { rr = Math.sin(a) * (t < 0.5 ? 1.0 : 1.0 - (t - 0.5) * 0.9); }
    if (f.shape === 'maca') { if (t > 0.88) y -= (t - 0.88) * 1.2; rr *= 1 + 0.06 * Math.sin(a * 2); }
    pts.push(new THREE.Vector2(Math.max(0.0001, rr * f.w), y * f.h));
  }
  const g = new THREE.LatheGeometry(pts, 64); g.computeVertexNormals(); return g;
}

// ---------------- personagem ----------------
const EXPR = {
  neutra: {brow: 0, browY: 0, mouth: 'flat', eye: 1},
  feliz: {brow: -0.05, browY: 0.03, mouth: 'smile', eye: 1},
  triste: {brow: 0.38, browY: 0.02, mouth: 'sad', eye: 0.95, look: [0, -0.02]},
  chorando: {brow: 0.45, browY: 0.03, mouth: 'cry', eye: 0.8, look: [0, -0.02]},
  brava: {brow: -0.5, browY: -0.03, mouth: 'angry', eye: 0.95},
  choque: {brow: 0.12, browY: 0.09, mouth: 'O', eye: 1.25},
  convencida: {brow: -0.15, browY: 0.0, mouth: 'smirk', eye: 0.75, browAsym: true},
  determinada: {brow: -0.3, browY: -0.01, mouth: 'flat', eye: 0.9},
  rindo: {brow: -0.05, browY: 0.05, mouth: 'laugh', eye: 0.15},
  envergonhada: {brow: 0.3, browY: 0.02, mouth: 'smallsad', eye: 0.9, blush: 0.8, look: [0.03, -0.03]},
  apaixonada: {brow: 0.1, browY: 0.05, mouth: 'smile', eye: 1.1, blush: 0.7},
};
const POSES = {
  parada: [[0.1, 0.05, 0.25], [0.1, 0.05, 0.25]],
  apontar: [[0.1, 0.05, 0.25], [0.35, 1.45, 0.1]],
  celular: [[0.1, 0.05, 0.25], [-0.25, 1.75, 0.1]],
  chorar: [[-0.3, 2.1, 0.15], [-0.3, 2.1, 0.15]],
  comemorar: [[2.5, 0.1, 0.3], [2.5, 0.1, 0.3]],
  bracos_cruzados: [[-0.05, 0.45, 1.85], [-0.05, 0.55, 1.75]],
  segurar: [[-0.35, 1.15, 0.1], [-0.35, 1.15, 0.1]],
  acenar: [[0.1, 0.05, 0.25], [2.3, 0.1, 0.6]],
  misturar: [[0.12, 0.5, 1.2], [0.15, 0.6, 1.0]],
  surpresa: [[0.9, 0.5, 0.6], [0.9, 0.5, 0.6]],
  maos_cintura: [[0.75, -0.25, 1.6], [0.75, -0.25, 1.6]],
  pensar: [[-0.2, 1.0, 1.2], [-0.45, 1.85, 0.1]],
  oferecer: [[0.1, 0.05, 0.25], [-0.2, 1.35, 0.05]],
  comer: [[0.1, 0.05, 0.25], [-0.5, 1.9, 0.05]],
};

const people = {};
function makePerson(id, o) {
  const f = FRUITS[o.fruta] || FRUITS.laranja, tx = fruitTex(o.fruta in FRUITS ? o.fruta : 'laranja');
  const root = new THREE.Group(); scene.add(root);
  const skin = M(f.base, {roughness: 0.5, clearcoat: 0.35});
  const top = M(o.roupa_cor || '#4a7fc1'), bottom = M(o.calca_cor || '#2f3e56');
  const P = {root, parts: {}, o, f};
  const hips = new THREE.Group(); hips.position.y = 0.95; root.add(hips);
  // pernas
  P.legs = [-1, 1].map(s => {
    const g = new THREE.Group(); g.position.set(s * 0.19, 0, 0); hips.add(g);
    add(CAP(0.15, 0.5), o.roupa === 'vestido' ? skin : bottom, 0, -0.42, 0, g);
    const sh = add(RB(0.3, 0.2, 0.46, 0.09), M(o.sapato || '#3a2a22'), 0, -0.84, 0.07, g);
    if (o.pantufa) { sh.material = M('#ffffff', {roughness: 0.9, clearcoat: 0}); for (const e of [-1, 1]) add(CAP(0.04, 0.12), M('#ffffff', {roughness: 0.9, clearcoat: 0}), e * 0.07, -0.66, 0.2, g); }
    return g;
  });
  const body = new THREE.Group(); body.position.y = 0.95; root.add(body); P.body = body;
  const torso = add(CAP(0.44, 0.48), top, 0, 0.5, 0, body); torso.scale.set(1, 1, 0.8); P.torso = torso;
  if (o.roupa === 'vestido') { const sk = add(CYL(0.4, 0.66, 0.75, 40), top, 0, 0.05, 0, body); sk.scale.z = 0.8; }
  else add(CYL(0.43, 0.42, 0.3, 32), bottom, 0, 0.08, 0, body).scale.z = 0.8;
  if (o.gravida) { const bz = add(SPH(0.36, 32, 24), top, 0, 0.22, 0.24, body); bz.scale.set(1, 0.95, 0.85); } // 29/12: barriga de grávida
  if (o.avental) { const ap = add(RB(0.66, 0.95, 0.05, 0.05), M(o.avental_cor || '#ffffff', {roughness: 0.8, clearcoat: 0}), 0, 0.3, 0.37, body); ap.rotation.x = -0.05; add(RB(0.3, 0.18, 0.03, 0.03), M('#f2a3a3'), 0, 0.15, 0.4, body); }
  if (o.terno) { add(RB(0.13, 0.48, 0.05, 0.03), M(o.gravata || '#c0392b'), 0, 0.62, 0.35, body).rotation.x = -0.1;
    for (const s of [-1, 1]) { const lp = add(RB(0.2, 0.6, 0.05, 0.04), top, s * 0.17, 0.65, 0.34, body); lp.rotation.z = s * 0.35; lp.material = M(shade(o.roupa_cor || '#2d3142', -0.2)); }
    add(RB(0.36, 0.2, 0.05, 0.04), M('#ffffff'), 0, 0.9, 0.3, body); }
  if (o.colar) for (let k = 0; k < 13; k++) { const a = -1.2 + k * 0.2; add(SPH(0.04, 12, 8), M('#fbf6ee', {roughness: 0.15, clearcoat: 1}), Math.sin(a) * 0.3, 0.88 - Math.cos(a) * 0.12 + 0.12, 0.28 + Math.cos(a) * 0.05, body); }
  // braços com cotovelo
  P.arms = [-1, 1].map(s => {
    const sh = new THREE.Group(); sh.position.set(s * 0.5, 0.86, 0); body.add(sh);
    add(SPH(0.15, 20, 16), top, 0, 0, 0, sh);
    add(CAP(0.125, 0.26), top, 0, -0.2, 0, sh);
    const el = new THREE.Group(); el.position.y = -0.38; sh.add(el);
    add(CAP(0.115, 0.24), o.manga_curta ? skin : top, 0, -0.17, 0, el);
    const hand = new THREE.Group(); hand.position.y = -0.38; el.add(hand);
    add(SPH(0.135, 20, 16), skin, 0, 0, 0, hand);
    add(SPH(0.06, 12, 10), skin, s * -0.09, 0.03, 0.06, hand);
    return {sh, el, hand, s};
  });
  // cabeça
  const neck = new THREE.Group(); neck.position.y = 1.9; root.add(neck); P.neck = neck;
  const head = new THREE.Group(); head.position.y = 0.55; neck.add(head); P.head = head;
  const hm = new THREE.MeshPhysicalMaterial({map: tx.map, bumpMap: tx.bump, bumpScale: 1.5, roughness: 0.42, clearcoat: 0.55, clearcoatRoughness: 0.35});
  add(fruitGeo(f), hm, 0, 0, 0, head);
  const ft = f.h;
  if (o.fruta === 'morango') { for (let k = 0; k < 7; k++) { const l = add(SPH(0.2, 16, 10), M('#3f9a3a', {roughness: 0.6}), 0, 0, 0, head); const a = k / 7 * Math.PI * 2; l.position.set(Math.cos(a) * 0.2, ft - 0.02, Math.sin(a) * 0.2); l.scale.set(1.2, 0.18, 0.5); l.rotation.y = -a; l.rotation.z = 0.35; } add(CYL(0.035, 0.045, 0.2, 10), M('#3f7a2a'), 0, ft + 0.1, 0, head); }
  else if (o.fruta === 'abacaxi') { for (let k = 0; k < 14; k++) { const a = k / 14 * Math.PI * 2, hh = 0.45 + (k % 3) * 0.15; const l = add(new THREE.ConeGeometry(0.08, hh, 6), M('#3c8f3d', {roughness: 0.55}), Math.cos(a) * 0.08, ft + hh / 2 - 0.05, Math.sin(a) * 0.08, head); l.rotation.z = -Math.cos(a) * 0.45; l.rotation.x = Math.sin(a) * 0.45; l.scale.z = 0.35; } }
  else if (o.fruta === 'melancia' || o.fruta === 'coco') { }
  else { add(CYL(0.03, 0.04, 0.2, 10), M('#6b4a2a'), 0, ft + 0.05, 0, head).rotation.z = 0.2;
    const lf = add(SPH(0.15, 16, 10), M('#4f9a3a', {roughness: 0.55}), 0.12, ft + 0.12, 0, head); lf.scale.set(1.3, 0.15, 0.6); lf.rotation.z = 0.5; }
  if (o.laco) { const lc = M(o.laco_cor || '#ff5fa2'); for (const s of [-1, 1]) { const b = add(SPH(0.13, 16, 12), lc, s * 0.14, ft * 0.7, 0.3, head); b.scale.set(1.2, 0.8, 0.45); b.rotation.z = s * 0.4; } add(SPH(0.06, 12, 10), lc, 0, ft * 0.7, 0.33, head); }
  if (o.lenco) { const lz = add(SPH(f.w * 1.04, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.32), M(o.lenco_cor || '#9aa3b0', {roughness: 0.8, clearcoat: 0}), 0, ft * 0.25, -0.02, head); lz.rotation.x = -0.35; }
  if (o.chapeu === 'chef') { add(CYL(f.w * 0.75, f.w * 0.75, 0.25, 32), M('#ffffff', {roughness: 0.8, clearcoat: 0}), 0, ft + 0.05, 0, head); for (let k = 0; k < 5; k++) add(SPH(0.22, 16, 12), M('#ffffff', {roughness: 0.8, clearcoat: 0}), Math.cos(k * 1.26) * 0.2, ft + 0.3, Math.sin(k * 1.26) * 0.2, head); }
  // 27/12: coroa dourada (realeza)
  if (o.chapeu === 'coroa') { const gm = M(o.chapeu_cor || '#f2c14e', {roughness: 0.25, metalness: 0.8, clearcoat: 1}); const cy = ft * (o.fruta === 'abacaxi' ? 0.78 : 0.92); const r = f.w * 0.42; add(CYL(r, r, 0.14, 32, 1, true), gm, 0, cy, 0, head); for (let k = 0; k < 7; k++) { const a = k * Math.PI * 2 / 7; add(new THREE.ConeGeometry(0.06, 0.2, 12), gm, Math.cos(a) * r, cy + 0.16, Math.sin(a) * r, head); add(SPH(0.035, 10, 8), M(['#e63946', '#2a9df4', '#2ec4b6'][k % 3], {roughness: 0.2, clearcoat: 1}), Math.cos(a) * r * 1.02, cy, Math.sin(a) * r * 1.02, head); } }
  if (o.chapeu === 'bone') { const c = add(SPH(f.w * 1.02, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.4), M(o.chapeu_cor || '#d33'), 0, ft * 0.3, 0, head); c.rotation.x = -0.25; add(RB(0.55, 0.04, 0.35, 0.02), M(o.chapeu_cor || '#d33'), 0, ft * 0.55, f.w * 0.85, head).rotation.x = 0.15; }
  // rosto
  const ey = f.eyeY, fz = radiusAt(f, ey) * 0.97, mz = radiusAt(f, ey - 0.27) * 0.97;
  const face = new THREE.Group(); face.position.set(0, 0, 0); head.add(face); P.face = face;
  P.eyes = [-1, 1].map(s => {
    const g = new THREE.Group(); g.position.set(s * 0.19, ey, fz - 0.06); face.add(g);
    const w = add(SPH(0.125, 28, 20), M('#ffffff', {roughness: 0.12, clearcoat: 1}), 0, 0, 0, g); w.scale.set(0.9, 1.12, 0.6);
    const pu = new THREE.Group(); g.add(pu);
    add(SPH(0.082, 24, 18), M(o.olho || '#4a2f1f', {roughness: 0.1, clearcoat: 1}), 0, 0, 0.055, pu).scale.set(0.9, 1.1, 0.5);
    add(SPH(0.046, 16, 12), M('#111111', {roughness: 0.05, clearcoat: 1}), 0, 0, 0.085, pu).scale.set(1, 1, 0.4);
    add(SPH(0.02, 10, 8), BASIC('#ffffff'), 0.028, 0.035, 0.1, pu);
    const lid = add(SPH(0.135, 24, 12, 0, Math.PI * 2, 0, Math.PI * 0.5), M(shade(f.base, -0.05), {roughness: 0.5}), 0, 0, 0, g); lid.scale.set(0.95, 1.15, 0.68);
    const br = add(RB(0.21, 0.05, 0.05, 0.022), M(o.sobrancelha || '#3a2418'), 0, 0.2, 0.04, g);
    if (o.cilios) for (let k = 0; k < 3; k++) { const c = add(RB(0.02, 0.08, 0.02, 0.01), M('#2a1a14'), s * (0.06 + k * 0.03), 0.12, 0.05, g); c.rotation.z = -s * (0.4 + k * 0.25); }
    return {g, pu, lid, br, s};
  });
  if (o.oculos) for (const s of [-1, 1]) { add(new THREE.TorusGeometry(0.14, 0.017, 10, 32), M('#222222', {metalness: 0.5}), s * 0.19, ey, fz + 0.03, face); add(RB(0.12, 0.02, 0.02, 0.01), M('#222222'), 0, ey + 0.02, fz + 0.04, face); }
  P.blush = [-1, 1].map(s => { const c = add(SPH(0.08, 16, 12), new THREE.MeshStandardMaterial({color: '#ff6f8f', transparent: true, opacity: 0.0, depthWrite: false}), s * 0.31, ey - 0.15, radiusAt(f, ey - 0.15) * 0.93, face); c.scale.set(1.4, 0.7, 0.3); c.castShadow = false; return c; });
  const mouth = new THREE.Group(); mouth.position.set(0, ey - 0.27, mz - 0.02); face.add(mouth); mouth.scale.setScalar(1.45); P.mouth = mouth;
  P.mOpen = add(SPH(0.1, 24, 16), M('#4a1a1e', {roughness: 0.6}), 0, 0, 0, mouth); P.mOpen.scale.set(1.1, 0.7, 0.35);
  P.tongue = add(SPH(0.05, 16, 12), M('#e86b6b'), 0, -0.035, 0.03, mouth); P.tongue.scale.set(1.3, 0.5, 0.4);
  P.teeth = add(RB(0.12, 0.035, 0.03, 0.012), M('#ffffff', {roughness: 0.2}), 0, 0.04, 0.03, mouth);
  P.smile = add(new THREE.TorusGeometry(0.1, 0.022, 12, 30, Math.PI), M('#5a1e22'), 0, 0.03, 0.02, mouth);
  if (o.bigode) for (const s of [-1, 1]) { const m = add(CAP(0.035, 0.12), M(o.sobrancelha || '#3a2418'), s * 0.08, 0.1, 0.05, mouth); m.rotation.z = s * 1.25; }
  if (o.batom) P.smile.material = M('#c2185b');
  people[id] = P; return P;
}

const lerp = (a, b, t) => a + (b - a) * t;
const ease = t => t < 0 ? 0 : t > 1 ? 1 : t * t * (3 - 2 * t);

function setArm(A, p, t) {
  const [ab, fl, el] = p;
  A.sh.rotation.set(-fl, 0, A.s * ab);
  A.el.rotation.set(-el, 0, 0);
}
function posePerson(P, a, t, amp, shotT) {
  const o = P.o, k = ease(shotT / 0.35);
  const x = a.x_fim != null ? lerp(a.x, a.x_fim, ease((shotT - (a.anda_ini || 0)) / (a.anda_dur || 1.5))) : a.x;
  const walking = a.x_fim != null && shotT > (a.anda_ini || 0) && shotT < (a.anda_ini || 0) + (a.anda_dur || 1.5);
  P.root.position.set(x, 0, a.z || 0);
  P.root.rotation.y = a.vira || 0;
  P.root.visible = true;
  const br = Math.sin(t * 2.2 + x) * 0.012;
  P.torso.scale.y = 1 + br; P.neck.position.y = 1.9 + br * 0.6;
  const bob = walking ? Math.abs(Math.sin(t * 9)) * 0.05 : 0;
  P.root.position.y = bob + (a.pulo ? Math.max(0, Math.sin(t * 7)) * 0.25 : 0);
  P.legs.forEach((g, i) => { g.rotation.x = walking ? Math.sin(t * 9 + i * Math.PI) * 0.5 : 0; });
  const pose = POSES[a.pose] || POSES.parada, prev = POSES[a.pose_antes] || POSES.parada;
  P.arms.forEach((A, i) => {
    let p = pose[i].map((v, j) => lerp(prev[i][j], v, k));
    if (walking && (a.pose || 'parada') === 'parada') p = [0.1, Math.sin(t * 9 + i * Math.PI) * 0.45, 0.3];
    if (a.pose === 'acenar' && i === 1) p = [p[0] + Math.sin(t * 10) * 0.25, p[1], p[2] + Math.sin(t * 10) * 0.2];
    if (a.pose === 'misturar' && i === 1) p = [p[0] + Math.sin(t * 8) * 0.12, p[1] + Math.cos(t * 8) * 0.12, p[2]];
    if (a.pose === 'comemorar') p = [p[0] + Math.sin(t * 9 + i) * 0.15, p[1], p[2]];
    if (a.pose === 'chorar') p = [p[0], p[1] + Math.sin(t * 14) * 0.04, p[2]];
    setArm(A, p, t);
  });
  const ex = EXPR[a.expr] || EXPR.neutra;
  const look = a.olhar != null ? a.olhar : 0;
  P.head.rotation.set((ex.look ? -ex.look[1] * 4 : 0) + Math.sin(t * 1.3 + x) * 0.03 + (a.expr === 'chorando' ? Math.sin(t * 12) * 0.03 + 0.12 : 0) + (a.expr === 'rindo' ? Math.sin(t * 16) * 0.05 - 0.1 : 0),
    look + Math.sin(t * 0.9 + x * 2) * 0.05, Math.sin(t * 1.1 + x) * 0.04 + (a.inclina || 0));
  if (amp > 0.05) P.head.rotation.x += amp * 0.06;
  const blinkPhase = (t + x * 1.7) % 3.3, blink = blinkPhase < 0.13 ? Math.sin(blinkPhase / 0.13 * Math.PI) : 0;
  P.eyes.forEach(E => {
    const eo = Math.max(0.05, Math.min(1.3, ex.eye));
    const close = Math.max(blink, eo < 1 ? 1 - eo : 0);
    E.g.scale.set(eo > 1 ? eo : 1, eo > 1 ? eo : 1, 1);
    E.lid.visible = close > 0.02; E.lid.rotation.x = lerp(-1.57, 1.57, close); E.lid.scale.y = 1.15;
    const lk = ex.look || [0, 0];
    E.pu.position.set(lk[0] + Math.sin(t * 0.7 + x) * 0.006 + (a.olho_x || 0), lk[1], 0);
    E.br.position.y = 0.2 + ex.browY + (eo > 1 ? 0.03 : 0);
    let ang = -E.s * ex.brow; if (ex.browAsym && E.s > 0) { ang = 0.25; E.br.position.y += 0.05; }
    E.br.rotation.z = ang;
  });
  P.blush.forEach(b => b.material.opacity = (ex.blush || 0.25) * 0.55);
  const talk = amp > 0.04;
  let mode = ex.mouth;
  P.mOpen.visible = P.tongue.visible = P.teeth.visible = P.smile.visible = false;
  P.mouth.rotation.z = 0;
  if (talk || mode === 'O' || mode === 'laugh' || mode === 'cry' || mode === 'angry' && amp > 0.02) {
    const base = mode === 'O' ? 0.9 : mode === 'laugh' ? 1.0 : mode === 'cry' ? 0.55 : 0;
    const op = Math.max(base + (mode === 'laugh' ? Math.abs(Math.sin(t * 16)) * 0.3 : 0), talk ? 0.25 + amp * 0.85 : 0);
    P.mOpen.visible = P.tongue.visible = true; P.teeth.visible = mode !== 'O';
    const wide = mode === 'laugh' || mode === 'smile' || mode === 'feliz' ? 1.35 : mode === 'O' ? 0.75 : 1.1;
    P.mOpen.scale.set(wide, Math.max(0.15, op) * 0.95, 0.35);
    P.tongue.position.y = -0.04 * op; P.teeth.position.y = 0.045 * Math.max(0.3, op) + 0.01;
    if (mode === 'cry' || mode === 'sad' || mode === 'smallsad') P.mOpen.scale.x *= 0.9;
  } else {
    P.smile.visible = true;
    const sm = P.smile; sm.scale.set(1, 1, 1); sm.position.set(0, 0.03, 0.02);
    if (mode === 'smile') sm.rotation.set(0, 0, Math.PI), sm.scale.set(1.15, 1.1, 1);
    else if (mode === 'sad' || mode === 'smallsad') { sm.rotation.set(0, 0, 0); sm.position.y = -0.06; sm.scale.set(mode === 'smallsad' ? 0.7 : 1, 0.8, 1); }
    else if (mode === 'smirk') { sm.rotation.set(0, 0, Math.PI + 0.35); sm.position.x = 0.03; sm.scale.set(0.9, 0.7, 1); }
    else if (mode === 'angry') { sm.rotation.set(0, 0, 0); sm.position.y = -0.06; sm.scale.set(1.1, 0.45, 1); }
    else { sm.rotation.set(0, 0, Math.PI); sm.scale.set(0.8, 0.25, 1); }
  }
}

// ---------------- cenários ----------------
const sets = {};
function floorTiles(g, c1, c2, size = 1) {
  const tx = canvasTex(512, 512, (x, w, h) => { x.fillStyle = c1; x.fillRect(0, 0, w, h); x.fillStyle = c2; x.fillRect(0, 0, w / 2, h / 2); x.fillRect(w / 2, h / 2, w / 2, h / 2); x.strokeStyle = 'rgba(0,0,0,0.08)'; x.lineWidth = 4; x.strokeRect(0, 0, w, h); x.strokeRect(0, 0, w / 2, h / 2); });
  tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(30 / size / 2, 30 / size / 2);
  const f = add(new THREE.PlaneGeometry(30, 30), new THREE.MeshPhysicalMaterial({map: tx, roughness: 0.55, clearcoat: 0.3}), 0, 0, 4, g); f.rotation.x = -Math.PI / 2; f.castShadow = false;
}
function wood(g, c = '#a06a3e') {
  const tx = canvasTex(512, 512, (x, w, h) => { for (let i = 0; i < 8; i++) { x.fillStyle = shade(c, (i % 3 - 1) * 0.08); x.fillRect(0, i * h / 8, w, h / 8); x.fillStyle = 'rgba(0,0,0,0.15)'; x.fillRect(0, i * h / 8, w, 3); x.fillRect(((i * 197) % w), i * h / 8, 3, h / 8); } const R = rng(5); for (let i = 0; i < 300; i++) { x.strokeStyle = 'rgba(60,30,10,0.12)'; x.beginPath(); const y = R() * h; x.moveTo(0, y); x.bezierCurveTo(w / 3, y + 6, w * 2 / 3, y - 6, w, y); x.stroke(); } });
  tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(8, 8); tx.rotation = Math.PI / 2;
  const f = add(new THREE.PlaneGeometry(30, 30), new THREE.MeshPhysicalMaterial({map: tx, roughness: 0.45, clearcoat: 0.5, clearcoatRoughness: 0.3}), 0, 0, 4, g); f.rotation.x = -Math.PI / 2; f.castShadow = false;
}
function wallP(g, c, z = -3.2) { const w = add(new THREE.PlaneGeometry(30, 14), M(c, {roughness: 0.9, clearcoat: 0}), 0, 7, z, g); w.castShadow = false; return w; }
function windowP(g, x, y, z, sky = '#bfe6ff', w = 2.2, h = 1.7) {
  const k = new THREE.Group(); k.position.set(x, y, z); g.add(k);
  add(RB(w, h, 0.12, 0.06), M('#ffffff'), 0, 0, 0, k);
  add(new THREE.PlaneGeometry(w - 0.3, h - 0.3), BASIC(sky), 0, 0, 0.07, k);
  add(RB(0.08, h - 0.3, 0.08, 0.03), M('#ffffff'), 0, 0, 0.09, k); add(RB(w - 0.3, 0.08, 0.08, 0.03), M('#ffffff'), 0, 0, 0.09, k);
  for (const s of [-1, 1]) { const c = add(RB(0.5, h + 0.5, 0.06, 0.03), M('#f4c6c0', {roughness: 0.9, clearcoat: 0}), s * (w / 2 + 0.2), -0.1, 0.12, k); }
  return k;
}
function plant(g, x, y, z, s = 1) {
  add(CYL(0.22 * s, 0.17 * s, 0.35 * s, 24), M('#d97b4a'), x, y + 0.17 * s, z, g);
  for (let k = 0; k < 8; k++) { const l = add(SPH(0.17 * s, 16, 12), M('#4f9a5a', {roughness: 0.6}), x + Math.cos(k * 0.9) * 0.18 * s, y + (0.5 + (k % 3) * 0.13) * s, z + Math.sin(k * 0.9) * 0.12 * s, g); l.scale.set(1, 1.6, 0.6); l.rotation.z = Math.cos(k) * 0.6; }
}
function frame(g, x, y, z, c) { add(RB(0.9, 0.7, 0.05, 0.03), M('#8a5a34'), x, y, z, g); add(new THREE.PlaneGeometry(0.75, 0.55), M(c, {roughness: 0.9, clearcoat: 0}), x, y, z + 0.03, g); }
function cake(parent, x, y, z, s = 1, c = '#fbd3e0') {
  const g = new THREE.Group(); g.position.set(x, y, z); g.scale.setScalar(s); parent.add(g);
  add(CYL(0.42, 0.42, 0.06, 40), M('#ffffff', {roughness: 0.2, clearcoat: 1}), 0, 0.03, 0, g);
  add(CYL(0.34, 0.34, 0.26, 40), M(c, {roughness: 0.5, clearcoat: 0.4}), 0, 0.19, 0, g);
  add(CYL(0.25, 0.25, 0.22, 40), M(shade(c, 0.05), {roughness: 0.5, clearcoat: 0.4}), 0, 0.43, 0, g);
  for (let k = 0; k < 12; k++) add(SPH(0.04, 12, 8), M('#ffffff', {roughness: 0.4}), Math.cos(k / 12 * 6.28) * 0.33, 0.33, Math.sin(k / 12 * 6.28) * 0.33, g);
  for (let k = 0; k < 6; k++) { const m = add(SPH(0.055, 16, 12), M('#e8323f', {roughness: 0.3, clearcoat: 1}), Math.cos(k / 6 * 6.28) * 0.15, 0.58, Math.sin(k / 6 * 6.28) * 0.15, g); m.scale.y = 1.2; }
  add(CYL(0.015, 0.015, 0.18, 8), M('#7fc8f8'), 0, 0.65, 0, g); add(SPH(0.025, 8, 8), new THREE.MeshBasicMaterial({color: '#ffcc33'}), 0, 0.76, 0, g);
  return g;
}

function buildSet(name, opts = {}) {
  if (sets[name]) return sets[name];
  const g = new THREE.Group(); g.visible = false; scene.add(g);
  const S = {g, bg: '#f3d7b5', sun: [-4, 7, 6], sunI: 2.4, hemi: 0.5, env: 0.55, exp: 1.05, extra: []};
  if (name === 'cozinha') {
    floorTiles(g, '#e2c29c', '#cfa77d'); wallP(g, '#f6e3c4');
    for (let y = 1.1; y < 3.3; y += 0.34) for (let x = -7; x < 7; x += 0.5) add(RB(0.47, 0.31, 0.04, 0.03), M((((x * 2 + y * 3) | 0) % 3) ? '#fbf3e6' : '#f1e2c8', {roughness: 0.35, clearcoat: 0.6}), x + ((Math.round(y / 0.34)) % 2 ? 0.25 : 0), y, -3.17, g).castShadow = false;
    windowP(g, -2.6, 4.3, -3.12);
    const c = new THREE.Group(); c.position.set(0, 0, -2.5); g.add(c);
    add(RB(10, 1.05, 1.1, 0.06), M('#8fbf9f', {roughness: 0.5}), 0, 0.53, 0, c);
    add(RB(10.2, 0.12, 1.25, 0.04), M('#f7f2ea', {roughness: 0.25, clearcoat: 0.8}), 0, 1.12, 0.02, c);
    for (let x = -4.5; x <= 4.5; x += 1.5) { add(RB(1.35, 0.85, 0.04, 0.03), M('#9ccbac'), x, 0.55, 0.57, c); add(RB(0.35, 0.06, 0.06, 0.03), M('#d9a441', {metalness: 0.8, roughness: 0.3}), x, 0.85, 0.62, c); }
    for (let x = 0.8; x <= 4.5; x += 1.25) { add(RB(1.2, 1.1, 0.6, 0.05), M('#9ccbac'), x, 4.6, -2.85, g); add(RB(0.06, 0.3, 0.06, 0.03), M('#d9a441', {metalness: 0.8, roughness: 0.3}), x + 0.45, 4.25, -2.53, g); }
    add(RB(1.4, 0.06, 0.9, 0.03), M('#2b2b30', {roughness: 0.3}), 1.9, 1.21, -2.45, g);
    add(CYL(0.42, 0.38, 0.5, 40), M('#c94f3d', {roughness: 0.3, clearcoat: 0.9}), 1.9, 1.49, -2.45, g);
    add(CYL(0.44, 0.44, 0.05, 40), M('#a63e2f', {roughness: 0.3, clearcoat: 0.9}), 1.9, 1.76, -2.45, g);
    plant(g, 3.9, 1.18, -2.5);
    for (let k = 0; k < 3; k++) { const j = add(CYL(0.14, 0.14, 0.32, 20), M(['#f2c14e', '#e07a5f', '#81b29a'][k], {roughness: 0.3, clearcoat: 0.8}), -1.2 + k * 0.35, 1.34, -2.6, g); }
    const lamp = new THREE.PointLight('#ffe2b8', 4, 10, 1.5); lamp.position.set(0, 5, 0); g.add(lamp);
  }
  if (name === 'sala') {
    wood(g, '#b07a4a'); wallP(g, opts.parede || '#e8d5f0');
    add(RB(30, 0.25, 0.1, 0.03), M('#ffffff'), 0, 0.12, -3.15, g);
    const rug = add(new THREE.CircleGeometry(2.6, 48), M('#d98c8c', {roughness: 1, clearcoat: 0}), 0.3, 0.01, 0.6, g); rug.rotation.x = -Math.PI / 2; rug.scale.y = 0.6;
    const so = new THREE.Group(); so.position.set(-2.8, 0, -2.4); g.add(so);
    add(RB(3, 0.6, 1.1, 0.2), M('#5b7db1', {roughness: 0.8, clearcoat: 0}), 0, 0.55, 0, so);
    add(RB(3, 1.0, 0.35, 0.18), M('#5b7db1', {roughness: 0.8, clearcoat: 0}), 0, 1.1, -0.4, so);
    for (const s of [-1, 1]) add(RB(0.35, 0.8, 1.1, 0.17), M('#4c6a99', {roughness: 0.8, clearcoat: 0}), s * 1.5, 0.75, 0, so);
    for (const s of [-1, 1]) add(RB(0.6, 0.55, 0.18, 0.12), M('#f2c14e', {roughness: 0.9, clearcoat: 0}), s * 0.7, 1.05, -0.15, so).rotation.z = s * 0.15;
    windowP(g, 1.6, 4.0, -3.12, opts.ceu || '#bfe6ff', 2.4, 2.0);
    frame(g, -2.8, 3.6, -3.13, '#7fb3d5'); frame(g, -1.6, 3.9, -3.13, '#f5b041');
    add(CYL(0.05, 0.05, 2.4, 12), M('#333333'), 3.8, 1.2, -2.6, g); add(CYL(0.25, 0.4, 0.45, 24, 1, true), M('#fff3d6', {side: THREE.DoubleSide, emissive: '#ffcf80', emissiveIntensity: 0.6}), 3.8, 2.5, -2.6, g);
    plant(g, 4.4, 0, -2.6, 1.6);
    add(RB(1.4, 0.08, 0.8, 0.04), M('#8a5a34', {roughness: 0.4, clearcoat: 0.6}), -2.8, 0.6, -0.9, g);
    for (const a of [-1, 1]) for (const b of [-1, 1]) add(CYL(0.04, 0.04, 0.55, 10), M('#6b4226'), -2.8 + a * 0.6, 0.28, -0.9 + b * 0.3, g);
  }
  if (name === 'loja') {
    floorTiles(g, '#f5e6e8', '#e8c9cf', 0.8); wallP(g, opts.parede || '#ffd9e4');
    const st = canvasTex(256, 256, (x, w, h) => { for (let i = 0; i < 8; i++) { x.fillStyle = i % 2 ? '#ffffff' : '#ffb3c8'; x.fillRect(i * w / 8, 0, w / 8, h); } });
    st.wrapS = THREE.RepeatWrapping; st.repeat.set(12, 1);
    add(new THREE.PlaneGeometry(30, 2.2), M('#ffffff', {map: st, roughness: 0.9, clearcoat: 0}), 0, 1.1, -3.18, g).castShadow = false;
    const sign = add(RB(4.4, 1.0, 0.12, 0.08), M('#ffffff'), 0, 5.0, -3.1, g);
    add(new THREE.PlaneGeometry(4.1, 0.8), new THREE.MeshBasicMaterial({map: textTex(opts.placa || 'DOCES', '#e84a7f', '#ffffff')}), 0, 5.0, -3.03, g);
    const ct = new THREE.Group(); ct.position.set(0, 0, -1.8); g.add(ct);
    add(RB(6, 1.1, 1.0, 0.08), M('#ffffff', {roughness: 0.3, clearcoat: 0.8}), 0, 0.55, 0, ct);
    add(RB(6.1, 0.08, 1.1, 0.04), M('#f7a8c0', {roughness: 0.3, clearcoat: 0.8}), 0, 1.14, 0, ct);
    const glass = add(RB(5.6, 0.7, 0.9, 0.04), new THREE.MeshPhysicalMaterial({color: '#ffffff', transmission: 0.9, roughness: 0.05, thickness: 0.1, transparent: true, opacity: 0.25}), 0, 1.55, 0, ct); glass.castShadow = false;
    for (let k = 0; k < 5; k++) cake(ct, -2.2 + k * 1.1, 1.18, 0, 0.55, ['#fbd3e0', '#fff2c7', '#d9f2e6', '#e7d4f7', '#ffd8b8'][k]);
    for (let x = -4; x <= 4; x += 2.6) { add(RB(2.0, 0.08, 0.5, 0.03), M('#ffffff'), x, 3.2, -3.0, g); for (let k = 0; k < 3; k++) cake(g, x - 0.6 + k * 0.6, 3.24, -3.0, 0.32, ['#fbd3e0', '#fff2c7', '#d9f2e6'][k]); }
    plant(g, 4.2, 0, -2.6, 1.4);
    const lamp = new THREE.PointLight('#ffe6f0', 5, 12, 1.4); lamp.position.set(0, 5, 1); g.add(lamp);
  }
  if (name === 'fachada') {
    S.bg = '#9fd8ff';
    const side = add(new THREE.PlaneGeometry(30, 6), M('#d8d2c8', {roughness: 0.9, clearcoat: 0}), 0, 0.01, 1.5, g); side.rotation.x = -Math.PI / 2; side.castShadow = false;
    const road = add(new THREE.PlaneGeometry(30, 10), M('#555a60', {roughness: 0.9, clearcoat: 0}), 0, 0, 9, g); road.rotation.x = -Math.PI / 2;
    add(RB(30, 0.15, 0.3, 0.05), M('#bdb6aa'), 0, 0.07, 4.5, g);
    add(new THREE.PlaneGeometry(30, 12), M('#f6c1cf', {roughness: 0.9, clearcoat: 0}), 0, 6, -1.6, g).castShadow = false;
    add(new THREE.PlaneGeometry(4.2, 3), new THREE.MeshPhysicalMaterial({color: '#cfe9ff', roughness: 0.05, clearcoat: 1, metalness: 0.2}), -2.3, 2.0, -1.55, g);
    add(RB(1.3, 2.6, 0.1, 0.05), M('#8a5a34'), 1.6, 1.3, -1.52, g); add(SPH(0.06), M('#d9a441', {metalness: 0.9, roughness: 0.2}), 2.05, 1.3, -1.43, g);
    for (let k = 0; k < 3; k++) cake(g, -3.4 + k * 1.1, 1.0, -1.45, 0.4, ['#fbd3e0', '#fff2c7', '#d9f2e6'][k]);
    const st = canvasTex(256, 64, (x, w, h) => { for (let i = 0; i < 8; i++) { x.fillStyle = i % 2 ? '#ffffff' : '#e84a7f'; x.fillRect(i * w / 8, 0, w / 8, h); } });
    st.wrapS = THREE.RepeatWrapping; st.repeat.set(6, 1);
    const aw = add(new THREE.PlaneGeometry(9, 1.2), M('#ffffff', {map: st, side: THREE.DoubleSide, roughness: 0.8, clearcoat: 0}), 0, 3.9, -1.0, g); aw.rotation.x = 0.6;
    add(RB(5.5, 1.1, 0.15, 0.08), M('#ffffff'), 0, 5.2, -1.5, g);
    add(new THREE.PlaneGeometry(5.2, 0.85), new THREE.MeshBasicMaterial({map: textTex(opts.placa || 'DOCES', '#e84a7f', '#ffffff')}), 0, 5.2, -1.41, g);
    for (const x of [-5.5, 5.5]) { add(CYL(0.15, 0.2, 2.5, 12), M('#7a5230'), x, 1.25, 0.5, g); add(SPH(1.0, 24, 16), M('#4f9a5a', {roughness: 0.7}), x, 3.0, 0.5, g); add(SPH(0.7, 20, 14), M('#5fae63', {roughness: 0.7}), x + 0.5, 3.4, 0.7, g); }
    S.sunI = 2.8; S.hemi = 0.7;
  }
  if (name === 'escritorio') {
    floorTiles(g, '#c9ced6', '#b8bec8', 1.2); wallP(g, opts.parede || '#dfe7ef');
    windowP(g, -2.2, 4.0, -3.12, '#a8d8ff', 3.0, 2.2);
    const d = new THREE.Group(); d.position.set(0.6, 0, -1.9); g.add(d);
    add(RB(3.0, 0.1, 1.3, 0.04), M('#f4f4f4', {roughness: 0.3, clearcoat: 0.8}), 0, 1.25, 0, d);
    for (const s of [-1, 1]) add(RB(0.1, 1.2, 1.2, 0.03), M('#9aa3ad'), s * 1.4, 0.6, 0, d);
    add(RB(1.1, 0.7, 0.06, 0.04), M('#222'), 0, 1.85, -0.3, d); add(new THREE.PlaneGeometry(1.0, 0.6), BASIC('#7fb7e6'), 0, 1.85, -0.26, d);
    add(RB(0.1, 0.35, 0.1, 0.03), M('#333'), 0, 1.45, -0.3, d);
    add(RB(0.7, 0.04, 0.25, 0.02), M('#333'), 0, 1.32, 0.2, d);
    for (let k = 0; k < 4; k++) add(RB(0.5, 0.06, 0.7, 0.02), M('#ffffff', {roughness: 0.9, clearcoat: 0}), -0.9, 1.33 + k * 0.06, 0.1, d).rotation.y = k * 0.1;
    add(CYL(0.09, 0.08, 0.2, 16), M('#c94f3d'), 1.0, 1.4, 0.1, d);
    plant(g, 3.8, 0, -2.6, 1.6);
    for (let x = 2.4; x <= 4.4; x += 1.0) add(RB(0.9, 2.6, 0.5, 0.04), M('#b0b8c2'), x, 1.3, -2.9, g);
  }
  if (name === 'quarto') {
    S.bg = '#2a2f55'; S.sunI = 0.9; S.hemi = 0.25; S.env = 0.3; S.sun = [3, 6, 4];
    wood(g, '#8a6a4a'); wallP(g, '#3f4a7a');
    windowP(g, 1.8, 4.0, -3.12, '#1b2148', 2.2, 1.8);
    add(SPH(0.25), new THREE.MeshBasicMaterial({color: '#fff6c8'}), 2.2, 4.3, -3.0, g);
    const bed = new THREE.Group(); bed.position.set(-2.3, 0, -1.8); g.add(bed);
    add(RB(2.4, 0.5, 3.2, 0.1), M('#8a5a34'), 0, 0.3, 0, bed); add(RB(2.3, 0.35, 3.0, 0.15), M('#ffffff', {roughness: 0.9, clearcoat: 0}), 0, 0.7, 0, bed);
    add(RB(2.35, 0.2, 2.0, 0.1), M('#e07a9a', {roughness: 0.9, clearcoat: 0}), 0, 0.85, 0.5, bed);
    add(RB(0.9, 0.25, 0.5, 0.12), M('#ffffff', {roughness: 0.9, clearcoat: 0}), -0.5, 0.95, -1.2, bed); add(RB(0.9, 0.25, 0.5, 0.12), M('#ffffff', {roughness: 0.9, clearcoat: 0}), 0.5, 0.95, -1.2, bed);
    add(RB(2.4, 1.6, 0.2, 0.08), M('#8a5a34'), 0, 1.0, -1.6, bed);
    add(RB(0.7, 0.8, 0.6, 0.05), M('#8a5a34'), 0.1, 0.4, -2.5, g);
    const l = new THREE.PointLight('#ffcc88', 7, 7, 1.6); l.position.set(0.1, 1.6, -2.4); g.add(l);
    add(SPH(0.22, 20, 14), M('#fff1c4', {emissive: '#ffcc66', emissiveIntensity: 1.2}), 0.1, 1.15, -2.5, g);
  }
  if (name === 'restaurante') {
    // 21/12: restaurante chique à noite (parede vinho, mesa com toalha, velas, luzinhas)
    S.bg = '#3a1420'; S.sunI = 1.3; S.hemi = 0.35; S.env = 0.4; S.sun = [-3, 6, 5];
    wood(g, '#6b3f26'); wallP(g, opts.parede || '#7a2338');
    add(RB(30, 1.4, 0.1, 0.03), M('#4a1222', {roughness: 0.6}), 0, 0.7, -3.12, g);
    add(RB(4.6, 0.9, 0.12, 0.06), M('#1a1a1a'), 0, 4.6, -3.08, g);
    add(new THREE.PlaneGeometry(4.3, 0.7), new THREE.MeshBasicMaterial({map: textTex(opts.placa || 'RESTAURANTE', '#1a1a1a', '#f2c14e')}), 0, 4.6, -3.0, g);
    for (let x = -6; x <= 6; x += 0.6) { const b = add(SPH(0.07, 10, 8), new THREE.MeshBasicMaterial({color: '#ffe08a'}), x, 3.7 + Math.sin(x * 1.3) * 0.18, -3.0, g); b.castShadow = false; }
    const tb = new THREE.Group(); tb.position.set(0, 0, -1.9); g.add(tb);
    add(CYL(0.9, 0.9, 0.06, 40), M('#ffffff', {roughness: 0.9, clearcoat: 0}), 0, 1.05, 0, tb);
    add(CYL(0.92, 0.75, 0.5, 40, 1, true), M('#fdfbf7', {roughness: 0.9, clearcoat: 0, side: THREE.DoubleSide}), 0, 0.8, 0, tb);
    add(CYL(0.08, 0.12, 0.8, 16), M('#3a2a1a'), 0, 0.4, 0, tb);
    for (const s of [-0.3, 0.3]) { add(CYL(0.03, 0.03, 0.22, 10), M('#fff8e0'), s * 0.6, 1.19, 0.1, tb); const fl = add(SPH(0.04, 10, 8), new THREE.MeshBasicMaterial({color: '#ffb347'}), s * 0.6, 1.33, 0.1, tb); fl.scale.y = 1.6; }
    for (const s of [-1, 1]) { const gl = add(CYL(0.07, 0.03, 0.14, 16), new THREE.MeshPhysicalMaterial({color: '#ffffff', transmission: 0.9, roughness: 0.05, transparent: true, opacity: 0.4}), s * 0.45, 1.25, 0.3, tb); add(CYL(0.012, 0.012, 0.12, 8), M('#dddddd'), s * 0.45, 1.13, 0.3, tb); add(CYL(0.06, 0.06, 0.05, 16), M('#8e1b34'), s * 0.45, 1.22, 0.3, tb); }
    add(SPH(0.12, 14, 10), M('#e84a5f'), 0, 1.15, -0.25, tb);
    for (const x of [-4.2, 4.2]) { add(CYL(0.7, 0.7, 0.05, 30), M('#ffffff', {roughness: 0.9, clearcoat: 0}), x, 1.05, -2.5, g); add(CYL(0.08, 0.12, 1.0, 14), M('#3a2a1a'), x, 0.5, -2.5, g); }
    for (const x of [-2.6, 2.6]) { const l = new THREE.PointLight('#ffcc88', 5, 8, 1.5); l.position.set(x, 4.2, -0.5); g.add(l); add(CYL(0.01, 0.01, 1.2, 6), M('#222'), x, 5.4, -0.8, g); add(CYL(0.15, 0.35, 0.3, 20, 1, true), M('#1a1a1a', {side: THREE.DoubleSide}), x, 4.7, -0.8, g); add(SPH(0.1, 12, 10), new THREE.MeshBasicMaterial({color: '#fff1c4'}), x, 4.58, -0.8, g); }
    plant(g, 5.0, 0, -2.7, 1.5);
  }
  if (name === 'piscina') {
    S.bg = '#8fd3ff'; S.sunI = 2.9; S.hemi = 0.8;
    const deck = add(new THREE.PlaneGeometry(30, 30), M('#e9dcc4', {roughness: 0.8, clearcoat: 0}), 0, 0, 4, g); deck.rotation.x = -Math.PI / 2; deck.castShadow = false;
    const water = add(new THREE.PlaneGeometry(9, 3.4), new THREE.MeshPhysicalMaterial({color: '#3fb6e8', roughness: 0.05, clearcoat: 1, transmission: 0.2}), 0, 0.02, -1.4, g); water.rotation.x = -Math.PI / 2; water.castShadow = false;
    S.water = water;
    add(RB(9.4, 0.12, 0.25, 0.05), M('#ffffff'), 0, 0.06, 0.4, g);
    add(new THREE.PlaneGeometry(30, 12), M('#bfe7c8', {roughness: 0.9, clearcoat: 0}), 0, 6, -3.6, g).castShadow = false;
    for (const x of [-5.2, 5.2]) { add(CYL(0.15, 0.2, 2.5, 12), M('#7a5230'), x, 1.25, -2.5, g); add(SPH(1.0, 24, 16), M('#4f9a5a', {roughness: 0.7}), x, 3.0, -2.5, g); }
    const bo = add(new THREE.TorusGeometry(0.35, 0.12, 16, 32), M('#ff5a5a'), 2.5, 0.08, -1.2, g); bo.rotation.x = -Math.PI / 2;
  }
  if (name === 'rua') {
    S.bg = '#a7dcff';
    const side = add(new THREE.PlaneGeometry(30, 6), M('#d8d2c8', {roughness: 0.9, clearcoat: 0}), 0, 0.01, 1.5, g); side.rotation.x = -Math.PI / 2; side.castShadow = false;
    const road = add(new THREE.PlaneGeometry(30, 10), M('#555a60', {roughness: 0.9, clearcoat: 0}), 0, 0, 9, g); road.rotation.x = -Math.PI / 2;
    const cols = ['#f6d6a8', '#bfe0d0', '#f2b5a7', '#d6cdee'];
    for (let k = -2; k <= 2; k++) { const c = cols[(k + 4) % 4]; add(RB(3.0, 5.5, 2, 0.05), M(c, {roughness: 0.9, clearcoat: 0}), k * 3.05, 2.75, -2.6, g);
      for (const yy of [1.6, 3.6]) for (const xx of [-0.7, 0.7]) add(RB(0.8, 1.0, 0.1, 0.05), M('#cfe9ff', {roughness: 0.1, clearcoat: 1}), k * 3.05 + xx, yy, -1.58, g); }
    for (const x of [-4.5, 4.5]) { add(CYL(0.15, 0.2, 2.5, 12), M('#7a5230'), x, 1.25, 0.6, g); add(SPH(1.0, 24, 16), M('#4f9a5a', {roughness: 0.7}), x, 3.0, 0.6, g); }
  }
  sets[name] = S; return S;
}

// ---------------- props ----------------
const propCache = {};
function makeProp(tipo) {
  const g = new THREE.Group();
  if (tipo === 'celular') { add(RB(0.24, 0.44, 0.05, 0.04), M('#1d1d22', {roughness: 0.2, clearcoat: 1}), 0, 0, 0, g); const s = add(new THREE.PlaneGeometry(0.2, 0.38), BASIC('#8fd6ff'), 0, 0, 0.03, g); }
  if (tipo === 'bolo') cake(g, 0, 0, 0, 0.6);
  if (tipo === 'bolo_feio') { add(CYL(0.3, 0.36, 0.25, 12), M('#7a4a2a', {roughness: 1, clearcoat: 0}), 0, 0.12, 0, g).rotation.z = 0.15; add(SPH(0.1, 10, 8), M('#222'), 0.1, 0.28, 0, g); }
  if (tipo === 'tigela') { add(new THREE.SphereGeometry(0.28, 32, 16, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), M('#ffffff', {side: THREE.DoubleSide, roughness: 0.2, clearcoat: 1}), 0, 0.28, 0, g); add(CYL(0.25, 0.25, 0.02, 32), M('#f7e3b0'), 0, 0.22, 0, g); const c = add(CYL(0.02, 0.02, 0.5, 8), M('#c8a165'), 0.08, 0.4, 0, g); c.rotation.z = 0.4; }
  if (tipo === 'livro') { add(RB(0.36, 0.5, 0.08, 0.02), M('#2d6cdf'), 0, 0, 0, g); add(RB(0.33, 0.47, 0.07, 0.01), M('#ffffff'), 0.015, 0, 0, g); }
  if (tipo === 'sacola') { add(RB(0.4, 0.45, 0.2, 0.03), M('#e84a7f'), 0, -0.25, 0, g); add(new THREE.TorusGeometry(0.1, 0.015, 8, 20, Math.PI), M('#e84a7f'), 0, -0.02, 0, g); }
  if (tipo === 'trofeu') { add(CYL(0.18, 0.08, 0.3, 24), M('#f2c14e', {metalness: 0.9, roughness: 0.25}), 0, 0.3, 0, g); add(CYL(0.04, 0.04, 0.15, 12), M('#f2c14e', {metalness: 0.9, roughness: 0.25}), 0, 0.08, 0, g); add(RB(0.25, 0.08, 0.2, 0.02), M('#5a3e1b'), 0, 0, 0, g); }
  if (tipo === 'dinheiro') { for (let k = 0; k < 5; k++) add(RB(0.4, 0.02, 0.2, 0.005), M('#5fbf6a', {roughness: 0.8, clearcoat: 0}), 0, k * 0.022, 0, g).rotation.y = k * 0.08; }
  if (tipo === 'carta') { add(RB(0.4, 0.28, 0.01, 0.005), M('#fff8e7', {roughness: 0.9, clearcoat: 0}), 0, 0, 0, g); add(SPH(0.04, 12, 8), M('#c0392b'), 0, 0, 0.01, g).scale.z = 0.3; }
  if (tipo === 'marmita') { add(RB(0.6, 0.22, 0.42, 0.05), M('#d8dde3', {metalness: 0.6, roughness: 0.35}), 0, 0.11, 0, g); add(RB(0.64, 0.06, 0.46, 0.03), M('#e9b44c'), 0, 0.25, 0, g); }
  if (tipo === 'microfone') { add(CYL(0.035, 0.05, 0.35, 12), M('#222'), 0, -0.15, 0, g); add(SPH(0.08, 16, 12), M('#888', {metalness: 0.8, roughness: 0.3}), 0, 0.06, 0, g); }
  if (tipo === 'vassoura') { add(CYL(0.025, 0.025, 1.3, 10), M('#b07a3a', {roughness: 0.7, clearcoat: 0}), 0, 0.2, 0, g); add(CYL(0.06, 0.2, 0.32, 14), M('#e2b84a', {roughness: 1, clearcoat: 0}), 0, -0.58, 0, g); add(CYL(0.065, 0.065, 0.06, 14), M('#c0392b'), 0, -0.42, 0, g); }
  if (tipo === 'anel') { add(RB(0.34, 0.16, 0.3, 0.03), M('#8e1b34', {roughness: 0.8, clearcoat: 0.2}), 0, 0.08, 0, g); const lid = add(RB(0.34, 0.05, 0.3, 0.02), M('#8e1b34', {roughness: 0.8, clearcoat: 0.2}), 0, 0.3, -0.13, g); lid.rotation.x = -1.2; add(RB(0.28, 0.03, 0.24, 0.01), M('#f2e6d8', {roughness: 1, clearcoat: 0}), 0, 0.165, 0, g); const r = add(new THREE.TorusGeometry(0.08, 0.018, 12, 32), M('#f2c14e', {metalness: 0.95, roughness: 0.2}), 0, 0.25, 0, g); const gem = add(new THREE.OctahedronGeometry(0.05), new THREE.MeshPhysicalMaterial({color: '#dff6ff', roughness: 0, metalness: 0.1, clearcoat: 1, emissive: '#9fdcff', emissiveIntensity: 0.6}), 0, 0.35, 0, g); gem.scale.set(1, 1.3, 1); }
  if (tipo === 'conta') { add(RB(0.32, 0.46, 0.04, 0.02), M('#1d1d22', {roughness: 0.5}), 0, 0, 0, g); add(new THREE.PlaneGeometry(0.24, 0.36), M('#ffffff', {roughness: 1, clearcoat: 0}), 0, 0.02, 0.025, g); for (let k = 0; k < 5; k++) add(new THREE.PlaneGeometry(0.18, 0.02), BASIC('#555555'), 0, 0.14 - k * 0.06, 0.027, g); }
  if (tipo === 'presente') { add(RB(0.45, 0.4, 0.45, 0.04), M('#7b5cd6'), 0, 0.2, 0, g); add(RB(0.47, 0.42, 0.08, 0.02), M('#f2c14e'), 0, 0.2, 0, g); add(RB(0.08, 0.42, 0.47, 0.02), M('#f2c14e'), 0, 0.2, 0, g); }
  return g;
}

// ---------------- efeitos e câmera ----------------
const fx = new THREE.Group(); scene.add(fx);
const tearMat = new THREE.MeshPhysicalMaterial({color: '#7fd3ff', roughness: 0.05, clearcoat: 1, transparent: true, opacity: 0.85});
const heartGeo = (() => { const s = new THREE.Shape(); s.moveTo(0, 0.25); s.bezierCurveTo(0, 0.3, -0.05, 0.4, -0.2, 0.4); s.bezierCurveTo(-0.45, 0.4, -0.45, 0.12, -0.45, 0.12); s.bezierCurveTo(-0.45, -0.05, -0.3, -0.22, 0, -0.4); s.bezierCurveTo(0.3, -0.22, 0.45, -0.05, 0.45, 0.12); s.bezierCurveTo(0.45, 0.12, 0.45, 0.4, 0.2, 0.4); s.bezierCurveTo(0.05, 0.4, 0, 0.3, 0, 0.25); return new THREE.ExtrudeGeometry(s, {depth: 0.12, bevelEnabled: true, bevelSize: 0.04, bevelThickness: 0.04, bevelSegments: 3}); })();
const heartMat = M('#ff3b6b', {roughness: 0.25, clearcoat: 1});
const starMat = new THREE.MeshBasicMaterial({color: '#ffe066'});
const steamMat = new THREE.MeshStandardMaterial({color: '#ffffff', transparent: true, opacity: 0.5, depthWrite: false});

function headWorld(P) { const v = new THREE.Vector3(); P.head.getWorldPosition(v); return v; }
function effects(shot, t) {
  fx.clear();
  for (const e of shot.efeitos || []) {
    const P = e.ator ? people[e.ator] : null; const hp = P ? headWorld(P) : new THREE.Vector3(e.x || 0, e.y || 2, e.z || 0);
    if (e.tipo === 'lagrimas' && P) for (const s of [-1, 1]) for (let k = 0; k < 3; k++) { const ph = ((t * 1.2 + k / 3) % 1); const q = P.eyes[s < 0 ? 0 : 1].g; const v = new THREE.Vector3(); q.getWorldPosition(v);
      const d = add(SPH(0.045, 12, 10), tearMat, v.x + s * 0.03, v.y - 0.08 - ph * 0.9, v.z + 0.12 + ph * 0.15, fx); d.scale.y = 1.4; d.castShadow = false; }
    if (e.tipo === 'coracoes') for (let k = 0; k < 9; k++) { const ph = (t * 0.45 + k / 9) % 1; const h = add(heartGeo, heartMat, hp.x + Math.sin(k * 2.3) * 0.9 + Math.sin(t * 2 + k) * 0.1, hp.y - 0.6 + ph * 2.2, hp.z + 0.5 + Math.cos(k) * 0.3, fx); h.scale.setScalar(0.35 * Math.sin(ph * Math.PI)); h.rotation.y = Math.sin(t * 2 + k) * 0.5; }
    if (e.tipo === 'brilhos') for (let k = 0; k < 14; k++) { const ph = (t * 0.8 + k / 14) % 1; const s = add(new THREE.OctahedronGeometry(0.08), starMat, hp.x + Math.cos(k * 1.7) * 1.0, hp.y - 0.4 + Math.sin(k * 2.1) * 0.9, hp.z + 0.6, fx); s.scale.set(1, 2.2, 1).multiplyScalar(Math.sin(ph * Math.PI)); s.rotation.y = t * 3; s.castShadow = false; }
    if (e.tipo === 'raiva' && P) for (let k = 0; k < 5; k++) { const ph = (t * 1.5 + k / 5) % 1; const s = add(SPH(0.12, 12, 10), steamMat, hp.x + (k % 2 ? 0.35 : -0.35) + Math.sin(t * 3 + k) * 0.05, hp.y + 0.6 + ph * 0.8, hp.z, fx); s.scale.setScalar(0.6 + ph); s.material = steamMat; s.castShadow = false; }
    if (e.tipo === 'exclamacao' && P) { const pop = Math.min(1, t / 0.2); const m = M('#ff3333'); add(RB(0.12, 0.42, 0.12, 0.05), m, hp.x + 0.55, hp.y + 0.95, hp.z, fx).scale.setScalar(pop); add(SPH(0.075), m, hp.x + 0.55, hp.y + 0.62, hp.z, fx).scale.setScalar(pop); }
    if (e.tipo === 'confete') { const R = rng(7); const cols = ['#ff5fa2', '#ffd23f', '#3ec1d3', '#7bd389', '#ff8c42']; for (let k = 0; k < 70; k++) { const x = (R() - 0.5) * 7, sp = 0.6 + R(), ph = (t * sp * 0.35 + R()) % 1; const c = add(RB(0.08, 0.14, 0.02, 0.005), M(cols[k % 5]), x + Math.sin(t * 2 + k) * 0.2, 5.5 - ph * 6, (R() - 0.3) * 3, fx); c.rotation.set(t * 3 + k, t * 2, k); c.castShadow = false; } }
    if (e.tipo === 'zzz' && P) { for (let k = 0; k < 3; k++) { const ph = (t * 0.5 + k / 3) % 1; const z = add(RB(0.25 * (1 - ph * 0.3), 0.05, 0.05, 0.02), M('#ffffff'), hp.x + 0.5 + ph * 0.6, hp.y + 0.5 + ph * 1.0, hp.z, fx); z.rotation.z = -0.5; } }
  }
}

function camFor(shot, t, d) {
  const c = shot.cam || 'geral', pIn = t / Math.max(d, 0.1);
  let tgt = new THREE.Vector3(0, 1.9, 0), dist = 13, h = 2.6, side = 0.2;
  const ids = (shot.atores || []).map(a => a.id);
  if (c.startsWith('close') || c.startsWith('medio')) {
    const id = c.split(':')[1] || ids[0]; const P = people[id];
    const hp = P ? headWorld(P) : tgt; tgt = hp.clone();
    const tm = (P && P.o.tamanho) || 1;
    if (c.startsWith('close')) { dist = 5.2 * Math.max(0.55, tm); h = hp.y + 0.2; tgt.y += 0.0; side = (P && P.root.position.x < 0 ? 0.5 : -0.5); }
    else { dist = 8.8 * Math.max(0.55, tm); h = hp.y + 0.05; tgt.y -= 0.4; side = (P && P.root.position.x < 0 ? 0.8 : -0.8); }
  } else if (c === 'dupla') { dist = 10.5; h = 2.5; tgt.y = 1.95; }
  else if (c === 'aberta') { dist = 17; h = 3.2; tgt.y = 2.6; }
  else if (c === 'baixo') { dist = 8.5; h = 0.9; tgt.y = 2.3; }
  else if (c === 'alto') { dist = 11; h = 6.5; tgt.y = 1.2; }
  if (c === 'geral' || c === 'dupla' || c === 'baixo' || c === 'alto' || c === 'aberta') {
    const xs = (shot.atores || []).map(a => a.x_fim != null ? lerp(a.x, a.x_fim, 0.5) : a.x); if (xs.length) tgt.x = (Math.min(...xs) + Math.max(...xs)) / 2;
  }
  // PUNCH (21/12, melhoria TikTok): nas cenas de gancho/revelação a câmera entra 22% mais perto em 0,35 s
  // e continua empurrando (12%), em vez do zoom lento de 7%. Automático na cena 0 e em cena com tremer; ou "punch": true.
  const punch = shot.punch === true || (shot.punch !== false && (shot._idx === 0 || shot.tremer));
  let push = 1 - (shot.zoom === false ? 0 : 0.07 * pIn);
  if (punch) { const k = Math.min(1, t / 0.35), e = 1 - Math.pow(1 - k, 3); push = 1 + 0.22 - 0.22 * e - 0.12 * pIn; }
  const sway = Math.sin(t * 0.6) * 0.08;
  cam.position.set(tgt.x + side + sway, h, tgt.z + dist * push);
  if (punch && t < 0.5) { const a = (0.5 - t) / 0.5 * 0.06; cam.position.x += Math.sin(t * 60) * a; cam.position.y += Math.cos(t * 47) * a; }
  if (shot.tremer) { cam.position.x += Math.sin(t * 50) * 0.04 * Math.max(0, 1 - t * 2); cam.position.y += Math.cos(t * 43) * 0.04 * Math.max(0, 1 - t * 2); }
  cam.lookAt(tgt);
}

// ---------------- 2D: legenda e selos ----------------
function roundRect(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }
function caption(text, t, d, speaker) {
  if (!text) return;
  const words = text.split(/\s+/), total = words.reduce((a, w) => a + w.length + 2, 0);
  let acc = 0, cur = 0; const tt = Math.min(1, t / Math.max(0.3, d - 0.35)) * total;
  for (let i = 0; i < words.length; i++) { acc += words[i].length + 2; if (tt >= acc - words[i].length - 2) cur = i; }
  ctx.font = '900 68px "Arial Black", Arial, sans-serif'; ctx.textBaseline = 'alphabetic';
  const sp = ctx.measureText(' ').width, maxw = 920, lines = []; let line = [], lw = 0;
  words.forEach((w, i) => { const ww = ctx.measureText(w.toUpperCase()).width; if (line.length && lw + sp + ww > maxw) { lines.push([line, lw]); line = []; lw = 0; } lw += (line.length ? sp : 0) + ww; line.push([i, w.toUpperCase(), ww]); });
  if (line.length) lines.push([line, lw]);
  const lh = 82, y0 = 1560 - (lines.length - 1) * lh / 2;
  if (speaker) { ctx.font = '900 40px "Arial Black", Arial'; const nw = ctx.measureText(speaker.toUpperCase()).width + 44; ctx.fillStyle = '#ffd23f'; roundRect(ctx, W / 2 - nw / 2, y0 - 125, nw, 58, 29); ctx.fill(); ctx.fillStyle = '#2a1a00'; ctx.textAlign = 'center'; ctx.fillText(speaker.toUpperCase(), W / 2, y0 - 82); ctx.textAlign = 'left'; ctx.font = '900 68px "Arial Black", Arial, sans-serif'; }
  lines.forEach(([ws, w], li) => {
    let x = W / 2 - w / 2; const y = y0 + li * lh;
    ws.forEach(([i, s, ww]) => {
      const on = i === cur, sc = on ? 1.08 : 1;
      ctx.save(); ctx.translate(x + ww / 2, y - 24); ctx.scale(sc, sc); ctx.translate(-(x + ww / 2), -(y - 24));
      ctx.lineJoin = 'round'; ctx.lineWidth = 14; ctx.strokeStyle = '#111'; ctx.strokeText(s, x, y);
      ctx.fillStyle = on ? '#ffd23f' : i < cur ? '#ffffff' : '#ffffff'; ctx.fillText(s, x, y); ctx.restore();
      x += ww + sp;
    });
  });
}
function badge(txt, t, y = 300, bg = '#ff3b6b', fg = '#ffffff') {
  if (!txt) return; const k = Math.min(1, t / 0.25), s = k < 1 ? 0.6 + 0.5 * Math.sin(k * Math.PI / 2) * 1.0 : 1 + Math.sin(t * 5) * 0.02;
  ctx.save(); ctx.translate(W / 2, y); ctx.rotate(-0.04); ctx.scale(s, s);
  ctx.font = '900 76px "Arial Black", Arial'; const w = ctx.measureText(txt).width + 80;
  ctx.fillStyle = 'rgba(0,0,0,0.3)'; roundRect(ctx, -w / 2 + 8, -60 + 10, w, 120, 30); ctx.fill();
  ctx.fillStyle = bg; roundRect(ctx, -w / 2, -60, w, 120, 30); ctx.fill();
  ctx.fillStyle = fg; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, 0, 4); ctx.restore(); ctx.textAlign = 'left';
}
function titleTop(txt, t) {
  if (!txt) return; ctx.save();
  // 20/12: sem fade-in. O 1º quadro precisa mostrar o título forte (antes saía rosa apagado na capa)
  const k = 1, pulse = 1 + 0.04 * Math.sin(t * 6);
  ctx.globalAlpha = 1; ctx.textAlign = 'center'; ctx.lineJoin = 'round';
  const fs = 86; ctx.font = `900 ${fs}px "Arial Black", Arial`;
  const words = String(txt).split(' '), lines = []; let cur = '';
  for (const w of words) { const tt = cur ? cur + ' ' + w : w; if (ctx.measureText(tt).width > W - 140 && cur) { lines.push(cur); cur = w; } else cur = tt; }
  if (cur) lines.push(cur);
  const lh = fs * 1.12, top = 120, boxH = lines.length * lh + 50;
  ctx.translate(W / 2, top + boxH / 2); ctx.scale(pulse * k + (1 - k) * 0.6, pulse * k + (1 - k) * 0.6); ctx.translate(-W / 2, -(top + boxH / 2));
  ctx.fillStyle = '#e8213f'; roundRect(ctx, 50, top, W - 100, boxH, 36); ctx.fill();
  ctx.lineWidth = 8; ctx.strokeStyle = '#ffffff'; roundRect(ctx, 50, top, W - 100, boxH, 36); ctx.stroke();
  lines.forEach((ln, j) => { const y = top + 25 + lh * (j + 0.8); ctx.lineWidth = 12; ctx.strokeStyle = '#111'; ctx.strokeText(ln, W / 2, y); ctx.fillStyle = '#ffe14d'; ctx.fillText(ln, W / 2, y); });
  ctx.restore(); ctx.textAlign = 'left';
}
function endcard(t, canal) {
  const k = Math.min(1, t / 0.4); ctx.fillStyle = `rgba(20,10,30,${0.55 * k})`; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.globalAlpha = k; ctx.textAlign = 'center';
  ctx.font = '900 110px "Arial Black", Arial'; ctx.lineJoin = 'round'; ctx.lineWidth = 18; ctx.strokeStyle = '#111';
  ctx.strokeText('VIROU O JOGO', W / 2, 820); ctx.fillStyle = '#ffd23f'; ctx.fillText('VIROU O JOGO', W / 2, 820);
  ctx.font = '900 56px "Arial Black", Arial'; ctx.lineWidth = 10; ctx.strokeText(canal, W / 2, 920); ctx.fillStyle = '#fff'; ctx.fillText(canal, W / 2, 920);
  ctx.fillStyle = '#ff3b6b'; roundRect(ctx, W / 2 - 330, 990, 660, 120, 60); ctx.fill(); ctx.fillStyle = '#fff'; ctx.font = '900 54px "Arial Black", Arial'; ctx.fillText(STORY.fim_texto || 'SEGUE PRA MAIS!', W / 2, 1070);
  ctx.restore(); ctx.textAlign = 'left';
}

// ---------------- API ----------------
let STORY = null; const shotProps = [];
window.setup = (story) => {
  STORY = story;
  for (const [id, o] of Object.entries(story.elenco)) makePerson(id, o);
  story.cenas.forEach((sh, i) => {
    buildSet(sh.cenario, story.cenarios?.[sh.cenario] || {});
    shotProps[i] = (sh.props || []).map(p => { const g = makeProp(p.tipo); g.visible = false; scene.add(g); return {g, p}; });
  });
  return true;
};
let lastSet = null;
window.frame = (i, t, d, amp, final) => {
  const sh = STORY.cenas[i];
  for (const [n, S] of Object.entries(sets)) S.g.visible = n === sh.cenario;
  const S = sets[sh.cenario];
  scene.background = new THREE.Color(S.bg); sun.intensity = S.sunI; sun.position.set(...S.sun); hemi.intensity = S.hemi; scene.environmentIntensity = S.env; gl.toneMappingExposure = S.exp;
  if (S.water) S.water.material.color.setHSL(0.55, 0.7, 0.55 + Math.sin(t * 2) * 0.02);
  for (const P of Object.values(people)) P.root.visible = false;
  (sh.atores || []).forEach(a => { const P = people[a.id]; if (P) { posePerson(P, a, t + i * 3.7, a.id === sh.fala ? amp : 0, t); P.root.scale.setScalar(P.o.tamanho || 1); if (a.y) P.root.position.y += a.y; } }); // 24/12: tamanho (bebê) e y (no colo)
  shotProps.forEach((arr, j) => arr.forEach(({g}) => g.visible = false));
  scene.updateMatrixWorld(true);
  (shotProps[i] || []).forEach(({g, p}) => {
    g.visible = true;
    if (p.mao) { const P = people[p.mao.split(':')[0]]; const A = P.arms[p.mao.endsWith('esq') ? 0 : 1]; const v = new THREE.Vector3(); A.hand.getWorldPosition(v); g.position.copy(v).add(new THREE.Vector3(...(p.off || [0, 0.05, 0.12]))); g.rotation.set(...(p.rot || [0, P.root.rotation.y, 0])); }
    else { g.position.set(p.x || 0, p.y || 0, p.z || 0); g.rotation.set(0, p.ry || 0, 0); }
    if (p.escala) g.scale.setScalar(p.escala);
    if (p.surge != null) { const k = Math.max(0, Math.min(1, (t - p.surge) / 0.3)); g.scale.setScalar((p.escala || 1) * (k < 1 ? k * 1.15 : 1)); }
  });
  effects(sh, t);
  sh._idx = i; camFor(sh, t, d);
  gl.render(scene, cam);
  ctx.drawImage(gl.domElement, 0, 0);
  const vg = ctx.createRadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.75); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,0.28)'); ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
  if (t < 0.15 && i > 0) { ctx.fillStyle = `rgba(255,255,255,${(0.15 - t) / 0.15 * 0.35})`; ctx.fillRect(0, 0, W, H); }
  if (i === 0) titleTop(STORY.titulo_topo, t);
  if (sh.selo) badge(sh.selo, t, sh.selo_y || 330, sh.selo_cor || '#ff3b6b');
  const spk = sh.fala && STORY.elenco[sh.fala] ? STORY.elenco[sh.fala].nome : null;
  caption(sh.legenda || sh.texto, t, d - (final ? 2.2 : 0), spk);
  if (final && t > d - 2.2) endcard(t - (d - 2.2), STORY.canal || '@viroujogo.historias');
  return out.toDataURL('image/jpeg', 0.92);
};
window.__ready = true;
