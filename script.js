// Kareem Mohamed — portfolio
const root = document.documentElement;
root.classList.add('js');
const motionOK = matchMedia('(prefers-reduced-motion: no-preference)');

// Theme: follows the OS until the visitor picks one.
const themeBtn = document.getElementById('theme');
const isDark = () =>
  root.dataset.theme ? root.dataset.theme === 'dark'
    : matchMedia('(prefers-color-scheme: dark)').matches;
const labelTheme = () =>
  themeBtn.setAttribute('aria-label', isDark() ? 'Switch to light theme' : 'Switch to dark theme');
labelTheme();
themeBtn.addEventListener('click', () => {
  const next = isDark() ? 'light' : 'dark';
  root.dataset.theme = next;
  localStorage.setItem('theme', next);
  labelTheme();
});

// Top bar border once the page scrolls.
const bar = document.querySelector('.bar');
const onScroll = () => bar.classList.toggle('scrolled', scrollY > 8);
addEventListener('scroll', onScroll, { passive: true });
requestAnimationFrame(onScroll);

// Scroll reveal.
const reveals = document.querySelectorAll('.reveal');
if ('IntersectionObserver' in window) {
  root.classList.add('io'); // reveal styles only apply once the observer exists
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
  reveals.forEach((el) => io.observe(el));
} else {
  reveals.forEach((el) => el.classList.add('in'));
}

// Highlight the nav link of the section in view.
const links = [...document.querySelectorAll('.nav a[href^="#"]')];
const sections = links.map((a) => document.querySelector(a.getAttribute('href')));
const navIo = new IntersectionObserver((entries) => {
  entries.forEach((e) => {
    if (!e.isIntersecting) return;
    links.forEach((a) => a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id));
  });
}, { rootMargin: '-45% 0px -50% 0px' });
sections.forEach((s) => s && navIo.observe(s));

// Screenshot viewer.
const viewer = document.getElementById('viewer');
if (viewer) {
const vBody = document.getElementById('viewer-body');
const vCap = document.getElementById('viewer-cap');
document.querySelectorAll('.shot').forEach((btn) => {
  btn.addEventListener('click', () => {
    const img = btn.querySelector('img');
    const full = new Image();
    full.src = btn.dataset.full;
    full.alt = img.alt;
    vBody.replaceChildren(full);
    vCap.textContent = btn.dataset.caption || '';
    viewer.classList.toggle('narrow', img.naturalHeight > img.naturalWidth);
    viewer.showModal();
  });
});
viewer.addEventListener('click', (e) => { if (e.target === viewer) viewer.close(); });
}

// Hero depth: each layer of the composition drifts with the pointer and the scroll.
// One rAF loop writes the `translate` property directly (entrance keyframes own `transform`).
// Pointer offset is eased with a frame-rate independent lerp; scroll depth is applied 1:1 so it never trails.
const screens = document.querySelector('.screens');
if (screens && motionOK.matches) {
  const layers = [
    { el: screens.querySelector('.term'), px: 14, py: 10, sy: 40 },
    { el: screens.querySelector('.portrait'), px: -8, py: -6, sy: -30 },
    { el: screens.querySelector('.count'), px: 26, py: 18, sy: -70 },
  ].filter((l) => l.el);
  const fine = matchMedia('(pointer: fine)').matches;
  let tx = 0, ty = 0, cx = 0, cy = 0, last = 0, raf = 0, visible = true;
  const frame = (now) => {
    raf = 0;
    const dt = last ? Math.min(now - last, 64) : 16;
    last = now;
    const k = 1 - Math.exp(-dt / 140); // ~140 ms time constant
    cx += (tx - cx) * k; cy += (ty - cy) * k;
    const sy = Math.min(scrollY / innerHeight, 1);
    for (const l of layers) {
      l.el.style.translate = `${(cx * l.px).toFixed(2)}px ${(cy * l.py + sy * l.sy).toFixed(2)}px`;
    }
    if (Math.abs(tx - cx) > 0.001 || Math.abs(ty - cy) > 0.001) kick(); else last = 0;
  };
  const kick = () => { if (!raf && visible) raf = requestAnimationFrame(frame); };
  if (fine) {
    addEventListener('pointermove', (e) => {
      tx = e.clientX / innerWidth - 0.5;
      ty = e.clientY / innerHeight - 0.5;
      kick();
    }, { passive: true });
  }
  addEventListener('scroll', kick, { passive: true });
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) kick(); }).observe(screens);
  kick();
}

