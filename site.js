/* MAVERIX site: shared motion for inner pages. Every effect has a finished state for reduced motion. */
{
const rm = matchMedia('(prefers-reduced-motion: reduce)');
const K = 0.49; // the wordmark's diagonal stroke slope (horizontal per vertical)
const cl = (x) => Math.min(1, Math.max(0, x));
const eIO = (x) => (x = cl(x), x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const header = $('#top');

const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: 0.15, rootMargin: '0px 0px -6% 0px' });
$$('.rv,[data-io]').forEach((el) => io.observe(el));

function offs(el, sec) { let x = 0, y = 0, n = el; while (n && n !== sec) { x += n.offsetLeft; y += n.offsetTop; n = n.offsetParent; } return { x, y, w: el.offsetWidth, h: el.offsetHeight }; }
const P = (p) => p[0].toFixed(1) + ',' + p[1].toFixed(1);
const draw = (svg, p) => $$('path', svg).forEach((path) => { path.style.strokeDashoffset = String(1 - p); });

function inkOf(w, sec) { const o = offs(w, sec), er = w.getBoundingClientRect(), rg = document.createRange(); rg.selectNodeContents(w); const rr = rg.getBoundingClientRect(); const l = o.x + (rr.left - er.left); return { l, r: l + rr.width, y: o.y + o.h * .52 }; }
function betweenWords(words, sec, gap) {
  // a line that travels between the lever words, from the edge of one to the facing edge of the next, never through the letters
  const k = words.map((w) => inkOf(w, sec)), pts = [];
  for (let i = 0; i < k.length - 1; i++) {
    const a = k[i], b = k[i + 1], right = (b.l + b.r) / 2 > (a.l + a.r) / 2;
    const p0 = [right ? a.r + gap : a.l - gap, a.y], p1 = [right ? b.l - gap : b.r + gap, b.y];
    if (!pts.length) pts.push(p0); pts.push(p1);
  }
  return 'M' + pts.map(P).join(' L');
}

