// Route Battle 3D — Siren League prototype.
// Real league models (Laura Matsuda, Atlanta Alphas / Karlach, LA HellHounds),
// joystick movement, Madden-style move buttons, league_contact-style contest math.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const LAURA_URL = window.__RB_LAURA_URL || '../models/laura.glb';
const KARLACH_URL = window.__RB_KARLACH_URL || '../models/karlach.glb';
const PROBE = new URLSearchParams(location.search).has('probe');

// Real Match 1 football stat lines (matches/match_001/STAT_LINES.md)
const STATS = {
  laura:   { name: 'Laura Matsuda', team: 'ATLANTA ALPHAS', color: 0x2e7dff,
             Mass: 58, Power: 68, Speed: 79, Agility: 76, Catch: 60, Tackle: 65, Grapple: 65, Stamina: 89, BreakTackle: 71, Route: 74 },
  karlach: { name: 'Karlach', team: 'LA HELLHOUNDS', color: 0xff5a3c,
             Mass: 88, Power: 92, Speed: 70, Agility: 65, Catch: 80, Tackle: 90, Grapple: 88, Stamina: 88, BreakTackle: 85, Route: 60 },
};
const FIELD = { halfW: 13, startZ: 12, endZ: -18, backZ: 20, frontZ: -24 };
const $ = id => document.getElementById(id);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
const rand = (a, b) => a + Math.random() * (b - a);

// ---------------- renderer / scene ----------------
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.setSize(innerWidth, innerHeight);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.15;
$('app').appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x070b16);
scene.fog = new THREE.Fog(0x070b16, 55, 130);
const camera = new THREE.PerspectiveCamera(55, innerWidth / innerHeight, 0.1, 300);

scene.add(new THREE.HemisphereLight(0x8fb4ff, 0x1a2410, 0.55));
const moon = new THREE.DirectionalLight(0xbfd4ff, 0.5);
moon.position.set(-18, 30, -10);
scene.add(moon);

// ---- field ----
function turfTexture() {
  const c = document.createElement('canvas'); c.width = 1024; c.height = 2048;
  const g = c.getContext('2d');
  g.fillStyle = '#1d6b24'; g.fillRect(0, 0, 1024, 2048);
  for (let i = 0; i < 2600; i++) { // turf noise
    g.fillStyle = Math.random() < .5 ? 'rgba(255,255,255,0.03)' : 'rgba(0,0,0,0.05)';
    g.fillRect(Math.random() * 1024, Math.random() * 2048, 3, 8);
  }
  const z2y = z => (z - FIELD.frontZ) / (FIELD.backZ - FIELD.frontZ) * 2048;
  const x2px = x => (x + 16) / 32 * 1024;
  // end zone
  g.fillStyle = '#12264f'; g.fillRect(0, 0, 1024, z2y(FIELD.endZ));
  g.fillStyle = '#ffd75e'; g.font = '900 92px Arial'; g.textAlign = 'center';
  g.fillText('ALPHAS', 512, z2y(FIELD.endZ) - 40);
  // yard lines every 5 m
  g.fillStyle = 'rgba(255,255,255,0.9)';
  for (let z = FIELD.frontZ; z <= FIELD.backZ; z += 5) g.fillRect(x2px(-FIELD.halfW), z2y(z) - 3, x2px(FIELD.halfW) - x2px(-FIELD.halfW), 6);
  // sidelines + hash marks
  g.fillRect(x2px(-FIELD.halfW) - 4, 0, 8, 2048); g.fillRect(x2px(FIELD.halfW) - 4, 0, 8, 2048);
  for (let z = FIELD.frontZ; z <= FIELD.backZ; z += 1) {
    g.fillRect(x2px(-3) - 2, z2y(z) - 2, 26, 4); g.fillRect(x2px(3) - 24, z2y(z) - 2, 26, 4);
  }
  // line of scrimmage
  g.fillStyle = '#2e7dff'; g.fillRect(x2px(-FIELD.halfW), z2y(FIELD.startZ) - 5, x2px(FIELD.halfW) - x2px(-FIELD.halfW), 10);
  const t = new THREE.CanvasTexture(c);
  t.anisotropy = 8; t.colorSpace = THREE.SRGBColorSpace;
  return t;
}
const turf = new THREE.Mesh(
  new THREE.PlaneGeometry(32, FIELD.backZ - FIELD.frontZ),
  new THREE.MeshStandardMaterial({ map: turfTexture(), roughness: 0.95 }));
turf.rotation.x = -Math.PI / 2;
turf.position.z = (FIELD.frontZ + FIELD.backZ) / 2;
turf.receiveShadow = true;
scene.add(turf);
const apron = new THREE.Mesh(new THREE.PlaneGeometry(240, 240),
  new THREE.MeshStandardMaterial({ color: 0x14171c, roughness: 1 }));
apron.rotation.x = -Math.PI / 2; apron.position.y = -0.03; apron.receiveShadow = true;
scene.add(apron);

// ---- street backdrop: fence, buildings, floodlights ----
function fenceTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 128;
  const g = c.getContext('2d');
  g.clearRect(0, 0, 128, 128);
  g.strokeStyle = 'rgba(190,200,210,0.85)'; g.lineWidth = 2;
  for (let i = -128; i < 256; i += 16) {
    g.beginPath(); g.moveTo(i, 0); g.lineTo(i + 128, 128); g.stroke();
    g.beginPath(); g.moveTo(i + 128, 0); g.lineTo(i, 128); g.stroke();
  }
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(30, 2);
  return t;
}
const fenceMat = new THREE.MeshBasicMaterial({ map: fenceTexture(), transparent: true, side: THREE.DoubleSide, depthWrite: false });
function addFence(w, x, z, ry) {
  const f = new THREE.Mesh(new THREE.PlaneGeometry(w, 3.2), fenceMat);
  f.position.set(x, 1.6, z); f.rotation.y = ry; scene.add(f);
}
addFence(70, 0, FIELD.frontZ - 3, 0); addFence(70, 0, FIELD.backZ + 3, 0);
addFence(50, -17.5, 0, Math.PI / 2); addFence(50, 17.5, 0, Math.PI / 2);

