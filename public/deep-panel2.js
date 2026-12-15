// FYF Markets Terminal — "Deep Read II": linked markets, volatility model, event study.
// Reads ./deep/phase2.json (scripts/deep_analytics2.py). Hidden if the file is missing; each card hides on its own if its block is absent.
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
  function kpi(l, v, s) { return '<div class="fp-kpi"><span>' + esc(l) + '</span><strong class="mono">' + v + '</strong><small>' + s + '</small></div>'; }
  function maths(t, h) { return '<details class="dp-maths"><summary>Show the maths · ' + esc(t) + '</summary><div>' + h + '</div></details>'; }
  function card(title, sub, body, cls) { var c = document.createElement("div"); c.className = "fp-card " + (cls || ""); c.innerHTML = '<div class="fp-card-h"><h3>' + esc(title) + '</h3><p>' + esc(sub) + '</p></div>' + body; return c; }

  function lineChart(series, opts) {      // series: [{pts:[[label,val]...], cls}], opts: {w,h,yfmt,zero,band:[lo[],hi[]] }
    var w = opts.w || (opts.wide ? fw() : 520), h = opts.h || 190, x0 = 38, x1 = w - 8, y0 = 10, y1 = h - 24;
    var s = svg(w, h, opts.label || "chart");
    var all = []; series.forEach(function (ss) { ss.pts.forEach(function (p) { all.push(p[1]); }); });
    if (opts.band) { opts.band[0].concat(opts.band[1]).forEach(function (v) { all.push(v); }); }
    var lo = Math.min.apply(null, all), hi = Math.max.apply(null, all); if (opts.zero) { lo = Math.min(lo, 0); hi = Math.max(hi, 0); }
    var pad = (hi - lo) * .08 || 1; lo -= pad; hi += pad;
    var len = Math.max.apply(null, series.map(function (x) { return x.pts.length; }));
    var xs = function (i) { return x0 + i / Math.max(len - 1, 1) * (x1 - x0); }, ys = function (v) { return y1 - (v - lo) / (hi - lo) * (y1 - y0); };
    var step = Math.pow(10, Math.floor(Math.log10((hi - lo) / 4))), m = (hi - lo) / 4 / step; step *= m >= 5 ? 5 : m >= 2.2 ? 2 : 1;
    for (var t = Math.ceil(lo / step) * step; t <= hi; t += step) {
      s.appendChild(el("line", { x1: x0, x2: x1, y1: ys(t), y2: ys(t), "class": Math.abs(t) < 1e-9 ? "fp-zero" : "fp-grid" }));
      s.appendChild(el("text", { x: x0 - 5, y: ys(t) + 3.5, "text-anchor": "end", "class": "fp-axis" }, (opts.yfmt || String)(Math.round(t * 100) / 100)));
    }
    if (opts.band) {
      var up = opts.band[1].map(function (v, i) { return (i ? "L" : "M") + xs(i).toFixed(1) + " " + ys(v).toFixed(1); }).join("");
      var dn = opts.band[0].map(function (v, i) { return "L" + xs(opts.band[0].length - 1 - i).toFixed(1) + " " + ys(opts.band[0][opts.band[0].length - 1 - i]).toFixed(1); }).join("");
      s.appendChild(el("path", { d: up + dn + "Z", "class": "fp-band" }));
    }
    series.forEach(function (ss) {
      s.appendChild(el("path", { d: ss.pts.map(function (p, i) { return (i ? "L" : "M") + xs(i).toFixed(1) + " " + ys(p[1]).toFixed(1); }).join(""), "class": "fp-line " + (ss.cls || "") }));
    });
    var labs = series[0].pts;
    (opts.xlabels || [0, Math.floor(labs.length / 2), labs.length - 1]).forEach(function (i, j, arr) {
      s.appendChild(el("text", { x: xs(i), y: h - 7, "text-anchor": j === 0 ? "start" : j === arr.length - 1 ? "end" : "middle", "class": "fp-axis" }, String(labs[i][0]).slice(0, opts.lab || 7)));
    });
    return s;
  }

  function render(D) {
    var root = $("deepPanel2"), grid = $("dp2Grid"); grid.innerHTML = "";
    var L = D.linked, VOL = D.volatility, EV = D.events;
    if (L && L.assets && L.assets.length) {
      var rows = L.assets.map(function (a) {
        var ci = a.corr_all_ci ? " (" + sg(a.corr_all_ci[0], 2) + " to " + sg(a.corr_all_ci[1], 2) + ")" : "";
        return "<tr data-asset=\"" + esc(a.id) + "\"><td>" + esc(a.label) + "</td><td>" + sg(a.corr_all, 2) + ci + "</td><td>" + sg(a.corr_1y, 2) + "</td><td>" + sg(a.corr_3y, 2) + "</td><td>" + (a.beta == null ? "—" : n(a.beta, 2) + " ± " + n(2 * a.beta_se, 2)) + "</td></tr>";
      }).join("");
      var body = '<table class="fp-table mono dp-table dp-click"><thead><tr><th>Market</th><th>Correlation, all (95% range)</th><th>1 year</th><th>3 years</th><th>Beta ± 2 s.e.</th></tr></thead><tbody>' + rows + '</tbody></table><div class="dp-note" id="dpRollNote"></div><div id="dpRoll"></div>' +
        '<p class="dp-note">Correlations use daily changes. US markets close after India, so a US session is paired with the next NIFTY trading day. Correlation is not causation, and it shifts over time (see the 60-day line). Based on ' + n(L.n_nifty_days, 0) + ' NIFTY sessions to ' + esc(L.last_date) + '.</p>' +
        maths("linked markets", "<p>ρ = Cov(r<sub>NIFTY</sub>, x) ÷ (σ<sub>NIFTY</sub>σ<sub>x</sub>). The interval uses Fisher's z: tanh(atanh ρ ± 1.96/√(n−3)).</p><p>Beta is the slope of NIFTY's daily % move on the other market's daily move (US 10-year: change in basis points). R² = ρ². It describes the past link and does not say that one market causes the other.</p>");
      var c = card("Linked markets", "How NIFTY has moved with the dollar, US stocks, US yields, gold and crude; click a row for its 60-day correlation", body, "dp-wide");
      grid.appendChild(c);
      var draw = function (id) {
        var a = L.assets.filter(function (x) { return x.id === id; })[0] || L.assets[0];
        c.querySelectorAll("tbody tr").forEach(function (tr) { tr.classList.toggle("is-active", tr.getAttribute("data-asset") === a.id); });
        $("dpRoll").innerHTML = ""; if (a.rolling_60d && a.rolling_60d.length > 5) $("dpRoll").appendChild(lineChart([{ pts: a.rolling_60d }], { zero: true, wide: true, h: 230, label: "Rolling 60-day correlation of NIFTY with " + a.label, xlabels: null }));
        $("dpRollNote").textContent = "60-day correlation with " + a.label + ": ranged " + (a.corr_range_3y ? sg(a.corr_range_3y[0], 2) + " to " + sg(a.corr_range_3y[1], 2) : "—") + " over three years.";
      };
      c.querySelectorAll("tbody tr").forEach(function (tr) { tr.addEventListener("click", function () { draw(tr.getAttribute("data-asset")); }); });
      draw(L.assets[0].id);
    }

    if (VOL) {
      var g = VOL.garch, v = VOL.vix, rv = VOL.range_vol, R = VOL.realised, b = "";
      b += '<div class="fp-kpis dp-kpis">' +
        kpi("Realised, 20 days", n(R.d20, 1) + "%", "Annualised, close to close. 60 days: " + n(R.d60, 1) + "%; 252 days: " + n(R.d252, 1) + "%") +
        (g ? kpi("Model volatility now", n(g.current_vol_ann_pct, 1) + "%", "Long-run level " + n(g.long_run_vol_ann_pct, 1) + "%; shocks fade with a half-life of about " + n(g.half_life_days, 0) + " sessions") : "") +
        (v ? kpi("VIX minus realised", sg(v.spread, 1, " pts"), ord(v.spread_pctile) + " percentile since " + esc(v.first) + "; VIX was above realised on " + n(v.share_vix_above_realised, 0) + "% of days") : "") + '</div>';
      var w = document.createElement("div"); w.innerHTML = b;
      if (g) {
        var t = g.term.map(function (p) { return ["next " + p[0] + "d", p[1]]; });
        var ts = lineChart([{ pts: t }], { label: "Model volatility by horizon", yfmt: function (x) { return x + "%"; }, xlabels: [0, 1, 2, 3, 4], lab: 9 });
        var h3 = document.createElement("h4"); h3.className = "dp-sub"; h3.textContent = "Model volatility, averaged over the next few sessions (annualised)"; w.appendChild(h3); w.appendChild(ts);
      }
      if (v && v.series && v.series.length > 10) {
        var h4 = document.createElement("h4"); h4.className = "dp-sub"; h4.textContent = "India VIX (teal) and 20-day realised volatility (grey), three years"; w.appendChild(h4);
        w.appendChild(lineChart([{ pts: v.series.map(function (p) { return [p[0], p[1]]; }) }, { pts: v.series.map(function (p) { return [p[0], p[2]]; }), cls: "fp-line-muted" }], { label: "India VIX and realised volatility", yfmt: function (x) { return x + "%"; } }));
      }
      var extra = document.createElement("div");
      extra.innerHTML = (rv && rv.parkinson_20d != null ? '<p class="dp-note">20-day volatility from daily ranges: Parkinson ' + n(rv.parkinson_20d, 1) + "%, Garman–Klass " + n(rv.garman_klass_20d, 1) + "%, against " + n(rv.close_to_close_20d, 1) + "% from closes. " + esc(rv.note) + "</p>" : '<p class="dp-warn">Range-based volatility is held back: ' + esc((rv && rv.note) || "") + "</p>") +
        '<p class="dp-note">The model describes how volatility has tended to cluster and fade. It is an estimate of the size of daily moves, with no view on direction.</p>' +
        maths("volatility", "<p>GARCH(1,1): σ²<sub>t+1</sub> = ω + α·r²<sub>t</sub> + β·σ²<sub>t</sub>, fitted by quasi-maximum likelihood on ten years of returns" + (g ? " (α = " + g.alpha + ", β = " + g.beta + ", α+β = " + g.persistence + ")" : "") + ". Horizon averages follow σ²<sub>h</sub> = σ̄² + (α+β)<sup>h</sup>(σ²<sub>1</sub> − σ̄²).</p><p>Parkinson: σ² = mean[(ln H/L)²] ÷ (4 ln 2). Garman–Klass adds the open–close term: ½(ln H/L)² − (2 ln 2 − 1)(ln C/O)². Both are annualised with √252.</p>");
      w.appendChild(extra);
      grid.appendChild(card("Volatility, three ways", "Realised, model-based and implied, side by side", "")).appendChild(w);
    }

    if (EV && EV.tags && Object.keys(EV.tags).length) {
      var tags = Object.keys(EV.tags);
      var ec = card("What happened around scheduled events", "Average NIFTY path from 5 sessions before to 10 after, with the number of events behind it", '<div class="dp-seg" id="dpEvSeg"></div><div id="dpEv"></div>');
      grid.appendChild(ec);
      var seg = $("dpEvSeg");
      tags.forEach(function (tg, i) { var bt = document.createElement("button"); bt.type = "button"; bt.className = "tm-seg-btn" + (i ? "" : " is-active"); bt.textContent = tg + " (" + EV.tags[tg].n + ")"; bt.setAttribute("data-t", tg); seg.appendChild(bt); });
      var drawE = function (tg) {
        var e = EV.tags[tg], pts = e.mean_path.map(function (v, i) { return [(i + EV.window[0] >= 0 ? "+" : "") + (i + EV.window[0]), v]; });
        var box = $("dpEv"); box.innerHTML = "";
        var opts = { zero: true, label: "Average cumulative move around " + tg + " events", yfmt: function (x) { return x + "%"; }, lab: 3, xlabels: [0, 5, 10, 15] };
        if (e.ci) opts.band = e.ci;
        box.appendChild(lineChart([{ pts: pts }], opts));
        var t = document.createElement("div");
        t.innerHTML = '<p class="dp-note">' + e.n + ' events. On event day the median move was ' + sg(e.day0_median_pct, 2, "%") + ", up on " + n(e.day0_up_share, 0) + "% of them; the typical size of the move was " + n(e.day0_abs_vs_typical, 1) + "× an ordinary day's. " +
          (e.ci ? "The shaded band is a 95% bootstrap interval across events." : "With fewer than 8 events no interval is drawn; read the individual cases below, not the average.") + "</p>" +
          '<table class="fp-table mono dp-table"><thead><tr><th>Event day</th><th>Move that day</th><th>+5 sessions</th></tr></thead><tbody>' +
          e.events.slice().reverse().map(function (x) { return "<tr><td>" + x.date + "</td><td>" + sg(x.day0_pct, 2, "%") + "</td><td>" + sg(x.plus5_pct, 2, "%") + "</td></tr>"; }).join("") + "</tbody></table>";
        box.appendChild(t);
      };
      seg.querySelectorAll("button").forEach(function (bt) { bt.addEventListener("click", function () { seg.querySelectorAll("button").forEach(function (x) { x.classList.toggle("is-active", x === bt); }); drawE(bt.getAttribute("data-t")); }); });
      drawE(tags[0]);
      ec.insertAdjacentHTML("beforeend", maths("event study", "<p>Path<sub>k</sub> = ln(C<sub>k</sub> ÷ C<sub>−1</sub>) − μ·(k+1), where C<sub>−1</sub> is the close before the event day (day 0) and μ is the long-run average daily log return. Events are averaged day by day; the band resamples whole events with replacement.</p><p>" + esc(EV.method) + " Event dates are listed in config/events.csv.</p>"));
    }
    $("dp2Foot").textContent = "Series used: " + Object.keys(D.meta.series).map(function (k) { return k + " " + D.meta.series[k].last; }).join(", ") + ".";
    root.hidden = !grid.children.length;
  }

  fetch("./deep/phase2.json" + V, { cache: "no-cache" }).then(function (r) { if (!r.ok) throw 0; return r.json(); })
    .then(function (d) { render(d);  if (window.FYF_DEEP_SET) FYF_DEEP_SET("deep2", d); }).catch(function () { /* stays hidden */ });
})();