// Project count card: counts up once (~1 s) after it lands. The real number is in the HTML.
const countEl = document.querySelector('.count-n');
if (countEl && motionOK.matches) {
  const target = parseInt(countEl.textContent, 10);
  if (target > 0) {
    countEl.textContent = '0';
    setTimeout(() => {
      const t0 = performance.now();
      const step = (now) => {
        const f = Math.min((now - t0) / 1000, 1);
        countEl.textContent = String(Math.round((1 - Math.pow(1 - f, 3)) * target));
        if (f < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    }, 600);
  }
}

// Living background: a quiet "system at work" behind the whole site.
// One fixed full-viewport canvas. A dot grid and wiring are laid out in document coordinates and scroll
// with the page: a service graph beside the hero, and two buses in the side gutters with a node per
// section. Small packets travel the wires. Decorative only: aria-hidden, pointer-events none,
// paused in hidden tabs, DPR capped, lighter on phones, a static frame when motion is reduced.
if (window.HTMLCanvasElement) {
  const start = () => initSystem();
  addEventListener('load', () => ('requestIdleCallback' in window ? requestIdleCallback(start, { timeout: 1500 }) : setTimeout(start, 300)), { once: true });
}

function initSystem() {
  const canvas = document.createElement('canvas');
  canvas.className = 'sys-bg';
  canvas.setAttribute('aria-hidden', 'true');
  const ctx = canvas.getContext('2d');
  if (!ctx) return;
  document.body.prepend(canvas);

  const GRID = 24;
  // Hero graph as fractions of the free area beside the copy; `m` marks the reduced phone graph.
  const NODES = {
    web: [0.06, 0.12, 'client'], cdn: [0.42, 0.04, 'edge'], api: [0.97, 0.1, 'api'],
    auth: [0.99, 0.42, 'auth'], hub: [0.93, 0.72, 'signalr'], db: [0.985, 0.96, 'postgres'],
    cache: [0.6, 0.98, 'redis'], job: [0.2, 0.94, 'worker'], app: [0, 0.55, 'app'],
  };
  const EDGES_ALL = [['web', 'cdn'], ['cdn', 'api'], ['api', 'auth'], ['api', 'hub'], ['hub', 'db'], ['db', 'cache'], ['cache', 'job'], ['job', 'app'], ['app', 'web']];
  const ROUTES_ALL = [
    ['web', 'cdn', 'api', 'hub', 'db'], ['db', 'hub', 'api', 'cdn', 'web'], ['api', 'auth'],
    ['job', 'cache', 'db'], ['db', 'cache', 'job', 'app'], ['app', 'web', 'cdn', 'api'],
  ];
  const EDGES_M = [['web', 'api'], ['api', 'hub'], ['hub', 'db']];
  const ROUTES_M = [['web', 'api', 'hub', 'db'], ['db', 'hub', 'api', 'web']];

  const small = () => innerWidth <= 720;
  let W = 0, H = 0, dpr = 1, colors = {}, pattern = null;
  let nodes = {}, wires = new Map(), edges = [], routes = [];
  let packets = [], pings = [], nextSpawn = 0, raf = 0, last = 0, pending = 0;
  let mx = -1e4, my = -1e4, spot = 0, spotTarget = 0;
  const animate = () => motionOK.matches && !document.hidden;

  // Canvas gradients interpolate unpremultiplied, so fade to the same colour at alpha 0 (not 'transparent').
  const clear = (hex) => {
    const h = hex.replace('#', '');
    const n = parseInt(h.length === 3 ? h.replace(/./g, '$&$&') : h, 16);
    return `rgba(${(n >> 16) & 255}, ${(n >> 8) & 255}, ${n & 255}, 0)`;
  };
  const snap = (v) => Math.round(v / GRID - 0.5) * GRID + GRID / 2 + 0.5;
  const docRect = (el) => { const b = el.getBoundingClientRect(); return { l: b.left, r: b.right, t: b.top + scrollY, b: b.bottom + scrollY }; };

  // Orthogonal route: horizontal first, then vertical (like a diagram connector).
  const route = (a, b) => {
    const pts = [[a.x, a.y], [b.x, a.y], [b.x, b.y]];
    const segs = []; let len = 0;
    for (let i = 1; i < pts.length; i++) {
      const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
      if (d > 0) { segs.push({ a: pts[i - 1], b: pts[i], d }); len += d; }
    }
    return { segs, len, top: Math.min(a.y, b.y), bottom: Math.max(a.y, b.y) };
  };
  const connect = (a, b) => {
    const w = route(nodes[a], nodes[b]);
    wires.set(a + '>' + b, w);
    wires.set(b + '>' + a, { ...w, segs: w.segs.slice().reverse().map((s) => ({ a: s.b, b: s.a, d: s.d })) });
    edges.push(w);
  };

  // Free area for the top graph: right of the hero copy (home) or of the case title.
  const heroArea = () => {
    const hero = document.querySelector('.hero');
    if (hero) {
      const ledger = hero.querySelector('.ledger');
      const h = docRect(hero);
      const yMax = ledger ? docRect(ledger).t - 28 : h.b - 40;
      if (small()) {
        const av = hero.querySelector('.avatar');
        const a = av ? docRect(av) : { r: 140, b: h.t + 180 };
        return { x0: a.r + 36, x1: W - 30, y0: h.t + 18, y1: Math.max(a.b - 6, h.t + 120), compact: true };
      }
      // tablets stack the hero, so there is no free column beside the copy
      if (innerWidth < 1100) return null;
      return { x0: docRect(hero.querySelector('.hero-copy')).r + 20, x1: W - 64, y0: h.t + 30, y1: yMax, compact: false };
    }
    const title = document.querySelector('.cs-title');
    const impact = document.querySelector('.cs-impact');
    const wrapEl = document.querySelector('.cs > .wrap');
    if (!title || !impact || !wrapEl || innerWidth <= 980) return null;
    const range = document.createRange();
    range.selectNodeContents(title);
    const w = docRect(wrapEl);
    return { x0: Math.max(w.l + (w.r - w.l) * 0.55, range.getBoundingClientRect().right + 64), x1: W - 64, y0: w.t + 20, y1: docRect(impact).t - 20, compact: false };
  };

  const layout = () => {
    W = document.documentElement.clientWidth; H = innerHeight;
    dpr = Math.min(devicePixelRatio || 1, small() ? 1.25 : 1.5);
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    nodes = {}; wires = new Map(); edges = []; routes = []; packets = []; pings = [];

    const A = heroArea();
    if (A) {
      const E = A.compact ? EDGES_M : EDGES_ALL;
      const used = new Set(E.flat());
      for (const [k, [fx, fy, label]] of Object.entries(NODES)) {
        if (used.has(k)) nodes[k] = { x: snap(A.x0 + fx * (A.x1 - A.x0)), y: snap(A.y0 + fy * (A.y1 - A.y0)), label };
      }
      E.forEach(([a, b]) => connect(a, b));
      routes.push(...(A.compact ? ROUTES_M : ROUTES_ALL));
    }

    // Side buses: only where the gutter beside the content is wide enough to stay clear of text.
    const wrapEl = document.querySelector('main .wrap');
    const gutter = wrapEl ? wrapEl.getBoundingClientRect().left + parseFloat(getComputedStyle(wrapEl).paddingLeft) : 0;
    if (gutter >= 120) {
      const xl = snap(gutter / 2), xr = snap(W - gutter / 2);
      const secs = [...document.querySelectorAll('main section[id], main .cs-section[id]')].filter((el) => el.offsetHeight > 0);
      const foot = document.querySelector('.foot');
      const ys = secs.map((el) => snap(docRect(el).t + 36));
      if (foot) ys.push(snap(docRect(foot).t - 36));
      const left = [], right = [];
      ys.forEach((y, i) => {
        const id = secs[i] ? '/' + secs[i].id : '';
        nodes['L' + i] = { x: xl, y, label: id, side: 'l' };
        nodes['R' + i] = { x: xr, y, label: '' };
        left.push('L' + i); right.push('R' + i);
        if (i) { connect('L' + (i - 1), 'L' + i); connect('R' + (i - 1), 'R' + i); }
      });
      // requests travel down the left bus, responses come back up the right one
      for (let i = 0; i + 1 < ys.length; i++) {
        routes.push(left.slice(i, i + 3));
        routes.push(right.slice(i, i + 3).reverse());
      }
    }
    pattern = null;
    paint(0);
  };

  const readColors = () => {
    const cs = getComputedStyle(document.documentElement);
    const v = (n) => cs.getPropertyValue(n).trim();
    colors = { graphite: v('--graphite'), cobalt: v('--cobalt'), amber: v('--amber'), fog: v('--fog') };
    pattern = null;
  };

  const gridPattern = () => {
    const t = document.createElement('canvas');
    const s = Math.round(GRID * dpr);
    t.width = t.height = s;
    const g = t.getContext('2d');
    g.fillStyle = colors.graphite; g.globalAlpha = 0.15;
    const r = 1.4 * dpr;
    g.fillRect(s / 2 - r / 2, s / 2 - r / 2, r, r);
    const p = ctx.createPattern(t, 'repeat');
    p.setTransform(new DOMMatrix().scale(1 / dpr));
    return p;
  };

  const pointAt = (wire, dist) => {
    for (const s of wire.segs) {
      if (dist <= s.d) { const f = dist / s.d; return [s.a[0] + (s.b[0] - s.a[0]) * f, s.a[1] + (s.b[1] - s.a[1]) * f]; }
      dist -= s.d;
    }
    const s = wire.segs[wire.segs.length - 1];
    return s ? s.b : [0, 0];
  };

  const spawn = () => {
    // Only start packets on routes that are on screen.
    const top = scrollY - 80, bottom = scrollY + H + 80;
    const live = routes.filter((r) => r.some((k) => nodes[k] && nodes[k].y > top && nodes[k].y < bottom) && r.length > 1);
    if (!live.length) return;
    const path = live[(Math.random() * live.length) | 0];
    const legs = [];
    for (let i = 1; i < path.length; i++) legs.push({ wire: wires.get(path[i - 1] + '>' + path[i]), to: path[i] });
    const amber = (path[0] === 'db' || path[0][0] === 'R') && Math.random() < 0.5;
    packets.push({ legs, leg: 0, t: 0, speed: 120 + Math.random() * 60, color: amber ? colors.amber : colors.cobalt });
  };

  const paint = (dt) => {
    if (!colors.graphite) readColors();
    if (!pattern) pattern = gridPattern();
    const sy = scrollY, top = sy - 40, bottom = sy + H + 40;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);

    // dot grid, scrolled with the page
    ctx.save();
    ctx.translate(0, -(sy % GRID));
    ctx.fillStyle = pattern;
    ctx.fillRect(0, 0, W, H + GRID);
    ctx.restore();

    // cursor spotlight (viewport space): soft cobalt glow plus brighter dots near the pointer
    spot += (spotTarget - spot) * (1 - Math.exp(-dt / 200));
    if (dt === 0) spot = spotTarget;
    if (spot > 0.01) {
      const R = 220;
      const g = ctx.createRadialGradient(mx, my, 0, mx, my, R);
      g.addColorStop(0, colors.cobalt); g.addColorStop(1, clear(colors.cobalt));
      ctx.globalAlpha = 0.06 * spot; ctx.fillStyle = g; ctx.fillRect(mx - R, my - R, R * 2, R * 2);
      ctx.fillStyle = colors.cobalt;
      const off = sy % GRID;
      const x0 = Math.floor((mx - R) / GRID) * GRID + GRID / 2;
      const y0 = Math.floor((my - R + off) / GRID) * GRID + GRID / 2 - off;
      for (let y = y0; y < my + R; y += GRID) for (let x = x0; x < mx + R; x += GRID) {
        const f = 1 - Math.hypot(x - mx, y - my) / R;
        if (f > 0) { ctx.globalAlpha = 0.5 * f * f * spot; ctx.fillRect(x - 1, y - 1, 2, 2); }
      }
      ctx.globalAlpha = 1;
    }

    // wiring and nodes, document space
    ctx.translate(0, -sy);
    ctx.strokeStyle = colors.graphite; ctx.globalAlpha = 0.2; ctx.lineWidth = 1;
    ctx.beginPath();
    for (const w of edges) {
      if (w.bottom < top || w.top > bottom) continue;
      for (const s of w.segs) { ctx.moveTo(s.a[0], s.a[1]); ctx.lineTo(s.b[0], s.b[1]); }
    }
    ctx.stroke();
    ctx.font = '500 10px "IBM Plex Mono", ui-monospace, monospace';
    ctx.textBaseline = 'middle';
    for (const n of Object.values(nodes)) {
      if (n.y < top || n.y > bottom) continue;
      ctx.globalAlpha = 1; ctx.fillStyle = colors.fog; ctx.fillRect(n.x - 4, n.y - 4, 8, 8);
      ctx.globalAlpha = 0.5; ctx.strokeStyle = colors.graphite; ctx.strokeRect(n.x - 3.5, n.y - 3.5, 7, 7);
      if (n.label) {
        const tw = ctx.measureText(n.label).width;
        // bus labels sit outside the node, toward the window edge, and only when they fit
        const x = n.side === 'l' ? n.x - 10 - tw : (n.x + 10 + tw > W ? n.x - 10 - tw : n.x + 10);
        if (x >= 6) { ctx.globalAlpha = 0.55; ctx.fillStyle = colors.graphite; ctx.fillText(n.label, x, n.side === 'l' ? n.y : n.y - 10); }
      }
    }
    ctx.globalAlpha = 1;

    for (let i = packets.length - 1; i >= 0; i--) {
      const p = packets[i], leg = p.legs[p.leg];
      p.t += (p.speed * dt) / 1000;
      if (p.t >= leg.wire.len) {
        pings.push({ x: nodes[leg.to].x, y: nodes[leg.to].y, age: 0, color: p.color });
        p.leg++; p.t = 0;
        if (p.leg >= p.legs.length) { packets.splice(i, 1); continue; }
      }
      const w = p.legs[p.leg].wire;
      const head = pointAt(w, p.t), mid = pointAt(w, Math.max(0, p.t - 13)), tail = pointAt(w, Math.max(0, p.t - 26));
      if (head[1] < top || head[1] > bottom) continue;
      const grad = ctx.createLinearGradient(tail[0], tail[1], head[0], head[1]);
      grad.addColorStop(0, clear(p.color)); grad.addColorStop(1, p.color);
      ctx.strokeStyle = grad; ctx.lineWidth = 1.5; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(tail[0], tail[1]); ctx.lineTo(mid[0], mid[1]); ctx.lineTo(head[0], head[1]); ctx.stroke();
      ctx.fillStyle = p.color; ctx.fillRect(head[0] - 1.5, head[1] - 1.5, 3, 3);
    }
    for (let i = pings.length - 1; i >= 0; i--) {
      const q = pings[i]; q.age += dt;
      const f = q.age / 700;
      if (f >= 1) { pings.splice(i, 1); continue; }
      const e = 1 - Math.pow(1 - f, 3);
      ctx.strokeStyle = q.color; ctx.globalAlpha = 0.5 * (1 - f); ctx.lineWidth = 1;
      ctx.strokeRect(q.x - 4 - e * 6, q.y - 4 - e * 6, 8 + e * 12, 8 + e * 12);
      ctx.globalAlpha = 1;
    }
  };

  const frame = (now) => {
    raf = 0;
    if (!animate()) { last = 0; return; }
    const dt = last ? Math.min(now - last, 50) : 16;
    // phones: ~30 fps is plenty for a background
    if (small() && last && now - last < 30) { raf = requestAnimationFrame(frame); return; }
    last = now;
    nextSpawn -= dt;
    if (nextSpawn <= 0 && packets.length < (small() ? 2 : 4)) { spawn(); nextSpawn = 900 + Math.random() * 1500; }
    paint(dt);
    raf = requestAnimationFrame(frame);
  };
  const run = () => { if (!raf && animate()) raf = requestAnimationFrame(frame); };
  // With motion reduced the background is still drawn, but only when the page scrolls or resizes.
  const repaint = () => {
    if (animate() || pending) return;
    pending = requestAnimationFrame(() => { pending = 0; paint(0); });
  };

  readColors();
  layout();
  canvas.classList.add('on');
  run();

  let resizeT = 0;
  const relayout = () => { clearTimeout(resizeT); resizeT = setTimeout(layout, 150); };
  addEventListener('resize', relayout);
  new ResizeObserver(relayout).observe(document.body);
  addEventListener('scroll', repaint, { passive: true });
  document.addEventListener('visibilitychange', run);
  motionOK.addEventListener('change', () => { packets = []; pings = []; paint(0); run(); });
  const recolor = () => { readColors(); paint(0); };
  new MutationObserver(recolor).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', recolor);
  if (matchMedia('(pointer: fine)').matches) {
    addEventListener('pointermove', (e) => { mx = e.clientX; my = e.clientY; spotTarget = 1; }, { passive: true });
    document.documentElement.addEventListener('pointerleave', () => { spotTarget = 0; });
  }
}
