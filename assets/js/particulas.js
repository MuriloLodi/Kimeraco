// Partículas 3D da home: uma nuvem vermelha que muda de forma conforme a seção
// (átomo → site → gráfico → campo → funil → marca Kimera). Fica atrás do conteúdo.
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js';

const canvas = document.getElementById('kp-canvas');
if (canvas) init();

function init() {
  const mobile = matchMedia('(max-width: 767px)').matches;
  const lowEnd = window._kimeraLowEnd || (navigator.hardwareConcurrency || 8) <= 4;
  const reduced = document.documentElement.dataset.motion === 'reduced'
    || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const N = mobile || lowEnd ? 4200 : 9000;

  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: true, powerPreference: 'high-performance' });
  } catch (e) { canvas.remove(); return; }
  const pix = Math.min(devicePixelRatio || 1, 1.75);
  renderer.setPixelRatio(pix);

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 100);
  camera.position.z = 10;
  const VIS_H = 2 * Math.tan((45 / 2) * Math.PI / 180) * 10; // altura visível no plano z=0

  // ─── formas (cada uma devolve N posições xyz) ───────────────────────
  const R = Math.random;
  const gauss = () => (R() + R() + R() - 1.5) / 1.5;

  function atom() {
    const a = new Float32Array(N * 3);
    for (let i = 0; i < N; i++) {
      let x, y, z;
      if (i < N * 0.34) {
        const u = R() * 2 - 1, t = R() * Math.PI * 2, r = 1.05 * Math.cbrt(0.35 + 0.65 * R());
        const s = Math.sqrt(1 - u * u);
        x = r * s * Math.cos(t); y = r * u; z = r * s * Math.sin(t);
      } else {
        const ring = i % 3, t = R() * Math.PI * 2;
        const ex = 2.7 + gauss() * 0.06, ey = 0.95 + gauss() * 0.05;
        let px = Math.cos(t) * ex, py = Math.sin(t) * ey, pz = gauss() * 0.05;
        const tilt = 0.5, rz = ring * (Math.PI / 3) + 0.35;
        const y2 = py * Math.cos(tilt) - pz * Math.sin(tilt); pz = py * Math.sin(tilt) + pz * Math.cos(tilt); py = y2;
        x = px * Math.cos(rz) - py * Math.sin(rz); y = px * Math.sin(rz) + py * Math.cos(rz); z = pz;
      }
      a[i * 3] = x; a[i * 3 + 1] = y; a[i * 3 + 2] = z;
    }
    return a;
  }

  function site() {
    const a = new Float32Array(N * 3), W = 2.2, H = 1.45;
    const seg = (x1, y1, x2, y2) => { const t = R(); return [x1 + (x2 - x1) * t + gauss() * 0.02, y1 + (y2 - y1) * t + gauss() * 0.02]; };
    for (let i = 0; i < N; i++) {
      const k = R(); let p;
      if (k < 0.24) { // moldura
        const s = (R() * 4) | 0;
        p = s === 0 ? seg(-W, H, W, H) : s === 1 ? seg(-W, -H, W, -H) : s === 2 ? seg(-W, -H, -W, H) : seg(W, -H, W, H);
      } else if (k < 0.3) p = seg(-W, H - 0.38, W, H - 0.38); // barra do navegador
      else if (k < 0.34) { const d = (R() * 3) | 0, t = R() * 6.283, r = 0.07 * Math.sqrt(R()); p = [-W + 0.25 + d * 0.22 + Math.cos(t) * r, H - 0.19 + Math.sin(t) * r]; }
      else if (k < 0.62) { // linhas de texto
        const l = (R() * 4) | 0, w = [1.9, 1.5, 1.7, 0.9][l];
        p = [-W + 0.35 + R() * w + gauss() * 0.01, 0.62 - l * 0.38 + gauss() * 0.045];
      } else if (k < 0.7) { const t = R(); p = [-W + 0.35 + t * 0.9, -1.05 + gauss() * 0.09]; } // botão
      else { const t = R() * 6.283, r = 0.78 * Math.sqrt(R()); p = [1.05 + Math.cos(t) * r, -0.15 + Math.sin(t) * r]; } // imagem redonda
      a[i * 3] = p[0]; a[i * 3 + 1] = p[1]; a[i * 3 + 2] = gauss() * 0.06;
    }
    return a;
  }

  function chart() {
    const a = new Float32Array(N * 3), base = -1.35;
    const hs = [0.7, 1.05, 0.95, 1.55, 1.9, 2.55];
    for (let i = 0; i < N; i++) {
      const k = R(); let x, y;
      if (k < 0.66) { const b = (R() * 6) | 0; x = -2.0 + b * 0.78 + (R() - 0.5) * 0.42; y = base + R() * hs[b]; }
      else if (k < 0.72) { x = -2.4 + R() * 4.9; y = base - 0.08 + gauss() * 0.02; }
      else { const t = R(); x = -2.2 + t * 4.6; y = base + 0.5 + Math.pow(t, 1.6) * 2.6 + Math.sin(t * 9) * 0.12 + gauss() * 0.03; }
      a[i * 3] = x; a[i * 3 + 1] = y; a[i * 3 + 2] = gauss() * 0.12;
    }
    return a;
  }

  function funnel() {
    const a = new Float32Array(N * 3);
    for (let i = 0; i < N; i++) {
      const t = R(), y = 1.7 - t * 3.4, r = 0.18 + 1.9 * Math.pow(1 - t, 2.1), ang = R() * 6.283;
      const rr = r * (0.94 + R() * 0.06);
      a[i * 3] = Math.cos(ang) * rr; a[i * 3 + 1] = y; a[i * 3 + 2] = Math.sin(ang) * rr;
    }
    return a;
  }

  function field() {
    const a = new Float32Array(N * 3);
    for (let i = 0; i < N; i++) {
      a[i * 3] = (R() - 0.5) * 16; a[i * 3 + 1] = (R() - 0.5) * 9; a[i * 3 + 2] = (R() - 0.5) * 6 - 1;
    }
    return a;
  }

  function wordmark() {
    const a = new Float32Array(N * 3), c = document.createElement('canvas');
    const w = 1200, h = 300; c.width = w; c.height = h;
    const g = c.getContext('2d');
    g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle';
    let fs = 250;
    g.font = `800 ${fs}px Syne, "Arial Black", sans-serif`;
    fs = Math.min(250, Math.floor(fs * (w * 0.94) / g.measureText('Kimera').width)); // cabe inteiro
    g.font = `800 ${fs}px Syne, "Arial Black", sans-serif`;
    g.fillText('Kimera', w / 2, h / 2 + 10);
    const d = g.getImageData(0, 0, w, h).data, pts = [];
    for (let y = 0; y < h; y += 2) for (let x = 0; x < w; x += 2) if (d[(y * w + x) * 4 + 3] > 140) pts.push(x, y);
    const n = pts.length / 2, sc = 5.6 / w;
    for (let i = 0; i < N; i++) {
      const j = ((R() * n) | 0) * 2;
      a[i * 3] = (pts[j] - w / 2) * sc + gauss() * 0.012;
      a[i * 3 + 1] = -(pts[j + 1] - h / 2) * sc + gauss() * 0.012;
      a[i * 3 + 2] = gauss() * 0.08;
    }
    return a;
  }

  const shapes = { atom: atom(), site: site(), chart: chart(), funnel: funnel(), field: field() };
  const getShape = name => {
    if (name === 'wordmark' && !shapes.wordmark) shapes.wordmark = wordmark(); // espera a fonte carregar
    return shapes[name];
  };

  // ─── o que cada seção mostra ────────────────────────────────────────
  // x/y em unidades da cena; op = opacidade; spin = gira no eixo Y
  const D = mobile
    ? { hero: [0, 1.4, 0.62, 0.55], side: [0, 0, 0.6, 0.2], mid: [0, 0, 0.6, 0.3] }
    : null;
  const stops = [
    { sel: '#hero', shape: 'atom', x: 2.9, y: 0.1, s: 1, op: 1, spin: true },
    { sel: '#manifesto', shape: 'atom', x: 3.7, y: -0.6, s: 0.8, op: 0.55, spin: true },
    { sel: '#solucoes', shape: 'site', x: 3.2, y: -0.3, s: 1.05, op: 0.95, spin: false },
    { sel: '#vitrine', shape: 'field', x: 0, y: 0, s: 1, op: 0.22, spin: false },
    { sel: '#value', shape: 'site', x: 3.3, y: -0.2, s: 0.95, op: 0.32, spin: false },
    { sel: '#metodo', shape: 'chart', x: -3.4, y: -0.6, s: 0.8, op: 0.16, spin: false },
    { sel: '#portfolio', shape: 'field', x: 0, y: 0, s: 1, op: 0.4, spin: false },
    { sel: '#depoimentos', shape: 'field', x: 0, y: 0, s: 1, op: 0.35, spin: false },
    { sel: '#faq', shape: 'field', x: 0, y: 0, s: 1, op: 0.3, spin: false },
    { sel: '#cta-final', shape: 'funnel', x: 3.4, y: 0, s: 1, op: 0.75, spin: true },
    { sel: 'footer', shape: 'wordmark', x: 0, y: 0, s: 1.55, op: 0.7, spin: false, anchor: '.kp-wordmark' },
  ].map(st => {
    if (mobile) {
      const m = st.sel === '#hero' ? D.hero : st.shape === 'field' ? D.mid : D.side;
      Object.assign(st, { x: m[0], y: st.sel === '#solucoes' ? 2.0 : m[1], s: st.anchor ? 0.62 : st.sel === '#solucoes' ? 0.5 : m[2], op: st.anchor ? 0.55 : st.sel === '#solucoes' ? 0.45 : m[3] });
    }
    return { ...st, el: document.querySelector(st.sel), anchorEl: st.anchor && document.querySelector(st.anchor) };
  }).filter(st => st.el);

  // ─── pontos ─────────────────────────────────────────────────────────
  const pos = field().slice(); // começa espalhado e se junta no átomo
  const speed = new Float32Array(N), rand = new Float32Array(N);
  for (let i = 0; i < N; i++) { speed[i] = 0.025 + R() * 0.05; rand[i] = R(); }
  const geo = new THREE.BufferGeometry();
  const posAttr = new THREE.BufferAttribute(pos, 3); posAttr.setUsage(THREE.DynamicDrawUsage);
  geo.setAttribute('position', posAttr);
  geo.setAttribute('aRand', new THREE.BufferAttribute(rand, 1));

  const mat = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    uniforms: { uTime: { value: 0 }, uSize: { value: mobile ? 34 : 30 }, uPix: { value: pix }, uOpacity: { value: 0 } },
    vertexShader: `
      attribute float aRand; uniform float uTime, uSize, uPix; varying float vR;
      void main() {
        vec3 p = position;
        p += 0.035 * vec3(sin(uTime * 1.3 + aRand * 40.0), cos(uTime * 1.1 + aRand * 31.0), sin(uTime * 0.9 + aRand * 17.0));
        vec4 mv = modelViewMatrix * vec4(p, 1.0);
        gl_PointSize = uSize * uPix * (0.45 + aRand * 0.9) / -mv.z;
        gl_Position = projectionMatrix * mv; vR = aRand;
      }`,
    fragmentShader: `
      uniform float uOpacity; varying float vR;
      void main() {
        float d = length(gl_PointCoord - 0.5); if (d > 0.5) discard;
        float a = smoothstep(0.5, 0.0, d);
        vec3 col = mix(vec3(1.0, 0.125, 0.125), vec3(1.0, 0.55, 0.45), step(0.86, vR));
        gl_FragColor = vec4(col, a * uOpacity * (0.35 + vR * 0.5));
      }`,
  });
  const points = new THREE.Points(geo, mat);
  const group = new THREE.Group(); group.add(points); scene.add(group);

  // ─── estado ─────────────────────────────────────────────────────────
  let cur = stops[0], curName = cur.shape, target = getShape(curName);
  const wantShape = st => st.el.dataset.shape || st.shape;
  const look = { x: cur.x, y: cur.y, s: cur.s, op: 0 };
  let spin = 0, mx = 0, my = 0, smx = 0, smy = 0;

  function pickStop() {
    const mid = innerHeight * 0.5;
    let best = stops[0];
    for (const st of stops) { const r = st.el.getBoundingClientRect(); if (r.top <= mid) best = st; }
    if (best !== cur) cur = best;
  }

  function resize() {
    const w = innerWidth, h = innerHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / h; camera.updateProjectionMatrix();
  }

  addEventListener('resize', resize);
  addEventListener('scroll', pickStop, { passive: true });
  addEventListener('pointermove', e => { mx = e.clientX / innerWidth - 0.5; my = e.clientY / innerHeight - 0.5; }, { passive: true });
  resize(); pickStop();

  const clock = new THREE.Clock();
  let running = true;
  document.addEventListener('visibilitychange', () => { running = !document.hidden; if (running) loop(); });

  function step(dt, t) {
    for (let i = 0; i < N * 3; i++) pos[i] += (target[i] - pos[i]) * speed[(i / 3) | 0];
    posAttr.needsUpdate = true;
    const want = wantShape(cur);
    if (want !== curName) { curName = want; target = getShape(want); }
    const k = 1 - Math.pow(0.04, dt);
    let ty = cur.y;
    if (cur.anchorEl) { // acompanha o elemento (marca no rodapé)
      const r = cur.anchorEl.getBoundingClientRect();
      ty = -((r.top + r.height / 2) / innerHeight - 0.5) * VIS_H;
    }
    look.x += (cur.x - look.x) * k; look.y += (ty - look.y) * (cur.anchorEl ? Math.max(k, 0.5) : k);
    look.s += (cur.s - look.s) * k; look.op += (cur.op - look.op) * k;
    smx += (mx - smx) * k; smy += (my - smy) * k;
    if (cur.spin || curName === 'funnel') spin += dt * 0.18;
    else spin += (Math.round(spin / 6.2832) * 6.2832 - spin) * k; // volta de frente
    group.position.set(look.x + smx * 0.4, look.y - smy * 0.3, 0);
    group.scale.setScalar(look.s);
    group.rotation.set(0.12 + smy * 0.25, spin + Math.sin(t * 0.3) * 0.18 + smx * 0.45, 0);
    mat.uniforms.uTime.value = t; mat.uniforms.uOpacity.value = look.op;
    renderer.render(scene, camera);
  }

  function loop() {
    if (!running) return;
    step(Math.min(clock.getDelta(), 0.05), clock.elapsedTime);
    requestAnimationFrame(loop);
  }

  if (reduced) { // sem animação: desenha a forma pronta e só troca ao rolar
    const still = () => { const w = wantShape(cur); if (w !== curName) { curName = w; target = getShape(w); } pos.set(target); look.x = cur.x; look.y = cur.anchorEl ? -((cur.anchorEl.getBoundingClientRect().top + cur.anchorEl.getBoundingClientRect().height / 2) / innerHeight - 0.5) * VIS_H : cur.y; look.s = cur.s; look.op = cur.op; posAttr.needsUpdate = true; step(0, 0); };
    addEventListener('scroll', () => requestAnimationFrame(still), { passive: true });
    still();
  } else loop();
}
