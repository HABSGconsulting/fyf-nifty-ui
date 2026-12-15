// FYF Markets Terminal — "Deep read" panel: today in context, temperament, range & drawdown, return distribution.
// Reads ./deep/latest.json (built by scripts/deep_analytics.py). Self-contained: hidden if the file is missing.
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  var V = "?v=" + Math.floor(Date.now() / 300000);
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function n(v, d) { return (v == null || isNaN(v)) ? "—" : Number(v).toLocaleString("en-IN", { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function sg(v, d, u) { return (v == null || isNaN(v)) ? "—" : (v > 0 ? "+" : v < 0 ? "−" : "") + n(Math.abs(v), d) + (u || ""); }
  function ord(v) { v = Math.round(v); var s = ["th", "st", "nd", "rd"], m = v % 100; return v + (s[(m - 20) % 10] || s[m] || s[0]); }
  function el(name, a, t) { var e = document.createElementNS(NS, name); for (var k in a) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; return e; }
  function fw(){ var c=document.querySelector(".tm-main")||document.body; return Math.max(300, Math.min(1180, c.clientWidth - 70)); }
  function svg(w, h, label) { return el("svg", { viewBox: "0 0 " + w + " " + h, role: "img", "aria-label": label, "class": "fp-svg", preserveAspectRatio: "xMidYMid meet" }); }
  function kpi(label, value, sub, cls) { return '<div class="fp-kpi ' + (cls || "") + '"><span>' + esc(label) + '</span><strong class="mono">' + value + '</strong><small>' + sub + '</small></div>'; }
  function maths(title, html) { return '<details class="dp-maths"><summary>Show the maths · ' + esc(title) + '</summary><div>' + html + '</div></details>'; }
  function card(title, sub, body, cls) {
    var c = document.createElement("div"); c.className = "fp-card " + (cls || "");
    c.innerHTML = '<div class="fp-card-h"><h3>' + esc(title) + '</h3><p>' + esc(sub) + '</p></div>' + body; return c;
  }

  // ---- charts ----
  function histogram(row) {
    var h = row.hist, w = fw(), ht = 210, x0 = 34, x1 = w - 8, y0 = 12, y1 = ht - 30;
    var s = svg(w, ht, "Histogram of daily returns with the bell curve a normal distribution would give");
    var max = 0; h.counts.forEach(function (v, i) { max = Math.max(max, v, h.normal[i]); });
    var bw = (x1 - x0) / h.counts.length, ys = function (v) { return y1 - v / max * (y1 - y0); };
    h.counts.forEach(function (v, i) {
      var tail = Math.abs((h.edges[i] + h.edges[i + 1]) / 2) >= 2;
      s.appendChild(el("rect", { x: x0 + i * bw + 1, y: ys(v), width: bw - 2, height: y1 - ys(v), "class": tail ? "dp-bar dp-bar-tail" : "dp-bar" }));
    });
    var d = h.normal.map(function (v, i) { return (i ? "L" : "M") + (x0 + (i + .5) * bw).toFixed(1) + " " + ys(v).toFixed(1); }).join("");
    s.appendChild(el("path", { d: d, "class": "dp-normal" }));
    s.appendChild(el("line", { x1: x0, x2: x1, y1: y1, y2: y1, "class": "fp-zero" }));
    [-4, -2, 0, 2, 4].forEach(function (t) {
      var x = x0 + (t + 5) / 10 * (x1 - x0);
      s.appendChild(el("text", { x: x, y: y1 + 14, "text-anchor": "middle", "class": "fp-axis" }, (t > 0 ? "+" : "") + t + "%"));
    });
    s.appendChild(el("text", { x: x1, y: y0 + 8, "text-anchor": "end", "class": "fp-band-label" }, "line = bell curve with the same mean and spread"));
    return s;
  }
  function underwater(uw, cur) {
    var w = 520, ht = 200, x0 = 34, x1 = w - 8, y0 = 10, y1 = ht - 26;
    var s = svg(w, ht, "Underwater chart: how far the index sat below its previous high, last ten years");
    var min = Math.min.apply(null, uw.map(function (p) { return p[1]; })) - 2;
    var xs = function (i) { return x0 + i / (uw.length - 1) * (x1 - x0); }, ys = function (v) { return y0 + (0 - v) / (0 - min) * (y1 - y0); };
    [0, -10, -20, -30].filter(function (t) { return t > min; }).forEach(function (t) {
      s.appendChild(el("line", { x1: x0, x2: x1, y1: ys(t), y2: ys(t), "class": t === 0 ? "fp-zero" : "fp-grid" }));
      s.appendChild(el("text", { x: x0 - 5, y: ys(t) + 3.5, "text-anchor": "end", "class": "fp-axis" }, t + "%"));
    });
    var line = uw.map(function (p, i) { return (i ? "L" : "M") + xs(i).toFixed(1) + " " + ys(p[1]).toFixed(1); }).join("");
    s.appendChild(el("path", { d: line + "L" + x1 + " " + ys(0) + "L" + x0 + " " + ys(0) + "Z", "class": "dp-uw" }));
    s.appendChild(el("path", { d: line, "class": "fp-line dp-uw-line" }));
    [0, Math.floor(uw.length / 2), uw.length - 1].forEach(function (i) {
      s.appendChild(el("text", { x: xs(i), y: ht - 8, "text-anchor": i === 0 ? "start" : i === uw.length - 1 ? "end" : "middle", "class": "fp-axis" }, uw[i][0].slice(0, 7)));
    });
    return s;
  }
  function band(pct, lo, hi, label) {
    var p = Math.max(0, Math.min(100, pct));
    return '<div class="dp-band"><i style="left:' + p + '%"></i></div><div class="dp-band-l"><span>' + lo + '</span><span>' + label + '</span><span>' + hi + '</span></div>';
  }

  function render(D) {
    var T = D.today, M = D.temperament, R = D.range, X = D.distribution, Q = D.quality;
    var root = $("deepPanel"); if (!root) return;
    $("dpKicker").textContent = "DEEP READ · " + D.meta.as_of;
    $("dpLead").textContent = leadSentence(D);
    var grid = $("dpGrid"); grid.innerHTML = "";
    var flags = (T.ohlc_flags || []);

    // 1. today in context
    var split = "";
    if (T.gap_pct != null) {
      var g = Math.abs(T.gap_pct), i = Math.abs(T.intraday_pct), tot = (g + i) || 1;
      split = '<div class="dp-split" aria-label="Overnight gap versus intraday move"><i class="dp-gap" style="width:' + (g / tot * 100).toFixed(0) + '%"></i><i class="dp-intra" style="width:' + (i / tot * 100).toFixed(0) + '%"></i></div>' +
        '<div class="dp-band-l"><span>Overnight gap ' + sg(T.gap_pct, 2, "%") + '</span><span>Open to close ' + sg(T.intraday_pct, 2, "%") + '</span></div>';
    }
    var oi = T.overnight_vs_intraday;
    var kp = '<div class="fp-kpis dp-kpis">' +
      kpi("Move vs the 1-year norm", sg(T.fixed_z, 2, "σ"), "Same yardstick as the top card: daily σ " + n(T.fixed_sigma_pct, 2) + "% over the past year. Measured against recent turbulence instead (σ " + n(T.ewma_sigma_pct, 2) + "%): " + sg(T.ewma_z, 2, "σ")) +
      kpi("Bigger than", n(T.rank_abs_1y, 0) + "%", "of the last " + T.n_1y + " sessions' moves; about 1 day in " + n(T.one_in_n_1y, 0) + " is this large or larger") +
      (T.close_location != null ? kpi("Close within the day", n(100 * T.close_location, 0) + "%", "0% = closed at the low, 100% = at the high") : kpi("Close within the day", "—", "waiting for the confirmed final bar")) +
      '</div>';
    var body = kp + split +
      (oi ? '<p class="dp-note">Over the last ' + oi.n + ' sessions the overnight gaps added up to ' + sg(oi.overnight_cum_pct, 1, "%") + ' and the open-to-close moves to ' + sg(oi.intraday_cum_pct, 1, "%") + '. On ' + oi.gap_dominated_days_pct + '% of days the gap was larger than the move after the open.</p>' : "") +
      (flags.length ? '<p class="dp-warn">Data check: ' + esc(flags.join("; ")) + '. Today\'s gap, range and close-position readings are hidden until the session\'s final bar is confirmed.</p>' : "") +
      maths("today's move",
        "<p>The headline σ is the top card's: today's simple % move ÷ the standard deviation of daily % moves over the past year. The second figure, σ<sub>t</sub>, uses an exponentially weighted variance: σ²<sub>t+1</sub> = 0.94·σ²<sub>t</sub> + 0.06·r²<sub>t</sub>. Recent big days count more, so the yardstick rises after turbulence and falls in calm spells.</p>" +
        "<p>Today: r = ln(" + n(T.close, 2) + " / " + n(T.prev_close, 2) + ") = " + sg(T.ret_pct, 2, "%") + "; σ before today = " + n(T.ewma_sigma_pct, 2) + "%; z = r / σ = " + sg(T.ewma_z, 2) + ".</p>" +
        "<p>'Bigger than' is the share of the last " + T.n_1y + " absolute daily moves smaller than today's, counted directly from history, with no bell-curve assumption.</p>");
    grid.appendChild(card("Today in context", "How unusual was the latest session, by measures that adapt to the market's current mood", body, "dp-wide"));

    // 2. temperament
    var vr = M.variance_ratio_1y, rg = M.regime, vx = M.vix_vs_realised;
    var tb = '<div class="fp-kpis dp-kpis">' +
      kpi("Path efficiency, 30 days", n(M.efficiency_ratio_30d, 2), ord(M.efficiency_pctile_all) + " percentile of " + n(M.efficiency_n, 0) + " windows since 2007. Typical: " + n(M.efficiency_median_all, 2)) +
      kpi("Volatility, 20 days", n(M.vol20_ann_pct, 1) + "%", ord(M.vol20_pctile_all) + " percentile of all history (annualised)") +
      (vx ? kpi("India VIX vs realised", sg(vx.spread_pts, 1, " pts"), "VIX " + n(vx.india_vix, 1) + " vs 30-day realised " + n(vx.realised_30d_ann_pct, 1) + "%: " + esc(vx.reading)) : "") +
      '</div>' + band(M.efficiency_pctile_all, "pure back-and-forth", "straight line", "where today's path efficiency ranks") +
      '<p class="dp-note">Path efficiency is net distance divided by the total distance travelled. Wide daily ranges can coexist with a fairly direct path; the two readings answer different questions.</p>' +
      '<div class="dp-regime"><strong>' + esc(rg.state || "—") + '</strong> for ' + (rg.days_in_state == null ? "—" : rg.days_in_state) + ' sessions. Past runs of this state lasted a median ' + (rg.typical_run_median == null ? "—" : rg.typical_run_median) + ' sessions (middle half: ' + (rg.typical_run_p25_p75 ? rg.typical_run_p25_p75.join("–") : "—") + '; ' + rg.episodes + ' episodes).</div>' +
      '<table class="fp-table mono dp-table"><thead><tr><th>State 20 sessions later</th><th>Share</th></tr></thead><tbody>' +
      (rg.after_20_sessions || []).map(function (r) { return "<tr><td>" + esc(r[0]) + "</td><td>" + r[1] + "%</td></tr>"; }).join("") + '</tbody></table>' +
      '<p class="dp-note">' + esc(rg.note) + (vr ? " Moves did not tend to continue or reverse over the past year (variance ratio " + n(vr.vr, 2) + ", p = " + n(vr.p, 2) + ")." : "") + '</p>' +
      maths("temperament",
        "<p>Path efficiency = |ln P<sub>t</sub> − ln P<sub>t−30</sub>| ÷ Σ|daily log moves| over 30 sessions (Kaufman). It is 1 for a straight line and near 0 for pure chop.</p>" +
        "<p>Regime = volatility third (20-day realised volatility against all history; cuts " + M.vol_tercile_cuts_pct.join("% and ") + "%) × 60-day direction (rising above +2%, falling below −2%), smoothed by the most common state of the last 5 sessions.</p>" +
        "<p>Variance ratio VR(5) = Var(5-day return) ÷ (5 × Var(1-day return)). Above 1 means moves tended to continue; below 1, to reverse. The z-test is robust to changing volatility (Lo–MacKinlay).</p>");
    grid.appendChild(card("Temperament, measured", "Direction, efficiency and volatility from the full record, with the sample behind each reading", tb));

    // 3. range & drawdown
    var es = R.episode_summary || {};
    var rb = '<div class="fp-kpis dp-kpis">' +
      kpi("Below the all-time high", sg(R.dd_from_ath_pct, 2, "%"), "High " + n(R.ath, 0) + " on " + R.ath_date + "; " + R.sessions_since_ath + " sessions ago") +
      kpi("Distance to 200-day average", sg(R.dist_200dma_pct, 1, "%"), ord(R.dist_200dma_pctile_all) + " percentile; the middle 90% of history sits between " + sg(R.dist_200dma_p5_p95[0], 0, "%") + " and " + sg(R.dist_200dma_p5_p95[1], 0, "%")) +
      kpi("Ulcer index, 1 year", n(R.ulcer_index_1y, 1), "Typical depth and length of time spent below the high (lower is smoother)") +
      '</div>';
    var wrap = document.createElement("div"); wrap.innerHTML = rb; wrap.appendChild(underwater(R.underwater_10y));
    var tail = document.createElement("div");
    tail.innerHTML = '<p class="dp-note">Since 2007 the index fell 5% or more from a high ' + (es.count_5pct || "—") + ' times. Typical: ' + sg(es.median_depth_pct, 1, "%") + ' deep, ' + (es.median_to_trough || "—") + ' sessions down, ' + (es.median_to_recover || "—") + ' to regain the high (' + (es.median_total || "—") + ' in all; a quarter took longer than ' + (es.p75_total || "—") + ').</p>' +
      '<table class="fp-table mono dp-table"><thead><tr><th>Peak</th><th>Low</th><th>Depth</th><th>Back at high · length</th></tr></thead><tbody>' +
      (R.episodes || []).slice(-5).reverse().map(function (e) { return "<tr><td>" + e.peak + "</td><td>" + e.trough + "</td><td>" + sg(e.depth_pct, 1, "%") + "</td><td>" + (e.recovered ? e.recovered.slice(0, 7) + " · " + e.total + " d" : "not yet") + "</td></tr>"; }).join("") + '</tbody></table>' +
      maths("drawdown",
        "<p>Drawdown<sub>t</sub> = P<sub>t</sub> ÷ max(P up to t) − 1. An episode runs from a high to the day the index first regains it; only falls of 5% or more are counted.</p>" +
        "<p>Ulcer index = √(mean of squared drawdowns over 252 sessions). 3-year Calmar ratio = " + n(R.cagr_3y_pct, 1) + "% annual growth ÷ " + n(Math.abs(R.max_dd_3y_pct), 1) + "% deepest fall = " + n(R.calmar_3y, 2) + ".</p>");
    wrap.appendChild(tail);
    grid.appendChild(card("Range, distance and recovery", "Where the index sits against its high and its 200-day average, and how past falls healed", "", "")).appendChild(wrap);

    // 4. distribution
    var y = X["1y"], a = X.all;
    var dt = '<div class="dp-seg"><button type="button" class="tm-seg-btn is-active" data-dp="1y">Past year</button><button type="button" class="tm-seg-btn" data-dp="all">Whole record</button></div><div id="dpHist"></div><div id="dpStats"></div>';
    var dc = card("How daily returns are really spread", "Counted from history and set against the bell curve most formulas assume", dt, "dp-wide");
    grid.appendChild(dc);
    function drawDist(key) {
      var r = X[key];
      $("dpHist").innerHTML = ""; $("dpHist").appendChild(histogram(r));
      $("dpStats").innerHTML = '<div class="fp-kpis dp-kpis">' +
        kpi("Beyond 2σ", r.beyond_2sd.actual + " days", "bell curve expects " + r.beyond_2sd.normal_expects) +
        kpi("Beyond 3σ", r.beyond_3sd.actual + " days", "bell curve expects " + r.beyond_3sd.normal_expects) +
        kpi("Excess kurtosis", n(r.excess_kurtosis, 1), "0 for a bell curve; higher means fatter tails. Skew " + sg(r.skew, 2)) + '</div>' +
        '<table class="fp-table mono dp-table"><thead><tr><th>Worst-day loss (1-day)</th><th>Counted from history</th><th>Bell-curve formula</th></tr></thead><tbody>' +
        ["95", "99"].map(function (q) { return "<tr><td>" + q + "% level</td><td>" + n(r.var_hist[q].var, 2) + "% (average beyond: " + n(r.var_hist[q].cvar, 2) + "%)</td><td>" + n(r.var_normal[q].var, 2) + "% (" + n(r.var_normal[q].cvar, 2) + "%)</td></tr>"; }).join("") + '</tbody></table>' +
        '<p class="dp-note">n = ' + n(r.n, 0) + ' sessions. Tail index (Hill) ' + n(r.hill_left, 1) + ' on the loss side; lower means fatter tails. ' + (key === "1y" ? "Volatility 95% interval for the year: " + X.ci_1y_vol_ann_pct[0] + "–" + X.ci_1y_vol_ann_pct[1] + "% (" + esc(X.ci_method) + ")." : "Worst day " + sg(r.worst_pct, 1, "%") + ", best " + sg(r.best_pct, 1, "%") + ".") + '</p>' +
        maths("distribution", "<p>z = (r − mean) ÷ sd. 'Beyond 2σ' counts days with |z| &gt; 2. For a bell curve that is 4.55% of days; 3σ is 0.27%.</p><p>Excess kurtosis = E[z⁴] − 3. Jarque–Bera tests skew and kurtosis together (p = " + r.jb_p + ").</p><p>VaR is the 5th or 1st percentile of daily returns; the average beyond it is the expected shortfall. The bell-curve column uses mean − z·sd.</p>");
    }
    drawDist("1y");
    dc.querySelectorAll("[data-dp]").forEach(function (b) {
      b.addEventListener("click", function () {
        dc.querySelectorAll("[data-dp]").forEach(function (x) { x.classList.toggle("is-active", x === b); });
        drawDist(b.getAttribute("data-dp"));
      });
    });

    // 5. data quality
    $("dpQuality").textContent = "Data check: " + Q.ohlc_days_checked + " daily bars tested; " + Q.zero_volume_days + " show zero volume, " + Q.high_below_body_days + " have a high below the open/close, " + Q.low_above_body_days + " a low above it. " + Q.note;
    root.hidden = false;
  }

  function leadSentence(D) {
    var T = D.today, M = D.temperament, R = D.range;
    return "The latest session (" + sg(T.ret_pct, 2, "%") + ") was " + sg(T.ewma_z, 2, "σ") + " against today's usual size and larger than " + n(T.rank_abs_1y, 0) +
      "% of the past year's moves. The 30-day path has been " + n(M.efficiency_ratio_30d, 2) + " efficient (" + ord(M.efficiency_pctile_all) +
      " percentile), and the index sits " + n(Math.abs(R.dd_from_ath_pct), 1) + "% below its high.";
  }

  fetch("./deep/latest.json" + V, { cache: "no-cache" }).then(function (r) { if (!r.ok) throw 0; return r.json(); })
    .then(function (d) { if (!d || !d.today) throw 0; render(d);  if (window.FYF_DEEP_SET) FYF_DEEP_SET("deep", d); }).catch(function () { /* stays hidden */ });
})();