/* connector geometry */
const conns = $$('svg.conn[data-geo]');
/* audience word: fit it to the content width and give the section copy room above it */
function fitBig() {
  $$('.bigword').forEach((el) => {
    const hero = el.parentElement, cs = getComputedStyle(hero), w = hero.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    el.style.fontSize = '100px'; const rg = document.createRange(); rg.selectNodeContents(el); const nat = rg.getBoundingClientRect().width;
    const fs = 100 * w / nat; el.style.fontSize = fs.toFixed(2) + 'px';
    hero.style.setProperty('--floor', Math.round(fs * .66 + (innerWidth > 820 ? 72 : 48)) + 'px');
  });
}
/* pinned scenes: if the content no longer fits the screen (big text settings, short landscape phones), let it scroll normally */
function checkPins() {
  $$('#idea, #together').forEach((sec) => {
    sec.classList.remove('unpinned');
    const pin = $('.pin', sec), inner = $('.inner', pin) || pin.firstElementChild;
    if (inner && inner.scrollHeight > pin.clientHeight - 24) sec.classList.add('unpinned');
  });
}
function layout() {
  checkPins();
  fitBig();
  conns.forEach((s) => {
    const sec = s.parentElement, W = sec.clientWidth, H = sec.clientHeight, ps = $$('path', s), g = s.dataset.geo;
    s.setAttribute('viewBox', `0 0 ${W} ${H}`);
    if (g === 'diag') { const cx = W * (+s.dataset.x || .86); ps[0].setAttribute('d', `M${cx - K * H / 2},0 L${cx + K * H / 2},${H}`); }
    if (g === 'thru') {
      ps[1].setAttribute('d', betweenWords($$(s.dataset.sel, sec), sec, Math.max(20, W * .018)));
      ps[0].setAttribute('d', 'M0,0');
    }
    if (g === 'converge') {
      // lines rise from the lower sides and meet behind the button, clear of every line of text
      const b = offs($(s.dataset.target, sec), sec), px = b.x + b.w / 2, py = b.y + b.h / 2;
      const W2 = W, H2 = H, yMax = H2 - 8;
      const ray = (side, sl) => { const ex = side < 0 ? 0 : W2, dx = Math.abs(px - ex); let ey = py + dx * sl, x0 = ex; if (ey > yMax) { x0 = px + side * (yMax - py) / sl; ey = yMax; } return `M${x0.toFixed(1)},${ey.toFixed(1)} L${px.toFixed(1)},${py.toFixed(1)}`; };
      // one pair of rays, faint at the edges and strongest at the button
      [[-1, 0], [1, 1]].forEach(([side, i]) => {
        const d = ray(side, .3), m = d.match(/M([\d.-]+),([\d.-]+) L([\d.-]+),([\d.-]+)/);
        ps[i].setAttribute('d', d);
        const ns = 'http://www.w3.org/2000/svg', id = 'fade' + Math.random().toString(36).slice(2, 8);
        let defs = s.querySelector('defs'); if (!defs) { defs = document.createElementNS(ns, 'defs'); s.prepend(defs); }
        const old = ps[i].dataset.grad && s.querySelector('#' + ps[i].dataset.grad); if (old) old.remove();
        const g = document.createElementNS(ns, 'linearGradient'); g.id = id; g.setAttribute('gradientUnits', 'userSpaceOnUse');
        g.setAttribute('x1', m[1]); g.setAttribute('y1', m[2]); g.setAttribute('x2', m[3]); g.setAttribute('y2', m[4]);
        g.innerHTML = '<stop offset="0" stop-color="#A8333B" stop-opacity="0"/><stop offset=".55" stop-color="#A8333B" stop-opacity=".55"/><stop offset="1" stop-color="#A8333B" stop-opacity="1"/>';
        defs.appendChild(g); ps[i].dataset.grad = id; ps[i].style.stroke = `url(#${id})`;
      });
      ps[2].setAttribute('d', 'M0,0'); ps[3].setAttribute('d', 'M0,0');
    }
    if (g === 'meet') { // page hero: three lines arrive from different edges and meet at one point
      const mx = W * (W > 820 ? .74 : .7), my = H * (W > 820 ? .34 : .26);
      ps[0].setAttribute('d', `M${mx - K * my},0 L${mx},${my}`);
      ps[1].setAttribute('d', `M${W},${my - (W - mx) * .38} L${mx},${my}`);
      ps[2].setAttribute('d', `M${mx - K * (H - my) * 1.6},${H} L${mx},${my}`);
    }
  });
  if (together) layoutTogether();
}
// hero lines draw once on load
$$('svg.conn[data-draw=load]').forEach((s) => { $$('path', s).forEach((p, i) => { p.style.strokeDashoffset = '1'; p.style.transition = `stroke-dashoffset ${rm.matches ? 0 : 2.2}s cubic-bezier(.2,.7,.2,1) ${rm.matches ? 0 : .35 + i * .28}s`; }); });

/* "How it comes together": three lines converge into one */
const together = $('#together');
let tg = null;
function layoutTogether() {
  const svg = $('svg', together), W = together.clientWidth, H = $('.pin', together).clientHeight, wide = W > 820;
  svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
  const ls = $$('path[data-l]', svg), merged = $('path[data-m]', svg), tx = $$('text', svg);
  if (wide) {
    const x0 = W * .5, mx = W * .82, my = H * .5, ys = [H * .26, H * .5, H * .74];
    ls.forEach((p, i) => p.setAttribute('d', `M${x0},${ys[i]} C${x0 + (mx - x0) * .55},${ys[i]} ${x0 + (mx - x0) * .6},${my} ${mx},${my}`));
    merged.setAttribute('d', `M${mx},${my} L${W},${my}`);
    tx.forEach((t, i) => { t.setAttribute('x', x0); t.setAttribute('y', ys[i] - 12); });
  } else {
    // phones: each line starts just after its label and all three meet at one point on the right
    const pad = (parseFloat(getComputedStyle($('.pin', together)).paddingLeft) || 0) + (parseFloat(getComputedStyle($('.inner', together)).paddingLeft) || 0) || 20;
    const ys = [H * .12, H * .2, H * .28], my = ys[1], mx = W - pad - 36;
    tx.forEach((t, i) => { t.setAttribute('x', pad); t.setAttribute('y', ys[i] + 4); });
    ls.forEach((p, i) => { const sx = pad + tx[i].getComputedTextLength() + 14;
      p.setAttribute('d', `M${sx},${ys[i]} C${sx + (mx - sx) * .5},${ys[i]} ${sx + (mx - sx) * .55},${my} ${mx},${my}`); });
    merged.setAttribute('d', `M${mx},${my} L${W},${my}`);
  }
  tg = { ls, merged, tx };
}

