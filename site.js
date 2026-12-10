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

/* connector geometry */
const conns = $$('svg.conn[data-geo]');
function layout() {
  conns.forEach((s) => {
    const sec = s.parentElement, W = sec.clientWidth, H = sec.clientHeight, ps = $$('path', s), g = s.dataset.geo;
    s.setAttribute('viewBox', `0 0 ${W} ${H}`);
    if (g === 'diag') { const cx = W * (+s.dataset.x || .86); ps[0].setAttribute('d', `M${cx - K * H / 2},0 L${cx + K * H / 2},${H}`); }
    if (g === 'thru') {
      const pts = $$(s.dataset.sel, sec).map((w) => { const r = offs(w, sec); return [r.x + r.w / 2, r.y + r.h * .55]; });
      const ext = (p, o, k) => [p[0] + (p[0] - o[0]) * k, p[1] + (p[1] - o[1]) * k];
      ps[1].setAttribute('d', 'M' + pts.map(P).join(' L'));
      ps[0].setAttribute('d', `M${P(ext(pts[0], pts[1], .7))} L${P(pts[0])} M${P(pts[pts.length - 1])} L${P(ext(pts[pts.length - 1], pts[pts.length - 2], .7))}`);
    }
    if (g === 'converge') {
      const b = offs($(s.dataset.target, sec), sec), px = b.x + b.w / 2, py = b.y + b.h / 2, sx = K * py;
      ps[0].setAttribute('d', `M${px - sx},0 L${px},${py}`); ps[1].setAttribute('d', `M${px + sx},0 L${px},${py}`);
      ps[2].setAttribute('d', `M${px - sx * 2.2},0 L${px - sx * .25},${py * .88}`); ps[3].setAttribute('d', `M${px + sx * 2.2},0 L${px + sx * .25},${py * .88}`);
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
  const svg = $('svg', together), W = together.clientWidth, H = innerHeight, wide = W > 820;
  svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
  const x0 = wide ? W * .5 : 0, mx = wide ? W * .82 : W * .78, my = wide ? H * .5 : H * .2;
  const ys = wide ? [H * .26, H * .5, H * .74] : [H * .1, H * .2, H * .3];
  const ls = $$('path[data-l]', svg), merged = $('path[data-m]', svg), tx = $$('text', svg);
  ls.forEach((p, i) => p.setAttribute('d', `M${x0},${ys[i]} C${x0 + (mx - x0) * .55},${ys[i]} ${x0 + (mx - x0) * .6},${my} ${mx},${my}`));
  merged.setAttribute('d', `M${mx},${my} L${W},${my}`);
  tx.forEach((t, i) => { t.setAttribute('x', x0 + (wide ? 0 : 20)); t.setAttribute('y', ys[i] - 12); });
  tg = { ls, merged, tx };
}

/* pinned "The idea" */
const idea = $('#idea');
const BLUR = [3, 7, 13, 22], FADE = [.62, .4, .24, .12];

function update() {
  const vh = innerHeight, still = rm.matches;
  header.classList.toggle('scrolled', scrollY > 40);
  conns.forEach((s) => {
    if (s.dataset.draw === 'load') return;
    const r = s.parentElement.getBoundingClientRect();
    let p;
    if (s.dataset.geo === 'thru') { const items = $$(s.dataset.sel, s.parentElement); const a = items[0].getBoundingClientRect(), b = items[items.length - 1].getBoundingClientRect(); p = cl((vh * .72 - a.top) / (b.bottom - a.top)); }
    else p = eIO((vh * .95 - r.top) / (r.height * .8));
    draw(s, still ? 1 : p);
  });
  if (idea) {
    const r = idea.getBoundingClientRect(), p = still ? 1 : cl(-r.top / (r.height - vh)), small = innerWidth < 820 ? .5 : 1;
    $$('[data-n]', idea).forEach((el, i) => { const d = cl((p - .06 - i * .1) / .28); el.style.filter = d > .001 ? `blur(${(BLUR[i] * small * d).toFixed(2)}px)` : 'none'; el.style.opacity = (1 - d * (1 - FADE[i])).toFixed(3); });
    $('.rule', idea).style.transform = `scaleX(${eIO((p - .55) / .12)})`;
    const o = eIO((p - .62) / .14), rs = $('.resolve', idea); rs.style.opacity = o.toFixed(3); rs.style.transform = `translateY(${(1 - o) * 24}px)`;
  }
  if (together && tg) {
    const r = together.getBoundingClientRect(), p = still ? 1 : cl(-r.top / (r.height - vh));
    tg.ls.forEach((l, i) => { l.style.strokeDashoffset = String(1 - eIO((p - i * .08) / .45)); });
    tg.tx.forEach((t, i) => { t.style.opacity = String(eIO((p - i * .08) / .15)); });
    tg.merged.style.strokeDashoffset = String(1 - eIO((p - .55) / .2));
    $$('.st', together).forEach((el, i) => { const o = eIO((p - .08 - i * .14) / .12); el.style.opacity = (.12 + .88 * o).toFixed(3); });
    const f = eIO((p - .72) / .12), fin = $('.final', together); fin.style.opacity = f.toFixed(3); fin.style.transform = `translateY(${(1 - f) * 18}px)`;
  }
  const split = $('#split');
  if (split) {
    const r = split.getBoundingClientRect(), p = still ? 1 : eIO((vh - r.top) / (vh * .85)), W = split.clientWidth, H = split.clientHeight, seam = $('.seam', split);
    if (innerWidth > 820) { const off = K * H / 2 * p; seam.style.clipPath = `polygon(${W / 2 - off}px 0, 100% 0, 100% 100%, ${W / 2 + off}px 100%)`; }
    else { const yb = $('.panel.r', split).offsetTop, s = W * .26 * p; seam.style.clipPath = `polygon(0 ${yb + s / 2}px, 100% ${yb - s / 2}px, 100% 100%, 0 100%)`; }
  }
}
let ticking = false;
addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(() => { ticking = false; update(); }); } }, { passive: true });
let rzt; addEventListener('resize', () => { clearTimeout(rzt); rzt = setTimeout(() => { layout(); update(); }, 80); });
if (rm.addEventListener) rm.addEventListener('change', update);
function boot() { layout(); update(); requestAnimationFrame(() => $$('svg.conn[data-draw=load] path').forEach((p) => { p.style.strokeDashoffset = '0'; })); }
boot();
if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { layout(); update(); });
addEventListener('load', () => { layout(); update(); });
window.MVXsite = { update };
}

/* mobile and tablet menu */
(() => {
  const btn = document.querySelector('.menuBtn'), menu = document.getElementById('mnav');
  if (!btn || !menu) return;
  const set = (open) => { btn.setAttribute('aria-expanded', String(open)); btn.querySelector('.sr').textContent = open ? 'Close menu' : 'Menu'; menu.hidden = !open; document.documentElement.classList.toggle('menuOpen', open); if (open) menu.querySelector('a').focus(); };
  btn.addEventListener('click', () => set(btn.getAttribute('aria-expanded') !== 'true'));
  menu.addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && !menu.hidden) { set(false); btn.focus(); } });
  matchMedia('(min-width: 981px)').addEventListener('change', (m) => { if (m.matches) set(false); });
})();
