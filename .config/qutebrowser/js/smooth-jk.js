// Vimium-style j/k scrolling. config.py inlines this file into the j/k bindings as
// `jseval -q <this file> window.__qbs(±1)` (a second command after jseval would become JS).
// Defines window.__qbs once per page (jseval world). Each call adds
// distance to a pending amount; one requestAnimationFrame loop eases toward it, so taps
// glide and a held key (dwl repeat 25/s) becomes one continuous movement.
if (!window.__qbs) (() => {
  const TAP = 120;      // px for a single press (Vimium C: 100)
  const HOLD = 50;      // px per key repeat while held -> ~1250 px/s at 25 repeats/s
  const TAU = 70;       // ms easing constant; smaller = snappier
  let remaining = 0, last = 0, el = null, raf = 0, prev = 0, carry = 0;

  const scrollable = (e) => {
    if (!e || e === document.body || e === document.documentElement) return false;
    const s = getComputedStyle(e);
    return /(auto|scroll|overlay)/.test(s.overflowY) && e.scrollHeight > e.clientHeight + 1;
  };
  const pickTarget = () => {
    const root = document.scrollingElement || document.documentElement;
    if (root.scrollHeight > root.clientHeight + 1 && getComputedStyle(document.body || root).overflowY !== 'hidden') {
      // the page itself scrolls; still prefer a focused scrollable pane (chat, sidebar)
      for (let e = document.activeElement; e; e = e.parentElement) if (scrollable(e)) return e;
      return root;
    }
    // apps that scroll an inner element: take the one under the screen centre, else the biggest
    for (let e = document.elementFromPoint(innerWidth / 2, innerHeight / 2); e; e = e.parentElement)
      if (scrollable(e)) return e;
    let best = root, area = 0;
    for (const e of document.querySelectorAll('div, main, section, article')) {
      if (!scrollable(e)) continue;
      const r = e.getBoundingClientRect(), a = r.width * r.height;
      if (a > area) { area = a; best = e; }
    }
    return best;
  };

  const step = (t) => {
    const dt = prev ? Math.min(Math.max(t - prev, 0), 50) : 16; prev = t;   // rAF time can precede the call
    let move = remaining * (1 - Math.exp(-dt / TAU));
    if (Math.abs(remaining) < 0.5) move = remaining;
    remaining -= move;
    carry += move;
    const whole = Math.trunc(carry); carry -= whole;
    if (whole) {
      const before = el.scrollTop;
      el.scrollTo({ top: before + whole, behavior: 'instant' });
      if (el.scrollTop === before) remaining = 0;   // hit top/bottom: stop
    }
    raf = remaining ? requestAnimationFrame(step) : 0;
  };

  window.__qbs = (dir) => {
    const now = performance.now();
    const held = now - last < 160;                  // repeats arrive every 40 ms; slack for jitter
    if (!held || !el) { el = pickTarget(); carry = 0; }
    if (Math.sign(remaining) !== dir) remaining = 0; // direction change: no overshoot
    remaining += dir * (held ? HOLD : TAP);
    last = now;
    if (!raf) { prev = 0; raf = requestAnimationFrame(step); }
  };
})();
