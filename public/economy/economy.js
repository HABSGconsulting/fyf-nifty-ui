(function () {
  "use strict";
  var node = document.getElementById("econContent");
  if (!node) return;
  var C = JSON.parse(node.textContent), U = C.ui, DATA = {}, lastFocus = null;

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function fmtDate(iso) { var p = (iso || "").split("-"); return p.length === 3 ? (+p[2]) + " " + U.months[+p[1] - 1] + " " + p[0] : iso; }
  function fmtNum(v, d) { return Number(v).toLocaleString("en-IN", { minimumFractionDigits: d == null ? 2 : d, maximumFractionDigits: d == null ? 2 : d }); }
  function chg(v, kind) { return v === null || v === undefined ? null : (v > 0 ? "+" : "") + (kind === "abs" ? fmtNum(v, Math.abs(v) >= 100 ? 0 : 2) : v.toFixed(2) + (kind === "pp" ? U.pp : "%")); }
  function $(id) { return document.getElementById(id); }

  function spark(vals) {
    if (!vals || vals.length < 3) return "";
    var w = 300, h = 44, lo = Math.min.apply(null, vals), hi = Math.max.apply(null, vals), r = hi - lo || 1;
    var pts = vals.map(function (v, i) { return [(i / (vals.length - 1)) * w, h - 4 - ((v - lo) / r) * (h - 8)]; });
    var line = pts.map(function (p) { return p[0].toFixed(1) + "," + p[1].toFixed(1); }).join(" ");
    return '<svg viewBox="0 0 ' + w + " " + h + '" preserveAspectRatio="none" aria-hidden="true"><polygon points="0,' + h + " " + line + " " + w + "," + h + '" class="sp-fill"/><polyline points="' + line + '" class="sp-line"/></svg>';
  }

  function paintCards() {
    Object.keys(DATA).forEach(function (k) {
      var x = DATA[k], card = document.querySelector('[data-ind="' + k + '"]');
      if (!card) return;
      var chips = [];
      if (k === "repo" && x.last_move_pp !== null && x.last_move_pp !== undefined) {
        chips.push(x.last_move_pp === 0 ? U.nochg : U.m_lastmove + " " + (x.last_move_pp > 0 ? "+" : "") + x.last_move_pp.toFixed(2) + U.pp);
      } else {
        if (chg(x.chg_1m, x.chg_kind)) chips.push(U.c1m + " " + chg(x.chg_1m, x.chg_kind));
        if (chg(x.chg_1y, x.chg_kind)) chips.push(U.c1y + " " + chg(x.chg_1y, x.chg_kind));
      }
      var unit = U_unit(k);
      var wk = C.inds[k] && C.inds[k].weekly_note && U.weekly_note;
      card.querySelector("[data-val]").innerHTML = '<span class="econ-big">' + fmtNum(x.value, x.decimals) + "<small>" + esc(unit) + "</small>" + (wk ? '<sup class="econ-ast" aria-hidden="true">*</sup>' : "") + "</span>" +
        '<span class="econ-sub">' + U.asof_prefix + " " + fmtDate(x.asof) + (chips.length ? " · " + chips.join(" · ") : "") + "</span>" +
        (x.stale ? '<span class="econ-warn">' + esc(U.stale) + "</span>" : "") +
        (x.note_key === "verify" ? '<span class="econ-warn">' + esc(U.verify) + "</span>" : "") +
        (wk ? '<span class="econ-footnote">' + esc(U.weekly_note.replace("{date}", fmtDate(x.asof))) + "</span>" : "");
      card.querySelector("[data-spark]").innerHTML = spark(x.spark);
      card.classList.add("has-data");
      var s = document.querySelector('[data-strip="' + k + '"]');
      if (s) { s.hidden = false; s.querySelector("[data-sval]").textContent = fmtNum(x.value, x.decimals) + (C.inds[k].unit.indexOf("%") === 0 ? "%" : ""); }
    });
    var strip = $("econStrip");
    if (strip && strip.querySelectorAll("[data-strip]:not([hidden])").length < 2) strip.hidden = true;
  }
  function U_unit(k) { return C.inds[k].unit; }

  function nowSentence(k, x) {
    if (!x) return U.pending_drawer;
    if (k === "repo") return U.now_repo.replace("{v}", fmtNum(x.value)).replace("{date}", fmtDate(x.asof)).replace("{mv}", x.last_move_pp === null || x.last_move_pp === undefined ? "—" : (x.last_move_pp > 0 ? "+" : "") + x.last_move_pp.toFixed(2));
    var base = { v: fmtNum(x.value, x.decimals), unit: U_unit(k), date: fmtDate(x.asof) };
    var c1m = chg(x.chg_1m, x.chg_kind), c1y = chg(x.chg_1y, x.chg_kind);
    if (c1m && c1y) return U.now.replace("{v}", base.v).replace("{unit}", base.unit).replace("{date}", base.date).replace("{c1m}", c1m).replace("{c1y}", c1y);
    return U.now_nohist.replace("{v}", base.v).replace("{unit}", base.unit).replace("{date}", base.date);
  }

  function metrics(k, x) {
    if (!x) return "";
    var m = [[U.m_latest, fmtNum(x.value, x.decimals) + " " + C.inds[k].unit.split(",")[0]]];
    if (k === "repo") {
      m.push([U.m_since, fmtDate(x.asof)]);
      if (x.last_move_pp !== null && x.last_move_pp !== undefined) m.push([U.m_lastmove, (x.last_move_pp > 0 ? "+" : "") + x.last_move_pp.toFixed(2) + U.pp]);
    } else {
      m.push([U.m_asof, fmtDate(x.asof)]);
      if (chg(x.chg_1m, x.chg_kind)) m.push([U.m_1m, chg(x.chg_1m, x.chg_kind)]);
      if (chg(x.chg_1y, x.chg_kind)) m.push([U.m_1y, chg(x.chg_1y, x.chg_kind)]);
    }
    if (x.breakdown) Object.keys(x.breakdown).forEach(function (b) { if (C.breakdown[b]) m.push([C.breakdown[b], fmtNum(x.breakdown[b], 0)]); });
    return '<div class="econ-dm">' + m.map(function (a) { return "<div><span>" + esc(a[0]) + "</span><strong>" + esc(a[1]) + "</strong></div>"; }).join("") + "</div>";
  }

  // A card with no live figure is not shown at all, and a section whose cards are all hidden goes with them.
  // They come back by themselves the day the figure exists. If the data file cannot be read, nothing is hidden.
  function hideEmpty() {
    document.querySelectorAll(".econ-card[data-ind]").forEach(function (c) { c.hidden = !DATA[c.getAttribute("data-ind")]; });
    document.querySelectorAll(".econ-strip-item[data-strip]").forEach(function (b) { if (!DATA[b.getAttribute("data-strip")]) b.hidden = true; });
    document.querySelectorAll(".econ-sec").forEach(function (sec) {
      var cards = sec.querySelectorAll(".econ-card[data-ind]");
      if (cards.length && !sec.querySelector(".econ-card[data-ind]:not([hidden])")) {
        sec.hidden = true;
        document.querySelectorAll('.econ-jump a[href="#' + sec.id + '"]').forEach(function (a) { a.hidden = true; });
      }
    });
  }

  function guideBlock(guides) {
    if (!guides.length) return "";
    var h = '<a class="econ-guide-cta" href="' + guides[0].href + '">' + esc(U.guide_cta.replace("{title}", guides[0].title)) + "</a>";
    if (guides.length > 1) h += '<div class="econ-related"><h4>' + esc(U.related) + "</h4><ul>" + guides.slice(1).map(function (g) { return '<li><a href="' + g.href + '">' + esc(g.title) + "</a></li>"; }).join("") + "</ul></div>";
    return h;
  }

  function open(kicker, title, html) {
    lastFocus = document.activeElement;
    $("econDrawerKicker").textContent = kicker;
    $("econDrawerTitle").textContent = title;
    $("econDrawerBody").innerHTML = html;
    $("econDrawerBody").scrollTop = 0;
    $("econBackdrop").hidden = false;
    $("econDrawer").classList.add("is-open");
    $("econDrawer").setAttribute("aria-hidden", "false");
    $("econDrawerClose").focus();
  }
  function close() {
    $("econBackdrop").hidden = true;
    $("econDrawer").classList.remove("is-open");
    $("econDrawer").setAttribute("aria-hidden", "true");
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  function contextBlock(k, x) {
    var v = x && x.spark; if (!v || v.length < 4) return "";
    var lo = Math.min.apply(null, v), hi = Math.max.apply(null, v), last = v[v.length - 1], first = v[0], r = hi - lo || 1, dd = x.decimals, f = function (n) { return fmtNum(n, dd); };
    var frac = (last - lo) / r, pos = frac >= 0.67 ? U.ctx_hi : frac <= 0.33 ? U.ctx_lo : U.ctx_mid, dl = last - first;
    var tr = Math.abs(dl) < 0.05 * r ? U.ctx_flat : dl > 0 ? U.ctx_up : U.ctx_dn;
    var w = 300, h = 90, pl = 4, pts = v.map(function (a, i) { return [pl + i / (v.length - 1) * (w - 2 * pl), 8 + (1 - (a - lo) / r) * (h - 22)]; });
    var svg = '<svg viewBox="0 0 ' + w + " " + h + '" class="econ-ctx-ch" role="img" aria-label="' + esc(U.h_ctx) + '"><line x1="0" x2="' + w + '" y1="8" y2="8" class="econ-grid-ln"/><line x1="0" x2="' + w + '" y1="' + (h - 14) + '" y2="' + (h - 14) + '" class="econ-grid-ln"/>' +
      '<polyline points="' + pts.map(function (p) { return p[0].toFixed(1) + "," + p[1].toFixed(1); }).join(" ") + '" fill="none" stroke="#0f766e" stroke-width="2"/><circle cx="' + pts[pts.length - 1][0] + '" cy="' + pts[pts.length - 1][1] + '" r="3.5" fill="#b45309"/>' +
      '<text x="' + (w - 2) + '" y="6" text-anchor="end" class="econ-ax">' + f(hi) + '</text><text x="' + (w - 2) + '" y="' + (h - 3) + '" text-anchor="end" class="econ-ax">' + f(lo) + "</text></svg>";
    return '<div class="econ-ds"><h4>' + esc(U.h_ctx) + "</h4>" + svg + "<p>" + esc(U.ctx_range.replace("{n}", v.length).replace("{lo}", f(lo)).replace("{hi}", f(hi)).replace("{v}", f(last)).replace("{pos}", pos)) + " " +
      esc(tr.replace("{first}", f(first)).replace("{d}", f(Math.abs(dl)))) + '</p><p class="econ-ctx-n">' + esc(U.ctx_note) + "</p></div>";
  }
  function openIndicator(k) {
    var i = C.inds[k], x = DATA[k];
    var h = metrics(k, x) +
      '<div class="econ-ds"><h4>' + esc(U.h_what) + "</h4><p>" + esc(i.what) + "</p><p>" + esc(nowSentence(k, x)) + "</p></div>" + contextBlock(k, x) +
      '<div class="econ-ds"><h4>' + esc(U.h_mislead) + "</h4><p>" + esc(i.caution) + "</p></div>" +
      '<div class="econ-ds"><h4>' + esc(U.h_mech) + "</h4><p>" + esc(i.mechanism) + "</p></div>" +
      '<div class="econ-q">' + esc(i.prompt) + "</div>" + guideBlock(i.guides) +
      '<p class="econ-srcline">' + esc(U.source_line.replace("{src}", i.source)) + (i.sourceUrl ? ' <a href="' + esc(i.sourceUrl) + '" target="_blank" rel="noopener">↗</a>' : "") + "</p>" +
      '<div class="econ-boundary">' + U.boundary + "</div>";
    open((U.kicker_ind + " · " + i.section).toUpperCase(), i.title, h);
  }
  function openSection(id) {
    var s = C.secs[id];
    open(U.kicker_sec.toUpperCase(), s.title, '<div class="econ-ds"><h4>' + esc(U.sec_what) + "</h4><p>" + esc(s.blurb) + "</p></div>" + guideBlock(s.guides) + '<div class="econ-boundary">' + U.boundary + "</div>");
  }
  function openMethod() {
    var m = C.method;
    var h = '<div class="econ-ds"><p>' + esc(U.method_p1) + "</p><p>" + esc(U.method_p2) + "</p></div>" +
      '<div class="econ-related"><h4>' + esc(U.method_guides) + "</h4><ul>" + m.guides.map(function (g) { return '<li><a href="' + g.href + '">' + esc(g.title) + "</a></li>"; }).join("") + "</ul></div>" +
      '<div class="econ-related"><h4>' + esc(U.method_sources) + "</h4><ul>" + m.sources.map(function (s) { return "<li>" + (s.url ? '<a href="' + esc(s.url) + '" target="_blank" rel="noopener">' + esc(s.name) + " ↗</a>" : esc(s.name)) + "</li>"; }).join("") + "</ul></div>" +
      '<div class="econ-boundary">' + U.boundary + "</div>";
    open(U.method_kicker.toUpperCase(), U.method_title, h);
  }

  document.addEventListener("click", function (ev) {
    var ib = ev.target.closest("[data-insight]");
    if (ib && INSIGHT[ib.getAttribute("data-insight")]) { var I = INSIGHT[ib.getAttribute("data-insight")]; return open(I.kick.toUpperCase(), I.title, I.html); }
    var c = ev.target.closest("[data-ind]"), s = ev.target.closest("[data-sec]"), st = ev.target.closest("[data-strip]");
    if (ev.target.closest("#econMethodBtn")) return openMethod();
    if (s) return openSection(s.getAttribute("data-sec"));
    if (st) return openIndicator(st.getAttribute("data-strip"));
    if (c && !ev.target.closest("a")) return openIndicator(c.getAttribute("data-ind"));
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape") return close();
    if ((ev.key === "Enter" || ev.key === " ") && ev.target.matches && ev.target.matches(".econ-card")) { ev.preventDefault(); openIndicator(ev.target.getAttribute("data-ind")); }
  });
  $("econBackdrop").addEventListener("click", close);
  $("econDrawerClose").addEventListener("click", close);

  fetch("/economy/data.json", { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
    if (!d || !d.indicators) return;
    DATA = d.indicators; paintCards(); hideEmpty(); placeConns();
    var el = $("econAsOf");
    if (el && d.generated) { el.hidden = false; el.textContent = U.built.replace("{date}", fmtDate(d.generated.slice(0, 10))); }
  }).catch(function () { /* cards keep their pending state */ });

  // ---- "How the pieces connect": history charts built from /economy/links.json, text from #econLinksText ----
  var LCOL = ["#0f766e", "#b45309", "#475569"];
  function lineChart(P, L) {
    var w = 640, h = 230, pl = 44, pr = P.dual ? 44 : 14, pt = 12, pb = 24, n = P.months.length;
    function rng(vals) { var v = vals.filter(function (x) { return x !== null && x !== undefined; }); var lo = Math.min.apply(null, v), hi = Math.max.apply(null, v); if (lo === hi) { lo -= 1; hi += 1; } var pad = (hi - lo) * 0.06; return [lo - pad, hi + pad]; }
    var groups = P.dual ? [[P.series[0]], [P.series[1]]] : [P.series];
    var rs = groups.map(function (g) { return rng([].concat.apply([], g.map(function (x) { return x.values; }))); });
    function X(i) { return pl + (i / (n - 1)) * (w - pl - pr); }
    function Y(v, r) { return pt + (1 - (v - r[0]) / (r[1] - r[0])) * (h - pt - pb); }
    var svg = '<svg viewBox="0 0 ' + w + " " + h + '" role="img" class="econ-ch" aria-label="' + esc(P.title) + '">';
    for (var t = 0; t <= 4; t++) {
      var gy = pt + (t / 4) * (h - pt - pb);
      svg += '<line x1="' + pl + '" x2="' + (w - pr) + '" y1="' + gy + '" y2="' + gy + '" class="econ-grid-ln"/>';
      var v0 = rs[0][1] - (t / 4) * (rs[0][1] - rs[0][0]);
      svg += '<text x="' + (pl - 6) + '" y="' + (gy + 3) + '" text-anchor="end" class="econ-ax" fill="' + LCOL[0] + '">' + fmtNum(v0, Math.abs(rs[0][1] - rs[0][0]) < 10 ? 1 : 0) + "</text>";
      if (P.dual) { var v1 = rs[1][1] - (t / 4) * (rs[1][1] - rs[1][0]); svg += '<text x="' + (w - pr + 6) + '" y="' + (gy + 3) + '" class="econ-ax" fill="' + LCOL[1] + '">' + fmtNum(v1, 0) + "</text>"; }
    }
    if (P.id === "rates" && L.ex) {
      var yv = function (v) { return Y(v, rs[0]); }, ex = L.ex, rl = P.series[2].values, tgt = function (txt, v) { return '<text x="' + (w - pr - 4) + '" y="' + (yv(v) - 3) + '" text-anchor="end" class="econ-ax" fill="#6b7280">' + esc(txt) + "</text>"; };
      var under = "";
      if (rs[0][0] < 2 && rs[0][1] > 6) under += '<rect x="' + pl + '" y="' + yv(6) + '" width="' + (w - pl - pr) + '" height="' + (yv(2) - yv(6)) + '" fill="#0f766e" opacity=".07"/>';
      for (var q = 0, st0 = -1; q <= n; q++) {
        var neg = q < n && rl[q] !== null && rl[q] < 0;
        if (neg && st0 < 0) st0 = q;
        if (!neg && st0 >= 0) { under += '<rect x="' + X(st0) + '" y="' + pt + '" width="' + Math.max(1.5, X(q - 1) - X(st0)) + '" height="' + (h - pt - pb) + '" fill="#b45309" opacity=".13"/>'; st0 = -1; }
      }
      svg = svg.replace(/(<svg[^>]*>)/, "$1" + under);
      if (rs[0][0] < 4 && rs[0][1] > 4) svg += '<line x1="' + pl + '" x2="' + (w - pr) + '" y1="' + yv(4) + '" y2="' + yv(4) + '" stroke="#6b7280" stroke-dasharray="5 4" stroke-width="1.2"/>' + tgt(ex.tgt, 4);
      Object.keys(ex.events || {}).forEach(function (m) { var i = P.months.indexOf(m); if (i < 0) return; svg += '<line x1="' + X(i) + '" x2="' + X(i) + '" y1="' + pt + '" y2="' + (h - pb) + '" stroke="#475569" stroke-width="1" stroke-dasharray="2 3"/><circle cx="' + X(i) + '" cy="' + (pt + 3) + '" r="3" fill="#475569"><title>' + esc(ex.events[m]) + "</title></circle>"; });
    }
    if (!P.dual && rs[0][0] < 0 && rs[0][1] > 0) svg += '<line x1="' + pl + '" x2="' + (w - pr) + '" y1="' + Y(0, rs[0]) + '" y2="' + Y(0, rs[0]) + '" class="econ-zero-ln"/>';
    var step = n > 150 ? 24 : n > 70 ? 12 : n > 30 ? 12 : 12, yrs = Math.max(1, Math.round(n / 12 / 6));
    P.months.forEach(function (m, i) { if (m.slice(5) === "01" && (+m.slice(0, 4)) % yrs === 0 || i === 0 && n < 14) svg += '<text x="' + X(i) + '" y="' + (h - 6) + '" text-anchor="middle" class="econ-ax">' + m.slice(0, 4) + "</text>"; });
    P.series.forEach(function (sr, k) {
      var r = rs[P.dual ? k : 0], pts = [];
      sr.values.forEach(function (v, i) { if (v !== null && v !== undefined) pts.push(X(i).toFixed(1) + "," + Y(v, r).toFixed(1)); });
      svg += '<polyline points="' + pts.join(" ") + '" fill="none" stroke="' + LCOL[k] + '" stroke-width="2" stroke-linejoin="round"/>';
    });
    svg += "</svg>";
    var leg = '<div class="econ-leg">' + P.series.map(function (sr, k) { return '<span><i style="background:' + LCOL[k] + '"></i>' + esc(L.labels[sr.key] || sr.key) + "</span>"; }).join("") + "</div>";
    return '<div class="econ-chwrap">' + svg + leg + "</div>";
  }
  function monthLabel(m, L) { return L.ui.months[+m.slice(5) - 1] + " " + m.slice(0, 4); }
  function corrWord(r, ui) { var a = Math.abs(r); return r >= 0.6 ? ui.w_pp : r >= 0.25 ? ui.w_p : r > -0.25 ? ui.w_0 : r > -0.6 ? ui.w_n : ui.w_nn; }
  function statLine(P, L) {
    var st = P.stat, T = L.panels[P.id], u = L.ui, nm = L.names;
    if (T.stat) return T.stat.replace(/\{(\w+)\}/g, function (_, k) {
      var rn = st.repo_now || {}; var map = { repo: st.latest && st.latest.repo, repo_now: rn.value !== undefined ? rn.value : (st.latest && st.latest.repo), since: rn.since ? monthLabel(rn.since.slice(0, 7), L) : "", to: st.to && monthLabel(st.to, L), cpi: st.latest && st.latest.cpi, real: st.latest && st.latest.real, below: st.below_zero_months, months: st.months,
                  from: st.from && monthLabel(st.from, L), start: st.start && monthLabel(st.start, L), usd: st.usd_total, inr: st.inr_total };
      var v = map[k]; return v === undefined || v === null ? "" : (typeof v === "number" ? fmtNum(v, k === "months" || k === "below" ? 0 : (k === "usd" || k === "inr" ? 0 : 2)) : v);
    });
    if (st.r === null || st.r === undefined) return "";
    var pair = { rupee: ["inr", "dxy"], oil: ["brent", "inr"], global: ["nifty", "sp"], growth: ["gdp", "nifty"], vix: ["nifty", "vix"] }[P.id];
    if (!pair) return "";
    return u.corr.replace("{from}", monthLabel(st.from, L)).replace("{to}", monthLabel(st.to, L)).replace("{n}", st.n).replace("{unit}", P.quarterly ? u.unit_quarter : u.unit_month)
      .replace("{a}", nm[pair[0]]).replace("{b}", nm[pair[1]]).replace("{r}", (st.r > 0 ? "+" : "") + st.r.toFixed(2)).replace("{word}", corrWord(st.r, u));
  }
  function sg(v, d) { return (v > 0 ? "+" : v < 0 ? "\u2212" : "") + Math.abs(v).toFixed(d == null ? 2 : d); }
  function fill(t, m) { return t.replace(/\{(\w+)\}/g, function (_, k) { return m[k] === undefined ? "" : m[k]; }); }
  function stepWord(L, q, k) { var a = q ? L.ex.step_q : L.ex.step_m; return Math.abs(k) === 1 ? a[0] : a[1]; }
  function scatter(P, T, L) {
    var S = P.stat, pts = S.pts; if (!pts || pts.length < 8) return "";
    var w = 300, h = 210, pl = 34, pb = 26, pt = 8, pr = 8, xr = S.xr, yr = S.yr;
    function X(v) { return pl + (v - xr[0]) / ((xr[1] - xr[0]) || 1) * (w - pl - pr); }
    function Y(v) { return pt + (1 - (v - yr[0]) / ((yr[1] - yr[0]) || 1)) * (h - pt - pb); }
    var n = pts.length, mx = 0, my = 0; pts.forEach(function (p) { mx += p[0] / n; my += p[1] / n; });
    var sxy = 0, sxx = 0; pts.forEach(function (p) { sxy += (p[0] - mx) * (p[1] - my); sxx += (p[0] - mx) * (p[0] - mx); });
    var b = sxx ? sxy / sxx : 0, a = my - b * mx;
    var svg = '<svg viewBox="0 0 ' + w + " " + h + '" class="econ-sc" role="img" aria-label="' + esc(T.xlab + " / " + T.ylab) + '">';
    if (xr[0] < 0 && xr[1] > 0) svg += '<line x1="' + X(0) + '" x2="' + X(0) + '" y1="' + pt + '" y2="' + (h - pb) + '" class="econ-zero-ln"/>';
    if (yr[0] < 0 && yr[1] > 0) svg += '<line x1="' + pl + '" x2="' + (w - pr) + '" y1="' + Y(0) + '" y2="' + Y(0) + '" class="econ-zero-ln"/>';
    svg += '<rect x="' + pl + '" y="' + pt + '" width="' + (w - pl - pr) + '" height="' + (h - pt - pb) + '" fill="none" stroke="#e4ddd0"/>';
    pts.forEach(function (p) { svg += '<circle cx="' + X(p[0]).toFixed(1) + '" cy="' + Y(p[1]).toFixed(1) + '" r="3" fill="#0f766e" fill-opacity=".55"/>'; });
    var x0 = xr[0], x1 = xr[1], y0 = a + b * x0, y1 = a + b * x1;
    y0 = Math.max(yr[0], Math.min(yr[1], y0)); y1 = Math.max(yr[0], Math.min(yr[1], y1));
    svg += '<line x1="' + X(x0) + '" y1="' + Y(a + b * x0 < yr[0] || a + b * x0 > yr[1] ? y0 : a + b * x0) + '" x2="' + X(x1) + '" y2="' + Y(a + b * x1 < yr[0] || a + b * x1 > yr[1] ? y1 : a + b * x1) + '" stroke="#b45309" stroke-width="2"/>';
    [xr[0], xr[1]].forEach(function (v, i) { svg += '<text x="' + X(v) + '" y="' + (h - 8) + '" text-anchor="' + (i ? "end" : "start") + '" class="econ-ax">' + fmtNum(v, Math.abs(v) < 10 ? 1 : 0) + "</text>"; });
    [yr[0], yr[1]].forEach(function (v) { svg += '<text x="' + (pl - 4) + '" y="' + (Y(v) + 3) + '" text-anchor="end" class="econ-ax">' + fmtNum(v, Math.abs(v) < 10 ? 1 : 0) + "</text>"; });
    return '<div class="econ-xp-sc"><h5>' + esc(fill(L.ex.sc_h, { period: P.quarterly ? L.ex.per_q : L.ex.per_m })) + "</h5>" + svg + "</svg><p>" + esc(fill(L.ex.sc_cap, { x: T.xlab, y: T.ylab })) + "</p></div>";
  }
  function citesHtml(T, L) {
    if (!T.cites || !T.cites.length) return "";
    return "<h5>" + esc(L.ex.cites_h) + '</h5><ul class="econ-xp-cites">' + T.cites.map(function (c) { return "<li>" + esc(c.t) + ' <a href="' + esc(c.url) + '" target="_blank" rel="noopener">' + esc(c.src) + " ↗</a></li>"; }).join("") + '</ul><p class="econ-xp-n">' + esc(L.ex.cites_n) + "</p>";
  }
  function explainRatesFull(P, T, L) {
    var x = L.ex, S = P.stat, rn = S.repo_now ? S.repo_now.value : S.latest.repo, real = P.series[2].values, cpi = P.series[1].values, n = real.length, avg = real.reduce(function (a, b) { return a + b; }, 0) / n;
    var hi = cpi.filter(function (v) { return v > 6; }).length, lo = cpi.filter(function (v) { return v < 2; }).length;
    var m = { real: sg(S.latest.real), repo: S.latest.repo.toFixed(2), cpi: S.latest.cpi.toFixed(2), from: monthLabel(S.from, L), avg: sg(avg), below: S.below_zero_months, months: n, share: Math.round(S.below_zero_months / n * 100), hi: hi, lo: lo, mid: n - hi - lo, r2: sg(rn - 2), r6: sg(rn - 6), repo_now: rn.toFixed(2), since: S.repo_now ? monthLabel(S.repo_now.since.slice(0, 7), L) : "", to: monthLabel(S.to, L) };
    var evs = Object.keys(x.events || {}).filter(function (k) { return P.months.indexOf(k) >= 0; });
    var key = '<p class="econ-xp-key"><i class="k-neg"></i>' + esc(x.neg_shade) + ' <i class="k-band"></i>' + esc(x.band) + ' <i class="k-tgt"></i>' + esc(x.tgt) + "</p>";
    var ev = evs.length ? '<p class="econ-xp-ev"><b>' + esc(x.ev_h) + ":</b> " + evs.map(function (k) { return esc(monthLabel(k, L) + ": " + x.events[k]); }).join("; ") + ". " + esc(x.ev_n) + "</p>" : "";
    return '<div class="econ-xp"><h4>' + esc(x.rates_h) + "</h4>" + key + "<ul><li>" + esc(fill(x.rates_b1, m)) + "</li><li>" + esc(x.rates_b2) + "</li><li>" + esc(fill(x.rates_b3, m)) + "</li><li>" + esc(fill(x.rates_b4, m)) + "</li></ul>" + ev +
      '<p class="econ-xp-cav">' + esc(x.rates_cav) + '</p><h5>' + esc(x.drivers_h) + "</h5><p>" + esc(T.drivers) + "</p>" + citesHtml(T, L) + '<p class="econ-xp-foot">' + esc(x.foot) + "</p></div>";
  }
  function explainFull(P, T, L) {
    var S = P.stat, x = L.ex; if (!x) return "";
    if (P.id === "rates") return explainRatesFull(P, T, L);
    if (S.r === null || S.r === undefined || !T.lead) return "";
    var q = !!P.quarterly, a = Math.abs(S.r), si = a < 0.2 ? 0 : a < 0.4 ? 1 : a < 0.7 ? 2 : 3, r = sg(S.r), li = [];
    var unit = q ? x.unit_q : x.unit_m;
    li.push(fill(x.scale, { r: r, s: x.s[si], sign: S.r >= 0 ? x.pos : x.neg }) + (T.meaning ? " " + T.meaning : ""));
    if (P.kind === "rebased" || P.dual) li.push(fill(x.levels, { cf: monthLabel(P.months[0], L), from: monthLabel(S.from, L), to: monthLabel(S.to, L) }));
    if (S.r2 !== undefined) { var p = Math.round(S.r2 * 100); li.push(fill(x.r2, { p: p, q: 100 - p })); }
    if (S.ci) li.push(fill(x.ci, { n: S.n_eff, unit: unit, lo: sg(S.ci[0]), hi: sg(S.ci[1]) }) + " " + (S.ci[0] <= 0 && S.ci[1] >= 0 ? x.ci0 : x.ci1) + (S.n_eff < S.n * 0.6 ? " " + fill(x.overlap, { neff: S.n_eff, n: S.n }) : ""));
    if (S.ex) li.push(fill(x.ex_a, { d: S.ex.dropped, r: sg(S.ex.r) }) + " " + (Math.abs(S.r) - Math.abs(S.ex.r) > 0.15 ? x.ex_big : x.ex_ok));
    if (S.roll) li.push(fill(x.roll, { w: S.roll.w, unit: (q ? x.step_q : x.step_m)[0], min: sg(S.roll.min), max: sg(S.roll.max), last: sg(S.roll.last) }) + (S.roll.neg_share > 0.05 && S.roll.neg_share < 0.95 ? " " + fill(x.roll_neg, { pct: Math.round(S.roll.neg_share * 100) }) : "") + " " + x.roll_end);
    if (S.rho !== null && S.rho !== undefined) li.push(fill(x.rho, { rho: sg(S.rho) }) + " " + (Math.abs(S.rho - S.r) > 0.2 ? fill(x.rho_gap, { r: r }) : fill(x.rho_ok, { r: r })));
    if (S.lag && S.lag.k !== 0 && Math.abs(S.lag.r) - a > 0.1) {
      var lead = S.lag.k > 0 ? T.lead[0] : T.lead[1], other = S.lag.k > 0 ? T.lead[1] : T.lead[0];
      li.push(fill(x.lag, { lead: lead, other: other, k: Math.abs(S.lag.k), u: stepWord(L, q, S.lag.k), rl: sg(S.lag.r), r: r }));
    }
    var tab = '<table class="econ-xp-tab"><caption>' + esc(x.tab_h) + "</caption><tbody>" + x.tab.map(function (t, i) { return "<tr" + (i === si ? ' class="on"' : "") + "><th scope=\"row\">" + esc(t[0]) + "</th><td>" + esc(t[1]) + "</td></tr>"; }).join("") + "</tbody></table><p class=\"econ-xp-n\">" + esc(x.tab_n) + "</p>";
    // position of r on the -1..+1 scale, with its range
    var pos = function (v) { return ((v + 1) / 2 * 100).toFixed(1); };
    var bar = '<div class="econ-xp-bar" role="img" aria-label="' + esc(r) + '"><span class="rg" style="left:' + (S.ci ? pos(S.ci[0]) : pos(S.r)) + "%;width:" + (S.ci ? (pos(S.ci[1]) - pos(S.ci[0])).toFixed(1) : 0) + '%"></span><span class="mk" style="left:' + pos(S.r) + '%"></span><em>\u22121</em><em>0</em><em>+1</em></div>';
    return '<div class="econ-xp"><h4>' + esc(x.h) + ' <span class="econ-xp-r">' + esc(r) + "</span></h4>" + bar + "<ul>" + li.map(function (t) { return "<li>" + esc(t) + "</li>"; }).join("") + "</ul>" +
      '<div class="econ-xp-two">' + scatter(P, T, L) + "<div>" + tab + "</div></div>" +
      "<h5>" + esc(x.drivers_h) + "</h5><p>" + esc(T.drivers) + "</p>" + citesHtml(T, L) + '<p class="econ-xp-foot">' + esc(x.foot) + "</p></div>";
  }
  var INSIGHT = {};
  function miniList(items) { return '<ul class="econ-mini-l">' + items.map(function (t) { return "<li>" + esc(t) + "</li>"; }).join("") + "</ul>"; }
  function explainMini(P, T, L) {
    var S = P.stat, x = L.ex; if (!x) return "";
    var cta = "";
    if (P.id === "rates") {
      var real = P.series[2].values, cpi = P.series[1].values, avg = real.reduce(function (a, b) { return a + b; }, 0) / real.length, hi = cpi.filter(function (v) { return v > 6; }).length;
      return '<div class="econ-mini">' + miniList([fill(x.m_rates1, { avg: sg(avg), from: monthLabel(S.from, L) }), fill(x.m_rates2, { hi: hi, months: real.length }), x.m_rates3]) + cta + "</div>";
    }
    if (S.r === null || S.r === undefined || !T.lead) return "";
    var a = Math.abs(S.r), si = a < 0.2 ? 0 : a < 0.4 ? 1 : a < 0.7 ? 2 : 3, li = [], r = sg(S.r);
    var pos = function (v) { return ((v + 1) / 2 * 100).toFixed(1); };
    var bar = '<div class="econ-xp-bar" role="img" aria-label="' + esc(r) + '"><span class="rg" style="left:' + (S.ci ? pos(S.ci[0]) : pos(S.r)) + "%;width:" + (S.ci ? (pos(S.ci[1]) - pos(S.ci[0])).toFixed(1) : 0) + '%"></span><span class="mk" style="left:' + pos(S.r) + '%"></span><em>\u22121</em><em>0</em><em>+1</em></div>';
    if (S.r2 !== undefined) li.push(fill(x.m_r2, { p: Math.round(S.r2 * 100) }));
    if (S.ci) li.push(fill(S.ci[0] <= 0 && S.ci[1] >= 0 ? x.m_ci0 : x.m_ci1, { lo: sg(S.ci[0]), hi: sg(S.ci[1]) }));
    if (S.ex && Math.abs(S.r) - Math.abs(S.ex.r) > 0.15) li.push(fill(x.m_ex, { r: sg(S.ex.r) }));
    else if (P.kind === "rebased" || P.dual) li.push(x.m_lev);
    return '<div class="econ-mini"><p class="econ-mini-h"><span class="econ-xp-r">' + esc(r) + "</span> " + esc(fill(x.m_head, { r: "", s: x.s[si], sign: S.r >= 0 ? x.pos : x.neg }).replace(/^[:\s]+/, "")) + "</p>" + bar + miniList(li) + cta + "</div>";
  }
  function dsec(h, t) { return t ? '<div class="econ-ds"><h4>' + esc(h) + "</h4><p>" + esc(t) + "</p></div>" : ""; }
  // Everything that explains a chart panel opens in the drawer; the guide links are reached only from there.
  function explain(P, T, L) {
    INSIGHT[P.id] = { title: T.title, kick: (L.ex && L.ex.kick) || "",
      html: dsec(L.ui.idea, T.idea) + dsec(L.ui.read, T.read) + explainFull(P, T, L) + guideBlock(T.guides || []) + '<div class="econ-boundary">' + U.boundary + "</div>" };
    return explainMini(P, T, L);
  }
  function matrixHtml(M, L) {
    var m = L.matrix, u = L.ui;
    INSIGHT.matrix = { title: u.table_h, kick: (L.ex && L.ex.kick) || "",
      html: dsec(u.idea, m.idea) + dsec(u.read, m.caution) + guideBlock(m.guides || []) + '<div class="econ-boundary">' + U.boundary + "</div>" };
    var h = '<article class="econ-lpanel"><button type="button" class="econ-ri econ-ri-abs" data-insight="matrix">' + esc((L.ex && L.ex.cta) || U.cue) + "</button><h3>" + esc(u.table_h) + "</h3>" +
      '<div class="econ-mx-wrap" tabindex="0" role="region" aria-label="' + esc(u.table_h) + '"><table class="econ-mx"><caption>' + esc(u.table_unit.replace("{from}", monthLabel(M.from, L)).replace("{to}", monthLabel(M.to, L))) + "</caption><thead><tr><th></th>" +
      M.keys.map(function (k) { return "<th scope=\"col\">" + esc(L.keys[k]) + "</th>"; }).join("") + "</tr></thead><tbody>";
    M.cells.forEach(function (row, i) {
      h += '<tr><th scope="row">' + esc(L.keys[M.keys[i]]) + "</th>" + row.map(function (v, j) {
        var a = v === null ? 0 : Math.abs(v), bg = i === j ? "#f3efe6" : (v >= 0 ? "rgba(15,118,110," : "rgba(180,83,9,") + (a * 0.55).toFixed(2) + ")";
        return '<td class="' + (i === j ? "mx-d" : (a >= 0.5 ? "mx-s" : "")) + '" style="background:' + bg + '">' + (v === null ? "–" : (i === j ? "·" : (v > 0 ? "+" : "") + v.toFixed(2))) + "</td>";
      }).join("") + "</tr>";
    });
    return h + "</tbody></table></div></article>";
  }
  // Each chart sits beside the numbers it explains: cards on the left, the linked chart(s) on the right.
  var HOME = { rates: "rates", growth: "growth", rupee: "currency", oil: "currency", gold: "currency", global: "global", vix: "global" };
  function panelHtml(P, T, L) {
    var st = statLine(P, L), mini = explain(P, T, L);
    var btn = '<button type="button" class="econ-ri econ-ri-abs" data-insight="' + esc(P.id) + '">' + esc((L.ex && L.ex.cta) || U.cue) + "</button>";
    return btn + '<div class="econ-lhead"><h3>' + esc(T.title) + "</h3></div>" + lineChart(P, L) + (st ? '<p class="econ-lstat">' + esc(st) + "</p>" : "") + mini;
  }
  var CONNS = [];
  function placeConns() {
    CONNS.forEach(function (x) {
      var vis = Array.prototype.filter.call(x.grid.children, function (c) { return c.classList.contains("econ-card") && !c.hidden; });
      var ref = vis[4] || null;               // four small boxes, then the chart, then the rest
      if (ref) x.grid.insertBefore(x.conn, ref); else x.grid.appendChild(x.conn);
    });
  }
  function paintLinks() {
    var tx = document.getElementById("econLinksText"), body = $("econLinksBody");
    if (!tx || !body) return;
    var L = JSON.parse(tx.textContent);
    fetch("/economy/links.json", { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
      if (!d) return;
      var homes = {};
      (d.panels || []).forEach(function (P) { var T = L.panels[P.id]; if (!T || !HOME[P.id]) return; P.title = T.title; (homes[HOME[P.id]] = homes[HOME[P.id]] || []).push([P, T]); });
      Object.keys(homes).forEach(function (sid) {
        var sec = $("sec-" + sid), grid = sec && sec.querySelector(".econ-grid");
        if (!grid) return;
        var list = homes[sid], conn = document.createElement("div");
        conn.className = "econ-conn";
        var tabs = list.length > 1 ? '<div class="econ-tabs" role="tablist">' + list.map(function (x, i) { return '<button type="button" role="tab" class="econ-tab" aria-selected="' + (i === 0) + '" data-tab="' + i + '">' + esc(x[1].title) + "</button>"; }).join("") + "</div>" : "";
        conn.innerHTML = tabs + list.map(function (x, i) { return '<div class="econ-lpanel" data-pane="' + i + '"' + (i ? " hidden" : "") + ">" + panelHtml(x[0], x[1], L) + "</div>"; }).join("");
        conn.addEventListener("click", function (ev) {
          var t = ev.target.closest(".econ-tab"); if (!t) return;
          conn.querySelectorAll(".econ-tab").forEach(function (b) { b.setAttribute("aria-selected", String(b === t)); });
          conn.querySelectorAll(".econ-lpanel").forEach(function (pn) { pn.hidden = pn.getAttribute("data-pane") !== t.getAttribute("data-tab"); });
        });
        CONNS.push({ grid: grid, conn: conn });
      });
      placeConns();
      if (d.matrix) {
        body.innerHTML = matrixHtml(d.matrix, L) + '<p class="econ-lnote">' + esc(L.ui.note) + "</p>";
        $("sec-links").hidden = false;
        var j = $("econLinksJump"); if (j) j.hidden = false;
      }
    }).catch(function () { /* the cards stay as they are */ });
  }
  paintLinks();
})();
