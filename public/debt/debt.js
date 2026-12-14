/* Debt lab: how yield and spread moves could affect each SEBI debt category.
 * Plain arithmetic on figures the reader can see and change. Not a forecast and not any scheme's own figures.
 * Model (all approximations, stated on the page):
 *   price effect  = -D x dy + 1/2 x C x dy^2        (D modified duration, C approx D x (D+1), dy as a fraction)
 *   spread effect = -D x share x dspread            (only the corporate share of the portfolio carries the spread)
 *   carry         = (yield + dy + share x dspread) x months / 12    (earned at the new yield, no roll-down)
 */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.DebtLab = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  function convexity(D) { return D * (D + 1); }
  /** dyBp, dsBp in basis points; yieldPct in percent; months holding. Returns fractions (0.01 = 1%). */
  function scenario(o) {
    var D = o.md, d = (o.dyBp || 0) / 10000, ds = (o.dsBp || 0) / 10000, sh = o.share || 0, y = (o.yieldPct || 0) / 100, m = o.months === undefined ? 12 : o.months;
    var rate = -D * d + 0.5 * convexity(D) * d * d;
    var spread = -D * sh * ds;
    var price = rate + spread;
    var newYield = Math.max(0, y + d + sh * ds);
    var carry = newYield * m / 12;
    var net = price + carry;
    var months = price < 0 && newYield > 0 ? (-price) / (newYield / 12) : 0;
    return { rate: rate, spread: spread, price: price, carry: carry, net: net, newYield: newYield, monthsToRecover: months };
  }

  /** price of a bond (face 100, annual coupon c %, yield y %) with n whole years left */
  function bondPrice(c, y, n) {
    var p = 0, r = y / 100;
    for (var k = 1; k <= n; k++) p += c / Math.pow(1 + r, k);
    return p + 100 / Math.pow(1 + r, n);
  }
  /** pull to par: price each year to maturity if the yield stays at y after a shock */
  function pullToPar(c, y, n) { var out = []; for (var t = 0; t <= n; t++) out.push(bondPrice(c, y, n - t)); return out; }
  /** value of 100 invested over t years in a constant-duration fund, with and without a yield shock at the start */
  function fundPaths(yieldPct, md, dyBp, years) {
    var y = yieldPct / 100, d = dyBp / 10000, hit = 1 - md * d + 0.5 * convexity(md) * d * d, base = [], shock = [];
    for (var t = 0; t <= years; t++) { base.push(100 * Math.pow(1 + y, t)); shock.push(100 * hit * Math.pow(1 + y + d, t)); }
    var cross = null; for (var t2 = 0; t2 <= years; t2++) if (shock[t2] >= base[t2] && t2 > 0) { cross = t2; break; }
    return { base: base, shock: shock, cross: cross };
  }
  /** credit event arithmetic */
  function credit(o) {
    var defaultHit = (o.share / 100) * (o.lossPct / 100);
    var downgradeHit = o.md * (o.downShare / 100) * (o.jumpBp / 10000);
    var months = (defaultHit + downgradeHit) > 0 && o.yieldPct > 0 ? (defaultHit + downgradeHit) / (o.yieldPct / 100 / 12) : 0;
    return { defaultHit: defaultHit, downgradeHit: downgradeHit, months: months };
  }

  /* ---------- page ---------- */
  var api = { scenario: scenario, convexity: convexity, bondPrice: bondPrice, pullToPar: pullToPar, fundPaths: fundPaths, credit: credit };
  if (typeof document === "undefined") return api;

  var $ = function (id) { return document.getElementById(id); };
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function pc(x, d) { var v = x * 100; if (Math.abs(v) < 0.05) v = 0; return (v > 0 ? "+" : v < 0 ? "−" : "") + Math.abs(v).toFixed(d === undefined ? 1 : d) + "%"; }
  function sgnBp(n) { return (n > 0 ? "+" : n < 0 ? "−" : "") + Math.abs(n) + " bp"; }
  var DATA = null, S = { dy: 100, ds: 50, months: 12 };

  function rows() {
    var Y = DATA.yields, band = Y.band_bp / 100;
    return DATA.categories.map(function (c) {
      var snap = Y.categories[c.id], mid = (c.md_lo + c.md_hi) / 2;
      var md = snap ? snap[1] : mid;
      return { c: c, md: md, mdFromSnapshot: !!snap, yieldPct: snap ? snap[0] : null, band: band };
    });
  }

  function drawTable() {
    var R = rows(), res = R.map(function (r) { return scenario({ md: r.md, dyBp: S.dy, dsBp: S.ds, share: r.c.corp_share, yieldPct: r.yieldPct === null ? 7.5 : r.yieldPct, months: S.months }); });
    var mx = 0.001; res.forEach(function (x) { mx = Math.max(mx, Math.abs(x.price), Math.abs(x.net)); });
    $("dlRows").innerHTML = R.map(function (r, k) {
      var x = res[k], w = function (v) { return Math.min(50, Math.abs(v) / mx * 50).toFixed(1); };
      var fall = x.price < 0 ? "dn" : "up", netc = x.net < 0 ? "dn" : "up";
      var yTxt = r.yieldPct === null ? "—" : r.yieldPct.toFixed(2) + "%" + '<small>' + (r.yieldPct - r.band).toFixed(2) + "–" + (r.yieldPct + r.band).toFixed(2) + "</small>";
      return '<details class="dl-row"><summary><span class="dl-n"><b>' + esc(r.c.name) + '</b><em>' + esc(r.c.irisk) + ' rate risk · ' + esc(r.c.crisk.split(" (")[0]) + ' credit risk</em></span>' +
        '<span class="dl-y">' + yTxt + '</span><span class="dl-d">' + r.md.toFixed(2) + (r.mdFromSnapshot ? "" : "*") + '</span>' +
        '<span class="dl-bar" role="img" aria-label="' + esc(r.c.name) + ': price effect ' + pc(x.price) + ', after holding ' + pc(x.net) + '"><i class="zero"></i><i class="b ' + fall + '" style="' + (x.price < 0 ? "right:50%;width:" + w(x.price) + "%" : "left:50%;width:" + w(x.price) + "%") + '"></i>' +
        '<i class="m ' + netc + '" style="left:' + (50 + (x.net < 0 ? -1 : 1) * Number(w(x.net))).toFixed(1) + '%"></i></span>' +
        '<span class="dl-v"><b class="' + fall + '">' + pc(x.price) + '</b><small>' + pc(x.net) + ' after ' + S.months + ' mo</small></span></summary>' +
        '<div class="dl-more"><dl><dt>SEBI rule</dt><dd>' + esc(r.c.rule) + '</dd><dt>Typical modified duration</dt><dd>' + esc(r.c.md_text) + '</dd><dt>Common risk class</dt><dd>' + esc(r.c.prc) + '</dd><dt>Common riskometer</dt><dd>' + esc(r.c.riskometer) + '</dd><dt>Road in the book</dt><dd>' + esc(r.c.road) + '</dd></dl>' +
        '<p>' + (x.price < 0 ? "On these levers the price could be about " + pc(-x.price) .replace("+", "") + " lower at the start. Earning " + (x.newYield * 100).toFixed(2) + "% a year, it could take about " + (x.monthsToRecover < 1 ? "under a month" : x.monthsToRecover.toFixed(0) + " months") + " of income to make that up." : "On these levers the price could be about " + pc(x.price) + " higher at the start.") + '</p>' +
        (r.c.id === "gilt_10y" ? '<p class="dl-w">' + esc(DATA.notes.gilt_10y) + "</p>" : "") + "</div></details>";
    }).join("");
  }

  function line(el, series, opt) {
    var W = 520, H = 210, m = { l: 44, r: 12, t: 12, b: 28 }, n = series[0].v.length - 1, all = [];
    series.forEach(function (s) { all = all.concat(s.v); });
    var lo = Math.min.apply(null, all), hi = Math.max.apply(null, all), pad = (hi - lo) * .08 || 1; lo -= pad; hi += pad;
    var X = function (i) { return m.l + i / n * (W - m.l - m.r); }, Yp = function (v) { return H - m.b - (v - lo) / (hi - lo) * (H - m.t - m.b); };
    var g = "";
    for (var k = 0; k <= 4; k++) { var v = lo + (hi - lo) * k / 4; g += '<line x1="' + m.l + '" x2="' + (W - m.r) + '" y1="' + Yp(v) + '" y2="' + Yp(v) + '" class="gl"/><text x="' + (m.l - 6) + '" y="' + (Yp(v) + 4) + '" text-anchor="end" class="ax">' + v.toFixed(opt.dec || 0) + "</text>"; }
    for (var t = 0; t <= n; t += Math.max(1, Math.ceil(n / 8))) g += '<text x="' + X(t) + '" y="' + (H - 8) + '" text-anchor="middle" class="ax">' + t + "</text>";
    var paths = series.map(function (s) { return '<path d="' + s.v.map(function (v, i) { return (i ? "L" : "M") + X(i).toFixed(1) + " " + Yp(v).toFixed(1); }).join("") + '" fill="none" stroke="' + s.color + '" stroke-width="2.5" stroke-linecap="round"' + (s.dash ? ' stroke-dasharray="6 4"' : "") + "/>"; }).join("");
    var mark = opt.mark !== undefined && opt.mark !== null ? '<line x1="' + X(opt.mark) + '" x2="' + X(opt.mark) + '" y1="' + m.t + '" y2="' + (H - m.b) + '" stroke="#475f58" stroke-dasharray="3 3"/><text x="' + X(opt.mark) + '" y="' + (m.t + 10) + '" text-anchor="middle" class="ax b">' + esc(opt.markLabel) + "</text>" : "";
    el.innerHTML = '<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + esc(opt.label) + '">' + g + mark + paths + "</svg>";
  }

  function drawHold() {
    var n = +$("hN").value, dy = +$("hDy").value, c = 7.5, y0 = c;
    $("hNv").textContent = n + (n === 1 ? " year" : " years"); $("hDyv").textContent = sgnBp(dy);
    var before = bondPrice(c, y0, n), after = bondPrice(c, y0 + dy / 100, n), path = pullToPar(c, y0 + dy / 100, n);
    line($("hChartA"), [{ v: path, color: "#d97706" }], { label: "Price of the bond each year until maturity", dec: 0, mark: null });
    $("hTextA").innerHTML = "A bond maturing in " + n + " years, 7.5% coupon. At a yield of 7.5% its price is " + before.toFixed(1) + ". If its yield moves " + sgnBp(dy) + ", the price is about <b>" + after.toFixed(1) + "</b>, and then moves back towards 100 as maturity nears. If the issuer pays as promised, the holder receives 100 at maturity whatever the price in between.";
    var D = 0; // Macaulay-based modified duration of that bond
    var P = bondPrice(c, y0, n), up = bondPrice(c, y0 + .5, n), dn = bondPrice(c, y0 - .5, n); D = (dn - up) / (2 * P * .005);
    var f = fundPaths(y0, D, dy, Math.max(2, Math.ceil(D * 2.2)));
    line($("hChartB"), [{ v: f.base, color: "#0f766e", dash: true }, { v: f.shock, color: "#d97706" }], { label: "Value of 100 invested in a fund of constant duration, with and without the yield move", dec: 0, mark: f.cross, markLabel: f.cross ? "about year " + f.cross : "" });
    $("hTextB").innerHTML = "A fund has no maturity date: it keeps replacing bonds. With a duration of about " + D.toFixed(1) + " years, the same move changes its value by about " + pc(-D * dy / 10000 + 0.5 * convexity(D) * Math.pow(dy / 10000, 2)) + " at the start (orange). Its recovery comes through the higher yield it then earns; on these numbers the two lines meet around " + (f.cross ? "year " + f.cross : "a later year than shown") + ". The dashed line is the same fund if yields had not moved.";
  }

  function drawCredit() {
    var o = { share: +$("cShare").value, lossPct: +$("cLoss").value, md: +$("cMd").value, downShare: +$("cDown").value, jumpBp: +$("cJump").value, yieldPct: +$("cYield").value };
    ["cShare", "cLoss", "cDown"].forEach(function (k) { $(k + "v").textContent = $(k).value + "%"; }); $("cMdv").textContent = (+$("cMd").value).toFixed(1) + " yrs"; $("cJumpv").textContent = sgnBp(+$("cJump").value); $("cYieldv").textContent = (+$("cYield").value).toFixed(1) + "%";
    var r = credit(o);
    $("cOut").innerHTML = '<div class="dl-tile"><small>If that one issuer defaults</small><b>' + pc(-r.defaultHit, 2) + '</b><span>' + o.share + '% of the portfolio × a ' + o.lossPct + '% loss</span></div>' +
      '<div class="dl-tile"><small>If paper in a rating downgrade reprices</small><b>' + pc(-r.downgradeHit, 2) + '</b><span>' + o.downShare + '% of the portfolio, spread up ' + o.jumpBp + ' bp, duration ' + o.md.toFixed(1) + '</span></div>' +
      '<p class="dl-cap">At a portfolio yield of ' + o.yieldPct.toFixed(1) + '%, income could take about ' + (r.months < 1 ? "under a month" : r.months.toFixed(0) + " months") + " to make up both together. A portfolio spread over many issuers has a smaller hit from any one of them; a concentrated one has a larger hit.</p>";
  }

  function bind() {
    [["lDy", "dy", "lDyv", sgnBp], ["lDs", "ds", "lDsv", sgnBp], ["lMo", "months", "lMov", function (v) { return v + " months"; }]].forEach(function (a) {
      var el = $(a[0]); el.addEventListener("input", function () { S[a[1]] = +el.value; $(a[2]).textContent = a[3](S[a[1]]); drawTable(); });
      el.value = S[a[1]]; $(a[2]).textContent = a[3](S[a[1]]);
    });
    document.querySelectorAll("[data-preset]").forEach(function (b) { b.addEventListener("click", function () { var p = b.getAttribute("data-preset").split(","); S.dy = +p[0]; S.ds = +p[1]; $("lDy").value = S.dy; $("lDs").value = S.ds; $("lDyv").textContent = sgnBp(S.dy); $("lDsv").textContent = sgnBp(S.ds); drawTable(); }); });
    ["hN", "hDy"].forEach(function (k) { $(k).addEventListener("input", drawHold); });
    ["cShare", "cLoss", "cMd", "cDown", "cJump", "cYield"].forEach(function (k) { $(k).addEventListener("input", drawCredit); });
    drawTable(); drawHold(); drawCredit();
  }
  document.addEventListener("DOMContentLoaded", function () { try { DATA = JSON.parse($("debtData").textContent); bind(); } catch (e) { if (window.console) console.error(e); } });
  return api;
});
