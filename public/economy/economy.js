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
      card.querySelector("[data-val]").innerHTML = '<span class="econ-big">' + fmtNum(x.value, x.decimals) + "<small>" + esc(unit) + "</small></span>" +
        '<span class="econ-sub">' + U.asof_prefix + " " + fmtDate(x.asof) + (chips.length ? " · " + chips.join(" · ") : "") + "</span>" +
        (x.stale ? '<span class="econ-warn">' + esc(U.stale) + "</span>" : "") +
        (x.note_key === "verify" ? '<span class="econ-warn">' + esc(U.verify) + "</span>" : "");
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

  function openIndicator(k) {
    var i = C.inds[k], x = DATA[k];
    var h = metrics(k, x) +
      '<div class="econ-ds"><h4>' + esc(U.h_what) + "</h4><p>" + esc(i.what) + "</p><p>" + esc(nowSentence(k, x)) + "</p></div>" +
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
      var map = { repo: st.latest && st.latest.repo, cpi: st.latest && st.latest.cpi, real: st.latest && st.latest.real, below: st.below_zero_months, months: st.months,
                  from: st.from && monthLabel(st.from, L), start: st.start && monthLabel(st.start, L), usd: st.usd_total, inr: st.inr_total };
      var v = map[k]; return v === undefined || v === null ? "" : (typeof v === "number" ? fmtNum(v, k === "months" || k === "below" ? 0 : (k === "usd" || k === "inr" ? 0 : 2)) : v);
    });
    if (st.r === null || st.r === undefined) return "";
    var pair = { rupee: ["inr", "dxy"], oil: ["brent", "inr"], global: ["nifty", "sp"], growth: ["gdp", "nifty"], vix: ["nifty", "vix"] }[P.id];
    if (!pair) return "";
    return u.corr.replace("{from}", monthLabel(st.from, L)).replace("{to}", monthLabel(st.to, L)).replace("{n}", st.n).replace("{unit}", P.quarterly ? u.unit_quarter : u.unit_month)
      .replace("{a}", nm[pair[0]]).replace("{b}", nm[pair[1]]).replace("{r}", (st.r > 0 ? "+" : "") + st.r.toFixed(2)).replace("{word}", corrWord(st.r, u));
  }
  function guidesHtml(gs, L) {
    if (!gs || !gs.length) return "";
    return '<ul class="econ-lguides">' + gs.map(function (g) { return '<li><a href="' + g.href + '">' + esc(L.ui.guide.replace("{title}", g.title)) + "</a></li>"; }).join("") + "</ul>";
  }
  function matrixHtml(M, L) {
    var m = L.matrix, u = L.ui;
    var h = '<article class="econ-lpanel"><h3>' + esc(u.table_h) + '</h3><p class="econ-lidea"><b>' + esc(u.idea) + ":</b> " + esc(m.idea) + "</p>" +
      '<div class="econ-mx-wrap"><table class="econ-mx"><caption>' + esc(u.table_unit.replace("{from}", monthLabel(M.from, L)).replace("{to}", monthLabel(M.to, L))) + "</caption><thead><tr><th></th>" +
      M.keys.map(function (k) { return "<th scope=\"col\">" + esc(L.keys[k]) + "</th>"; }).join("") + "</tr></thead><tbody>";
    M.cells.forEach(function (row, i) {
      h += '<tr><th scope="row">' + esc(L.keys[M.keys[i]]) + "</th>" + row.map(function (v, j) {
        var a = v === null ? 0 : Math.abs(v), bg = i === j ? "#f3efe6" : (v >= 0 ? "rgba(15,118,110," : "rgba(180,83,9,") + (a * 0.55).toFixed(2) + ")";
        return '<td class="' + (i === j ? "mx-d" : (a >= 0.5 ? "mx-s" : "")) + '" style="background:' + bg + '">' + (v === null ? "–" : (i === j ? "·" : (v > 0 ? "+" : "") + v.toFixed(2))) + "</td>";
      }).join("") + "</tr>";
    });
    return h + '</tbody></table></div><p class="econ-lread">' + esc(m.caution) + "</p>" + guidesHtml(m.guides, L) + "</article>";
  }
  // Each chart sits beside the numbers it explains: cards on the left, the linked chart(s) on the right.
  var HOME = { rates: "rates", growth: "growth", rupee: "currency", oil: "currency", gold: "currency", global: "global", vix: "global" };
  function panelHtml(P, T, L) {
    var st = statLine(P, L);
    return '<h3>' + esc(T.title) + "</h3>" + lineChart(P, L) + (st ? '<p class="econ-lstat">' + esc(st) + "</p>" : "") +
      '<details class="econ-ldet"><summary>' + esc(L.ui.idea) + " / " + esc(L.ui.read) + "</summary>" +
      '<p class="econ-lidea"><b>' + esc(L.ui.idea) + ":</b> " + esc(T.idea) + '</p><p class="econ-lread"><b>' + esc(L.ui.read) + ":</b> " + esc(T.read) + "</p>" + guidesHtml(T.guides, L) + "</details>";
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
