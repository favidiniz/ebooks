// Uso: node frames.js 01 [fps]  → captura los cuadros de 01.html en frames/01/
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const id = process.argv[2], fps = +(process.argv[3] || 30);
  const out = path.join(__dirname, 'frames', id);
  fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, id + '.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))));
  if (await p.evaluate(() => window.prepare ? 1 : 0)) await p.evaluate(() => window.prepare());
  const dur = await p.evaluate(() => window.DUR);
  const n = Math.round(dur * fps);
  for (let i = 0; i < n; i++) {
    await p.evaluate(t => window.seek(t), i / fps);
    await p.screenshot({ path: path.join(out, String(i).padStart(4, '0') + '.png') });
  }
  await b.close();
  console.log(id, n, 'cuadros');
})();
