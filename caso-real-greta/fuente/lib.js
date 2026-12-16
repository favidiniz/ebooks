// Motor GRETA: línea de tiempo determinista. Cada lámina define window.DUR y window.scene(t).
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, k) => a + (b - a) * k;
const prog = (t, a, b) => clamp((t - a) / (b - a));
const E = {
  lin: k => k,
  out3: k => 1 - Math.pow(1 - k, 3),
  out5: k => 1 - Math.pow(1 - k, 5),
  in3: k => k * k * k,
  io: k => (k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2),
  sine: k => -(Math.cos(Math.PI * k) - 1) / 2,
  back: k => { const c = 1.70158, d = c + 1; return 1 + d * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); },
  backS: k => { const c = 2.6, d = c + 1; return 1 + d * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); },
  elastic: k => k === 0 || k === 1 ? k : Math.pow(2, -10 * k) * Math.sin((k * 10 - .75) * (2 * Math.PI) / 3) + 1,
};
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
function css(el, o) { if (typeof el === 'string') el = $(el); if (!el) return; for (const k in o) el.style[k] = o[k]; }
// pseudo-aleatorio determinista
function rnd(i) { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

// Firma Tryangle: logo, numeración, pie con barra de progreso
function firma(n, total, dark) {
  const st = $('#stage');
  const logo = dark ? 'tryangle_negativo_transparente.svg' : 'tryangle_principal_color.svg';
  st.insertAdjacentHTML('beforeend',
    `<img class="ty-logo" src="assets/${logo}">
     <div class="ty-num" style="color:${dark ? '#fff' : 'var(--marino)'}">${String(n).padStart(2, '0')} / ${total}</div>
     <div class="ty-foot" style="color:${dark ? '#fff' : 'var(--marino)'}"><span>@tryangleagency</span><span class="ty-bar"><i id="tybar"></i></span><span>Caso real · GRETA</span></div>`);
  window.__firma = { n, total };
}
function firmaSeek(t) {
  const f = window.__firma; if (!f) return;
  const k = E.out3(prog(t, (window.FIRMA_IN||0) + .2, (window.FIRMA_IN||0) + 1.6));
  const a = (f.n - 1) / f.total, b = f.n / f.total;
  css('#tybar', { width: (lerp(a, b, k) * 100) + '%' });
  const t0 = window.FIRMA_IN || 0; const op = E.out3(prog(t, t0, t0 + .5));
  $$('.ty-logo,.ty-num,.ty-foot').forEach(e => e.style.opacity = op);
}
window.seek = t => { window.scene(t); firmaSeek(t); };
