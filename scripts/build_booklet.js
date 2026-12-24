// Builds public/booklet/fyf-market-booklet.pdf from the live terminal page.
// One topic per A4-landscape page, full bleed, uniform header and footer. Run: node scripts/build_booklet.js [baseUrl]
const { chromium } = require("playwright");
const http = require("http"), fs = require("fs"), path = require("path");

const ROOT = path.join(__dirname, "..", "public");
const OUT = path.join(ROOT, "booklet", "fyf-market-booklet.pdf");
const MIME = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".svg": "image/svg+xml", ".png": "image/png", ".woff2": "font/woff2" };

function serve() {
  return new Promise((res) => {
    const s = http.createServer((q, r) => {
      let p = decodeURIComponent(q.url.split("?")[0]); if (p.endsWith("/")) p += "index.html";
      const f = path.join(ROOT, p);
      if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
      r.writeHead(200, { "Content-Type": MIME[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(r);
    }).listen(0, () => res(s));
  });
}

const PAGE_CSS = `
@page { size: 297mm 210mm; margin: 0; }
html, body { margin: 0 !important; padding: 0 !important; background: #fff !important; }
body > *:not(#booklet) { display: none !important; }
#booklet { display: block; }
.pg { position: relative; width: 297mm; height: 210mm; overflow: hidden; page-break-after: always; break-after: page; background: #FAF7F2; display: flex; flex-direction: column; font-family: Inter, system-ui, sans-serif; }
.pg:last-child { page-break-after: auto; break-after: auto; }
.pg-h { flex: 0 0 15mm; background: #122B25; color: #fff; display: flex; align-items: center; justify-content: space-between; padding: 0 12mm; gap: 8mm; font-size: 10.5pt; }
.pg-h b { font-size: 12pt; letter-spacing: .01em; } .pg-h small { color: #9EE6DA; font-size: 8.5pt; display: block; }
.pg-h .t { font-weight: 700; font-size: 12pt; text-align: center; flex: 1; }
.pg-h .d { text-align: right; font-size: 8.5pt; color: #D7E6E1; line-height: 1.35; }
.pg-f { flex: 0 0 11mm; flex-shrink: 0; background: #122B25; color: #D7E6E1; display: flex; align-items: center; justify-content: space-between; padding: 0 12mm; font-size: 7.6pt; gap: 6mm; line-height: 1.25; }
.pg-f .id { display: block; font-size: 12pt; line-height: 1.15; color: #fff; white-space: nowrap; }
.pg-f strong { color: #fff; } .pg-f .n { color: #9EE6DA; font-weight: 700; white-space: nowrap; }
.pg-b { flex: 1; position: relative; overflow: hidden; padding: 6mm 12mm 4mm; box-sizing: border-box; }
.pg-in { transform-origin: 0 0; position: absolute; left: 12mm; top: 6mm; --surface: #FAF7F2; }
.pg-in .tm-panel, .pg-in .fp-card, .pg-in .tm-quote-panel, .pg-in .tm-chart-panel, .pg-in [class*="panel"] { background: #FAF7F2 !important; box-shadow: none !important; }
.pg-in .fp-svg, .pg-in svg { background: transparent !important; }
.pg-in > * { margin: 0 !important; }
.pg-in .tm-card-cue, .pg-in .tm-link-cue, .pg-in button.tm-seg-btn:not(.is-active), .pg-in .tm-scroller-bar, .pg-in .tm-drawer-btn { display: none !important; }
.pg-in .tm-clickable { box-shadow: none !important; }
.pg-in [hidden] { display: none !important; }
.cover { background: linear-gradient(135deg, #122B25 0%, #0F766E 120%); color: #fff; }
.cover .cv { position: absolute; left: 0; right: 0; top: 0; bottom: 11mm; align-items: center; display: grid; grid-template-columns: .75fr 1.6fr; gap: 16mm; padding: 8mm 16mm; gap: 12mm; }
.cover h1 { font-size: 26pt; line-height: 1.08; margin: 0 0 6mm; letter-spacing: -.01em; }
.cover .k { color: #9EE6DA; font-size: 10pt; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; margin-bottom: 5mm; }
.cover p { font-size: 10.5pt; line-height: 1.55; color: #D7E6E1; margin: 0 0 4mm; max-width: 120mm; }
.cover .dt { margin-top: 10mm; font-size: 11pt; } .cover .dt b { color: #fff; }
.cover .tc { display: grid; grid-template-columns: 1fr 1fr; gap: 8mm; } .cover ol { margin: 0; padding: 0; list-style: none; font-size: 8.4pt; }
.cover li { break-inside: avoid; display: flex; gap: 6px; padding: 1mm 0; line-height: 1.25; border-bottom: 1px solid rgba(255,255,255,.16); color: #EAF3F0; }
.cover li i { flex: 1; border-bottom: 1px dotted rgba(255,255,255,.3); margin: 0 4px 5px; } .cover li span:last-child { color: #9EE6DA; font-weight: 700; }
.cover .cvh { font-size: 10pt; color: #9EE6DA; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; margin-bottom: 4mm; }
.cover .pg-f { background: rgba(0,0,0,.28); }
.last .box { max-width: 230mm; margin: 6mm auto 0; font-size: 11.5pt; line-height: 1.65; color: #3D524C; }
.last h2 { font-size: 20pt; color: #122B25; margin: 0 0 6mm; } .last p { margin: 0 0 5mm; }
`;

(async () => {
  const srv = await serve(); const base = process.argv[2] || `http://localhost:${srv.address().port}/`;
  const browser = await chromium.launch(); const page = await browser.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 2 });
  await page.emulateMedia({ media: "screen" });
  page.on("pageerror", (e) => console.log("pageerror:", e.message));
  await page.goto(base + "index.html", { waitUntil: "networkidle" });
  await page.evaluate(() => { document.documentElement.removeAttribute("data-theme"); try { localStorage.removeItem("tm-theme"); } catch (e) {} });
  await page.waitForTimeout(3500);

  const ARN_VALID = JSON.parse(fs.readFileSync(path.join(__dirname, "..", "config", "arn.json"), "utf8")).arn_valid_till_en;
  const info = await page.evaluate(([css, ARN_VALID]) => {
    const $ = (s, r) => (r || document).querySelector(s), txt = (e) => (e ? e.textContent.replace(/\s+/g, " ").trim() : "");
    const asof = (txt($("#metaUpdated")).match(/\d{4}-\d{2}-\d{2}/) || [""])[0];
    const gen = new Date().toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kolkata" });
    const asofNice = asof ? new Date(asof + "T00:00:00").toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric" }) : "";
    document.querySelectorAll("details").forEach((d) => (d.open = true));
    document.querySelectorAll(".tm-drawer, .tm-drawer-backdrop").forEach((e) => e.remove());

    // ---- collect topic units, in page order ----
    const main = $("main.tm-main"); const units = [];
    const visible = (e) => e && !e.hidden && e.getClientRects().length && e.offsetHeight > 20;
    const KEEP = new Set(["NIFTY", "P/E", "P/B", "VIX", "NSE", "SIP", "XIRR", "II", "AMFI", "ARN", "RBI", "SMA", "RSI"]);
    const tc = (t) => ((t.replace(/[^A-Z]/g, "").length > 0.6 * t.replace(/[^A-Za-z]/g, "").length) && /[A-Z]{3}/.test(t)) ? t.toLowerCase().replace(/(^|[\s·(\-–—/])([a-z])/g, (m, a, b) => a + b.toUpperCase()).replace(/\b(nifty|vix|nse|sip|xirr|amfi|arn|rbi|sma|rsi|ii)\b/gi, (m) => m.toUpperCase()).replace(/P\/e/g, "P/E").replace(/P\/b/g, "P/B") : t;
    const title = (e, fb) => { const h = $("h2, h3", e) || $(".tm-panel-kicker, summary", e); const t = (h ? txt(h) : "").replace(/Read insight.*$/, "").replace(/\s*\(.*$/, "").trim(); return tc(t || fb).slice(0, 80); };
    const push = (e, t) => { if (visible(e)) units.push({ el: e, title: t || title(e, "Market data") }); };
    [...main.children].forEach((c) => {
      if (c.matches(".tm-alert, .tm-stale-alert")) return;
      if (c.matches(".tm-hero-deck, .tm-two-col")) { [...c.children].forEach((x) => push(x)); return; }
      if (c.matches(".dp-panel")) {
        const t = txt($("h2", c)) || "Deep read", kick = tc(txt($(".fp-kicker, .tm-panel-kicker", c)));
        const cards = [...c.querySelectorAll(".fp-card")];
        const head = $(".fp-head, header", c);
        if (head && visible(head) && !cards.length) push(c, t);
        cards.forEach((k) => { if (visible(k)) units.push({ el: k, title: txt($("h3", k)) }); });
        return;
      }
      if (c.id === "futuresPanel") {
        if (!visible(c)) return;
        const part = (cls, nodes) => { const d = document.createElement("div"); d.className = cls; nodes.filter(Boolean).forEach((n) => d.appendChild(n)); return d; };
        const g = $("#futGrid", c), cards = g ? [...g.children] : [], K = (id) => $("#" + id, c);
        const shell = (kids) => { const d = document.createElement("section"); d.className = "tm-panel fp-panel"; kids.filter(Boolean).forEach((n) => d.appendChild(n)); return d; };
        const tw = $(".fp-table-wrap", c), notes = $(".fp-notes", c);
        units.push({ el: shell([$(".tm-section-head", c), K("futLead"), K("futKpis"), K("futToolbar"), tw]), title: "Futures term structure" });
        units.push({ el: shell([part(g.className, cards.slice(0, 3))]), title: "Futures · premium, basis and carry (1 of 2)" });
        units.push({ el: shell([part(g.className, cards.slice(3))]), title: "Futures · premium, basis and carry (2 of 2)" });
        units.push({ el: shell([notes, K("futDisclaimer")]), title: "Futures · how to read this panel" });
        return;
      }
      push(c);
    });

    // ---- build pages ----
    const wrap = document.createElement("div"); wrap.id = "booklet";
    const st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
    document.body.appendChild(wrap);
    const mk = (cls, t) => {
      const pg = document.createElement("section"); pg.className = "pg " + (cls || "");
      pg.innerHTML = `<div class="pg-h"><div><b>Markets</b><small>By Fund Your Freedom</small></div><div class="t">${t || ""}</div><div class="d">NIFTY 50 · data as of ${asofNice}<br>Generated ${gen}</div></div><div class="pg-b"></div>` +
        `<div class="pg-f"><span><span class="id">Akhilesh Gururani · AMFI-registered Mutual Fund Distributor · ARN-76668 · EUIN E-136766</span><strong>Mutual Fund investments are subject to market risks, read all scheme related documents carefully.</strong> · Education, not advice</span><span class="n"></span></div>`;
      return pg;
    };
    const pages = [], toc = [];
    units.forEach((u) => {
      const pg = mk("", u.title.replace(/</g, "&lt;")); const body = $(".pg-b", pg); const inn = document.createElement("div"); inn.className = "pg-in"; inn.appendChild(u.el); body.appendChild(inn);
      wrap.appendChild(pg); pages.push({ pg, inn, body, title: u.title });
    });
    pages.forEach((p) => {                      // fit each topic: lay out, measure the real content box, scale uniformly, centre
      const AW = p.body.clientWidth - 2 * 45.35, H = p.body.clientHeight - 14; let best = null;
      const clipped = () => [...p.inn.querySelectorAll("*")].some((e) => { const o = getComputedStyle(e).overflowX; return (o === "auto" || o === "scroll" || o === "hidden") && e.scrollWidth > e.clientWidth + 2; });
      [1320, 1200, 1100, 1040, 940, 860, 780, 700, 620, 560, 500, 440].forEach((Wl) => {
        p.inn.style.transform = "none"; p.inn.style.width = Wl + "px";
        const r = p.inn.firstElementChild.getBoundingClientRect(), h = p.inn.scrollHeight, cw = Math.min(r.width, Wl);
        if (clipped() || p.inn.scrollWidth > Wl + 2 || cw < 200) return;
        const sc = Math.min(AW / cw, H / h, 1.9); if (!best || sc > best.sc + 0.005) best = { Wl, h, cw, sc };
      });
      if (!best) { p.inn.style.width = "1320px"; const h = p.inn.scrollHeight; best = { Wl: 1320, h, cw: 1320, sc: Math.min(AW / 1320, H / h) }; }
      if (best.sc < 1.0) {                      // tall, narrow topics: try two columns (chart beside table) and keep it if it fills the page better
        const card = p.inn.firstElementChild; let alt = null;
        card.style.columnCount = 2; card.style.columnGap = "36px"; card.style.columnFill = "balance";
        [...card.children].forEach((c) => { c.style.breakInside = "avoid"; });
        [1320, 1200, 1100, 1040, 940, 860, 780].forEach((Wl) => {
          p.inn.style.transform = "none"; p.inn.style.width = Wl + "px"; const h = p.inn.scrollHeight, cw = Math.min(card.getBoundingClientRect().width, Wl);
          if (clipped() || p.inn.scrollWidth > Wl + 2 || card.scrollWidth > card.clientWidth + 2) return;
          const sc = Math.min(AW / cw, H / h, 1.9); if (!alt || sc > alt.sc + 0.005) alt = { Wl, h, cw, sc };
        });
        if (alt && alt.sc > best.sc * 1.15) { best = alt; } else { card.style.columnCount = ""; [...card.children].forEach((c) => { c.style.breakInside = ""; }); }
      }
      p.inn.style.width = best.Wl + "px"; p.inn.style.transform = `scale(${best.sc})`; p.s = best.sc;
      const left = (p.body.clientWidth - best.cw * best.sc) / 2, top = 22.7 + Math.max(0, (H - best.h * best.sc) / 2);
      p.inn.style.left = left + "px"; p.inn.style.top = top + "px";
    });
    // ---- cover and closing page ----
    const cover = mk("cover", "");
    $(".pg-h", cover).style.visibility = "hidden";
    cover.insertBefore(Object.assign(document.createElement("div"), { className: "cv" }), $(".pg-f", cover));
    pages.forEach((p, i) => { p.pg.querySelector(".n").textContent = `Page ${i + 2}`; });
    const last = mk("last", "Disclosures"); $(".pg-b", last).innerHTML = `<div class="box"><h2>Important information</h2>
      <p><strong>Mutual Fund investments are subject to market risks, read all scheme related documents carefully.</strong></p>
      <p>Akhilesh Gururani is an AMFI-registered Mutual Fund Distributor, ARN-76668 (valid till ${ARN_VALID}), EUIN E-136766. This booklet is strictly for investor education and historical perspective: it describes past data, is not investment advice and is not a recommendation of any scheme or security. Past performance may or may not be sustained in the future.</p>
      <p>Every figure is a descriptive statistic of past data with its sample size. Nothing here is a forecast. Sources are named on the live terminal at markets.fundyourfreedom.in; the methodology page explains each measure.</p>
      <p>Disclosures and disclaimer: fundyourfreedom.in/legal · Verify the ARN at amfiindia.com/locate-distributor · SEBI SCORES: scores.sebi.gov.in</p></div>`;
    wrap.insertBefore(cover, wrap.firstChild); wrap.appendChild(last);
    const total = pages.length + 2;
    wrap.querySelectorAll(".pg").forEach((pg, i) => { const n = $(".n", pg); if (n) n.textContent = `Page ${i + 1} of ${total}`; });
    $(".cv", cover).innerHTML = `<div><div class="k">Fund Your Freedom · Markets</div><h1>NIFTY 50<br>Market State Booklet</h1>
      <p>One topic to a page: price, valuation, sectors, volatility, linked markets, futures and the calendar record, drawn from the live terminal.</p>
      <p>Descriptive statistics of past data. Education, not advice.</p>
      <div class="dt">Data as of <b>${asofNice}</b><br>Generated <b>${gen}</b></div></div>
      <div><div class="cvh">Contents</div><div class="tc">${[pages.slice(0, Math.ceil(pages.length / 2)), pages.slice(Math.ceil(pages.length / 2))].map((grp, g) => `<ol>${grp.map((p, i) => `<li><span>${p.title.replace(/</g, "&lt;")}</span><i></i><span>${i + 2 + g * Math.ceil(pages.length / 2)}</span></li>`).join("")}</ol>`).join("")}</div></div>`;
    return { pages: pages.length, scales: pages.map((p) => [p.title, +p.s.toFixed(2)]) };
  }, [PAGE_CSS, ARN_VALID]);

  console.log("topics:", info.pages); info.scales.forEach((x) => console.log(" ", x[1], x[0]));
  fs.mkdirSync(path.dirname(OUT), { recursive: true });
  await page.emulateMedia({ media: "print" });
  await page.pdf({ path: OUT, width: "297mm", height: "210mm", printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 }, preferCSSPageSize: true });
  console.log("wrote", OUT, (fs.statSync(OUT).size / 1024).toFixed(0) + " KB");
  await browser.close(); srv.close();
})();
