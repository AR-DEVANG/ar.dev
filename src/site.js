(() => {
  'use strict';
  const root = document.documentElement;
  const store = {
    get: k => { try { return localStorage.getItem(k); } catch { return null; } },
    set: (k, v) => { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch {} }
  };
  const mqReduce = matchMedia('(prefers-reduced-motion: reduce)');
  const mqDark = matchMedia('(prefers-color-scheme: dark)');
  const reduced = () => mqReduce.matches || root.dataset.motion === 'reduce';

  /* ---------- Appearance and motion ---------- */
  const themeBtns = document.querySelectorAll('[data-theme-set]');
  const motionBtns = document.querySelectorAll('[data-motion-set]');
  function applyTheme(v) {
    if (v === 'light' || v === 'dark') root.dataset.theme = v; else delete root.dataset.theme;
    themeBtns.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.themeSet === (v || 'system'))));
    ground.rebuild();
  }
  function applyMotion(v) {
    if (v === 'reduce') root.dataset.motion = 'reduce'; else delete root.dataset.motion;
    motionBtns.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.motionSet === (v || 'system'))));
  }

  /* ---------- Spine: x follows the dot in the wordmark ---------- */
  const dot = document.querySelector('.wordmark .node');
  const hero = document.querySelector('.hero');
  const dashed = document.querySelector('.spine-line.dashed');
  const solid = document.querySelector('.spine-line.solid');
  const about = document.querySelector('.about-body');
  const main = document.querySelector('main');
  function placeSpine() {
    if (dot) {
      const r = dot.getBoundingClientRect();
      root.style.setProperty('--spine-x', (r.left + r.width / 2).toFixed(1) + 'px');
    }
    if (hero && dashed && solid) {
      const h = hero.offsetTop + hero.offsetHeight;
      dashed.style.top = '0px'; dashed.style.height = h + 'px';
      solid.style.top = h + 'px';
      // the spine runs into the About node and stops there
      const end = about && (about.getBoundingClientRect().top - main.getBoundingClientRect().top + 47.5);
      if (end > h) { solid.style.bottom = 'auto'; solid.style.height = (end - h) + 'px'; }
    }
  }

  /* ---------- Menu ---------- */
  const top = document.querySelector('.top');
  const menuBtn = document.querySelector('.menu-btn');
  function setMenu(open) {
    top.classList.toggle('open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
  }
  menuBtn.addEventListener('click', () => setMenu(!top.classList.contains('open')));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });
  document.addEventListener('click', e => { if (!e.target.closest('.top')) setMenu(false); });
  document.querySelectorAll('.menu a[href^="#"]').forEach(a => a.addEventListener('click', () => setMenu(false)));

  /* ---------- Field filter ---------- */
  const chips = [...document.querySelectorAll('.chip[data-field]')];
  const FIELDS = Object.fromEntries(chips.map(c => [c.dataset.field, c.dataset.name]));
  const cards = [...document.querySelectorAll('.card')];
  const goals = [...document.querySelectorAll('.goal')];
  const status = document.querySelector('.filter-status');
  let field = null;
  function setField(f) {
    field = f && f !== field ? f : null;
    chips.forEach(c => c.setAttribute('aria-pressed', String(c.dataset.field === field)));
    let shown = 0;
    cards.forEach(c => {
      const on = !field || c.dataset.fields.split(' ').includes(field);
      c.hidden = !on; if (on) shown++;
    });
    goals.forEach(g => { g.hidden = !g.querySelector('.card:not([hidden])'); });
    status.textContent = '';
    if (field) {
      status.append(`Showing ${shown} of ${cards.length} in ${field} · ${FIELDS[field]}. `);
      const b = document.createElement('button');
      b.type = 'button'; b.textContent = 'Show all';
      b.addEventListener('click', () => setField(null));
      status.append(b);
    }
    ground.select(field);
    placeSpine();
  }
  chips.forEach(c => c.addEventListener('click', () => setField(c.dataset.field)));

  /* ---------- The card under the read head ---------- */
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('here', e.isIntersecting)),
      { rootMargin: '-38% 0px -52% 0px' });
    cards.forEach(c => io.observe(c));
  }

  /* ---------- The ground: a salt flat of hexagons, six field regions ---------- */
  const ground = (() => {
    const cv = document.getElementById('ground');
    const tip = document.querySelector('.ground-tip');
    if (!cv || !cv.getContext) return { rebuild() {}, select() {} };
    const ctx = cv.getContext('2d');
    const base = document.createElement('canvas');
    const bctx = base.getContext('2d');
    // Six seeds on a hexagon, the order of the position poster's ring. On wide screens the ring sits in the
    // empty band right of the content column, so its labels never sit under text; elsewhere it spans the screen.
    const CODES = ['BE', 'XR', 'HC', 'AI', 'SD', 'SC'];
    let SEEDS = [];
    function placeSeeds() {
      const wide = W >= 1100;
      const cx = wide ? .80 : .5, cy = .52, rx = wide ? .115 : .34, ry = wide ? .23 : .34;
      SEEDS = CODES.map((c, i) => { const a = Math.PI / 180 * (-150 + 60 * i); return [c, cx + rx * Math.cos(a), cy + ry * Math.sin(a)]; });
    }
    let W = 0, H = 0, R = 22, dpr = 1, cells = [], byKey = new Map(), energy, col = {}, hoverRegion = -1, selRegion = -1, raf = 0, lastIdx = -1;

    const hash = (x, y) => { let h = (x * 374761393 + y * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177; return ((h ^ (h >>> 16)) >>> 0) / 4294967295; };
    function noise(x, y) { // smooth value noise
      const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi;
      const s = t => t * t * (3 - 2 * t), u = s(xf), v = s(yf);
      const a = hash(xi, yi), b = hash(xi + 1, yi), c = hash(xi, yi + 1), d = hash(xi + 1, yi + 1);
      return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
    }
    const rgb = name => getComputedStyle(root).getPropertyValue(name).trim();

    function build() {
      dpr = Math.min(2, window.devicePixelRatio || 1);
      W = innerWidth; H = innerHeight;
      R = W < 700 ? 17 : 22;
      placeSeeds();
      for (const c of [cv, base]) { c.width = Math.round(W * dpr); c.height = Math.round(H * dpr); }
      col = { glow: rgb('--glow'), rim: rgb('--rim'), shadow: rgb('--rim-shadow'), a: rgb('--cell-a').split(','), b: rgb('--cell-b').split(','),
              bg: rgb('--bg'), ink: rgb('--ink'), muted: rgb('--muted') };
      cells = []; byKey = new Map();
      const sq = Math.sqrt(3), jit = R * .17;
      const corner = (x, y) => { // shared corners get the same jitter, so the crust tiles without gaps
        const kx = Math.round(x * 4), ky = Math.round(y * 4);
        return [x + (hash(kx, ky) - .5) * 2 * jit, y + (hash(ky + 7, kx - 3) - .5) * 2 * jit];
      };
      const rows = Math.ceil(H / (1.5 * R)) + 2;
      for (let r = -1; r < rows; r++) {
        const qStart = -Math.ceil(r / 2) - 1, qEnd = qStart + Math.ceil(W / (sq * R)) + 3;
        for (let q = qStart; q < qEnd; q++) {
          const cx = sq * R * (q + r / 2), cy = 1.5 * R * r;
          const pts = [];
          for (let i = 0; i < 6; i++) { const a = Math.PI / 180 * (60 * i - 30); pts.push(corner(cx + R * Math.cos(a), cy + R * Math.sin(a))); }
          let best = 0, bd = Infinity;
          SEEDS.forEach(([, fx, fy], i) => {
            const d = Math.hypot(cx - fx * W, cy - fy * H) + (noise(cx / 140 + i * 3, cy / 140) - .5) * 46;
            if (d < bd) { bd = d; best = i; }
          });
          const tone = Math.min(1, Math.max(0, noise(cx / 260, cy / 260) * .8 + hash(q, r) * .35 - .05));
          cells.push({ q, r, cx, cy, pts, region: best, tone });
          byKey.set(q + ',' + r, cells.length - 1);
        }
      }
      energy = new Float32Array(cells.length);
      drawBase();
      frame();
    }

    function path(c2, pts) { c2.beginPath(); c2.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < 6; i++) c2.lineTo(pts[i][0], pts[i][1]); c2.closePath(); }
    const NB = [[1, 0], [0, 1], [-1, 1], [-1, 0], [0, -1], [1, -1]];
    function neighbourRegion(c, i) { // region across edge i (corner i → i+1)
      const a = c.pts[i], b = c.pts[(i + 1) % 6];
      const mx = (a[0] + b[0]) / 2 * 2 - c.cx, my = (a[1] + b[1]) / 2 * 2 - c.cy;
      for (const [dq, dr] of NB) { const j = byKey.get((c.q + dq) + ',' + (c.r + dr)); if (j != null && Math.hypot(cells[j].cx - mx, cells[j].cy - my) < R * .9) return cells[j].region; }
      return c.region;
    }

    function drawBase() {
      const g = bctx; g.setTransform(dpr, 0, 0, dpr, 0, 0);
      g.fillStyle = col.bg; g.fillRect(0, 0, W, H);
      const A = col.a.map(Number), B = col.b.map(Number);
      for (const c of cells) {
        path(g, c.pts);
        g.fillStyle = `rgb(${A.map((v, i) => Math.round(v + (B[i] - v) * c.tone)).join(',')})`;
        g.fill();
      }
      // salt rims: a soft shadow under each ridge, then the bright crest
      g.lineJoin = 'round';
      g.save(); g.translate(0, 1.2); g.strokeStyle = `rgba(${col.shadow},.34)`; g.lineWidth = 1.3;
      for (const c of cells) { path(g, c.pts); g.stroke(); }
      g.restore();
      g.strokeStyle = `rgba(${col.rim},.95)`; g.lineWidth = 1.5;
      for (const c of cells) { path(g, c.pts); g.stroke(); }
      // field borders, a little heavier
      g.strokeStyle = `rgba(${col.shadow},.62)`; g.lineWidth = 1.6; g.setLineDash([3, 4]);
      for (const c of cells) for (let i = 0; i < 6; i++) if (neighbourRegion(c, i) !== c.region) {
        const a = c.pts[i], b = c.pts[(i + 1) % 6]; g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.stroke();
      }
      g.setLineDash([]);
    }

    let blockers = [];  // hero text and buttons: a resting label never draws under them
    function label(g, i, strong) {
      if (W < 1100 && !strong) return;
      const [code, fx, fy] = SEEDS[i];
      const x = fx * W, y = fy * H;
      if (!strong && blockers.some(r => x + 90 > r.left && x - 90 < r.right && y + 22 > r.top && y - 16 < r.bottom)) return;
      g.textAlign = 'center';
      g.font = `600 ${strong ? 14 : 12}px ui-monospace, SFMono-Regular, Menlo, monospace`;
      g.fillStyle = strong ? `rgb(${col.glow})` : col.muted;
      g.fillText(code, x, y);
      if (W >= 700) {
        g.font = '10px ui-monospace, SFMono-Regular, Menlo, monospace';
        g.fillText((FIELDS[code] || '').toUpperCase(), x, y + 15);
      }
    }

    function frame() {
      raf = 0;
      const g = ctx; g.setTransform(1, 0, 0, 1, 0, 0);
      g.drawImage(base, 0, 0); g.setTransform(dpr, 0, 0, dpr, 0, 0);
      for (const [ri, a] of [[selRegion, .13], [hoverRegion, .06]]) {
        if (ri < 0) continue;
        g.fillStyle = `rgba(${col.glow},${a})`;
        for (const c of cells) if (c.region === ri) { path(g, c.pts); g.fill(); }
      }
      let live = false;
      g.lineJoin = 'round';
      for (let i = 0; i < cells.length; i++) {
        const e = energy[i];
        if (e < .02) { energy[i] = 0; continue; }
        live = true;
        const c = cells[i];
        path(g, c.pts);
        g.fillStyle = `rgba(${col.glow},${(.28 * e).toFixed(3)})`; g.fill();
        g.shadowColor = `rgba(${col.glow},${(.9 * e).toFixed(3)})`; g.shadowBlur = 14 * e;
        g.strokeStyle = `rgba(${col.glow},${(.85 * e).toFixed(3)})`; g.lineWidth = 1.6; g.stroke();
        g.shadowBlur = 0;
        if (!reduced()) energy[i] = e * .9;
      }
      blockers = [...document.querySelectorAll('.hero h1, .hero .lede, .hero .fields, .hero .eyebrow, .hero .hint')].map(el => el.getBoundingClientRect());
      SEEDS.forEach((_, i) => label(g, i, i === hoverRegion || i === selRegion));
      if (live && !reduced()) raf = requestAnimationFrame(frame);
    }
    const kick = () => { if (!raf) raf = requestAnimationFrame(frame); };

    function cellAt(x, y) {
      const qf = (Math.sqrt(3) / 3 * x - y / 3) / R, rf = (2 / 3 * y) / R;
      let q = Math.round(qf), r = Math.round(rf), s = Math.round(-qf - rf);
      const dq = Math.abs(q - qf), dr = Math.abs(r - rf), ds = Math.abs(s + qf + rf);
      if (dq > dr && dq > ds) q = -r - s; else if (dr > ds) r = -q - s;
      const i = byKey.get(q + ',' + r);
      return i == null ? -1 : i;
    }

    const CONTENT = 'a,button,input,label,.card-body,.goal-head,.hero h1,.lede,.eyebrow,.fields,.about-body,.top,.mode,.menu,footer p';
    let overGround = false;
    function move(e) {
      const i = cellAt(e.clientX, e.clientY);
      if (i < 0) return;
      if (reduced()) { if (i !== lastIdx) { energy.fill(0); energy[i] = 1; } }
      else {
        const c = cells[i], rad = R * 3.4;
        for (let dq = -4; dq <= 4; dq++) for (let dr = -4; dr <= 4; dr++) {
          const j = byKey.get((c.q + dq) + ',' + (c.r + dr)); if (j == null) continue;
          const d = Math.hypot(cells[j].cx - e.clientX, cells[j].cy - e.clientY);
          if (d < rad) energy[j] = Math.max(energy[j], 1 - d / rad);
        }
      }
      lastIdx = i;
      if (e.pointerType && e.pointerType !== 'mouse') {
        // A finger on the ground is usually the start of a scroll: glow only. No label, tint or filter;
        // on touch screens the field chips do the filtering.
        clearHover(); kick(); return;
      }
      overGround = !(e.target instanceof Element && e.target.closest(CONTENT));
      document.body.classList.toggle('over-ground', overGround);
      hoverRegion = overGround ? cells[i].region : -1;
      if (tip) {
        tip.classList.toggle('on', overGround);
        if (overGround) {
          const code = SEEDS[cells[i].region][0];
          tip.textContent = `${code} · ${FIELDS[code] || ''} · ${field === code ? 'show all' : 'filter'}`;
          tip.style.left = e.clientX + 'px'; tip.style.top = e.clientY + 'px';
        }
      }
      kick();
    }
    function clearHover() {
      overGround = false; hoverRegion = -1;
      document.body.classList.remove('over-ground');
      tip && tip.classList.remove('on');
    }
    addEventListener('pointermove', move, { passive: true });
    addEventListener('pointerdown', move, { passive: true });
    document.addEventListener('pointerleave', () => { clearHover(); kick(); });
    // Content moves under a still pointer while scrolling, so a label from before the scroll is stale.
    addEventListener('scroll', () => { if (overGround || hoverRegion >= 0) { clearHover(); kick(); } }, { passive: true });
    addEventListener('click', e => {
      if (!overGround || (e.target instanceof Element && e.target.closest(CONTENT))) return;
      const i = cellAt(e.clientX, e.clientY);
      if (i >= 0) setField(SEEDS[cells[i].region][0]);
    });
    let t;
    addEventListener('resize', () => { clearTimeout(t); t = setTimeout(() => { build(); placeSpine(); }, 120); });
    return {
      rebuild() { if (W) build(); },
      select(f) { selRegion = SEEDS.findIndex(s => s[0] === f); kick(); },
      start: build
    };
  })();

  /* ---------- Wire up ---------- */
  themeBtns.forEach(b => b.addEventListener('click', () => { const v = b.dataset.themeSet; store.set('ardev-theme', v === 'system' ? null : v); applyTheme(v); }));
  motionBtns.forEach(b => b.addEventListener('click', () => { const v = b.dataset.motionSet; store.set('ardev-motion', v === 'system' ? null : v); applyMotion(v); }));
  mqDark.addEventListener('change', () => ground.rebuild());
  ground.start && ground.start();
  applyTheme(store.get('ardev-theme'));
  applyMotion(store.get('ardev-motion'));
  placeSpine();
  addEventListener('load', placeSpine);
  if ('ResizeObserver' in window) new ResizeObserver(() => placeSpine()).observe(main);
  root.dataset.js = '';
})();
