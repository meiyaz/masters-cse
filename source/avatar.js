/* Semora's 3D tutor: an original character built from simple shapes, with a mouth driven by the words being spoken. */
import {Scene, PerspectiveCamera, WebGLRenderer, Group, Mesh, SphereGeometry, CapsuleGeometry, TorusGeometry, CylinderGeometry, LatheGeometry, Vector2, Vector3, CatmullRomCurve3, TubeGeometry, BufferGeometry, Float32BufferAttribute, ShapeGeometry, Shape, MeshStandardMaterial, MeshBasicMaterial, HemisphereLight, DirectionalLight, SRGBColorSpace, ACESFilmicToneMapping} from 'three';

const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
/* letter -> [how open, how wide] */
const VIS = {a: [1, .95], e: [.55, 1.15], i: [.42, 1.2], o: [.85, .62], u: [.5, .5], y: [.4, 1.1], w: [.35, .45], m: [0, .95], b: [0, .95], p: [0, .95], f: [.12, 1], v: [.12, 1], l: [.38, .95], r: [.32, .75], s: [.16, 1.1], z: [.16, 1.1], t: [.22, 1], d: [.25, 1], n: [.2, 1], c: [.25, .95], k: [.3, .95], g: [.3, .95], h: [.45, .95], j: [.3, .75], q: [.35, .6], x: [.2, 1.05]};
/* Tamil vowels and lip letters */
[['அஆாஅ', [.95, .95]], ['இஈிீ', [.42, 1.18]], ['உஊுூ', [.42, .52]], ['எஏஐெேை', [.55, 1.12]], ['ஒஓஔொோௌ', [.75, .62]], ['பம', [0, .95]], ['வ', [.15, .9]], ['்', [.08, 1]]].forEach(([s, v]) => { for (const c of s) VIS[c] = v; });

