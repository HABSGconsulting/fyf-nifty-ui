(function () {
  "use strict";
  var HI = document.documentElement.lang === "hi";
  var MONTHS = HI ? ["जनवरी","फरवरी","मार्च","अप्रैल","मई","जून","जुलाई","अगस्त","सितंबर","अक्टूबर","नवंबर","दिसंबर"]
                  : ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
  var L = HI ? {asof:"अद्यतन", m1:"1 माह", y1:"1 वर्ष", nochg:"पिछली बैठक में कोई परिवर्तन नहीं", last:"पिछला परिवर्तन",
                stale:"दैनिक शृंखला के लिए अपेक्षा से पुराना", pp:" अंक", built:"आँकड़ा-फ़ाइल", built2:"को बनी। हर टाइल अपनी अद्यतन तिथि दिखाती है।",
                verify:"आरबीआई की प्रेस प्रकाशनी से सत्यापन की प्रतीक्षा"}
              : {asof:"As of", m1:"1M", y1:"1Y", nochg:"No change at the last meeting", last:"Last move", stale:"Older than expected for a daily series",
                pp:" pp", built:"Data file built", built2:". Each tile shows its own as-of date.", verify:"Awaiting verification against the RBI press release"};
  function fmtDate(iso) { var p = (iso || "").split("-"); return p.length === 3 ? (+p[2]) + " " + MONTHS[+p[1] - 1] + " " + p[0] : iso; }
  function fmtNum(v) { return Number(v).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
  function chg(label, v, kind) {
    if (v === null || v === undefined) return "";
    var s = (v > 0 ? "+" : "") + v.toFixed(2) + (kind === "pp" ? L.pp : "%");
    return label + " " + s;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  fetch("/economy/data.json", { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
    if (!d || !d.indicators) return;
    var latest = "";
    Object.keys(d.indicators).forEach(function (k) {
      var x = d.indicators[k], host = document.querySelector('[data-ind="' + k + '"]'), tile = host && host.querySelector("[data-val]");
      if (!tile) return;
      var unit = host.getAttribute("data-unit") || x.unit;
      var parts = [];
      if (k === "repo" && x.last_move_pp !== null && x.last_move_pp !== undefined) {
        parts.push(x.last_move_pp === 0 ? L.nochg : L.last + " " + (x.last_move_pp > 0 ? "+" : "") + x.last_move_pp.toFixed(2) + L.pp);
      } else {
        parts.push(chg(L.m1, x.chg_1m, x.chg_kind), chg(L.y1, x.chg_1y, x.chg_kind));
      }
      parts = parts.filter(Boolean);
      tile.innerHTML = '<span class="big">' + fmtNum(x.value) + '<small>' + esc(unit) + '</small></span>' +
        '<span class="sub">' + L.asof + ' ' + fmtDate(x.asof) + (parts.length ? " · " + parts.join(" · ") : "") + '</span>' +
        (x.stale ? '<span class="warn">' + L.stale + '</span>' : "") +
        (x.note ? '<span class="warn">' + esc(x.note_key === "verify" ? L.verify : x.note) + '</span>' : "");
      var s = document.querySelector('[data-strip="' + k + '"]');
      if (s) { s.hidden = false; s.querySelector("[data-sval]").textContent = fmtNum(x.value) + (x.unit.indexOf("%") === 0 ? "%" : ""); }
      if (x.asof > latest) latest = x.asof;
    });
    var strip = document.getElementById("econStrip");
    if (strip && strip.querySelectorAll("[data-strip]:not([hidden])").length < 2) strip.hidden = true;
    var el = document.getElementById("econAsOf");
    if (el && d.generated) { el.hidden = false; el.textContent = L.built + " " + fmtDate(d.generated.slice(0, 10)) + L.built2; }
  }).catch(function () { /* tiles keep their official-source links */ });
})();
