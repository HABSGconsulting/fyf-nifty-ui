(function () {
  "use strict";
  var MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
  function fmtDate(iso) { var p = (iso || "").split("-"); return p.length === 3 ? (+p[2]) + " " + MONTHS[+p[1] - 1] + " " + p[0] : iso; }
  function fmtNum(v) { return Number(v).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
  function chg(label, v, kind) {
    if (v === null || v === undefined) return "";
    var s = (v > 0 ? "+" : "") + v.toFixed(2) + (kind === "pp" ? " pp" : "%");
    return label + " " + s;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  fetch("/economy/data.json", { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
    if (!d || !d.indicators) return;
    var latest = "";
    Object.keys(d.indicators).forEach(function (k) {
      var x = d.indicators[k], tile = document.querySelector('[data-ind="' + k + '"] [data-val]');
      if (!tile) return;
      var parts = [];
      if (k === "repo" && x.last_move_pp !== null && x.last_move_pp !== undefined) {
        parts.push(x.last_move_pp === 0 ? "No change at the last meeting" : "Last move " + (x.last_move_pp > 0 ? "+" : "") + x.last_move_pp.toFixed(2) + " pp");
      } else {
        parts.push(chg("1M", x.chg_1m, x.chg_kind), chg("1Y", x.chg_1y, x.chg_kind));
      }
      parts = parts.filter(Boolean);
      tile.innerHTML = '<span class="big">' + fmtNum(x.value) + '<small>' + esc(x.unit) + '</small></span>' +
        '<span class="sub">As of ' + fmtDate(x.asof) + (parts.length ? " · " + parts.join(" · ") : "") + '</span>' +
        (x.stale ? '<span class="warn">Older than expected for a daily series</span>' : "") +
        (x.note ? '<span class="warn">' + esc(x.note) + '</span>' : "");
      var s = document.querySelector('[data-strip="' + k + '"]');
      if (s) { s.hidden = false; s.querySelector("[data-sval]").textContent = fmtNum(x.value) + (x.unit.indexOf("%") === 0 ? "%" : ""); }
      if (x.asof > latest) latest = x.asof;
    });
    var strip = document.getElementById("econStrip");
    if (strip && strip.querySelectorAll("[data-strip]:not([hidden])").length < 2) strip.hidden = true;
    var el = document.getElementById("econAsOf");
    if (el && d.generated) { el.hidden = false; el.textContent = "Data file built " + fmtDate(d.generated.slice(0, 10)) + ". Each tile shows its own as-of date."; }
  }).catch(function () { /* tiles keep their official-source links */ });
})();