export function create(host) {
  const canvas = document.createElement('canvas'); canvas.setAttribute('aria-hidden', 'true');
  const renderer = new WebGLRenderer({canvas, antialias: true, alpha: true, powerPreference: 'low-power'});
  renderer.outputColorSpace = SRGBColorSpace; renderer.toneMapping = ACESFilmicToneMapping; renderer.toneMappingExposure = 1.12;
  host.append(canvas);
  const scene = new Scene(), cam = new PerspectiveCamera(26, 1, .1, 50); cam.position.set(.22, -.42, 9.3); cam.lookAt(.22, -.62, 0);
  scene.add(new HemisphereLight(0xffffff, 0x8899bb, 1.5));
  const key = new DirectionalLight(0xfff1e0, 2.4); key.position.set(-2.5, 3, 5); scene.add(key);
  const rim = new DirectionalLight(0x8fc4ff, 1.6); rim.position.set(3.5, 2.5, -2); scene.add(rim);

  const mat = (c, r = .6, m = 0) => new MeshStandardMaterial({color: c, roughness: r, metalness: m});
  const SKIN = mat(0xc98a5e, .55), SKIN2 = mat(0xb87850, .6), HAIR = mat(0x1d1512, .5), SUIT = mat(0x223a63, .85), LAPEL = mat(0x2d4b7c, .8), COLLAR = mat(0xe3edf8, .8), FLAP = mat(0xffffff, .75), TIE = mat(0x9c2331, .6), GOLD = mat(0xe0b04a, .35, .5), WOOD = mat(0xd9a45b, .55), WHITE = mat(0xffffff, .25), IRIS = mat(0x4a2c17, .3), BLACK = new MeshBasicMaterial({color: 0x0a0605}), FRAME = mat(0x23303f, .3, .3), LIP = mat(0xa9583f, .5), MOUTH = new MeshBasicMaterial({color: 0x3a0f10}), TONGUE = mat(0xd4615c, .5), SHINE = new MeshBasicMaterial({color: 0xffffff});
  const S = (r, m, x, y, z, sx = 1, sy = 1, sz = 1, seg = 40) => { const o = new Mesh(new SphereGeometry(r, seg, seg), m); o.position.set(x, y, z); o.scale.set(sx, sy, sz); return o; };

  const guy = new Group(); scene.add(guy);
  /* body */
  const body = new Group(); body.position.y = .2; guy.add(body);
  const pts = new CatmullRomCurve3([[1.45, -2.9], [1.44, -2.3], [1.36, -1.86], [1.12, -1.55], [.74, -1.37], [.42, -1.27], [.36, -1.2]].map(p => new Vector3(p[0], p[1], 0))).getPoints(48).map(p => new Vector2(p.x, p.y));
  const torso = new Mesh(new LatheGeometry(pts, 56), SUIT); torso.scale.z = .62; body.add(torso);
  const neck = new Mesh(new CylinderGeometry(.3, .34, .62, 32), SKIN2); neck.position.y = -1.08; body.add(neck);
  /* the front of the blazer: shirt, tie and lapels lie on the curve of the chest */
  const rad = y => { for (let i = 1; i < pts.length; i++) if (y <= pts[i].y) { const p = pts[i - 1], q = pts[i], k = (y - p.y) / (q.y - p.y || 1); return p.x + (q.x - p.x) * k; } return pts[pts.length - 1].x; };
  const chest = (x, y) => .62 * Math.sqrt(Math.max(.0004, rad(y) ** 2 - x * x));
  const cloth = (y0, y1, l, r, off, m) => { const P = [], I = [], ny = 26, nx = 10; for (let j = 0; j <= ny; j++) { const y = y0 + (y1 - y0) * j / ny, a = l(j / ny), b = r(j / ny); for (let i = 0; i <= nx; i++) { const x = a + (b - a) * i / nx; P.push(x, y, chest(x, y) + off); } } for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const k = j * (nx + 1) + i; I.push(k, k + nx + 1, k + 1, k + 1, k + nx + 1, k + nx + 2); } const g = new BufferGeometry(); g.setAttribute('position', new Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); const o = new Mesh(g, m); body.add(o); return o; };
  const V0 = -1.27, V1 = -2.42, vx = k => .36 * (1 - k) + .02;
  cloth(V0, V1, k => -vx(k), k => vx(k), .012, COLLAR);
  cloth(-1.36, -1.5, k => -.085 + .02 * k, k => .085 - .02 * k, .045, TIE); cloth(-1.49, -2.4, k => -.055 - .045 * Math.min(1, k * 1.6), k => .055 + .045 * Math.min(1, k * 1.6), .03, TIE);
  [-1, 1].forEach(s => { const e = k => s * (vx(k) - .01), f = k => s * (vx(k) + (k < .42 ? .1 + .3 * k : .226 * (1 - (k - .42) / .58) + .02)); cloth(V0 - .02, V1 - .02, s > 0 ? e : f, s > 0 ? f : e, .035, LAPEL); });
  const col = new Mesh(new TorusGeometry(.355, .055, 16, 48), COLLAR); col.rotation.x = Math.PI / 2 + .14; col.position.set(0, -1.25, .02); body.add(col);
  [-1, 1].forEach(s => { const e = k => s * (.035 + .13 * k), f = k => s * (.37 - .19 * k); cloth(-1.26, -1.6, s > 0 ? e : f, s > 0 ? f : e, .06, FLAP); });
  [-2.52, -2.78].forEach(y => body.add(S(.045, GOLD, .02, y, chest(.02, y) + .02, 1, 1, .5, 16)));
  cloth(-1.98, -2.03, () => .5, () => .8, .022, LAPEL); const pen = new Mesh(new CylinderGeometry(.018, .018, .16, 10), GOLD); pen.position.set(.6, -1.94, chest(.6, -1.94) + .05); body.add(pen);
  /* arms: shoulder, elbow, hand. His right hand holds the pointer, the other one explains. */
  const tube = (a, b, r0, r1, m) => { const d = new Vector3().subVectors(b, a), o = new Mesh(new CylinderGeometry(r1, r0, d.length(), 24), m); o.position.copy(a).addScaledVector(d, .5); o.quaternion.setFromUnitVectors(new Vector3(0, 1, 0), d.normalize()); return o; };
  const arm = k => { const sh = new Group(); sh.position.set(1.09 * k, -1.84, .02); body.add(sh); sh.add(S(.315, SUIT, 0, .02, 0, 1, .92, .95, 28), tube(new Vector3(0, 0, 0), new Vector3(0, -.92, 0), .32, .25, SUIT));
    const el = new Group(); el.position.y = -.92; sh.add(el); el.add(S(.25, SUIT, 0, 0, 0, 1, 1, 1, 24), tube(new Vector3(0, 0, 0), new Vector3(0, -.78, 0), .25, .19, SUIT), tube(new Vector3(0, -.77, 0), new Vector3(0, -.86, 0), .185, .18, COLLAR));
    const wr = new Group(); wr.position.y = -.9; el.add(wr); return {sh, el, wr}; };
  const finger = (g, x, y, l, rz, m = SKIN) => { const o = new Mesh(new CapsuleGeometry(.05, l, 6, 12), m); o.position.set(x + Math.sin(-rz) * -l * .5, y - l * .5, 0); o.rotation.z = rz; g.add(o); return o; };
  const aR = arm(1), aL = arm(-1);
  aR.wr.add(S(.17, SKIN, 0, -.12, 0, .95, 1.05, .8, 24)); [-.09, -.03, .03, .09].forEach((x, i) => aR.wr.add(S(.062, SKIN2, x * 1.3, -.2, .1, 1, .9, 1.3, 14)));
  const stick = new Group(); stick.position.set(0, -.16, .1); aR.wr.add(stick); const st = new Mesh(new CylinderGeometry(.02, .036, 1.7, 12), WOOD); st.position.y = -.45; st.rotation.x = Math.PI; stick.add(st, S(.06, TIE, 0, -1.31, 0, 1, 1, 1, 16));
  aL.wr.add(S(.17, SKIN, 0, -.13, 0, 1, 1.15, .55, 24)); [[-.115, .2, .1], [-.04, .24, .03], [.035, .23, -.03], [.11, .18, -.1]].forEach(([x, l, r]) => finger(aL.wr, x, -.24, l, r)); const th = finger(aL.wr, .17, -.08, .14, .85); th.position.x = .2;

  /* head */
  const head = new Group(); head.position.y = -.72; guy.add(head);
  const H = new Group(); H.position.y = .78; head.add(H);
  /* one smooth head: a sphere that narrows towards the chin */
  const HW = .83, HZ = .82, up1 = .98, dn1 = 1.0, cy = .08;
  const tx = u => u < 0 ? 1 - .2 * Math.pow(-u, 1.8) : 1, tz = u => u < 0 ? 1 - .1 * u * u : 1;
  const faceZ = (x, y) => { const u = clamp((y - cy) / (y < cy ? dn1 : up1), -1, 1), ux = x / (HW * tx(u)); return HZ * tz(u) * Math.sqrt(Math.max(.02, 1 - u * u - ux * ux)); };
  const hg = new SphereGeometry(1, 72, 60), hp = hg.attributes.position; for (let i = 0; i < hp.count; i++) { const u = hp.getY(i); hp.setXYZ(i, hp.getX(i) * HW * tx(u), u * (u < 0 ? dn1 : up1) + cy, hp.getZ(i) * HZ * tz(u)); } hg.computeVertexNormals();
  const face = new Mesh(hg, SKIN); H.add(face); const rest = hp.array.slice();
  const jawDrop = o => { const a = hp.array; for (let i = 1; i < a.length; i += 3) { const y = rest[i]; a[i] = y < -.45 ? y - o * .07 * Math.min(1, (-.45 - y) / .3) : y; } hp.needsUpdate = true; };
  H.add(S(.17, SKIN2, -.8, -.04, -.03, .55, 1.1, .85), S(.17, SKIN2, .8, -.04, -.03, .55, 1.1, .85));
  H.add(S(.1, SKIN2, 0, -.14, .85, .95, .82, 1), S(.07, SKIN, 0, .02, .82, .8, 1.7, .7));
  /* hair: cap plus a swept fringe */
  const cap = new Mesh(new SphereGeometry(.9, 56, 40, 0, Math.PI * 2, 0, Math.PI * .5), HAIR); cap.position.set(0, .2, -.05); cap.rotation.x = -.5; cap.scale.set(.965, 1.0, .95); H.add(cap);
  H.add(S(.74, HAIR, 0, .12, -.3, 1.1, 1.06, .86));
  const hd = (u, v, k = 1) => new Vector3(.86 * k * Math.sin(u), .1 + .98 * k * Math.cos(u) * Math.cos(v), -.03 + .87 * k * Math.cos(u) * Math.sin(v));
  const lock = (u0, u1, v0, v1, r, k0 = 1.0) => { const n = 9, P = []; for (let i = 0; i <= n; i++) { const f = i / n; P.push(hd(u0 + (u1 - u0) * f, v0 + (v1 - v0) * f, k0 + .07 * Math.sin(f * Math.PI))); } const g = new TubeGeometry(new CatmullRomCurve3(P), 28, r, 12), q = g.attributes.position; H.add(new Mesh(g, HAIR)); H.add(S(r, HAIR, P[0].x, P[0].y, P[0].z, 1, 1, 1, 14), S(r, HAIR, P[n].x, P[n].y, P[n].z, 1, 1, 1, 14)); };
  for (let i = 0; i < 9; i++) { const v = .86 - i * .24; lock(-.4, 1.2 - Math.max(0, .5 - i * .25), v, v * .55 + (i < 2 ? .12 : 0), .125 - (i ? 0 : .02), i < 2 ? 1.03 : 1.0); }
  for (let i = 0; i < 8; i++) { const v = .8 - i * .26; lock(-.5, -1.2 + (i ? 0 : .3), v, v * .6, .105, .985); }

  /* moustache */
  [-1, 1].forEach(s => { const c = new CatmullRomCurve3([[.012, -.262], [.09, -.262], [.175, -.282], [.245, -.322]].map(([x, y]) => new Vector3(x * s, y, faceZ(x, y) + .012))); const e = c.getPoint(1), m = c.getPoint(0); H.add(S(.036, HAIR, e.x, e.y, e.z, 1, 1, .8, 14), S(.036, HAIR, m.x, m.y, m.z, 1, 1, .8, 14)); H.add(new Mesh(new TubeGeometry(c, 24, .038, 10), HAIR)); });

  /* eyes */
  const eyes = [-1, 1].map(k => {
    const g = new Group(); g.position.set(.3 * k, .1, .7); g.rotation.y = .3 * k; H.add(g);
    g.add(S(.145, WHITE, 0, 0, 0, .95, 1.1, .6));
    const p = new Group(); g.add(p); p.add(S(.082, IRIS, 0, 0, .062, 1, 1, .5), S(.046, BLACK, 0, 0, .092, 1, 1, .45), S(.018, SHINE, -.028, .034, .112, 1, 1, .5, 12));
    const lid = new Mesh(new SphereGeometry(.158, 32, 24, 0, Math.PI * 2, 0, Math.PI * .5), SKIN2); lid.scale.set(.97, 1.08, .68); lid.rotation.x = -.95; g.add(lid);
    const br = new Mesh(new CapsuleGeometry(.031, .2, 6, 12), HAIR); br.rotation.z = Math.PI / 2 + .1 * -k; br.position.set(.31 * k, .345, .775); br.rotation.y = .25 * k; H.add(br);
    const rimG = new Mesh(new TorusGeometry(.215, .019, 12, 56), FRAME); rimG.position.set(.305 * k, .085, .84); rimG.rotation.y = .17 * k; H.add(rimG);
    const arm = new Mesh(new TubeGeometry(new CatmullRomCurve3([new Vector3(.515 * k, .1, .8), new Vector3(.7 * k, .11, .58), new Vector3(.845 * k, .1, .1)]), 20, .015, 8), FRAME); H.add(arm);
    return {p, lid, br, k};
  });
  const bridge = new Mesh(new TorusGeometry(.092, .017, 10, 24, Math.PI), FRAME); bridge.position.set(0, .085, .875); bridge.scale.y = .55; H.add(bridge);

  /* mouth: lips and the opening are redrawn every frame from two numbers, open and wide */
  const M = new Group(); M.position.set(0, -.44, 0); H.add(M);
  const N = 28, mk = m => { const o = new Mesh(new ShapeGeometry(new Shape([new Vector2(0, 0), new Vector2(.1, 0), new Vector2(0, .1)])), m); M.add(o); return o; };
  const hole = mk(MOUTH), teeth = mk(new MeshBasicMaterial({color: 0xf6f3ee})), tongue = mk(new MeshBasicMaterial({color: 0xc9524f})), lipU = new Mesh(undefined, LIP), lipL = new Mesh(undefined, LIP); M.add(lipU, lipL); LIP.depthTest = false; [hole, tongue, teeth, lipU, lipL].forEach((o, i) => { o.material.depthTest = false; o.renderOrder = i + 1; });
  const bend = (x, y) => faceZ(x, y - .44);                       /* follow the curve of the face */
  function drawMouth(open, wide, smile) {
    const w = .245 * wide, up = .012 + open * .055, dn = .012 + open * .185, c = smile * .1;
    const U = [], L = []; for (let i = 0; i <= N; i++) { const t = i / N * 2 - 1, x = t * w, a = Math.sqrt(Math.max(0, 1 - t * t)), base = c * t * t - c * .55; U.push([x, base + up * a]); L.push([x, base - dn * a]); }
    const fill = (mesh, A, B, z) => { const sh = new Shape(A.concat(B.slice().reverse()).map(p => new Vector2(p[0], p[1]))); mesh.geometry.dispose(); const g = new ShapeGeometry(sh), q = g.attributes.position; for (let i = 0; i < q.count; i++) q.setZ(i, bend(q.getX(i), q.getY(i)) + z); mesh.geometry = g; };
    fill(hole, U, L, .012);
    const show = open > .1; teeth.visible = tongue.visible = show;
    if (show) { const th = Math.min(.05, (up + dn) * .3); fill(teeth, U.slice(3, N - 2), U.slice(3, N - 2).map(p => [p[0], p[1] - th * (1 - Math.pow(p[0] / w, 4))]), .02);
      const h = dn * .55; fill(tongue, L.slice(6, N - 5).map(p => [p[0], p[1] + h * (1 - Math.pow(p[0] / (w * .62), 2)) * .9]), L.slice(6, N - 5), .018); }
    const tube = (mesh, A, r) => { if (mesh.geometry) mesh.geometry.dispose(); mesh.geometry = new TubeGeometry(new CatmullRomCurve3(A.filter((_, i) => i % 4 === 0).map(p => new Vector3(p[0], p[1], bend(p[0], p[1]) + .012))), 24, r, 8); };
    tube(lipU, U, .02); tube(lipL, L, .025);
  }

  /* ---- what he is doing ---- */
  let mode = 'idle', text = '', pos = 0, speed = 14, talking = false, on = false, raf = 0, last = 0, t = 0, blink = 1.5, cur = [0, 1, 1], look = [0, 0], size = 0;
  const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  let src = null;
  function viseme(dt) {
    if (src) { const v = src(); return v[0] < .04 ? [0, 1] : [clamp(v[0] * 1.05, 0, 1), 1.18 - .5 * v[0] + .25 * v[1]]; }
    if (!talking) return [0, 1];
    pos += dt * speed; const i = Math.floor(pos), ch = (text[i] || '').toLowerCase();
    if (i >= text.length) { const w = Math.abs(Math.sin(t * 9)); return [.15 + .45 * w, 1]; }      /* the voice is a little slower than expected */
    if (/[.,!?;:]/.test(ch)) { pos -= dt * speed * .72; return [0, 1]; }
    if (ch === ' ') return [.1, 1];
    return VIS[ch] || [.3, 1];
  }
  function frame(now) {
    if (!on) return; raf = requestAnimationFrame(frame); if (now - last < 30) return; const dt = Math.min(.1, (now - last) / 1000); last = now; t += dt;
    fit(); step(dt); renderer.render(scene, cam);
  }
  function step(dt) {
    const v = viseme(dt), k = 1 - Math.exp(-dt * 24), smile = mode === 'think' ? .25 : talking ? .55 : 1;
    cur[0] += (v[0] - cur[0]) * k; cur[1] += (v[1] - cur[1]) * k; cur[2] += (smile - cur[2]) * (1 - Math.exp(-dt * 6)); drawMouth(clamp(cur[0], 0, 1), cur[1], cur[2]);
    jawDrop(cur[0]);
    const a = calm ? .25 : 1, T = {speak: [Math.sin(t * 1.7) * .13, Math.sin(t * 2.3) * .05 + cur[0] * .03, Math.sin(t * 1.1) * .05], listen: [.08, .07 + Math.max(0, Math.sin(t * 1.5)) * .05, .13], think: [-.26, -.12, -.07 + Math.sin(t) * .02]}[talking ? 'speak' : mode] || [Math.sin(t * .6) * .1, Math.sin(t * .9) * .02, 0];
    const s = 1 - Math.exp(-dt * 5); head.rotation.y += (T[0] * a - head.rotation.y) * s; head.rotation.x += (T[1] * a - head.rotation.x) * s; head.rotation.z += (T[2] * a - head.rotation.z) * s;
    body.scale.y = 1 + Math.sin(t * 1.6) * .004 * a;
    /* [shoulder x, shoulder z, elbow x, elbow z, wrist z] for the pointer hand and the free hand */
    const w = t * 1.25, up = 2.55 + Math.sin(w) * .12 * a, P = talking ? [[-.2, .22 + Math.sin(w * .8) * .04 * a, .5, up, -.1 + Math.sin(w * 1.3) * .1 * a], [-.45 + Math.sin(w * 1.4) * .07 * a, -.16, -2.02 + Math.sin(w * 1.7) * .16 * a, .42 + Math.sin(w * 1.1) * .26 * a, .1 + Math.sin(w * 2.1) * .22 * a]]
      : mode === 'listen' ? [[-.2, .16, .45, 2.7, -.1], [-.4, -.14, -1.7, .7, 0]] : mode === 'think' ? [[-.2, .16, .45, 2.7, -.1], [-.6, -.1, -2.2, .78, .2]] : [[-.2, .18, .45, 2.65 + Math.sin(t * .7) * .03, -.1], [-.35, -.12, -1.55, .62, 0]];
    [aR, aL].forEach((m, i) => { const p = P[i], q = 1 - Math.exp(-dt * 6); m.sh.rotation.x += (p[0] - m.sh.rotation.x) * q; m.sh.rotation.z += (p[1] - m.sh.rotation.z) * q; m.el.rotation.x += (p[2] - m.el.rotation.x) * q; m.el.rotation.z += (p[3] - m.el.rotation.z) * q; m.wr.rotation.z += (p[4] - m.wr.rotation.z) * q; });
    blink -= dt; if (blink < -.16) blink = 2 + Math.random() * 3; const shut = blink < 0 ? Math.sin(clamp(-blink / .16, 0, 1) * Math.PI) : 0;
    const L = mode === 'think' && !talking ? [-.045, .05] : [Math.sin(t * .7) * .008, 0]; look[0] += (L[0] - look[0]) * s; look[1] += (L[1] - look[1]) * s;
    const lift = mode === 'listen' ? .045 : mode === 'think' ? .03 : talking ? cur[0] * .025 : 0;
    eyes.forEach(e => { e.p.position.set(look[0] - .026 * e.k, look[1], 0); e.lid.rotation.x = -.95 + shut * 1.75; e.br.position.y += (.345 + lift * (mode === 'think' && e.k > 0 ? 1.8 : 1) - e.br.position.y) * s; });
  }
  function fit() { const w = host.clientWidth, h = host.clientHeight; if (!w || !h) return; const z = w * 10000 + h; if (z === size) return; size = z; renderer.setPixelRatio(Math.min(2, devicePixelRatio || 1)); renderer.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); }
  drawMouth(0, 1, 1);
  return {
    mode(m) { mode = m || 'idle'; },
    speak(s, rate = 1) { text = s; pos = 0; speed = 14.5 * rate; talking = true; },
    at(i) { if (talking && Math.abs(i - pos) > 1) pos = i; },
    hush() { if (!src) talking = false; },
    /* a real voice is playing: the mouth follows its loudness */
    live(f) { src = f; talking = !!f; },
    run(yes) { if (yes === on) return; on = yes; cancelAnimationFrame(raf); if (on) { last = performance.now(); raf = requestAnimationFrame(frame); } },
    still(m, o) { mode = m; fit(); if (o) { talking = true; text = o.repeat(400); pos = 0; speed = 1; } else talking = false; for (let i = 0; i < 60; i++) step(.03); blink = 1; step(.001); renderer.render(scene, cam); return canvas.toDataURL('image/png'); }
  };
}