/* pinned "The idea": the "more" lines fade and drift apart, then the answer lands */
const idea = $('#idea');
const FADE = [.5, .3, .18, .08];
const ideaEls = idea ? { noise: $$('[data-n]', idea), rule: $('.rule', idea), resolve: $('.resolve', idea) } : null;
const tgEls = together ? { st: $$('.st', together), fin: $('.final', together) } : null;
const split = $('#split'), seam = split && $('.seam', split);
let splitBox = null;
const connInfo = conns.filter((s) => s.dataset.draw !== 'load').map((s) => ({ s, sec: s.parentElement, items: s.dataset.geo === 'thru' ? $$(s.dataset.sel, s.parentElement) : null, last: -1 }));

/* only sections on or near the screen do any work while scrolling */
const live = new Set();
const vio = new IntersectionObserver((es) => { es.forEach((e) => { e.isIntersecting ? live.add(e.target) : live.delete(e.target); }); requestAnimationFrame(update); }, { rootMargin: '25% 0px' });
connInfo.forEach((c) => vio.observe(c.sec)); [idea, together, split].forEach((el) => el && vio.observe(el));

const set = (el, prop, v) => { if (el.style[prop] !== v) el.style[prop] = v; };
let wasScrolled = null;
function update() {
  const vh = innerHeight, still = rm.matches, y = scrollY;
  // read phase: every measurement first, no style writes in between
  const cr = connInfo.filter((c) => live.has(c.sec)).map((c) => c.items
    ? { c, a: c.items[0].getBoundingClientRect(), b: c.items[c.items.length - 1].getBoundingClientRect() }
    : { c, r: c.sec.getBoundingClientRect() });
  const ir = idea && live.has(idea) ? idea.getBoundingClientRect() : null;
  const tr = together && tg && live.has(together) ? together.getBoundingClientRect() : null;
  const sr = split && live.has(split) ? split.getBoundingClientRect() : null;
  // write phase
  const sc = y > 40; if (sc !== wasScrolled) { header.classList.toggle('scrolled', sc); wasScrolled = sc; }
  cr.forEach(({ c, a, b, r }) => {
    let p = still ? 1 : a ? cl((vh * .72 - a.top) / (b.bottom - a.top)) : eIO((vh * .95 - r.top) / (r.height * .8));
    p = Math.round(p * 500) / 500; if (p !== c.last) { c.last = p; draw(c.s, p); }
  });
  if (ir) {
    const p = still || idea.classList.contains('unpinned') ? 1 : cl(-ir.top / (ir.height - vh));
    ideaEls.noise.forEach((el, i) => { const d = cl((p - .06 - i * .1) / .28); set(el, 'opacity', (1 - d * (1 - FADE[i])).toFixed(3)); set(el, 'transform', d > .001 ? `translate3d(${(d * (i + 1) * 10).toFixed(1)}px,0,0)` : 'none'); });
    set(ideaEls.rule, 'transform', `scaleX(${eIO((p - .55) / .12).toFixed(3)})`);
    const o = eIO((p - .62) / .14); set(ideaEls.resolve, 'opacity', o.toFixed(3)); set(ideaEls.resolve, 'transform', `translate3d(0,${((1 - o) * 24).toFixed(1)}px,0)`);
  }
  if (tr) {
    const p = still || together.classList.contains('unpinned') ? 1 : cl(-tr.top / (tr.height - vh));
    const lag = innerWidth > 820 ? .08 : 0;
    tg.ls.forEach((l, i) => set(l, 'strokeDashoffset', (1 - eIO((p - i * lag) / .45)).toFixed(3)));
    tg.tx.forEach((t, i) => set(t, 'opacity', eIO((p - i * lag) / .15).toFixed(3)));
    set(tg.merged, 'strokeDashoffset', (1 - eIO((p - .55) / .2)).toFixed(3));
    tgEls.st.forEach((el, i) => set(el, 'opacity', (.12 + .88 * eIO((p - .08 - i * .14) / .12)).toFixed(3)));
    const f = eIO((p - .72) / .12); set(tgEls.fin, 'opacity', f.toFixed(3)); set(tgEls.fin, 'transform', `translate3d(0,${((1 - f) * 18).toFixed(1)}px,0)`);
  }
  if (sr && splitBox) {
    const p = still ? 1 : eIO((vh - sr.top) / (vh * .85)), { W, H, yb, wide } = splitBox;
    if (wide) { const off = (K * H / 2 * p).toFixed(1); set(seam, 'clipPath', `polygon(${W / 2 - off}px 0, 100% 0, 100% 100%, ${W / 2 + +off}px 100%)`); }
    else { const s2 = W * .26 * p; set(seam, 'clipPath', `polygon(0 ${(yb + s2 / 2).toFixed(1)}px, 100% ${(yb - s2 / 2).toFixed(1)}px, 100% 100%, 0 100%)`); }
  }
}
function measureSplit() { if (split) splitBox = { W: split.clientWidth, H: split.clientHeight, yb: $('.panel.r', split).offsetTop, wide: innerWidth > 820 }; }
let ticking = false;
addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(() => { ticking = false; update(); }); } }, { passive: true });
let rzt; addEventListener('resize', () => { clearTimeout(rzt); rzt = setTimeout(() => { layout(); measureSplit(); update(); }, 80); });
if (rm.addEventListener) rm.addEventListener('change', update);
function boot() { layout(); measureSplit(); update(); requestAnimationFrame(() => $$('svg.conn[data-draw=load] path').forEach((p) => { p.style.strokeDashoffset = '0'; })); }
boot();
if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { layout(); measureSplit(); update(); });
addEventListener('load', () => { layout(); measureSplit(); update(); });
window.MVXsite = { update };
}