function buildingTexture(base, lit) {
  const c = document.createElement('canvas'); c.width = 128; c.height = 256;
  const g = c.getContext('2d');
  g.fillStyle = base; g.fillRect(0, 0, 128, 256);
  for (let y = 10; y < 240; y += 22) for (let x = 10; x < 110; x += 24) {
    g.fillStyle = Math.random() < lit ? '#ffd98a' : '#232a38';
    g.fillRect(x, y, 13, 14);
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
const bTexA = buildingTexture('#1a1f2b', .38), bTexB = buildingTexture('#241d1a', .3), bTexC = buildingTexture('#161c26', .45);
[[-30, -34, 16, 30, bTexA], [-9, -38, 14, 38, bTexB], [14, -36, 18, 26, bTexC], [33, -32, 13, 34, bTexA],
 [-32, 30, 15, 24, bTexC], [30, 32, 17, 28, bTexB], [0, 42, 20, 20, bTexA], [-38, 0, 12, 30, bTexB], [38, 2, 12, 26, bTexC]
].forEach(([x, z, w, h, t]) => {
  const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, 10),
    new THREE.MeshStandardMaterial({ map: t, roughness: .9 }));
  b.position.set(x, h / 2, z); scene.add(b);
});
// floodlight poles
const spotTargets = [];
[[-15, FIELD.frontZ + 1], [15, FIELD.frontZ + 1], [-15, 6], [15, 6]].forEach(([x, z], i) => {
  const pole = new THREE.Mesh(new THREE.CylinderGeometry(.18, .24, 11, 8),
    new THREE.MeshStandardMaterial({ color: 0x30343c, roughness: .6, metalness: .6 }));
  pole.position.set(x, 5.5, z); scene.add(pole);
  const head = new THREE.Mesh(new THREE.BoxGeometry(1.7, .7, .3),
    new THREE.MeshStandardMaterial({ color: 0x222, emissive: 0xfff2cc, emissiveIntensity: 2.2 }));
  head.position.set(x, 11.1, z); head.lookAt(0, 0, -4); scene.add(head);
  if (i < 2) {
    const s = new THREE.SpotLight(0xfff3d0, 900, 90, .62, .45, 1.6);
    s.position.set(x, 11, z);
    s.target.position.set(0, 0, -4); s.castShadow = i === 0;
    if (s.castShadow) { s.shadow.mapSize.set(1024, 1024); }
    scene.add(s, s.target); spotTargets.push(s);
  }
});
// cones at the line
const coneMat = new THREE.MeshStandardMaterial({ color: 0xff6a00, roughness: .7 });
for (let x = -12; x <= 12; x += 4) {
  const cone = new THREE.Mesh(new THREE.ConeGeometry(.22, .5, 10), coneMat);
  cone.position.set(x, .25, FIELD.startZ + 1.2); cone.castShadow = true; scene.add(cone);
}
// football
const ball = new THREE.Group();
{
  const b = new THREE.Mesh(new THREE.SphereGeometry(.17, 18, 14),
    new THREE.MeshStandardMaterial({ color: 0x7a3b14, roughness: .55 }));
  b.scale.set(1, .78, 1.55); b.castShadow = true; ball.add(b);
  const lace = new THREE.Mesh(new THREE.BoxGeometry(.02, .02, .16),
    new THREE.MeshStandardMaterial({ color: 0xffffff }));
  lace.position.y = .14; ball.add(lace);
  ball.visible = false; scene.add(ball);
}
// dust particles
const DUST_N = 240;
const dustGeo = new THREE.BufferGeometry();
const dustPos = new Float32Array(DUST_N * 3);
const dustVel = new Float32Array(DUST_N * 3);
dustGeo.setAttribute('position', new THREE.BufferAttribute(dustPos, 3));
const dust = new THREE.Points(dustGeo, new THREE.PointsMaterial({
  color: 0xcbb98a, size: .14, transparent: true, opacity: 0, depthWrite: false }));
dust.frustumCulled = false; scene.add(dust);
let dustLife = 0;
function dustBurst(x, z, power = 1) {
  for (let i = 0; i < DUST_N; i++) {
    dustPos[i * 3] = x + rand(-.3, .3); dustPos[i * 3 + 1] = .12; dustPos[i * 3 + 2] = z + rand(-.3, .3);
    const a = Math.random() * Math.PI * 2, r = rand(.4, 2.1) * power;
    dustVel[i * 3] = Math.cos(a) * r; dustVel[i * 3 + 1] = rand(.6, 2.4) * power; dustVel[i * 3 + 2] = Math.sin(a) * r;
  }
  dustGeo.attributes.position.needsUpdate = true;
  dustLife = 1;
}
function tickDust(dt) {
  if (dustLife <= 0) { dust.material.opacity = 0; return; }
  dustLife -= dt * .9;
  for (let i = 0; i < DUST_N; i++) {
    dustVel[i * 3 + 1] -= 3.4 * dt;
    dustPos[i * 3] += dustVel[i * 3] * dt;
    dustPos[i * 3 + 1] = Math.max(.05, dustPos[i * 3 + 1] + dustVel[i * 3 + 1] * dt);
    dustPos[i * 3 + 2] += dustVel[i * 3 + 2] * dt;
  }
  dustGeo.attributes.position.needsUpdate = true;
  dust.material.opacity = clamp(dustLife, 0, 1) * .85;
}

// ---------------- characters ----------------
const normName = s => s.toLowerCase().replace(/[^a-z0-9]/g, '');
const BONE_CANDIDATES = {
  spine:  ['defspine', 'spine', 'abdomenlower', 'abdomen', 'spine1'],
  chest:  ['defchest', 'defspine003', 'defspine002', 'chest', 'chestupper', 'chestlower', 'spine003', 'spine002', 'spine2'],
  head:   ['defspine006', 'defhead', 'head', 'neckupper'],
  thighL: ['defthighl', 'thighbendl', 'thighl', 'lthigh', 'lthighbend', 'leftthigh', 'thighleft'],
  thighR: ['defthighr', 'thighbendr', 'thighr', 'rthigh', 'rthighbend', 'rightthigh', 'thighright'],
  shinL:  ['defshinl', 'shinbendl', 'shinl', 'lshin', 'leftshin', 'calfl', 'lcalf'],
  shinR:  ['defshinr', 'shinbendr', 'shinr', 'rshin', 'rightshin', 'calfr', 'rcalf'],
  footL:  ['deffootl', 'footl', 'lfoot', 'leftfoot'],
  footR:  ['deffootr', 'footr', 'rfoot', 'rightfoot'],
  uarmL:  ['defupperarml', 'upperarmbendl', 'upperarml', 'lupperarm', 'lshldr', 'leftupperarm', 'upperarmleft'],
  uarmR:  ['defupperarmr', 'upperarmbendr', 'upperarmr', 'rupperarm', 'rshldr', 'rightupperarm', 'upperarmright'],
  farmL:  ['defforearml', 'forearmbendl', 'forearml', 'lforearm', 'leftforearm'],
  farmR:  ['defforearmr', 'forearmbendr', 'forearmr', 'rforearm', 'rightforearm'],
  handL:  ['defhandl', 'handl', 'hand0l', 'lhand', 'lefthand'],
  handR:  ['defhandr', 'handr', 'hand0r', 'rhand', 'righthand'],
};

