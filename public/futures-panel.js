// FYF Markets Terminal — NIFTY Futures Term Structure report panel.
// Reads ./futures/latest.json, history.json, lifecycle.json (published by the futures-eod workflow).
// Self-contained: if latest.json is missing or fails, the panel stays hidden and nothing else is affected.
(function () {
  "use strict";

  var V = "?v=" + Math.floor(Date.now() / 300000);
  var BASE = "./futures/";
  var D = { latest: null, history: null, life: null, long: null };
  var SPAN = "1y";
  var NS = "http://www.w3.org/2000/svg";

  function $(id) { return document.getElementById(id); }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function num(n, d) {
    if (n === null || n === undefined || isNaN(n)) return "—";
    return Number(n).toLocaleString("en-IN", { minimumFractionDigits: d, maximumFractionDigits: d });
  }
  function sgn(n, d, unit) {
    if (n === null || n === undefined || isNaN(n)) return "—";
    var v = Number(n);
    return (v > 0 ? "+" : v < 0 ? "−" : "") + num(Math.abs(v), d) + (unit || "");
  }
  function pct(n, d) { return (n === null || n === undefined || isNaN(n)) ? "—" : num(n, d) + "%"; }
  var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  function dShort(iso) {
    var p = String(iso || "").split("-");
    return p.length === 3 ? parseInt(p[2], 10) + " " + MON[parseInt(p[1], 10) - 1] : iso;
  }
  function dMonYr(iso) {
    var p = String(iso || "").split("-");
    return p.length === 3 ? MON[parseInt(p[1], 10) - 1] + " '" + p[0].slice(2) : iso;
  }
  function get(url) {
    return fetch(url + V, { cache: "no-cache" }).then(function (r) {
      if (!r.ok) throw new Error(url + " " + r.status);
      return r.json();
    });
  }

  // ---------- tiny SVG helpers ----------
  function el(name, attrs, text) {
    var e = document.createElementNS(NS, name);
    for (var k in attrs) if (attrs.hasOwnProperty(k)) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    return e;
  }
  function scale(d0, d1, r0, r1) {
    var span = d1 - d0 || 1;
    return function (v) { return r0 + (v - d0) / span * (r1 - r0); };
  }
  function niceTicks(lo, hi, n) {
    var span = hi - lo || 1, step = Math.pow(10, Math.floor(Math.log10(span / n)));
    var err = span / n / step;
    step *= err >= 7 ? 10 : err >= 3 ? 5 : err >= 1.5 ? 2 : 1;
    var t = [], v = Math.ceil(lo / step) * step;
    for (; v <= hi + 1e-9; v += step) t.push((Math.round(v / step) * step) || 0);
    return t;
  }
  function frame(w, h, label) {
    var s = el("svg", { viewBox: "0 0 " + w + " " + h, role: "img", "aria-label": label, "class": "fp-svg", preserveAspectRatio: "xMidYMid meet" });
    return s;
  }
  function yGrid(svg, ys, ticks, x0, x1, fmt) {
    ticks.forEach(function (t) {
      var y = ys(t);
      svg.appendChild(el("line", { x1: x0, x2: x1, y1: y, y2: y, "class": t === 0 ? "fp-zero" : "fp-grid" }));
      svg.appendChild(el("text", { x: x0 - 6, y: y + 3.5, "text-anchor": "end", "class": "fp-axis" }, fmt(t)));
    });
  }

  // ---------- chart 1: term structure today ----------
  function chartCurve(L) {
    var cs = L.contracts || [], w = 520, h = 230, m = { l: 44, r: 62, t: 18, b: 34 };
    var svg = frame(w, h, "Annualised futures premium by contract month compared with the repo rate");
    var vals = cs.map(function (c) { return c.ann_basis_pct; }).filter(function (v) { return v != null; });
    vals.push(L.repo_rate, 0);
    var lo = Math.min.apply(null, vals), hi = Math.max.apply(null, vals);
    lo = Math.min(0, lo - 0.5); hi = hi + 1;
    var ys = scale(lo, hi, h - m.b, m.t);
    yGrid(svg, ys, niceTicks(lo, hi, 4), m.l, w - m.r, function (t) { return t + "%"; });
    var slot = (w - m.l - m.r) / Math.max(cs.length, 1);
    // repo line
    var yr = ys(L.repo_rate);
    svg.appendChild(el("line", { x1: m.l, x2: w - m.r, y1: yr, y2: yr, "class": "fp-repo-line" }));
    svg.appendChild(el("text", { x: w - m.r + 6, y: yr - 2, "text-anchor": "start", "class": "fp-repo-label" }, "RBI repo"));
    svg.appendChild(el("text", { x: w - m.r + 6, y: yr + 11, "text-anchor": "start", "class": "fp-repo-label" }, num(L.repo_rate, 2) + "%"));
    cs.forEach(function (c, i) {
      var cx = m.l + slot * (i + 0.5), bw = Math.min(70, slot * 0.5);
      var isHead = c.rank === L.headline_rank;
      if (c.ann_basis_pct == null) {
        svg.appendChild(el("text", { x: cx, y: ys(0) - 8, "text-anchor": "middle", "class": "fp-na" }, "not shown"));
        svg.appendChild(el("text", { x: cx, y: ys(0) + 5, "text-anchor": "middle", "class": "fp-na-sub" }, "under 7 days"));
      } else {
        var y1 = ys(c.ann_basis_pct), y0 = ys(0);
        svg.appendChild(el("rect", {
          x: cx - bw / 2, y: Math.min(y1, y0), width: bw, height: Math.max(1, Math.abs(y0 - y1)),
          rx: 4, "class": isHead ? "fp-bar fp-bar-head" : "fp-bar"
        }));
        svg.appendChild(el("text", { x: cx, y: Math.min(y1, y0) - 6, "text-anchor": "middle", "class": "fp-val" }, num(c.ann_basis_pct, 2) + "%"));
      }
      svg.appendChild(el("text", { x: cx, y: h - 16, "text-anchor": "middle", "class": "fp-cat" }, c.month_abbr + (isHead ? " · headline" : "")));
      svg.appendChild(el("text", { x: cx, y: h - 4, "text-anchor": "middle", "class": "fp-cat-sub" }, c.dte + " days left"));
    });
    return svg;
  }

  // ---------- chart 2: what the premium is made of (waterfall) ----------
  function chartWalk(L, hc) {
    var w = 520, h = 230, m = { l: 44, r: 12, t: 20, b: 44 };
    var svg = frame(w, h, "Breakdown of the futures premium into interest, dividends and an unexplained remainder");
    if (hc.fair_value == null) return null;
    var S = L.spot_close, r = L.repo_rate, q = L.div_yield_used || 0, dte = hc.dte;
    var carry = S * r / 100 * dte / 365, div = -S * q / 100 * dte / 365, fair = carry + div;
    var resid = hc.premium_over_fair_pts, total = hc.basis_pts;
    var steps = [
      { k: "Interest at repo", v: carry, from: 0, to: carry, t: "delta" },
      { k: "Dividends missed", v: div, from: carry, to: fair, t: "delta" },
      { k: "Rough fair gap", v: fair, from: 0, to: fair, t: "sub" },
      { k: "Not explained", v: resid, from: fair, to: fair + resid, t: "delta" },
      { k: "Actual gap", v: total, from: 0, to: total, t: "total" }
    ];
    var all = [0];
    steps.forEach(function (s) { all.push(s.from, s.to); });
    var lo = Math.min.apply(null, all), hi = Math.max.apply(null, all), pad = (hi - lo) * 0.14 || 5;
    lo = Math.min(0, lo - pad * 0.4); hi += pad;
    var ys = scale(lo, hi, h - m.b, m.t);
    yGrid(svg, ys, niceTicks(lo, hi, 4), m.l, w - m.r, function (t) { return num(t, 0); });
    var slot = (w - m.l - m.r) / steps.length, bw = slot * 0.56;
    steps.forEach(function (s, i) {
      var cx = m.l + slot * (i + 0.5), ya = ys(s.from), yb = ys(s.to);
      var cls = s.t === "total" ? "fp-w-total" : s.t === "sub" ? "fp-w-sub" : (s.v >= 0 ? "fp-w-up" : "fp-w-down");
      svg.appendChild(el("rect", { x: cx - bw / 2, y: Math.min(ya, yb), width: bw, height: Math.max(1.5, Math.abs(ya - yb)), rx: 3, "class": cls }));
      if (i < steps.length - 1) {
        var nxt = steps[i + 1], lvl = s.t === "delta" ? s.to : s.to;
        if (nxt.t === "delta") svg.appendChild(el("line", { x1: cx + bw / 2, x2: cx + slot - bw / 2, y1: ys(lvl), y2: ys(lvl), "class": "fp-conn" }));
      }
      var top = Math.min(ya, yb);
      svg.appendChild(el("text", { x: cx, y: top - 5, "text-anchor": "middle", "class": "fp-val" }, (s.t === "delta" ? sgn(s.v, 1) : num(s.v, 1))));
      var parts = s.k.split(" ");
      var mid = Math.ceil(parts.length / 2);
      svg.appendChild(el("text", { x: cx, y: h - 24, "text-anchor": "middle", "class": "fp-cat" }, parts.slice(0, mid).join(" ")));
      svg.appendChild(el("text", { x: cx, y: h - 11, "text-anchor": "middle", "class": "fp-cat" }, parts.slice(mid).join(" ")));
    });
    svg._walk = { carry: carry, div: div, fair: fair, resid: resid, total: total };
    return svg;
  }

  // ---------- chart 3 & 4: history (annualised vs repo; gap over repo with band) ----------
  function timeAxis(svg, ser, xs, y, h, long) {
    var n = ser.length, last = "";
    var every = Math.max(1, Math.round(n / (long ? 8 : 6)));
    for (var i = 0; i < n; i += every) {
      var lab = long ? String(ser[i].date).slice(0, 4) : dMonYr(ser[i].date);
      if (lab === last) continue;
      last = lab;
      svg.appendChild(el("text", { x: xs(i), y: h - 8, "text-anchor": "middle", "class": "fp-axis" }, lab));
    }
  }
  function chartHistory(ser, mode, band, long) {
    var w = 520, h = 230, m = { l: 44, r: 14, t: 16, b: 30 };
    var svg = frame(w, h, mode === "ann" ? "Annualised futures premium and repo rate over time" : "Annualised premium minus repo rate over time");
    var pts = ser.filter(function (p) { return p.headline_ann_basis != null; });
    if (pts.length < 2) return null;
    var key = mode === "ann" ? "headline_ann_basis" : "excess_over_repo_pp";
    var vals = pts.map(function (p) { return p[key]; });
    if (mode === "ann") pts.forEach(function (p) { vals.push(p.repo_rate); });
    if (band && band.p25 != null) vals.push(band.p25, band.p75);
    if (mode === "gap") vals.push(0);
    var lo = Math.min.apply(null, vals), hi = Math.max.apply(null, vals), pad = (hi - lo) * 0.1 || 0.5;
    lo -= pad; hi += pad;
    var ys = scale(lo, hi, h - m.b, m.t), xs = scale(0, pts.length - 1, m.l, w - m.r);
    yGrid(svg, ys, niceTicks(lo, hi, 4), m.l, w - m.r, function (t) { return num(t, t % 1 ? 1 : 0) + (mode === "ann" ? "%" : ""); });
    if (mode === "gap" && band && band.p25 != null) {
      svg.appendChild(el("rect", { x: m.l, y: ys(band.p75), width: w - m.l - m.r, height: Math.max(1, ys(band.p25) - ys(band.p75)), "class": "fp-band" }));
    }
    var repoD = "";
    if (mode === "ann") {
      var d = "";
      pts.forEach(function (p, i) { var y = ys(p.repo_rate); d += (i ? "L" : "M") + xs(i).toFixed(1) + " " + y.toFixed(1); });
      repoD = d;
      var area = "";
      pts.forEach(function (p, i) { area += (i ? "L" : "M") + xs(i).toFixed(1) + " " + ys(p[key]).toFixed(1); });
      for (var j = pts.length - 1; j >= 0; j--) area += "L" + xs(j).toFixed(1) + " " + ys(pts[j].repo_rate).toFixed(1);
      svg.appendChild(el("path", { d: area + "Z", "class": "fp-area" }));
    }
    var line = "";
    pts.forEach(function (p, i) { line += (i ? "L" : "M") + xs(i).toFixed(1) + " " + ys(p[key]).toFixed(1); });
    // daily series: faint raw line + 5-session median on top (calmer, same data)
    var smooth = !long && pts.length >= 10;
    svg.appendChild(el("path", { d: line, "class": smooth ? "fp-line fp-line-faint" : "fp-line" }));
    if (smooth) {
      var sd = "";
      pts.forEach(function (p, i) {
        var win = pts.slice(Math.max(0, i - 4), i + 1).map(function (q) { return q[key]; }).sort(function (a, b) { return a - b; });
        var med = win.length % 2 ? win[(win.length - 1) / 2] : (win[win.length / 2 - 1] + win[win.length / 2]) / 2;
        sd += (i ? "L" : "M") + xs(i).toFixed(1) + " " + ys(med).toFixed(1);
      });
      svg.appendChild(el("path", { d: sd, "class": "fp-line fp-line-med" }));
    }
    if (mode === "ann") svg.appendChild(el("path", { d: repoD, "class": "fp-repo-path" }));
    var lastP = pts[pts.length - 1];
    svg.appendChild(el("circle", { cx: xs(pts.length - 1), cy: ys(lastP[key]), r: 4, "class": "fp-dot" }));
    timeAxis(svg, pts, xs, 0, h, long);
    // hover read-out
    var cap = el("g", { "class": "fp-hover", style: "display:none" });
    var vl = el("line", { y1: m.t, y2: h - m.b, "class": "fp-vline" });
    var hd = el("circle", { r: 3.5, "class": "fp-dot" });
    cap.appendChild(vl); cap.appendChild(hd);
    svg.appendChild(cap);
    svg._long = !!long; svg._pts = pts; svg._xs = xs; svg._ys = ys; svg._key = key; svg._w = w; svg._m = m; svg._cap = cap; svg._vl = vl; svg._hd = hd;
    return svg;
  }
  function attachHover(svg, readout, mode) {
    if (!svg || !svg._pts) return;
    function move(ev) {
      var r = svg.getBoundingClientRect();
      var px = ((ev.touches ? ev.touches[0].clientX : ev.clientX) - r.left) / r.width * svg._w;
      var best = 0, bd = 1e9;
      svg._pts.forEach(function (p, i) { var d = Math.abs(svg._xs(i) - px); if (d < bd) { bd = d; best = i; } });
      var p = svg._pts[best], x = svg._xs(best), y = svg._ys(p[svg._key]);
      svg._cap.style.display = "";
      svg._vl.setAttribute("x1", x); svg._vl.setAttribute("x2", x);
      svg._hd.setAttribute("cx", x); svg._hd.setAttribute("cy", y);
      readout.textContent = (svg._long ? "week ending " + p.date : dShort(p.date)) + " · " + (mode === "ann"
        ? "premium " + num(p.headline_ann_basis, 2) + "% a year vs repo " + num(p.repo_rate, 2) + "%"
        : "gap over repo " + sgn(p.excess_over_repo_pp, 2, " pp"));
    }
    function leave() { svg._cap.style.display = "none"; readout.textContent = readout.getAttribute("data-default") || ""; }
    svg.addEventListener("mousemove", move); svg.addEventListener("touchmove", move, { passive: true });
    svg.addEventListener("mouseleave", leave); svg.addEventListener("touchend", leave);
  }

  // ---------- chart 5: lifecycle ----------
  function chartLife(life, L) {
    if (!life || !life.median_path || life.median_path.length < 8) return null;
    var w = 520, h = 230, m = { l: 44, r: 14, t: 16, b: 34 };
    var svg = frame(w, h, "Median futures premium by days left to expiry across recent contracts");
    var mp = life.median_path.filter(function (p) { return p.n >= 3 && p.dte <= 62; }).sort(function (a, b) { return b.dte - a.dte; });
    if (mp.length < 8) return null;
    var cur = null;
    (life.contracts || []).forEach(function (c) { if (c.expiry_date === L.contracts[0].expiry_date) cur = c; });
    var vals = mp.map(function (p) { return p.median_basis_pts; }).concat([0]);
    if (cur) cur.points.forEach(function (p) { if (p.dte <= 62) vals.push(p.basis_pts); });
    var lo = Math.min.apply(null, vals), hi = Math.max.apply(null, vals), pad = (hi - lo) * 0.1 || 5;
    lo -= pad; hi += pad;
    var xs = scale(62, 0, m.l, w - m.r), ys = scale(lo, hi, h - m.b, m.t);
    yGrid(svg, ys, niceTicks(lo, hi, 4), m.l, w - m.r, function (t) { return num(t, 0); });
    [60, 45, 30, 15, 0].forEach(function (t) {
      svg.appendChild(el("text", { x: xs(t), y: h - 16, "text-anchor": "middle", "class": "fp-axis" }, t));
    });
    svg.appendChild(el("text", { x: (m.l + w - m.r) / 2, y: h - 3, "text-anchor": "middle", "class": "fp-axis" }, "days left to expiry"));
    var d = "";
    mp.forEach(function (p, i) { d += (i ? "L" : "M") + xs(p.dte).toFixed(1) + " " + ys(p.median_basis_pts).toFixed(1); });
    svg.appendChild(el("path", { d: d, "class": "fp-line fp-line-muted" }));
    if (cur) {
      var pts = cur.points.filter(function (p) { return p.dte <= 62; }).sort(function (a, b) { return b.dte - a.dte; });
      var d2 = "";
      pts.forEach(function (p, i) { d2 += (i ? "L" : "M") + xs(p.dte).toFixed(1) + " " + ys(p.basis_pts).toFixed(1); });
      if (pts.length > 1) svg.appendChild(el("path", { d: d2, "class": "fp-line" }));
      var lp = pts[pts.length - 1];
      if (lp) svg.appendChild(el("circle", { cx: xs(lp.dte), cy: ys(lp.basis_pts), r: 4, "class": "fp-dot" }));
    }
    return svg;
  }

  // ---------- assemble ----------
  function card(title, sub, inner, id) {
    var c = document.createElement("div");
    c.className = "fp-card"; if (id) c.id = id;
    c.innerHTML = '<div class="fp-card-h"><h3>' + esc(title) + '</h3><p>' + esc(sub) + '</p></div>';
    if (inner) c.appendChild(inner);
    return c;
  }
  function placeholder(msg) {
    var d = document.createElement("div"); d.className = "fp-empty"; d.textContent = msg; return d;
  }
  function stat(label, value, sub, cls) {
    return '<div class="fp-kpi ' + (cls || "") + '"><span>' + esc(label) + '</span><strong class="mono">' + value + '</strong><small>' + sub + '</small></div>';
  }


  function quart(vals) {
    var v = vals.slice().sort(function (a, b) { return a - b; });
    function q(p) { var i = (v.length - 1) * p, lo = Math.floor(i), hi = Math.ceil(i); return v[lo] + (v[hi] - v[lo]) * (i - lo); }
    return v.length >= 20 ? { p25: q(0.25), p75: q(0.75) } : { p25: null, p75: null };
  }
  function drawHistory(c3, c4, L, ser) {
    var useLong = SPAN === "max" && D.long && D.long.series && D.long.series.length > 50;
    var data, band, s3, s4, note;
    if (useLong) {
      data = D.long.series.filter(function (p) { return p.ann != null; }).map(function (p) {
        return { date: p.date, headline_ann_basis: p.ann, repo_rate: p.repo, excess_over_repo_pp: p.gap };
      });
      band = quart(data.map(function (p) { return p.excess_over_repo_pp; }).filter(function (v) { return v != null; }));
      note = "one point per week since " + D.long.start.slice(0, 4);
    } else {
      data = ser; band = { p25: L.p25_excess_1y, p75: L.p75_excess_1y }; note = "daily, past year; the bold line is the 5-session median, the faint line the daily value";
    }
    var enough = data.filter(function (p) { return p.headline_ann_basis != null; }).length >= 20;
    function setCard(c, title, sub, inner, readout) {
      c.innerHTML = '<div class="fp-card-h"><h3>' + esc(title) + '</h3><p>' + esc(sub) + '</p></div>';
      c.appendChild(inner);
      if (readout) c.appendChild(readout);
    }
    if (!enough) {
      var msg = "History is still building (" + ser.length + " session" + (ser.length === 1 ? "" : "s") + " stored). These charts appear once the backfill has run.";
      setCard(c3, "Premium vs repo", "Annualised premium and the RBI repo rate over time", placeholder(msg));
      setCard(c4, "Gap over repo, in context", "Where today's gap sits in the past year", placeholder(msg));
      return;
    }
    s3 = chartHistory(data, "ann", null, useLong); s4 = chartHistory(data, "gap", band, useLong);
    function ro() { var r = document.createElement("div"); r.className = "fp-readout mono"; r.setAttribute("data-default", "Hover or touch the chart for values"); r.textContent = r.getAttribute("data-default"); return r; }
    var r3 = ro(), r4 = ro();
    setCard(c3, useLong ? "Premium vs repo, since " + D.long.start.slice(0, 4) : "Premium vs repo, past year",
      "Shaded area is the premium above the policy rate (" + note + "). The headline contract rolls to the next month in the last week.", s3, r3);
    setCard(c4, useLong ? "Gap over repo, whole record" : "Gap over repo, in context",
      "Annualised premium minus repo; the band covers the middle half of the days shown (" + note + ")", s4, r4);
    attachHover(s3, r3, "ann"); attachHover(s4, r4, "gap");
  }

  function render() {
    var L = D.latest, ser = (D.history && D.history.series) || [];
    var root = $("futuresPanel"); if (!root) return;
    var hc = L.contracts.filter(function (c) { return c.rank === L.headline_rank; })[0] || L.contracts[0];
    var W = L.wording || {};

    $("futKicker").textContent = "DERIVATIVES · NSE END-OF-DAY · " + (L.trade_date_human || L.trade_date).toUpperCase();
    var pill = $("futState");
    pill.textContent = L.state_label || "";
    pill.className = "tm-val-zone-badge mono fp-state fp-state-" + String(L.state_label || "").toLowerCase().replace(/[^a-z]+/g, "-");

    var stale = $("futStale");
    if (L.stale && W.stale_banner) { stale.textContent = W.stale_banner; stale.hidden = false; } else { stale.hidden = true; }

    $("futLead").textContent = W.live_sentence || "";

    // KPI strip
    var n1 = L.n_1y || 0, minObs = 120;
    var pctTxt, pctSub;
    if (L.pct_1y != null) {
      pctTxt = num(L.pct_1y, 0) + "th";
      pctSub = "of the past " + n1 + " sessions were at or below today's gap" + (L.pct_all != null ? " · " + num(L.pct_all, 0) + "th across the whole record" : "");
    } else {
      pctTxt = "Building";
      pctSub = n1 + " of " + minObs + " sessions needed for a percentile";
    }
    $("futKpis").innerHTML =
      stat("Annualised premium", pct(hc.ann_basis_pct, 2), L.headline_5d_median != null ? "5-day median " + num(L.headline_5d_median, 2) + "% · " + esc(hc.month_abbr) + " contract" : esc(hc.month_abbr) + " contract · " + hc.dte + " days left") +
      stat("RBI repo rate", pct(L.repo_rate, 2), "in force since " + esc(L.repo_effective_human || "")) +
      stat("Gap over repo", sgn(hc.excess_over_repo_pp, 2, " pp"), "premium % a year minus repo %") +
      stat("Where this gap sits", pctTxt, pctSub);

    // charts
    var grid = $("futGrid"); grid.innerHTML = "";

    grid.appendChild(card("The curve today", "Annualised premium of each contract against the repo rate", chartCurve(L)));

    var walk = chartWalk(L, hc);
    grid.appendChild(card("What the premium is made of",
      esc0(hc.month_abbr) + " contract, in index points: simple interest and dividend model vs the actual gap",
      walk || placeholder("Fair-value walk needs a dividend-yield assumption.")));

    var c3 = card("", "", null), c4 = card("", "", null);
    c3.classList.add("fp-hist"); c4.classList.add("fp-hist");
    grid.appendChild(c3); grid.appendChild(c4);
    drawHistory(c3, c4, L, ser);

    var life = chartLife(D.life, L);
    grid.appendChild(card("Life of a contract",
      "Median premium path as expiry approaches (grey), with the current contract in teal",
      life || placeholder("Needs about a year of history across several expiries.")));

    // spreads + rollover + lot card
    var side = document.createElement("div"); side.className = "fp-card";
    var sp = (L.calendar_spreads || []).map(function (s) {
      return '<div class="fp-row"><span>' + esc(s.pair) + '</span><strong class="mono">' + sgn(s.spread_pts, 2, " pts") + '</strong><small>' +
        num(s.spread_pct, 3) + '% over ' + s.days_between + ' days' + (s.ann_spread_pct != null ? ' · ' + num(s.ann_spread_pct, 2) + '% a year' : '') + '</small></div>';
    }).join("");
    var roll = L.rollover_pct != null
      ? '<div class="fp-row"><span>Open interest in next month</span><strong class="mono">' + num(L.rollover_pct, 1) + '%</strong><small>' +
        (L.rollover_median_12_expiries != null ? 'median at this point in last 12 expiries: ' + num(L.rollover_median_12_expiries, 1) + '%' : 'rollover week') + '</small></div>'
      : "";
    side.innerHTML = '<div class="fp-card-h"><h3>Spreads &amp; positioning</h3><p>Price gaps between neighbouring months and where open interest sits</p></div>' +
      sp + roll +
      '<div class="fp-row"><span>Open interest, all three months</span><strong class="mono">' + num(L.total_oi, 0) + '</strong><small>' +
      (L.oi_change_pct != null ? sgn(L.oi_change_pct, 2, "%") + ' on the previous session' : '') + '</small></div>' +
      '<div class="fp-row"><span>One lot</span><strong class="mono">₹' + num(L.one_lot_value_lakh, 2) + ' lakh</strong><small>' + L.lot_size + ' units × ' + esc(hc.month_abbr) + ' settle</small></div>';
    grid.appendChild(side);

    // table
    var rows = L.contracts.map(function (c) {
      return '<tr' + (c.rank === L.headline_rank ? ' class="is-head"' : '') + '><th scope="row">' + esc(c.month_abbr) + ' <small>' + esc(c.expiry_label) + '</small></th>' +
        '<td>' + c.dte + '</td><td>' + num(c.settle_price, 2) + '</td><td>' + sgn(c.basis_pts, 2) + '</td><td>' + sgn(c.basis_pct, 3, "%") + '</td>' +
        '<td>' + (c.ann_basis_pct != null ? num(c.ann_basis_pct, 2) + "%" : "—") + '</td><td>' + (c.excess_over_repo_pp != null ? sgn(c.excess_over_repo_pp, 2, " pp") : "—") + '</td>' +
        '<td>' + (c.fair_value != null ? num(c.fair_value, 2) : "—") + '</td><td>' + (c.premium_over_fair_pts != null ? sgn(c.premium_over_fair_pts, 2) : "—") + '</td></tr>';
    }).join("");
    $("futTable").innerHTML = '<thead><tr><th>Contract</th><th>Days left</th><th>Settle</th><th>Gap, pts</th><th>Gap %</th><th>Per year</th><th>Over repo</th><th>Rough fair value</th><th>Over fair, pts</th></tr></thead><tbody>' + rows + '</tbody>';

    // reading notes (descriptive only)
    var notes = [];
    if (walk && walk._walk) {
      var w = walk._walk;
      notes.push("Of the " + num(Math.abs(hc.basis_pts), 1) + "-point gap on the " + hc.month_full + " contract, about " + num(w.carry, 1) + " points is simple interest at the repo rate over " + hc.dte + " days and " + num(Math.abs(w.div), 1) + " points is the dividends the futures buyer does not receive (at a " + num(L.div_yield_used, 2) + "% dividend yield). That leaves " + sgn(w.resid, 1) + " points that this simple model does not explain.");
    }
    var anns = L.contracts.filter(function (c) { return c.ann_basis_pct != null; });
    if (anns.length >= 2) {
      var a0 = anns[0], aN = anns[anns.length - 1], diff = aN.ann_basis_pct - a0.ann_basis_pct;
      notes.push("Annualised, the " + aN.month_abbr + " contract carries " + num(aN.ann_basis_pct, 2) + "% against " + num(a0.ann_basis_pct, 2) + "% for " + a0.month_abbr + (Math.abs(diff) < 0.15 ? " — the curve is close to flat." : diff > 0 ? " — the curve rises with distance." : " — the curve falls with distance."));
    }
    if (L.pct_1y != null) {
      notes.push("The current gap over repo, " + sgn(hc.excess_over_repo_pp, 2, " pp") + ", is higher than or equal to the gap on " + num(L.pct_1y, 0) + "% of the past " + n1 + " sessions. The near-month future closed below the index on " + L.discount_days_1y + " of " + L.discount_obs_1y + " sessions in that period.");
    }
    notes.push("The repo rate moved to " + num(L.repo_rate, 2) + "% on " + (L.repo_effective_human || "its last change") + ". When the repo rate changes, the same premium means a different gap over repo, which is why this page measures the gap rather than the premium alone.");
    $("futNotes").innerHTML = notes.map(function (n) { return "<li>" + esc(n) + "</li>"; }).join("");

    $("futSource").textContent = "Source: NSE F&O end-of-day file and NSE index close; RBI repo rate. Dividend yield " + num(L.div_yield_used, 2) + "% is the " + (L.div_yield_source || "assumed figure") + " as of " + (L.div_yield_as_of || "—") + ", held fixed between manual updates. Settlement prices are used for futures; annualised figures use actual days over a 365-day year and are hidden inside 7 days of expiry.";

    var tb = $("futToolbar");
    if (tb && D.long && D.long.series && D.long.series.length > 50) {
      tb.hidden = false;
      var meta = $("futSpanNote"); if (meta) meta.textContent = num(D.long.sessions, 0) + " sessions since " + D.long.start;
    }
    root.hidden = false;
  }
  function esc0(s) { return String(s); }

  // ---------- drawer ----------
  function openDrawer() {
    var L = D.latest; if (!L || !$("insightDrawer")) return;
    var P = (L.wording && L.wording.main_popup) || {};
    var hc = L.contracts.filter(function (c) { return c.rank === L.headline_rank; })[0] || L.contracts[0];
    var metrics = [
      ["Contract", esc(hc.month_full) + " · " + hc.dte + " days"],
      ["Gap to index", sgn(hc.basis_pts, 2, " pts")],
      ["Annualised", pct(hc.ann_basis_pct, 2)],
      ["RBI repo", pct(L.repo_rate, 2)]
    ].map(function (x) { return '<div class="tm-dm-box"><span>' + x[0] + '</span><strong class="mono">' + x[1] + '</strong></div>'; }).join("");
    var small = L.wording && L.wording.small_popups || {};
    var extra = [small.rough_fair_value, small.calendar_spread, small.rollover].filter(Boolean)
      .map(function (t) { return "<p>" + esc(t) + "</p>"; }).join("");
    $("drawerKicker").textContent = P.kicker || "FUTURES TERM STRUCTURE";
    $("drawerTitle").textContent = P.title || "Futures Premium Explained";
    $("drawerBody").innerHTML =
      '<div class="tm-drawer-metrics">' + metrics + '</div>' +
      '<div class="tm-drawer-section"><h4>What you are looking at</h4><p>' + esc(P.live_paragraph) + '</p></div>' +
      '<div class="tm-drawer-section"><h4>Why the headline can mislead</h4><p>' + esc(P.why_misleads) + '</p></div>' +
      '<div class="tm-drawer-section"><h4>How the mechanism works</h4><p>' + esc(P.how_it_works) + '</p></div>' +
      (extra ? '<div class="tm-drawer-section"><h4>The other panels</h4>' + extra + '</div>' : '') +
      '<div class="tm-drawer-question">' + esc(P.question_to_keep) + '</div>' +
      (P.guide_url ? '<a class="tm-drawer-guide-link" href="' + esc(P.guide_url) + '">' + esc(P.guide_label || "Read the full guide →") + '</a>' : '') +
      '<div class="tm-drawer-boundary"><strong>Where personal context matters:</strong> ' + esc(P.personal_context_note) + '</div>';
    $("drawerBackdrop").hidden = false;
    $("insightDrawer").classList.add("is-open");
    $("insightDrawer").setAttribute("aria-hidden", "false");
  }

  function wire() {
    ["futCue", "futLead"].forEach(function (id) {
      var n = $(id); if (n) n.addEventListener("click", openDrawer);
    });
    document.querySelectorAll("[data-fp-span]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        SPAN = btn.getAttribute("data-fp-span");
        document.querySelectorAll("[data-fp-span]").forEach(function (x) { x.classList.toggle("is-active", x === btn); });
        var cards = document.querySelectorAll(".fp-hist");
        if (cards.length === 2) drawHistory(cards[0], cards[1], D.latest, (D.history && D.history.series) || []);
      });
    });
    var b = $("futOpen"); if (b) b.addEventListener("click", function (e) { e.stopPropagation(); openDrawer(); });
  }

  // ---------- boot ----------
  get(BASE + "latest.json").then(function (l) {
    if (!l || !l.contracts || !l.contracts.length) throw new Error("empty");
    D.latest = l;
    return Promise.all([
      get(BASE + "history.json").catch(function () { return null; }),
      get(BASE + "lifecycle.json").catch(function () { return null; }),
      get(BASE + "history_long.json").catch(function () { return null; })
    ]);
  }).then(function (r) {
    D.history = r[0]; D.life = r[1]; D.long = r[2];
    render(); wire();
  }).catch(function () { /* panel stays hidden */ });
})();
