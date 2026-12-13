// html -> PDF (A4 portrait, no margins). Warns when a page's content overflows its body.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [inp, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const pg = await b.newPage();
  await pg.goto('file://' + path.resolve(inp), { waitUntil: 'load' });
  await pg.evaluate(() => document.fonts.ready);
  const bad = await pg.evaluate(() => [...document.querySelectorAll('.pg')].map((p, i) => {
    const bd = p.querySelector('.bd'); return bd.scrollHeight - bd.clientHeight > 1 ? `page ${i + 1} (${bd.dataset.title}) overflows by ${bd.scrollHeight - bd.clientHeight}px` : null; }).filter(Boolean));
  bad.forEach(m => console.log('OVERFLOW', m));
  await pg.pdf({ path: out, format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 }, preferCSSPageSize: true });
  await b.close();
  if (bad.length && process.env.STRICT) process.exit(2);
})();