class Character {
  constructor(key, stats, targetHeight) {
    this.key = key; this.stats = stats; this.targetHeight = targetHeight;
    this.group = new THREE.Group();          // field position + heading
    this.pivot = new THREE.Group();          // tumble pivot
    this.group.add(this.pivot);
    this.pos = new THREE.Vector3();
    this.vel = new THREE.Vector2(0, 0);      // x, z
    this.heading = Math.PI;                  // face -Z (up-field)
    this.speed = 0;
    this.phase = Math.random() * 6;
    this.bones = {}; this.rest = {};
    this.poseCur = {};                        // role -> THREE.Quaternion (smoothed)
    this.state = 'idle';                      // idle | run | down | held | getup
    this.downT = 0; this.fallDir = 1; this.fallSide = 0;
    this.flop = null;
    this.move = null; this.moveT = 0;         // active special move
    this.stamina = 1;
    this.airY = 0; this.vy = 0;               // jump/dive height
    this.contactCd = 0;
    this.pitchSign = 1;                       // rig pitch convention (calibrated per model)
  }
  async load(url) {
    const gltf = await new GLTFLoader().loadAsync(url);
    this.model = gltf.scene;
    // normalize: measure height, scale to target, feet on y=0
    const box = new THREE.Box3().setFromObject(this.model);
    const h = box.max.y - box.min.y;
    const s = this.targetHeight / h;
    this.model.scale.setScalar(s);
    this.model.position.y = -box.min.y * s;
    this.baseModelY = this.model.position.y;
    this.model.traverse(o => { if (o.isMesh) { o.castShadow = true; o.frustumCulled = false; } });
    this.pivot.add(this.model);
    // find bones
    const byNorm = {};
    this.model.traverse(o => { if (o.isBone) byNorm[normName(o.name)] = o; });
    for (const [role, cands] of Object.entries(BONE_CANDIDATES)) {
      for (const c of cands) {
        if (byNorm[c]) { this.bones[role] = byNorm[c]; break; }
      }
      if (!this.bones[role]) { // loose contains-match fallback
        const hit = Object.keys(byNorm).find(n => cands.some(c => n.includes(c)));
        if (hit) this.bones[role] = byNorm[hit];
      }
    }
    // Re-chain flat rigs: Karlach's G8F export parents every limb bone straight
    // to the hip, so a thigh rotation would leave shin/foot behind and tear the
    // leg at the knee. attach() preserves world transforms (rest pose and skin
    // bind matrices stay exact) while restoring the anatomical chain.
    this.model.updateMatrixWorld(true);
    const B = this.bones;
    const chain = (child, parent) => {
      if (!child || !parent || child.parent === parent) return;
      let p = parent; while (p) { if (p === child) return; p = p.parent; } // cycle guard
      parent.attach(child);
    };
    for (const s of ['L', 'R']) {
      chain(B['shin' + s], B['thigh' + s]);
      chain(B['foot' + s], B['shin' + s]);
      chain(B['farm' + s], B['uarm' + s]);
      chain(B['hand' + s], B['farm' + s]);
      chain(B['uarm' + s], B.chest);
    }
    this.model.updateMatrixWorld(true);
    for (const role of Object.keys(this.bones)) {
      this.rest[role] = this.bones[role].quaternion.clone();
      this.poseCur[role] = this.bones[role].quaternion.clone();
    }
    this.boneReport = Object.fromEntries(Object.entries(this.bones).map(([k, b]) => [k, b.name]));
    scene.add(this.group);
    return this;
  }
  get topSpeed() { return 4.4 + this.stats.Speed * 0.042; }        // Laura 7.7, Karlach 7.3
  get accel() { return 10 + this.stats.Agility * 0.12; }
  momentum() { return this.stats.Mass * (this.speed / this.topSpeed); }
  place(x, z, heading) {
    this.pos.set(x, 0, z); this.heading = heading;
    this.vel.set(0, 0); this.speed = 0; this.airY = 0; this.vy = 0;
    this.state = 'idle'; this.move = null;
    this.model.rotation.set(0, 0, 0); this.model.position.y = this.baseModelY;
    this.syncTransform(0);
  }
  startMove(name) {
    if (this.state === 'down' || this.state === 'held' || this.move) return false;
    const M = {
      jukeL: .42, jukeR: .42, spin: .4, hurdle: .62, dive: .58, stiffarm: .5,
      wrap: .45, divetackle: .6,
    };
    if (!(name in M)) return false;
    this.move = name; this.moveT = 0;
    if (name === 'jukeL') this.vel.x -= 4.6;
    if (name === 'jukeR') this.vel.x += 4.6;
    if (name === 'hurdle' && this.airY === 0) this.vy = 4.7;
    if (name === 'dive' && this.airY === 0) { this.vy = 3.1; this.boost(2.6); }
    if (name === 'divetackle' && this.airY === 0) { this.vy = 2.9; this.boost(3.4); }
    if (name === 'wrap') this.boost(1.6);
    return true;
  }
  boost(f) { // forward burst along heading
    this.vel.x += Math.sin(this.heading) * f;
    this.vel.y += Math.cos(this.heading) * f;
  }
  knockDown(power, dirX, dirZ, hard = false) {
    this.state = 'down'; this.downT = 0; this.move = null;
    this.fallPower = clamp(power, .5, 2.2);
    this.fallDir = (dirZ * Math.cos(this.heading) - dirX * Math.sin(this.heading)) >= 0 ? 1 : -1;
    this.fallSide = clamp((dirX * Math.cos(this.heading) + dirZ * Math.sin(this.heading)) * 1.4, -1, 1);
    this.slide = new THREE.Vector2(dirX, dirZ).multiplyScalar(1.6 * this.fallPower);
    this.flop = {};
    for (const r of ['uarmL', 'uarmR', 'farmL', 'farmR', 'thighL', 'thighR', 'shinL', 'shinR'])
      this.flop[r] = [rand(-.7, .7), rand(-.4, .4), rand(-.9, .9)];
    if (hard) dustBurst(this.pos.x, this.pos.z, 1.3);
  }
  getUp() { if (this.state === 'down') { this.state = 'getup'; this.downT = 0; } }
  // ---- per-frame update ----
  update(dt, control) {
    // control: {mx, mz (desired world dir -1..1), sprint}
    this.contactCd = Math.max(0, this.contactCd - dt);
    const top = this.topSpeed * (control.sprint && this.stamina > .05 ? 1.32 : 1);
    if (control.sprint && (Math.abs(control.mx) + Math.abs(control.mz)) > .1 && this.state === 'run')
      this.stamina = Math.max(0, this.stamina - dt * (0.32 - this.stats.Stamina * 0.0022));
    else this.stamina = Math.min(1, this.stamina + dt * .12);

    if (this.state === 'down') {
      this.downT += dt;
      this.pos.x += this.slide.x * dt; this.pos.z += this.slide.y * dt;
      this.slide.multiplyScalar(Math.max(0, 1 - dt * 3.2));
      this.speed = this.slide.length();
      this.vel.set(this.slide.x, this.slide.y);
    } else if (this.state === 'held') {
      this.speed = 0; this.vel.set(0, 0);
    } else {
      // steering toward desired velocity (analog)
      const dvx = control.mx * top, dvz = control.mz * top;
      const k = 1 - Math.exp(-dt * (this.accel / Math.max(1, top)) * 2.4);
      this.vel.x += (dvx - this.vel.x) * k;
      this.vel.y += (dvz - this.vel.y) * k;
      this.pos.x += this.vel.x * dt;
      this.pos.z += this.vel.y * dt;
      this.speed = this.vel.length();
      if (this.speed > .4) {
        const target = Math.atan2(this.vel.x, this.vel.y);
        let d = target - this.heading;
        while (d > Math.PI) d -= Math.PI * 2;
        while (d < -Math.PI) d += Math.PI * 2;
        this.heading += d * (1 - Math.exp(-dt * (4 + this.stats.Agility * .06)));
        this.state = 'run';
      } else if (this.state === 'run' && this.speed <= .4) this.state = 'idle';
    }
    // vertical (jump / dive arcs)
    if (this.vy !== 0 || this.airY > 0) {
      this.vy -= 12.5 * dt;
      this.airY += this.vy * dt;
      if (this.airY <= 0) { this.airY = 0; this.vy = 0; if (this.move === 'hurdle' || this.move === 'dive' || this.move === 'divetackle') this.move = null; }
    }
    // move timers
    if (this.move) {
      this.moveT += dt;
      const dur = { jukeL: .42, jukeR: .42, spin: .4, hurdle: .62, dive: .58, stiffarm: .5, wrap: .45, divetackle: .6 }[this.move];
      if (this.moveT >= dur && this.airY === 0) this.move = null;
      if (this.move === 'spin') this.heading += dt * (Math.PI * 2 / .4);
    }
    this.phase += dt * (3 + this.speed * 1.9) * (this.state === 'run' ? 1 : 0);
    this.syncTransform(dt);
    this.applyPose(dt);
  }
  syncTransform(dt) {
    this.group.position.set(this.pos.x, 0, this.pos.z);
    this.group.rotation.y = this.heading;
    // tumble / air / held offsets on the model root
    const m = this.model; if (!m) return;
    let rx = 0, rz = 0, y = this.baseModelY + this.airY, extraYaw = 0;
    if (this.state === 'down') {
      const t = clamp(this.downT / .5, 0, 1), e = 1 - Math.pow(1 - t, 3);
      rx = -this.fallDir * e * 1.45;
      rz = this.fallSide * e * .8;
      y = this.baseModelY + Math.sin(t * Math.PI) * .18 - e * (this.targetHeight * .38);
    } else if (this.state === 'getup') {
      const t = clamp(this.downT / .6, 0, 1);
      this.downT += dt;
      rx = -this.fallDir * (1 - t) * 1.45;
      rz = this.fallSide * (1 - t) * .8;
      y = this.baseModelY - (1 - t) * (this.targetHeight * .38);
      if (t >= 1) this.state = 'idle';
    }
    if (this.move === 'dive' || this.move === 'divetackle') rx = -.9 * Math.sin(Math.PI * clamp(this.moveT / .58, 0, 1));
    if (this.move === 'spin') extraYaw = 0; // heading already spins
    m.rotation.set(rx, extraYaw, rz);
    m.position.y = y;
  }
  // ---- procedural pose on the real rig ----
  poseTargets() {
    const T = {}; const S = this.pitchSign;
    const set = (r, x, y, z) => { T[r] = [x * (r.startsWith('thigh') || r.startsWith('shin') || r.startsWith('uarm') || r.startsWith('farm') || r === 'spine' || r === 'chest' ? S : 1), y, z]; };
    const t = performance.now() / 1000;
    if (this.state === 'down' || this.state === 'getup') {
      const f = this.flop || {};
      for (const r of Object.keys(f)) set(r, f[r][0] * .8, f[r][1], f[r][2]);
      set('spine', .12, 0, .1); set('head', -.2, 0, .15);
      set('thighL', f.thighL ? f.thighL[0] : .3, 0, .18); set('thighR', f.thighR ? f.thighR[0] : -.2, 0, -.15);
      return T;
    }
    if (this.state === 'held') { // dangling in the lift
      const w = Math.sin(t * 22) * .16, w2 = Math.cos(t * 19) * .14;
      set('thighL', .55 + w, 0, .12); set('thighR', .4 - w, 0, -.1);
      set('shinL', .7 + w2, 0, 0); set('shinR', .55 - w2, 0, 0);
      set('uarmL', -2.4 + w, 0, -.7); set('uarmR', -2.5 - w, 0, .7);
      set('farmL', .4, 0, 0); set('farmR', .4, 0, 0);
      set('spine', .1, 0, 0); set('head', -.25, 0, 0);
      return T;
    }
    const sp = clamp(this.speed / this.topSpeed, 0, 1);
    if (this.state === 'run' || sp > .03) {
      const p = this.phase, a = .25 + .75 * sp;
      set('thighL', Math.sin(p) * .88 * a, 0, .04);
      set('thighR', Math.sin(p + Math.PI) * .88 * a, 0, -.04);
      set('shinL', clamp(-Math.sin(p - .7), 0, 1) * 1.25 * a + .08, 0, 0);
      set('shinR', clamp(-Math.sin(p + Math.PI - .7), 0, 1) * 1.25 * a + .08, 0, 0);
      set('footL', -Math.sin(p) * .3 * a, 0, 0);
      set('footR', -Math.sin(p + Math.PI) * .3 * a, 0, 0);
      set('uarmL', Math.sin(p + Math.PI) * .78 * a, 0, .14);
      set('uarmR', Math.sin(p) * .78 * a, 0, -.14);
      set('farmL', .55 + Math.sin(p + Math.PI) * .25 * a, 0, 0);
      set('farmR', .55 + Math.sin(p) * .25 * a, 0, 0);
      set('spine', .16 * sp + Math.sin(p * 2) * .025, Math.sin(p) * .07, 0);
      set('chest', .05, -Math.sin(p) * .05, 0);
      set('head', -.12 * sp, -Math.sin(p) * .03, 0);
    } else { // idle breathing
      const b = Math.sin(t * 1.7 + this.phase) * .02;
      set('spine', .02 + b, 0, 0); set('chest', b, 0, 0); set('head', 0, Math.sin(t * .4) * .06, 0);
      set('uarmL', .04, 0, .07); set('uarmR', .04, 0, -.07);
      set('farmL', .18, 0, 0); set('farmR', .18, 0, 0);
      set('thighL', .02, 0, .02); set('thighR', -.02, 0, -.02);
    }
    // move overlays
    if (this.move === 'jukeL' || this.move === 'jukeR') {
      const d = this.move === 'jukeL' ? 1 : -1, k = Math.sin(Math.PI * clamp(this.moveT / .42, 0, 1));
      T.spine = [T.spine ? T.spine[0] : 0, 0, d * .38 * k];
      T.chest = [0, d * .3 * k, 0];
    }
    if (this.move === 'hurdle') {
      const k = Math.sin(Math.PI * clamp(this.moveT / .62, 0, 1));
      T.thighL = [.95 * k * S, 0, .1]; T.thighR = [.8 * k * S, 0, -.1];
      T.shinL = [1.15 * k * S, 0, 0]; T.shinR = [1.3 * k * S, 0, 0];
      T.uarmL = [-.9 * k * S, 0, -.5 * k]; T.uarmR = [-.9 * k * S, 0, .5 * k];
    }
    if (this.move === 'stiffarm') {
      const side = this.stiffSide || 'L', k = Math.sin(Math.PI * clamp(this.moveT / .5, 0, 1));
      const arm = side === 'L' ? 'uarmL' : 'uarmR', frm = side === 'L' ? 'farmL' : 'farmR';
      T[arm] = [-1.45 * k * S, 0, side === 'L' ? .25 : -.25];
      T[frm] = [.06 * k * S, 0, 0];
    }
    if (this.move === 'wrap' || this.move === 'divetackle') {
      const k = Math.sin(Math.PI * clamp(this.moveT / .45, 0, 1));
      T.uarmL = [-1.15 * k * S, 0, -.3]; T.uarmR = [-1.15 * k * S, 0, .3];
      T.farmL = [.5 * k * S, 0, 0]; T.farmR = [.5 * k * S, 0, 0];
      T.spine = [.3 * k * S, 0, 0];
    }
    if (this.lifting) { // defender mid-lift-slam: arms up, driving through
      const k = this.liftK || 0;
      T.uarmL = [-2.6 * k * S, 0, -.35]; T.uarmR = [-2.6 * k * S, 0, .35];
      T.spine = [-.08 * k * S, 0, 0];
      T.thighL = [.25 * k * S, 0, .06]; T.thighR = [.25 * k * S, 0, -.06];
    }
    return T;
  }
  applyPose(dt) {
    const T = this.poseTargets();
    const k = 1 - Math.exp(-dt * (this.state === 'down' ? 7 : 16));
    const e = new THREE.Euler(), q = new THREE.Quaternion();
    for (const role of Object.keys(this.bones)) {
      const off = T[role] || [0, 0, 0];
      e.set(off[0], off[1], off[2]);
      q.setFromEuler(e);
      const target = this.rest[role].clone().multiply(q);
      this.poseCur[role].slerp(target, k);
      this.bones[role].quaternion.copy(this.poseCur[role]);
    }
  }
}

