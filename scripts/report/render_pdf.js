// html -> PDF (A4 portrait, no margins).
// Before printing, a page whose content runs into its "Read more" line (or past the bottom of its body) is scaled
// down a little, at most to 86%, so text never prints on top of the guide link. Pages that still do not fit are
// reported as OVERFLOW (and fail the run when STRICT is set).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [inp, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const pg = await b.newPage();
  await pg.goto('file://' + path.resolve(inp), { waitUntil: 'load' });
  await pg.evaluate(() => document.fonts.ready);
  const res = await pg.evaluate(() => {
    const MIN = 0.86, STEP = 0.02, GAP = 3;
    const fitted = [], bad = [];
    [...document.querySelectorAll('.pg')].forEach((p, i) => {
      const bd = p.querySelector('.bd'); if (!bd) return;
      const more = bd.querySelector(':scope > .more');
      const kids = [...bd.children].filter(c => c !== more);
      const measure = () => {
        const r = bd.getBoundingClientRect();
        const limit = more ? more.getBoundingClientRect().top - r.top - GAP
                           : r.height - parseFloat(getComputedStyle(bd).paddingBottom || '0');
        const bottom = Math.max(0, ...kids.map(c => c.getBoundingClientRect().bottom - r.top));
        return { over: Math.ceil(bottom - limit), scroll: bd.scrollHeight - bd.clientHeight };
      };
      let m = measure(), z = 1;
      while ((m.over > 0 || m.scroll > 1) && z - STEP >= MIN - 1e-9) {
        z = Math.round((z - STEP) * 100) / 100;
        kids.forEach(c => { c.style.zoom = String(z); });
        m = measure();
      }
      const title = bd.dataset.title || '';
      if (z < 1) fitted.push(`page ${i + 1} (${title}) scaled to ${Math.round(z * 100)}%`);
      if (m.over > 0 || m.scroll > 1) bad.push(`page ${i + 1} (${title}) overflows by ${Math.max(m.over, m.scroll)}px even at ${Math.round(z * 100)}%`);
    });
    return { fitted, bad };
  });
  res.fitted.forEach(m => console.log('FIT', m));
  res.bad.forEach(m => console.log('OVERFLOW', m));
  await pg.pdf({ path: out, format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 }, preferCSSPageSize: true });
  await b.close();
  if (res.bad.length && process.env.STRICT) process.exit(2);
})();
