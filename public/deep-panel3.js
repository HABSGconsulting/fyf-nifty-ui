// FYF Markets Terminal — "Valuation in history": P/E, P/B, dividend yield, earnings yield vs repo,
// price = earnings x P/E, and what happened after similar starting valuations. Reads ./deep/valuation.json; hidden if missing.
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg", V = "?v=" + Math.floor(Date.now() / 300000);
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function n(v, d) { return (v == null || isNaN(v)) ? "—" : Number(v).toLocaleString("en-IN", { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function sg(v, d, u) { return (v == null || isNaN(v)) ? "—" : (v > 0 ? "+" : v < 0 ? "−" : "") + n(Math.abs(v), d) + (u || ""); }
  function ord(v) { v = Math.round(v); var s = ["th", "st", "nd", "rd"], m = v % 100; return v + (s[(m - 20) % 10] || s[m] || s[0]); }
  function el(name, a, t) { var e = document.createElementNS(NS, name); for (var k in a) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; return e; }
  function fw(){ var c=document.querySelector(".tm-main")||document.body; return Math.max(300, Math.min(1180, c.clientWidth - 70)); }
  function svg(w, h, label) { return el("svg", { viewBox: "0 0 " + w + " " + h, role: "img", "aria-label": label, "class": "fp-svg", preserveAspectRatio: "xMidYMid meet" }); }
  function kpi(l, v, s) { return '<div class="fp-kpi"><span>' + esc(l) + '</span><strong class="mono">' + v + '</strong><small>' + s + '</small></div>'; }
  function maths(t, h) { return '<details class="dp-maths"><summary>Show the maths · ' + esc(t) + '</summary><div>' + h + '</div></details>'; }
  function card(title, sub, body, cls) { var c = document.createElement("div"); c.className = "fp-card " + (cls || ""); c.innerHTML = '<div class="fp-card-h"><h3>' + esc(title) + '</h3><p>' + esc(sub) + '</p></div>' + body; return c; }
  function sc(d0, d1, r0, r1) { return function (v) { return r0 + (v - d0) / ((d1 - d0) || 1) * (r1 - r0); }; }

  function peChart(D) {
    var w = fw(), h = 250, x0 = 34, x1 = w - 8, y0 = 10, y1 = h - 24, S = D.pe_series, B = D.pe_bands;
    var s = svg(w, h, "P/E history with its 10th, 25th, 50th, 75th and 90th percentile lines");
    var vals = S.map(function (p) { return p[1]; }), lo = Math.min.apply(null, vals) - 1, hi = Math.max.apply(null, vals) + 1;
    var xs = function (i) { return x0 + i / (S.length - 1) * (x1 - x0); }, ys = sc(lo, hi, y1, y0);
    [["10", "10th"], ["25", "25th"], ["50", "median"], ["75", "75th"], ["90", "90th"]].forEach(function (b) {
      s.appendChild(el("line", { x1: x0, x2: x1, y1: ys(B[b[0]]), y2: ys(B[b[0]]), "class": b[0] === "50" ? "fp-repo-line" : "fp-grid" }));
      s.appendChild(el("text", { x: x1, y: ys(B[b[0]]) - 3, "text-anchor": "end", "class": "fp-band-label" }, b[1] + " " + B[b[0]]));
    });
    s.appendChild(el("path", { d: S.map(function (p, i) { return (i ? "L" : "M") + xs(i).toFixed(1) + " " + ys(p[1]).toFixed(1); }).join(""), "class": "fp-line" }));
    var bi = S.findIndex(function (p) { return p[0] >= D.meta.break_date; });
    if (bi > 0) { s.appendChild(el("line", { x1: xs(bi), x2: xs(bi), y1: y0, y2: y1, "class": "fp-grid", "stroke-dasharray": "3 3" })); s.appendChild(el("text", { x: xs(bi) + 4, y: y1 - 4, "class": "fp-band-label" }, "earnings basis changed")); }
    [0, Math.floor(S.length / 2), S.length - 1].forEach(function (i, j, a) { s.appendChild(el("text", { x: xs(i), y: h - 7, "text-anchor": j === 0 ? "start" : j === a.length - 1 ? "end" : "middle", "class": "fp-axis" }, S[i][0].slice(0, 7))); });
    for (var t = Math.ceil(lo / 10) * 10; t <= hi; t += 10) { s.appendChild(el("text", { x: x0 - 5, y: ys(t) + 3.5, "text-anchor": "end", "class": "fp-axis" }, String(t))); }
    return s;
  }
  function scatter(F, pe) {
    var w = fw(), h = 260, x0 = 38, x1 = w - 8, y0 = 10, y1 = h - 26, P = F.scatter;
    var s = svg(w, h, "Starting P/E against the annual return over the next " + F.years + " years");
    var xv = P.map(function (p) { return p[0]; }), yv = P.map(function (p) { return p[1]; });
    var xlo = Math.min.apply(null, xv) - 1, xhi = Math.max.apply(null, xv.concat([pe])) + 1, ylo = Math.min.apply(null, yv.concat([0])) - 2, yhi = Math.max.apply(null, yv) + 2;
    var xs = sc(xlo, xhi, x0, x1), ys = sc(ylo, yhi, y1, y0);
    s.appendChild(el("line", { x1: x0, x2: x1, y1: ys(0), y2: ys(0), "class": "fp-zero" }));
    P.forEach(function (p) { s.appendChild(el("circle", { cx: xs(p[0]), cy: ys(p[1]), r: 2.2, "class": "dp-dot" })); });
    s.appendChild(el("line", { x1: xs(xlo), y1: ys(F.slope_pp_per_pe_point * xlo + F.intercept), x2: xs(xhi), y2: ys(F.slope_pp_per_pe_point * xhi + F.intercept), "class": "fp-repo-line" }));
    s.appendChild(el("line", { x1: xs(pe), x2: xs(pe), y1: y0, y2: y1, "class": "dp-now" }));
    s.appendChild(el("text", { x: xs(pe) + 4, y: y0 + 9, "class": "fp-band-label" }, "today " + n(pe, 1)));
    for (var t = Math.ceil(ylo / 5) * 5; t <= yhi; t += 5) s.appendChild(el("text", { x: x0 - 5, y: ys(t) + 3.5, "text-anchor": "end", "class": "fp-axis" }, t + "%"));
    for (var u = Math.ceil(xlo / 5) * 5; u <= xhi; u += 5) s.appendChild(el("text", { x: xs(u), y: h - 8, "text-anchor": "middle", "class": "fp-axis" }, String(u)));
    return s;
  }

  function render(D) {
    var C = D.current, grid = $("dp3Grid"); grid.innerHTML = "";
    $("dp3Lead").textContent = "The index P/E of " + n(C.pe, 1) + " is higher than " + n(C.pe_pctile_all, 0) + "% of days on the whole record" + (C.pe_pctile_post != null ? " and " + n(C.pe_pctile_post, 0) + "% of days since the 2021 earnings-basis change" : "") + ". Earnings yield (" + n(C.earnings_yield, 1) + "%) sits " + sg(C.ey_minus_repo, 2, " pts") + " against the RBI repo rate.";
    var k = '<div class="fp-kpis dp-kpis">' +
      kpi("P/E", n(C.pe, 1), ord(C.pe_pctile_all) + " percentile of " + n(D.meta.rows, 0) + " days since " + esc(D.meta.first) + (C.pe_pctile_post != null ? "; " + ord(C.pe_pctile_post) + " since 2021 (median " + n(C.pe_median_post, 1) + ")" : "")) +
      kpi("P/B and dividend yield", n(C.pb, 2) + " · " + n(C.dy, 2) + "%", (C.pb_pctile_all != null ? "P/B " + ord(C.pb_pctile_all) + " percentile" : "") + (C.dy_pctile_all != null ? "; yield " + ord(C.dy_pctile_all) + " percentile" : "")) +
      kpi("Earnings yield minus repo", sg(C.ey_minus_repo, 2, " pts"), C.ey_minus_repo_pctile != null ? ord(C.ey_minus_repo_pctile) + " percentile of " + n(C.ey_minus_repo_n, 0) + " days; repo " + n(C.repo_rate, 2) + "%" : "") + '</div>';
    var c1 = card("Where the P/E stands", "Today against its own history, with percentile lines", k, "dp-wide");
    c1.appendChild(peChart(D));
    c1.insertAdjacentHTML("beforeend", '<p class="dp-note">' + esc(D.meta.break_note) + '</p>' + maths("valuation percentiles", "<p>Percentile = share of days on which the P/E was at or below today's. Earnings yield = 100 ÷ P/E. The repo comparison subtracts the RBI repo rate in force on each day.</p><p>These describe where the number sits against its own past. They do not say whether the market is right, and a higher or lower P/E is not by itself a reason to act.</p>"));
    grid.appendChild(c1);

    if (D.decomposition && D.decomposition.length) {
      var rows = D.decomposition.map(function (x) {
        return "<tr><td>" + x.years + " year" + (x.years > 1 ? "s" : "") + "</td><td>" + sg(x.price_cagr, 1, "%") + "</td><td>" + (x.crosses_basis_break ? '<span class="dp-note">spans the 2021 basis change</span>' : sg(x.earnings_cagr, 1, "%")) + "</td><td>" + (x.crosses_basis_break ? "—" : sg(x.pe_change_cagr, 1, "%") + " (" + n(x.pe_then, 1) + " → " + n(x.pe_now, 1) + ")") + "</td></tr>";
      }).join("");
      grid.appendChild(card("Price = earnings × P/E", "What drove the index's growth per year: earnings or the multiple placed on them",
        '<table class="fp-table mono dp-table"><thead><tr><th>Period</th><th>Index</th><th>Earnings</th><th>P/E change</th></tr></thead><tbody>' + rows + '</tbody></table>' +
        '<p class="dp-note">Implied earnings = index level ÷ P/E. Annual rates compound, so (1 + earnings) × (1 + P/E change) = 1 + index.</p>' +
        maths("decomposition", "<p>Price = Earnings × P/E, so the index's growth rate splits exactly into the growth of implied earnings and the change in the multiple. Windows that cross March 2021 mix two earnings definitions and are left undivided.</p>"), "dp-wide"));
    }

    ["5y", "3y"].forEach(function (key) {
      var F = D.forward && D.forward[key]; if (!F) return;
      var tr = F.table.map(function (q) {
        var cur = q.quintile === F.current_quintile ? ' class="is-active"' : "";
        return "<tr" + cur + "><td>" + q.quintile + (cur ? " (today)" : "") + "</td><td>" + n(q.pe_range[0], 0) + "–" + n(q.pe_range[1], 0) + "</td><td>" + sg(q.median_cagr, 1, "%") + "</td><td>" + sg(q.p10_p90[0], 0) + " to " + sg(q.p10_p90[1], 0, "%") + "</td><td>" + n(q.share_positive, 0) + "%</td></tr>";
      }).join("");
      var c = card("What followed from similar P/E levels · " + F.years + " years", "Annual return over the next " + F.years + " years, grouped by the P/E on the starting day (fifths of all days)",
        '', "dp-wide");
      var tbl = document.createElement("div"); tbl.className = "dp-fwd-t"; tbl.innerHTML = '<table class="fp-table mono dp-table"><thead><tr><th>Fifth</th><th>Starting P/E</th><th>Median a year</th><th>Middle 80%</th><th>Gains</th></tr></thead><tbody>' + tr + '</tbody></table>';
      var fwd = document.createElement("div"); fwd.className = "dp-fwd"; var ch = document.createElement("div"); ch.className = "dp-fwd-c"; ch.appendChild(scatter(F, C.pe));
      fwd.appendChild(tbl); fwd.appendChild(ch); c.appendChild(fwd);
      c.insertAdjacentHTML("beforeend", '<p class="dp-note">Slope: ' + sg(F.slope_pp_per_pe_point, 2) + " points of annual return per extra P/E point (95% range " + (F.slope_ci ? sg(F.slope_ci[0], 2) + " to " + sg(F.slope_ci[1], 2) : "—") + "); R² " + n(F.r_squared, 2) + ". Start dates " + esc(F.first_start) + " to " + esc(F.last_start) + ". Because " + F.years + "-year windows overlap, those " + n(F.n_days, 0) + " days hold only about " + n(F.independent_periods, 1) + " independent periods. This is how things went before, from similar starting points; it is not a forecast.</p>" +
        maths("forward outcomes", "<p>For each day, the annual return is (P<sub>t+" + F.years + "y</sub> ÷ P<sub>t</sub>)<sup>1/" + F.years + "</sup> − 1 on the index level (price return, without dividends). Days are grouped into fifths by starting P/E. The line is an ordinary least-squares fit; its interval resamples blocks of " + F.years + " years to respect the overlap.</p>"));
      grid.appendChild(c);
    });
    $("dp3Foot").textContent = "Source: NSE Indices P/E, P/B and dividend yield for the NIFTY 50, as of " + D.meta.as_of + ".";
    $("deepPanel3").hidden = false;
  }

  fetch("./deep/valuation.json" + V, { cache: "no-cache" }).then(function (r) { if (!r.ok) throw 0; return r.json(); })
    .then(function (d) { if (!d || !d.current) throw 0; render(d);  if (window.FYF_DEEP_SET) FYF_DEEP_SET("deep3", d); }).catch(function () { /* stays hidden */ });
})();