// ---------------- input: joystick + move buttons + keys ----------------
const joy = { x: 0, y: 0, active: false, id: null };
const stick = $('stick'), knob = $('stickKnob');
function stickSet(dx, dy) {
  const max = 40;
  const len = Math.hypot(dx, dy);
  const cl = len > max ? max / len : 1;
  knob.style.transform = `translate(calc(-50% + ${dx * cl}px), calc(-50% + ${dy * cl}px))`;
  joy.x = (dx * cl) / max; joy.y = (dy * cl) / max;
}
stick.addEventListener('pointerdown', e => { joy.active = true; joy.id = e.pointerId; stick.setPointerCapture(e.pointerId); const r = stick.getBoundingClientRect(); stickSet(e.clientX - (r.left + r.width / 2), e.clientY - (r.top + r.height / 2)); });
stick.addEventListener('pointermove', e => { if (!joy.active || e.pointerId !== joy.id) return; const r = stick.getBoundingClientRect(); stickSet(e.clientX - (r.left + r.width / 2), e.clientY - (r.top + r.height / 2)); });
const stickEnd = e => { if (e.pointerId === joy.id) { joy.active = false; joy.x = joy.y = 0; knob.style.transform = 'translate(-50%,-50%)'; } };
stick.addEventListener('pointerup', stickEnd); stick.addEventListener('pointercancel', stickEnd);

