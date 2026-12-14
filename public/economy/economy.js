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
    DATA = d.indicators; paintCards(); hideEmpty();
    var el = $("econAsOf");
    if (el && d.generated) { el.hidden = false; el.textContent = U.built.replace("{date}", fmtDate(d.generated.slice(0, 10))); }
  }).catch(function () { /* cards keep their pending state */ });
})();