/* mobile and tablet menu */
(() => {
  const btn = document.querySelector('.menuBtn'), menu = document.getElementById('mnav');
  if (!btn || !menu) return;
  const behind = () => document.querySelectorAll('main, footer, .skip');
  const set = (open) => { btn.setAttribute('aria-expanded', String(open)); btn.querySelector('.sr').textContent = open ? 'Close menu' : 'Menu'; menu.hidden = !open; document.documentElement.classList.toggle('menuOpen', open); behind().forEach((el) => { el.inert = open; }); if (open) menu.querySelector('a').focus(); };
  btn.addEventListener('click', () => set(btn.getAttribute('aria-expanded') !== 'true'));
  menu.addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && !menu.hidden) { set(false); btn.focus(); } });
  matchMedia('(min-width: 981px)').addEventListener('change', (m) => { if (m.matches) set(false); });
})();

/* keep the last two words of every paragraph and heading together, in every browser */
(() => {
  const sel = 'p, li, h1, h2, h3, dd, blockquote, figcaption';
  document.querySelectorAll(sel).forEach((el) => {
    if (el.closest('nav, .btn, .chips, header')) return;
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let last = null;
    while (w.nextNode()) if (w.currentNode.textContent.trim()) last = w.currentNode;
    if (!last) return;
    const t = last.textContent, m = t.match(/^(.*\S)\s+(\S+\s*)$/s);
    if (!m || el.textContent.trim().split(/\s+/).length < 4) return;
    last.textContent = m[1] + '\u00A0' + m[2];
    // never let the joined words run past the edge: undo if anything now overflows
    const box = last.parentElement.closest('.mask') || el;
    if (box.scrollWidth > box.clientWidth + 1) last.textContent = t;
  });
})();