const keys = {};
addEventListener('keydown', e => { keys[e.code] = true; onKeyMove(e.code, true); });
addEventListener('keyup', e => { keys[e.code] = false; onKeyMove(e.code, false); });
let keyRamp = { x: 0, y: 0 };
function keyInput(dt) {
  const tx = (keys.KeyD ? 1 : 0) - (keys.KeyA ? 1 : 0);
  const ty = (keys.KeyS ? 1 : 0) - (keys.KeyW ? 1 : 0); // W = up-field (-Z)
  const r = 1 - Math.exp(-dt * 9); // analog-feel ramp
  keyRamp.x += (tx - keyRamp.x) * r; keyRamp.y += (ty - keyRamp.y) * r;
  return keyRamp;
}
const MOVE_DEFS = {
  runner: [
    { id: 'sprint', label: 'SPRINT', key: 'SHIFT', hold: true },
    { id: 'jukeL', label: 'JUKE ◀', key: 'Q' },
    { id: 'jukeR', label: 'JUKE ▶', key: 'E' },
    { id: 'spin', label: 'SPIN', key: 'SPACE' },
    { id: 'hurdle', label: 'HURDLE', key: 'F' },
    { id: 'dive', label: 'DIVE', key: 'G' },
    { id: 'stiffarm', label: 'STIFF-ARM', key: 'H' },
  ],
  defender: [
    { id: 'sprint', label: 'SPRINT', key: 'SHIFT', hold: true },
    { id: 'wrap', label: 'WRAP TACKLE', key: 'SPACE' },
    { id: 'divetackle', label: 'DIVE TACKLE', key: 'G' },
    { id: 'liftslam', label: '💥 LIFT SLAM', key: 'L', special: true },
  ],
};
const held = {};
let currentRole = 'runner';
function buildButtons(role) {
  currentRole = role;
  const box = $('moves'); box.innerHTML = '';
  for (const def of MOVE_DEFS[role]) {
    const b = document.createElement('div');
    b.className = 'mbtn' + (def.special ? ' hidden' : '');
    b.id = 'btn_' + def.id;
    b.innerHTML = `<span>${def.label}</span><span class="key">${def.key}</span>`;
    const dn = e => { e.preventDefault(); held[def.id] = true; b.classList.add('on'); pressMove(def.id); };
    const up = () => { held[def.id] = false; b.classList.remove('on'); };
    b.addEventListener('pointerdown', dn);
    b.addEventListener('pointerup', up); b.addEventListener('pointerleave', up); b.addEventListener('pointercancel', up);
    box.appendChild(b);
  }
}
function onKeyMove(code, down) {
  const map = { ShiftLeft: 'sprint', ShiftRight: 'sprint', KeyQ: 'jukeL', KeyE: 'jukeR', Space: currentRole === 'runner' ? 'spin' : 'wrap', KeyF: 'hurdle', KeyG: currentRole === 'runner' ? 'dive' : 'divetackle', KeyH: 'stiffarm', KeyL: 'liftslam' };
  const id = map[code]; if (!id) return;
  held[id] = down;
  const b = $('btn_' + id); if (b) b.classList.toggle('on', down);
  if (down) pressMove(id);
}

// ---------------- game state ----------------
const laura = new Character('laura', STATS.laura, 1.68);
const karlach = new Character('karlach', STATS.karlach, 1.96);
const G = {
  phase: 'loading', // loading | menu | countdown | play | grapple | resolve | over
  rep: 0, you: 0, cpu: 0, clock: 0, phaseT: 0,
  playerRole: 'runner', outcomes: [], contacts: 0, lastForce: 0,
  grapple: null, winner: null,
};
// The matchup is fixed — Laura always carries, Karlach always defends.
// The PLAYER alternates sides each rep: odd reps you run (Laura), even reps you hunt (Karlach).
const runnerChar = () => laura;
const defenderChar = () => karlach;
const playerChar = () => G.playerRole === 'runner' ? laura : karlach;
const cpuChar = () => G.playerRole === 'runner' ? karlach : laura;

