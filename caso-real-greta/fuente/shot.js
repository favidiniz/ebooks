// Uso: node shot.js 01.html salida.png [t]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [, , html, out, t] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(__dirname, html));
  await p.evaluate(() => document.fonts.ready);
  if (t !== undefined) await p.evaluate(x => window.seek && window.seek(+x), t);
  await p.waitForTimeout(150);
  await p.screenshot({ path: out });
  await b.close();
})();
