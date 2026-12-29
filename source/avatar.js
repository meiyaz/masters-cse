/* Semora's 3D tutor: a young techie with a headset, a hoodie and his laptop. An original character built from simple shapes, with a mouth driven by the words being spoken. */
import {Scene, PerspectiveCamera, WebGLRenderer, Group, Mesh, SphereGeometry, CapsuleGeometry, TorusGeometry, CylinderGeometry, LatheGeometry, Vector2, Vector3, CatmullRomCurve3, TubeGeometry, BufferGeometry, Float32BufferAttribute, ShapeGeometry, ExtrudeGeometry, PlaneGeometry, CanvasTexture, Shape, MeshStandardMaterial, MeshBasicMaterial, HemisphereLight, DirectionalLight, SRGBColorSpace, ACESFilmicToneMapping} from 'three';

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
  const scene = new Scene(), cam = new PerspectiveCamera(26, 1, .1, 50); cam.position.set(.2, -.34, 9.35); cam.lookAt(.2, -.53, 0);
  scene.add(new HemisphereLight(0xffffff, 0x8899bb, 1.5));
  const key = new DirectionalLight(0xfff1e0, 2.4); key.position.set(-2.5, 3, 5); scene.add(key);
  const rim = new DirectionalLight(0x8fc4ff, 1.6); rim.position.set(3.5, 2.5, -2); scene.add(rim);

  const mat = (c, r = .6, m = 0) => new MeshStandardMaterial({color: c, roughness: r, metalness: m});
  const SKIN = mat(0xc98a5e, .55), FACE = mat(0xffffff, .55), SKIN2 = mat(0xb87850, .6), HAIR = mat(0x17110f, .55), FADE = mat(0x33241d, .8), HOOD = mat(0x0f7f5b, .92), HOOD2 = mat(0x0b6146, .95), RIB = mat(0x0a5a41, .95), TEE = mat(0xf2f5f7, .85), CORD = mat(0xf4f7f9, .6), WHITE = mat(0xffffff, .25), IRIS = mat(0x4a2c17, .3), BLACK = new MeshBasicMaterial({color: 0x0a0605}), FRAME = mat(0x14181f, .28, .2), LIP = mat(0xa9583f, .5), MOUTH = new MeshBasicMaterial({color: 0x3a0f10}), SHINE = new MeshBasicMaterial({color: 0xffffff}), SET = mat(0x232a35, .4, .25), PAD = mat(0x11151b, .8), GLOW = new MeshBasicMaterial({color: 0x2fe3a0, toneMapped: false}), LID = mat(0xc3ccd8, .42, .3), LID2 = mat(0x7e8996, .4, .5), WATCH = mat(0x14181f, .3, .3);
  FACE.vertexColors = true;
  const S = (r, m, x, y, z, sx = 1, sy = 1, sz = 1, seg = 40) => { const o = new Mesh(new SphereGeometry(r, seg, seg), m); o.position.set(x, y, z); o.scale.set(sx, sy, sz); return o; };

  const guy = new Group(); scene.add(guy);
  /* body */
  const body = new Group(); body.position.y = .2; guy.add(body);
  const pts = new CatmullRomCurve3([[1.45, -2.9], [1.44, -2.3], [1.36, -1.86], [1.12, -1.55], [.74, -1.37], [.42, -1.27], [.36, -1.2]].map(p => new Vector3(p[0], p[1], 0))).getPoints(48).map(p => new Vector2(p.x, p.y));
  const torso = new Mesh(new LatheGeometry(pts, 56), HOOD); torso.scale.z = .62; body.add(torso);
  const neck = new Mesh(new CylinderGeometry(.3, .34, .62, 32), SKIN2); neck.position.y = -1.08; body.add(neck);
  /* the front of the blazer: shirt, tie and lapels lie on the curve of the chest */
  const rad = y => { for (let i = 1; i < pts.length; i++) if (y <= pts[i].y) { const p = pts[i - 1], q = pts[i], k = (y - p.y) / (q.y - p.y || 1); return p.x + (q.x - p.x) * k; } return pts[pts.length - 1].x; };
  const chest = (x, y) => .62 * Math.sqrt(Math.max(.0004, rad(y) ** 2 - x * x));
  const cloth = (y0, y1, l, r, off, m) => { const P = [], I = [], ny = 26, nx = 10; for (let j = 0; j <= ny; j++) { const y = y0 + (y1 - y0) * j / ny, a = l(j / ny), b = r(j / ny); for (let i = 0; i <= nx; i++) { const x = a + (b - a) * i / nx; P.push(x, y, chest(x, y) + off); } } for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const k = j * (nx + 1) + i; I.push(k, k + nx + 1, k + 1, k + 1, k + nx + 1, k + nx + 2); } const g = new BufferGeometry(); g.setAttribute('position', new Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); const o = new Mesh(g, m); body.add(o); return o; };
  /* tee at the neck, hood, cords, zip and pocket */
  cloth(-1.25, -1.62, k => -.3 * (1 - k * k) - .02, k => .3 * (1 - k * k) + .02, .012, TEE);
  const col = new Mesh(new TorusGeometry(.35, .05, 16, 48), TEE); col.rotation.x = Math.PI / 2 + .14; col.position.set(0, -1.25, .02); body.add(col);
  const roll = (P, R, m) => { const c = new CatmullRomCurve3(P.map(p => new Vector3(...p))), g = new TubeGeometry(c, 60, 1, 18), q = g.attributes.position, nr = g.attributes.normal, v = new Vector3(); for (let i = 0; i < q.count; i++) { const f = Math.floor(i / 19) / 60; c.getPointAt(Math.min(1, f), v); const k = R(f); q.setXYZ(i, v.x + nr.getX(i) * k, v.y + nr.getY(i) * k, v.z + nr.getZ(i) * k); } g.computeVertexNormals(); const o = new Mesh(g, m); body.add(o); return o; };
  roll([[.05, -1.66, .6], [.24, -1.46, .6], [.52, -1.22, .36], [.66, -1.02, -.06], [.46, -.92, -.5], [0, -.9, -.64], [-.46, -.92, -.5], [-.66, -1.02, -.06], [-.52, -1.22, .36], [-.24, -1.46, .6], [-.05, -1.66, .6]], f => .06 + .13 * Math.sin(Math.PI * f), HOOD2);
  cloth(-1.66, -2.9, () => -.022, () => .022, .02, RIB); body.add(S(.045, LID2, 0, -1.7, chest(0, -1.7) + .04, .7, 1.2, .5, 14));
  [-1, 1].forEach(s => { const c = new CatmullRomCurve3([[.17, -1.5, .7], [.2, -1.66, chest(.2, -1.66) + .07], [.215, -1.85, chest(.21, -1.85) + .045], [.2, -2.08 - .07 * s, chest(.2, -2.1) + .045]].map(p => new Vector3(p[0] * s, p[1], p[2]))); body.add(new Mesh(new TubeGeometry(c, 24, .022, 10), CORD)); const e = c.getPoint(1); body.add(S(.034, LID2, e.x, e.y - .03, e.z, .9, 1.7, .9, 14)); });
  /* arms: shoulder, elbow, hand. One hand stays at the laptop, the other one explains. */
  const tube = (a, b, r0, r1, m) => { const d = new Vector3().subVectors(b, a), o = new Mesh(new CylinderGeometry(r1, r0, d.length(), 24), m); o.position.copy(a).addScaledVector(d, .5); o.quaternion.setFromUnitVectors(new Vector3(0, 1, 0), d.normalize()); return o; };
  const arm = k => { const sh = new Group(); sh.position.set(1.09 * k, -1.84, .02); body.add(sh); sh.add(S(.33, HOOD, 0, .02, 0, 1, .92, .95, 28), tube(new Vector3(0, 0, 0), new Vector3(0, -.92, 0), .335, .27, HOOD));
    const el = new Group(); el.position.y = -.92; sh.add(el); el.add(S(.27, HOOD, 0, 0, 0, 1, 1, 1, 24), tube(new Vector3(0, 0, 0), new Vector3(0, -.7, 0), .27, .22, HOOD), tube(new Vector3(0, -.68, 0), new Vector3(0, -.84, 0), .195, .175, RIB));
    const wr = new Group(); wr.position.y = -.9; el.add(wr); return {sh, el, wr}; };
  const finger = (g, x, y, l, rz, m = SKIN) => { const o = new Mesh(new CapsuleGeometry(.05, l, 6, 12), m); o.position.set(x + Math.sin(-rz) * -l * .5, y - l * .5, 0); o.rotation.z = rz; g.add(o); return o; };
  const aR = arm(1), aL = arm(-1);
  const palm = (g, k) => { g.add(S(.17, SKIN, 0, -.13, 0, 1, 1.15, .55, 24)); [[-.115, .2, .1], [-.04, .24, .03], [.035, .23, -.03], [.11, .18, -.1]].forEach(([x, l, r]) => finger(g, x * k, -.24, l, r * k)); const th = finger(g, .17 * k, -.08, .14, .85 * k); th.position.x = .2 * k; };
  palm(aL.wr, 1); palm(aR.wr, -1);
  /* a smart watch */
  const wa = new Mesh(new CylinderGeometry(.2, .2, .1, 28), WATCH); wa.position.y = -.86; aL.el.add(wa); const wf = new Mesh(new CylinderGeometry(.06, .06, .05, 24), GLOW); wf.rotation.x = Math.PI / 2; wf.position.set(0, -.86, -.2); aL.el.add(wf);

  /* the laptop in front of him: we see the back of the lid */
  const box = (w, h, d, rr, m) => { const a = w / 2, b = h / 2, q = new Shape(); q.moveTo(-a + rr, -b); q.lineTo(a - rr, -b); q.quadraticCurveTo(a, -b, a, -b + rr); q.lineTo(a, b - rr); q.quadraticCurveTo(a, b, a - rr, b); q.lineTo(-a + rr, b); q.quadraticCurveTo(-a, b, -a, b - rr); q.lineTo(-a, -b + rr); q.quadraticCurveTo(-a, -b, -a + rr, -b); const g = new ExtrudeGeometry(q, {depth: d, bevelEnabled: true, bevelThickness: .012, bevelSize: .012, bevelSegments: 3, curveSegments: 12}); g.translate(0, 0, -d / 2); return new Mesh(g, m); };
  const lap = new Group(); lap.position.set(.12, -2.36, 1.35); lap.rotation.set(.16, -.05, 0); guy.add(lap);
  lap.add(box(1.86, 1.16, .04, .1, LID));
  const bar = (g, x0, y0, x1, y1, r, m, z) => { const o = tube(new Vector3(x0, y0, z), new Vector3(x1, y1, z), r, r, m); g.add(o, S(r, m, x0, y0, z, 1, 1, 1, 10), S(r, m, x1, y1, z, 1, 1, 1, 10)); return o; };
  const logo = (g, k, r, m, z, oy = 0) => { bar(g, -.17 * k, .13 * k + oy, -.31 * k, oy, r, m, z); bar(g, -.31 * k, oy, -.17 * k, -.13 * k + oy, r, m, z); bar(g, .17 * k, .13 * k + oy, .31 * k, oy, r, m, z); bar(g, .31 * k, oy, .17 * k, -.13 * k + oy, r, m, z); bar(g, .06 * k, .17 * k + oy, -.06 * k, -.17 * k + oy, r, m, z); };
  logo(lap, .95, .026, GLOW, .035, .27);

  /* a sheet of code floats beside him; it is typed while he talks */
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 300; const cx = cv.getContext('2d'), tex = new CanvasTexture(cv); tex.colorSpace = SRGBColorSpace;
  const CODE = [[0, [62, '#c792ea'], [74, '#82aaff']], [1, [40, '#ffcb6b'], [22, '#89ddff'], [58, '#c3e88d']], [1, [52, '#c792ea'], [66, '#ffcb6b']], [2, [84, '#82aaff'], [36, '#f78c6c']], [2, [46, '#c3e88d'], [60, '#89ddff']], [1, [30, '#c792ea']], [1, [70, '#ffcb6b'], [44, '#c3e88d']], [2, [56, '#89ddff'], [50, '#82aaff']], [1, [38, '#f78c6c'], [70, '#c3e88d']], [0, [26, '#c792ea']]], TOT = CODE.reduce((a, l) => a + l.slice(1).reduce((b, w) => b + w[0], 0), 0);
  let typed = -1; const code = n => { n = Math.floor(n); if (n === typed) return; typed = n; cx.clearRect(0, 0, 256, 300); cx.fillStyle = '#101a2b'; cx.beginPath(); cx.roundRect(4, 4, 248, 292, 22); cx.fill(); cx.lineWidth = 5; cx.strokeStyle = '#2fe3a0'; cx.stroke(); ['#ff6b6b', '#ffd43b', '#3ddc97'].forEach((c, i) => { cx.fillStyle = c; cx.beginPath(); cx.arc(30 + i * 24, 31, 7.5, 0, 7); cx.fill(); }); let left = n, y = 62, end = null; for (const l of CODE) { let x = 24 + l[0] * 26; for (const w of l.slice(1)) { const q = Math.min(w[0], Math.max(0, left)); left -= w[0]; if (q > 3) { cx.fillStyle = w[1]; cx.beginPath(); cx.roundRect(x, y, q, 13, 6.5); cx.fill(); end = [x + q + 5, y]; } x += w[0] + 11; } y += 23.5; } if (n < TOT && end) { cx.fillStyle = '#fff'; cx.fillRect(end[0], end[1] - 2, 5, 17); } tex.needsUpdate = true; };
  const pane = new Mesh(new PlaneGeometry(1.12, 1.31), new MeshBasicMaterial({map: tex, transparent: true, toneMapped: false})); pane.position.set(1.8, -.42, -.3); pane.rotation.y = -.34; scene.add(pane); code(TOT);

  /* head */
  const head = new Group(); head.position.y = -.72; guy.add(head);
  const H = new Group(); H.position.y = .78; head.add(H);
  /* one smooth head: a sphere that narrows towards the chin */
  const HW = .83, HZ = .82, up1 = .98, dn1 = 1.0, cy = .08;
  const tx = u => u < 0 ? 1 - .2 * Math.pow(-u, 1.8) : 1, tz = u => u < 0 ? 1 - .1 * u * u : 1;
  const faceZ = (x, y) => { const u = clamp((y - cy) / (y < cy ? dn1 : up1), -1, 1), ux = x / (HW * tx(u)); return HZ * tz(u) * Math.sqrt(Math.max(.02, 1 - u * u - ux * ux)); };
  const hg = new SphereGeometry(1, 112, 96), hp = hg.attributes.position; for (let i = 0; i < hp.count; i++) { const u = hp.getY(i); hp.setXYZ(i, hp.getX(i) * HW * tx(u), u * (u < 0 ? dn1 : up1) + cy, hp.getZ(i) * HZ * tz(u)); } hg.computeVertexNormals();
  { const A = [.584, .254, .112], B = [.2, .092, .05], C = [], sm = (a, b, x) => { x = clamp((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); }; for (let i = 0; i < hp.count; i++) { const x = Math.abs(hp.getX(i)), y = hp.getY(i), z = hp.getZ(i); let k = 0; if (z > -.35) { k = 1 - sm(-.5 + .52 * Math.pow(x / .75, 2.2), -.36 + .6 * Math.pow(x / .75, 2.2), y); if (z > .3) k = Math.max(k, .62 * (1 - sm(.06, .36, x)) * (1 - sm(.01, .1, Math.abs(y + .295 + .5 * x * x)))); if (z > .3) k *= sm(.75, 1.15, Math.hypot(x / .27, (y + .455) / .1)); } k *= .62; C.push(...A.map((a, j) => a + (B[j] - a) * k)); } hg.setAttribute('color', new Float32BufferAttribute(C, 3)); }
  const face = new Mesh(hg, FACE); H.add(face); const rest = hp.array.slice();
  const jawDrop = o => { const a = hp.array; for (let i = 1; i < a.length; i += 3) { const y = rest[i]; a[i] = y < -.45 ? y - o * .07 * Math.min(1, (-.45 - y) / .3) : y; } hp.needsUpdate = true; };
  H.add(S(.17, SKIN2, -.8, -.04, -.03, .55, 1.1, .85), S(.17, SKIN2, .8, -.04, -.03, .55, 1.1, .85));
  H.add(S(.1, SKIN2, 0, -.14, .85, .95, .82, 1), S(.07, SKIN, 0, .02, .82, .8, 1.7, .7));
  /* hair: short sides and a messy top */
  const cap = new Mesh(new SphereGeometry(.9, 56, 40, 0, Math.PI * 2, 0, Math.PI * .5), FADE); cap.position.set(0, .16, -.06); cap.rotation.x = -.42; cap.scale.set(.945, .97, .945); H.add(cap);
  H.add(S(.74, FADE, 0, .1, -.3, 1.08, 1.06, .86));
  const hd = (u, v, k = 1) => new Vector3(.86 * k * Math.sin(u), .1 + .98 * k * Math.cos(u) * Math.cos(v), -.03 + .87 * k * Math.cos(u) * Math.sin(v));
  const lock = (u0, u1, v0, v1, r0, r1, k0, k1, b) => { const n = 24, P = []; for (let i = 0; i <= 8; i++) { const f = i / 8; P.push(hd(u0 + (u1 - u0) * f, v0 + (v1 - v0) * f, k0 + (k1 - k0) * f + b * Math.sin(f * Math.PI))); } const c = new CatmullRomCurve3(P), g = new TubeGeometry(c, n, 1, 12), q = g.attributes.position, nr = g.attributes.normal, w = new Vector3(); for (let i = 0; i < q.count; i++) { const f = Math.floor(i / 13) / n; c.getPointAt(f, w); const k = r0 + (r1 - r0) * f; q.setXYZ(i, w.x + nr.getX(i) * k, w.y + nr.getY(i) * k, w.z + nr.getZ(i) * k); } g.computeVertexNormals(); H.add(new Mesh(g, HAIR)); const a = c.getPoint(0), z = c.getPoint(1); H.add(S(r0, HAIR, a.x, a.y, a.z, 1, 1, 1, 14), S(r1, HAIR, z.x, z.y, z.z, 1, 1, 1, 14)); };
  for (let i = 0; i < 7; i++) { const u = -.62 + i * .2; lock(u, u * .85 + .1, -.75, .2, .15, .17, .98, 1.02, .03); }
  for (let i = 0; i < 7; i++) { const u = -.6 + i * .195, j = [0, .05, -.03, .06, .01, .05, -.02][i]; lock(u, u + .2, .62 + j * .4, .66 + j, .17, .055, .98, 1.2 + j, .07); lock(u + .05, u + .24, .28, .3 + j, .18, .07, 1.0, 1.21 - j, .05); }

  /* headset: band, cups with a light ring, and a small mic */
  const band = new Mesh(new TorusGeometry(1, .05, 14, 60, Math.PI), SET); band.scale.set(.96, 1.24, 1.5); band.position.set(0, .03, -.06); H.add(band);
  [-1, 1].forEach(k => { const c = new Group(); c.position.set(.93 * k, -.03, -.04); c.rotation.z = Math.PI / 2 * -k; H.add(c); const p = new Mesh(new CylinderGeometry(.27, .3, .13, 36), PAD); p.position.y = -.07; const o = new Mesh(new CylinderGeometry(.23, .28, .14, 36), SET); o.position.y = .05; const g = new Mesh(new TorusGeometry(.17, .022, 10, 40), GLOW); g.rotation.x = Math.PI / 2; g.position.y = .125; c.add(p, o, g); });
  { const c = new CatmullRomCurve3([[-.98, -.2, .04], [-.96, -.42, .3], [-.78, -.6, .62], [-.5, -.64, .82]].map(p => new Vector3(...p))); H.add(new Mesh(new TubeGeometry(c, 30, .022, 10), SET)); const m = new Mesh(new CapsuleGeometry(.05, .1, 6, 14), PAD); m.position.set(-.45, -.635, .85); m.rotation.z = Math.PI / 2 - .1; m.rotation.y = -.4; H.add(m); }

  /* eyes */
  const eyes = [-1, 1].map(k => {
    const g = new Group(); g.position.set(.3 * k, .1, .7); g.rotation.y = .3 * k; H.add(g);
    g.add(S(.145, WHITE, 0, 0, 0, .95, 1.1, .6));
    const p = new Group(); g.add(p); p.add(S(.082, IRIS, 0, 0, .062, 1, 1, .5), S(.046, BLACK, 0, 0, .092, 1, 1, .45), S(.018, SHINE, -.028, .034, .112, 1, 1, .5, 12));
    const lid = new Mesh(new SphereGeometry(.158, 32, 24, 0, Math.PI * 2, 0, Math.PI * .5), SKIN2); lid.scale.set(.97, 1.08, .68); lid.rotation.x = -.95; g.add(lid);
    const br = new Mesh(new CapsuleGeometry(.036, .22, 6, 12), HAIR); br.rotation.z = Math.PI / 2 + .1 * -k; br.position.set(.31 * k, .37, .765); br.rotation.y = .25 * k; H.add(br);
    const el = Array.from({length: 40}, (_, i) => { const a = i / 40 * Math.PI * 2, c = Math.cos(a), d = Math.sin(a), e = .42; return [Math.sign(c) * Math.pow(Math.abs(c), e) * .235, Math.sign(d) * Math.pow(Math.abs(d), e) * .185]; });
    const rg = new Group(); rg.position.set(.305 * k, .085, .85); rg.rotation.y = .17 * k; H.add(rg); rg.add(new Mesh(new TubeGeometry(new CatmullRomCurve3(el.map(p => new Vector3(p[0], p[1], 0)), true), 80, .027, 10, true), FRAME));
    const gl = new Mesh(new ShapeGeometry(new Shape(el.map(p => new Vector2(p[0], p[1])))), new MeshBasicMaterial({color: 0x9fd8ff, transparent: true, opacity: .13, depthWrite: false})); rg.add(gl);
    const arm = new Mesh(new TubeGeometry(new CatmullRomCurve3([new Vector3(.535 * k, .15, .8), new Vector3(.72 * k, .15, .56), new Vector3(.85 * k, .12, .15)]), 20, .024, 8), FRAME); H.add(arm);
    return {p, lid, br, k};
  });
  const bridge = new Mesh(new TorusGeometry(.085, .025, 10, 24, Math.PI), FRAME); bridge.position.set(0, .12, .89); bridge.scale.y = .5; H.add(bridge);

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
  let mode = 'idle', text = '', pos = 0, speed = 14, talking = false, on = false, raf = 0, last = 0, t = 0, blink = 1.5, cur = [0, 1, 1], look = [0, 0], size = 0, prog = 0;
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
    if (talking || mode === 'think') { prog = (prog + dt * 90) % (TOT * 1.35); code(Math.min(TOT, prog)); } else if (typed < TOT) code(Math.min(TOT, prog = typed + dt * 400));
    pane.position.y = -.42 + Math.sin(t * 1.1) * .03 * a;
    const s = 1 - Math.exp(-dt * 5); head.rotation.y += (T[0] * a - head.rotation.y) * s; head.rotation.x += (T[1] * a - head.rotation.x) * s; head.rotation.z += (T[2] * a - head.rotation.z) * s;
    body.scale.y = 1 + Math.sin(t * 1.6) * .004 * a;
    /* [shoulder x, shoulder z, elbow x, elbow z, wrist z]: the hand at the keys and the hand that explains */
    const w = t * 1.25, ty = Math.sin(t * 7) * .02 * a, key = [-.12 + ty, .02, -.95, -.5, 0], P = talking ? [key, [-.42 + Math.sin(w * 1.4) * .07 * a, -.26, -2.2 + Math.sin(w * 1.7) * .16 * a, .12 + Math.sin(w * 1.1) * .22 * a, .05 + Math.sin(w * 2.1) * .24 * a]]
      : mode === 'think' ? [key, [-.62, -.02, -2.15, .5, .2]] : [key, [-.12 - ty, -.02, -.95, .5, 0]];
    [aR, aL].forEach((m, i) => { const p = P[i], q = 1 - Math.exp(-dt * 6); m.sh.rotation.x += (p[0] - m.sh.rotation.x) * q; m.sh.rotation.z += (p[1] - m.sh.rotation.z) * q; m.el.rotation.x += (p[2] - m.el.rotation.x) * q; m.el.rotation.z += (p[3] - m.el.rotation.z) * q; m.wr.rotation.z += (p[4] - m.wr.rotation.z) * q; });
    blink -= dt; if (blink < -.16) blink = 2 + Math.random() * 3; const shut = blink < 0 ? Math.sin(clamp(-blink / .16, 0, 1) * Math.PI) : 0;
    const L = mode === 'think' && !talking ? [-.045, .05] : [Math.sin(t * .7) * .008, 0]; look[0] += (L[0] - look[0]) * s; look[1] += (L[1] - look[1]) * s;
    const lift = mode === 'listen' ? .045 : mode === 'think' ? .03 : talking ? cur[0] * .025 : 0;
    eyes.forEach(e => { e.p.position.set(look[0] - .026 * e.k, look[1], 0); e.lid.rotation.x = -.95 + shut * 1.75; e.br.position.y += (.37 + lift * (mode === 'think' && e.k > 0 ? 1.8 : 1) - e.br.position.y) * s; });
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