function banner(main, sub = '', ms = 1500) {
  const b = $('banner');
  b.innerHTML = main + (sub ? `<small>${sub}</small>` : '');
  b.style.opacity = 1;
  clearTimeout(banner._t);
  banner._t = setTimeout(() => b.style.opacity = 0, ms);
}
function showForce(force, label) {
  force = Math.max(0, force);
  const hf = $('hitforce');
  hf.innerHTML = `${label}<br><span class="hfnum">${Math.round(force).toLocaleString()}</span>`;
  hf.style.opacity = 1;
  clearTimeout(showForce._t);
  showForce._t = setTimeout(() => hf.style.opacity = 0, 1600);
  G.lastForce = Math.round(force);
}
function prompt(txt, ms = 0) {
  const p = $('prompt');
  if (!txt) { p.style.display = 'none'; return; }
  p.textContent = txt; p.style.display = 'block';
  if (ms) setTimeout(() => { if (p.textContent === txt) p.style.display = 'none'; }, ms);
}
function statCard(el, c, focusStats) {
  el.innerHTML = `<div class="nm">${c.stats.name}</div><div class="tm">${c.stats.team}</div>` +
    focusStats.map(s => `<div class="row"><span>${s}</span><span>${c.stats[s]}</span></div>`).join('');
}
function refreshCards() {
  statCard($('cardL'), laura, ['Mass', 'Speed', 'Agility', 'BreakTackle']);
  statCard($('cardR'), karlach, ['Mass', 'Power', 'Tackle', 'Grapple']);
}
function refreshScore() {
  $('scoreYou').textContent = G.you;
  $('scoreCpu').textContent = G.cpu;
  $('repLbl').textContent = `REP ${Math.min(G.rep, 8)} OF 8`;
}

// ---------------- moves ----------------
function pressMove(id) {
  if (G.phase === 'grapple' && id === 'liftslam') { doLiftSlam(); return; }
  if (G.phase !== 'play') return;
  const pc = playerChar();
  if (id === 'sprint') return; // hold-type, read from held[]
  if (id === 'liftslam') return; // only live during the grapple window
  if (id === 'stiffarm') {
    const d = defenderChar();
    pc.stiffSide = (d.pos.x < pc.pos.x) ? 'R' : 'L';
  }
  pc.startMove(id);
}

// ---------------- AI ----------------
const ai = { route: [], wp: 0, moveCd: 0, defCd: 0 };
function pickRoute() {
  const x0 = rand(-4, 4);
  const pats = [
    [[x0, 2], [x0, -8], [x0 + rand(-3, 3), FIELD.endZ - 2]],                                  // go
    [[x0, 4], [x0 - 6, -4], [-8, -13], [-8, FIELD.endZ - 2]],                                 // slant
    [[x0, 4], [x0 + 7, -2], [10, -10], [10, FIELD.endZ - 2]],                                  // out
    [[x0, 2], [x0 + rand(-2, 2), -6], [x0 - 7, -12], [x0 + 4, FIELD.endZ - 2]],                // zig
  ];
  ai.route = pats[Math.floor(Math.random() * pats.length)];
  ai.wp = 0;
}
function aiRunnerControl(dt) {
  const c = laura, d = karlach;
  ai.moveCd -= dt;
  const wp = ai.route[ai.wp];
  let mx = 0, mz = -1;
  if (wp) {
    const dx = wp[0] - c.pos.x, dz = wp[1] - c.pos.z;
    const L = Math.hypot(dx, dz);
    if (L < 1.6 && ai.wp < ai.route.length - 1) ai.wp++;
    mx = dx / (L || 1); mz = dz / (L || 1);
  }
  // evade Karlach
  const dist = Math.hypot(d.pos.x - c.pos.x, d.pos.z - c.pos.z);
  if (dist < 2.4 && ai.moveCd <= 0) {
    const r = Math.random();
    if (r < .30) c.startMove(d.pos.x < c.pos.x ? 'jukeR' : 'jukeL');
    else if (r < .42) c.startMove('spin');
    else if (r < .55 && d.move === 'divetackle') c.startMove('hurdle');
    else if (r < .66) { c.stiffSide = d.pos.x < c.pos.x ? 'R' : 'L'; c.startMove('stiffarm'); }
    ai.moveCd = rand(1.1, 1.8);
  }
  const nearLine = c.pos.z < FIELD.endZ + 4;
  return { mx, mz, sprint: c.pos.z > -6 || nearLine };
}
function aiDefenderControl(dt) {
  const c = karlach, r = laura;
  ai.defCd -= dt;
  // pursuit: aim at an intercept point ahead of the runner
  const lead = clamp(Math.hypot(r.pos.x - c.pos.x, r.pos.z - c.pos.z) / 6.3, 0, .85);
  const tx = r.pos.x + r.vel.x * lead, tz = r.pos.z + r.vel.y * lead;
  let dx = tx - c.pos.x, dz = tz - c.pos.z;
  const L = Math.hypot(dx, dz) || 1;
  const dist = Math.hypot(r.pos.x - c.pos.x, r.pos.z - c.pos.z);
  if (ai.defCd <= 0 && c.state !== 'down') {
    if (dist < 1.55) { c.startMove('wrap'); ai.defCd = rand(.7, 1.2); }
    else if (dist > 2.0 && dist < 3.6 && Math.random() < .62) { c.startMove('divetackle'); ai.defCd = rand(1.2, 2); }
  }
  return { mx: dx / L, mz: dz / L, sprint: dist > 5 };
}

// ---------------- contact: league_contact-style contest ----------------
function resolveContact() {
  const R = laura, D = karlach;
  if (R.contactCd > 0 || R.state === 'down' || D.state === 'down' || R.state === 'held') return;
  const dx = R.pos.x - D.pos.x, dz = R.pos.z - D.pos.z;
  const dist = Math.hypot(dx, dz);
  if (dist > 1.05) return;
  G.contacts++;
  const relVx = R.vel.x - D.vel.x, relVz = R.vel.y - D.vel.y;
  const closing = clamp(Math.hypot(relVx, relVz) / 6, .45, 1.6);
  const rSpeedN = R.speed / R.topSpeed;
  // runner score: break-tackle + live momentum (Mass x speed), move bonuses
  let runScore = .55 * R.stats.BreakTackle + .45 * (R.stats.Mass * rSpeedN);
  let defMoveMult = 1, defMoveName = 'CONTACT';
  if (R.move === 'stiffarm' && R.moveT < .45) {
    // stiff-arm into the defender's front arc: she stumbles, play lives
    D.knockDown(.55, -dx, -dz, false);
    D.state = 'down'; D.downT = -.55; // stumble: extra time on the ground
    R.contactCd = 1.0; R.vel.multiplyScalar(.82);
    banner('STIFF-ARM!', `${R.stats.name} shoves ${D.stats.name} down`);
    showForce(R.stats.Power * 9 * closing, 'STIFF-ARM FORCE');
    return;
  }
  if (R.airY > .5 && D.airY === 0 && D.move !== 'wrap') {
    // hurdled clean over a grounded/dive defender
    if (D.move === 'divetackle') { D.knockDown(.8, dx, dz, false); banner('HURDLED!', 'clean over the dive'); }
    R.contactCd = .8;
    return;
  }
  if ((R.move === 'jukeL' || R.move === 'jukeR') && R.moveT < .3) runScore *= 1.4;
  if (R.move === 'spin') runScore *= 1.35;
  if (R.airY > .3) runScore *= 1.15;
  if (D.move === 'wrap') { defMoveMult = 1.12; defMoveName = 'WRAP TACKLE'; }
  if (D.move === 'divetackle') { defMoveMult = 1.32; defMoveName = 'DIVE TACKLE'; }
  if (R.move === 'dive') runScore *= .92; // runner exposed mid-dive
  const defScore = (.55 * D.stats.Tackle + .45 * D.stats.Power) * closing * defMoveMult * rand(.9, 1.1);
  const force = defScore * closing * 9 + (defScore - runScore) * 6;
  const margin = defScore / Math.max(1, runScore);
  const toDef = new THREE.Vector2(dx, dz).normalize();

  if (margin >= 1.02 && D.move === 'wrap' && margin < 1.9 && G.phase === 'play') {
    // GRAPPLE WINDOW: she has her wrapped — lift slam on the table
    G.phase = 'grapple'; G.phaseT = 0;
    G.grapple = { force, defMoveName };
    R.state = 'held'; D.move = null;
    R.pos.x = D.pos.x + toDef.x * .55; R.pos.z = D.pos.z + toDef.y * .55;
    R.heading = Math.atan2(-toDef.x, -toDef.y);
    D.heading = Math.atan2(toDef.x, toDef.y);
    if (G.playerRole === 'defender') {
      const b = $('btn_liftslam');
      if (b) { b.classList.remove('hidden'); b.classList.add('flash'); }
      prompt('💥 GRAPPLE! Hit LIFT SLAM!', 950);
    } else {
      prompt('Karlach has her wrapped…', 950);
    }
    showForce(force, 'GRAPPLE — HIT FORCE');
    if (G.playerRole === 'runner' && Math.random() < .4) setTimeout(() => { if (G.phase === 'grapple') doLiftSlam(); }, 420);
    return;
  }
  if (margin >= 1.3) {
    R.knockDown(margin, toDef.x, toDef.y, true);
    banner('💥 BIG HIT!', defMoveName);
    showForce(force, 'HIT FORCE');
    endRep('defender', 'tackle');
  } else if (margin >= 1.0) {
    R.knockDown(margin * .8, toDef.x, toDef.y, false);
    banner('TACKLED', defMoveName);
    showForce(force, 'HIT FORCE');
    endRep('defender', 'tackle');
  } else {
    // broken tackle
    if (D.move === 'divetackle' || D.move === 'wrap') D.knockDown(.7, -toDef.x, -toDef.y, false);
    else { D.vel.multiplyScalar(.3); }
    R.contactCd = 1.0; R.vel.multiplyScalar(.78);
    banner('BROKEN TACKLE!', `${R.stats.name} runs through it`);
    showForce(force, 'HIT FORCE');
  }
}
function doLiftSlam() {
  if (G.phase !== 'grapple') return;
  const R = laura, D = karlach;
  G.phase = 'slam'; G.phaseT = 0;
  const b = $('btn_liftslam'); if (b) { b.classList.add('hidden'); b.classList.remove('flash'); }
  prompt('');
  D.lifting = true;
  showForce(G.grapple.force * 1.6, '💥 LIFT SLAM FORCE');
}
function tickSlam(dt) {
  const R = laura, D = karlach;
  G.phaseT += dt;
  const t = G.phaseT;
  D.liftK = clamp(t / .8, 0, 1);
  if (t < .85) {           // the lift: runner rises, dangling
    const k = t / .85, e = 1 - Math.pow(1 - k, 2);
    R.model.position.y = R.baseModelY + e * 1.5;
    R.model.rotation.x = -.25 * e;
  } else if (t < 1.05) {   // the slam: down hard
    const k = (t - .85) / .2;
    R.model.position.y = R.baseModelY + 1.5 * (1 - k * k);
    R.model.rotation.x = -.25 - k * 1.1;
  } else {
    D.lifting = false; D.liftK = 0;
    R.model.rotation.x = 0;
    const dx = R.pos.x - D.pos.x, dz = R.pos.z - D.pos.z;
    R.state = 'idle'; R.place(R.pos.x, R.pos.z, R.heading);
    R.knockDown(1.9, dx, dz, true);
    dustBurst(R.pos.x, R.pos.z, 1.8);
    shake = .5;
    banner('💥 LIFT SLAM!', `${D.stats.name} plants ${R.stats.name}`);
    endRep('defender', 'slam');
  }
}

// ---------------- rep flow ----------------
let shake = 0;
function setupRep() {
  G.rep++;
  G.playerRole = G.rep % 2 === 1 ? 'runner' : 'defender';
  buildButtons(G.playerRole);
  refreshScore();
  laura.place(rand(-2.5, 2.5), FIELD.startZ, Math.PI);
  karlach.place(laura.pos.x + rand(-3.5, 3.5), FIELD.startZ - rand(6.5, 8.5), 0);
  karlach.heading = Math.atan2(laura.pos.x - karlach.pos.x, laura.pos.z - karlach.pos.z);
  ball.visible = true;
  ai.moveCd = 1; ai.defCd = .8;
  pickRoute();
  G.clock = 12; G.phase = 'countdown'; G.phaseT = 0;
  banner(G.playerRole === 'runner' ? `REP ${G.rep} — YOUR BALL` : `REP ${G.rep} — DEFEND`,
         G.playerRole === 'runner' ? 'Get Laura to the end zone' : 'Stop Laura before the end zone', 1300);
}
function endRep(winnerSide, how) {
  if (G.phase === 'resolve' || G.phase === 'over') return;
  const playerWon = (winnerSide === 'runner') === (G.playerRole === 'runner');
  if (playerWon) G.you++; else G.cpu++;
  G.outcomes.push(`${how}:${winnerSide}${playerWon ? '(you)' : '(cpu)'}`);
  refreshScore();
  G.phase = 'resolve'; G.phaseT = 0;
  setTimeout(() => { if (laura.state === 'down') laura.getUp(); if (karlach.state === 'down') karlach.getUp(); }, 900);
}
function checkGameOver() {
  if (G.you >= 5 || G.cpu >= 5 || (G.rep >= 8 && G.you !== G.cpu)) {
    G.phase = 'over';
    const win = G.you > G.cpu;
    G.winner = win ? 'you' : 'cpu';
    const ov = $('overlay');
    ov.style.display = 'flex';
    ov.querySelector('h1').textContent = win ? '🏆 YOU WIN THE ROUTE BATTLE' : 'CPU TAKES IT';
    ov.querySelector('h2').textContent = `FINAL — YOU ${G.you} · CPU ${G.cpu}`;
    ov.querySelector('p').innerHTML = `Reps: ${G.outcomes.join(' · ')}<br><br>Same two real models, same field — run it back whenever.`;
    $('startBtn').textContent = 'RUN IT BACK';
    $('loadmsg').textContent = '';
    return true;
  }
  return false;
}

// ---------------- probe (automated verification driver) ----------------
const probeLog = [];
if (PROBE) {
  window.__RB = { ready: false, G, laura, karlach, log: probeLog };
  const probeOut = document.createElement('div');
  probeOut.id = 'probeOut';
  document.body.appendChild(probeOut);
  setInterval(() => {
    probeOut.textContent = `RBPROBE ready=${window.__RB.ready} phase=${G.phase} rep=${G.rep} you=${G.you} cpu=${G.cpu} contacts=${G.contacts} lastForce=${G.lastForce} outcomes=${G.outcomes.join(',')} lauraPos=${laura.pos.x.toFixed(1)},${laura.pos.z.toFixed(1)} karlachPos=${karlach.pos.x.toFixed(1)},${karlach.pos.z.toFixed(1)} lauraState=${laura.state} karlachState=${karlach.state}`;
  }, 500);
  setInterval(() => {
    if (G.phase !== 'play') return;
    // drive the player's side like the AI would
    if (G.playerRole === 'runner') {
      const c = aiRunnerControl(0.15); probeInput.mx = c.mx; probeInput.mz = c.mz; probeInput.sprint = c.sprint;
    } else {
      const c = aiDefenderControl(0.15); probeInput.mx = c.mx; probeInput.mz = c.mz; probeInput.sprint = c.sprint;
      const d = Math.hypot(laura.pos.x - karlach.pos.x, laura.pos.z - karlach.pos.z);
      if (d < 1.4) pressMove('wrap'); else if (d > 2 && d < 3.2 && Math.random() < .3) pressMove('divetackle');
    }
    if (G.phase === 'grapple' && G.playerRole === 'defender') pressMove('liftslam');
  }, 150);
}
const probeInput = { mx: 0, mz: 0, sprint: false };

// ---------------- main loop ----------------
const clockT = new THREE.Clock();
let camPos = new THREE.Vector3(0, 3.4, 22);
function playerControl(dt) {
  if (PROBE && G.phase === 'play') return probeInput;
  const ki = keyInput(dt);
  let mx = joy.x + ki.x, mz = joy.y + ki.y;
  const L = Math.hypot(mx, mz);
  if (L > 1) { mx /= L; mz /= L; }
  return { mx, mz, sprint: !!(held.sprint || keys.ShiftLeft || keys.ShiftRight) };
}
function animate() {
  requestAnimationFrame(animate);
  const dt = Math.min(clockT.getDelta(), .05);
  const t = clockT.elapsedTime;

  if (G.phase === 'countdown') {
    G.phaseT += dt;
    laura.update(dt, { mx: 0, mz: 0, sprint: false });
    karlach.update(dt, { mx: 0, mz: 0, sprint: false });
    if (G.phaseT > 1.15) { G.phase = 'play'; prompt(''); }
  } else if (G.phase === 'play') {
    G.clock -= dt;
    const pc = playerChar();
    const pCtrl = playerControl(dt);
    const rCtrl = G.playerRole === 'runner' ? pCtrl : aiRunnerControl(dt);
    const dCtrl = G.playerRole === 'defender' ? pCtrl : aiDefenderControl(dt);
    laura.update(dt, rCtrl);
    karlach.update(dt, dCtrl);
    // keep them on the field apron
    for (const c of [laura, karlach]) {
      c.pos.x = clamp(c.pos.x, -17, 17);
      c.pos.z = clamp(c.pos.z, FIELD.frontZ - 1, FIELD.backZ);
    }
    ball.position.set(laura.pos.x + Math.sin(laura.heading) * .35, 1.02 + laura.airY, laura.pos.z + Math.cos(laura.heading) * .35);
    ball.rotation.y = laura.heading;
    resolveContact();
    if (G.phase === 'play') {
      if (laura.pos.z <= FIELD.endZ && Math.abs(laura.pos.x) <= FIELD.halfW) {
        banner('🏈 TOUCHDOWN!', `${laura.stats.name} takes it in`);
        dustBurst(laura.pos.x, laura.pos.z, 1);
        endRep('runner', 'td');
      } else if (Math.abs(laura.pos.x) > FIELD.halfW + .6 && laura.pos.z < FIELD.startZ) {
        banner('OUT OF BOUNDS', 'defense holds');
        endRep('defender', 'oob');
      } else if (G.clock <= 0) {
        banner('REP OVER', 'the defense runs out the clock');
        endRep('defender', 'clock');
      }
    }
    $('momentumFill').style.width = `${Math.round(laura.momentum() / laura.stats.Mass * 100)}%`;
  } else if (G.phase === 'grapple') {
    G.phaseT += dt;
    laura.update(dt, { mx: 0, mz: 0, sprint: false });
    karlach.update(dt, { mx: 0, mz: 0, sprint: false });
    if (G.phaseT > .95) { // window missed: the wrap finishes as a normal tackle
      const b = $('btn_liftslam'); if (b) { b.classList.add('hidden'); b.classList.remove('flash'); }
      prompt('');
      laura.state = 'idle';
      const dx = laura.pos.x - karlach.pos.x, dz = laura.pos.z - karlach.pos.z;
      laura.knockDown(1.0, dx, dz, false);
      banner('TACKLED', 'WRAP TACKLE — the slam window closes');
      endRep('defender', 'tackle');
    }
  } else if (G.phase === 'slam') {
    tickSlam(dt);
    laura.applyPose(dt); karlach.applyPose(dt);
    karlach.syncTransform(dt);
  } else if (G.phase === 'resolve') {
    G.phaseT += dt;
    laura.update(dt, { mx: 0, mz: 0, sprint: false });
    karlach.update(dt, { mx: 0, mz: 0, sprint: false });
    if (G.phaseT > 1.7) { if (!checkGameOver()) setupRep(); }
  } else {
    laura.update(dt, { mx: 0, mz: 0, sprint: false });
    karlach.update(dt, { mx: 0, mz: 0, sprint: false });
  }
  tickDust(dt);
  // camera: behind the player character, SLF-style
  const focus = (G.phase === 'menu' || G.phase === 'loading') ? laura : playerChar();
  const fx = focus.pos.x * .82, fz = focus.pos.z;
  const want = new THREE.Vector3(fx + Math.sin(focus.heading) * -1.2, 3.3, fz + 8.4);
  camPos.lerp(want, 1 - Math.exp(-dt * 4.5));
  camera.position.copy(camPos);
  if (shake > 0) { shake -= dt; camera.position.x += rand(-1, 1) * shake * .3; camera.position.y += rand(-1, 1) * shake * .3; }
  camera.lookAt(focus.pos.x, 1.15, focus.pos.z - 3.5);
  const targetFov = focus === laura && laura.speed > 6.4 ? 62 : 55;
  camera.fov += (targetFov - camera.fov) * dt * 3;
  camera.updateProjectionMatrix();
  renderer.render(scene, camera);
}

// ---------------- boot ----------------
(async () => {
  try {
    await laura.load(LAURA_URL);
    await karlach.load(KARLACH_URL);
    laura.place(-1.5, 6, Math.PI);
    karlach.place(2.5, 0, Math.PI * .9);
    refreshCards(); refreshScore();
    G.phase = 'menu';
    $('loadmsg').textContent = 'Models loaded — Laura Matsuda & Karlach, from the project files.';
    if (PROBE) {
      window.__RB.ready = true;
      window.__RB.bones = { laura: laura.boneReport, karlach: karlach.boneReport };
      $('overlay').style.display = 'none';
      setupRep();
    }
    console.log('RB3D bones laura', JSON.stringify(laura.boneReport));
    console.log('RB3D bones karlach', JSON.stringify(karlach.boneReport));
  } catch (err) {
    $('loadmsg').textContent = 'Model load failed: ' + err.message;
    console.error(err);
  }
  animate();
})();
$('startBtn').addEventListener('click', () => {
  $('overlay').style.display = 'none';
  if (G.phase === 'over') { G.you = 0; G.cpu = 0; G.rep = 0; G.outcomes = []; }
  setupRep();
});
addEventListener('resize', () => {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
});
