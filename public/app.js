(function () {
  "use strict";

  var DATA_URL = "./chart-data.json?v=" + Math.floor(Date.now() / 300000);
  var payload = null;
  var retMode = "pct";
  var wdMode = "1y";
  var dispWin = "30d";
  var wfSpan = 30;
  var mbWin = "10y";      // 30 or 90 calendar days in viewport
  var wfEndIdx = null;  // index in payload.history marking right edge of viewport

  function $(id) { return document.getElementById(id); }

  function ord(v) { v = Math.round(v); var s = ["th", "st", "nd", "rd"], m = v % 100; return v + (s[(m - 20) % 10] || s[m] || s[0]); }
  function fmtNum(n, dec) {
    if (n === null || n === undefined || isNaN(n)) return "—";
    return Number(n).toLocaleString("en-IN", { minimumFractionDigits: dec, maximumFractionDigits: dec });
  }

  function fmtSignedPct(n) {
    if (n === null || n === undefined || isNaN(n)) return "—";
    var v = Number(n);
    return (v > 0 ? "+" : "") + v.toFixed(2) + "%";
  }

  function fmtSignedPts(n) {
    if (n === null || n === undefined || isNaN(n)) return "—";
    var v = Number(n);
    return (v > 0 ? "+" : "") + fmtNum(v, 2);
  }

  function fmtDateShort(iso) {
    if (!iso) return "";
    var parts = iso.split("-");
    if (parts.length !== 3) return iso;
    var months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
    return parseInt(parts[2], 10) + " " + (months[parseInt(parts[1], 10) - 1] || parts[1]);
  }

  function fmtMonth(ym) {
    var parts = ym.split("-");
    var months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
    return (months[parseInt(parts[1], 10) - 1] || parts[1]) + " '" + parts[0].slice(2);
  }

  function getHistory(data) {
    return (data.history && data.history.length) ? data.history : (data.days || []);
  }

  function getLatestTrading(data) {
    var h = getHistory(data);
    for (var i = h.length - 1; i >= 0; i--) {
      if (h[i].type === "trading") return h[i];
    }
    return null;
  }

  function renderHero(data) {
    var meta = data.meta || {};
    var idxName = meta.display_name || "NIFTY 50";
    var exch = meta.exchange || "NSE";
    if ($("instrumentPill")) $("instrumentPill").textContent = exch + " · " + idxName;
    if ($("heroKicker")) $("heroKicker").textContent = idxName + " · CLOSING LEVEL";
    document.title = idxName + " Market Terminal | Fund Your Freedom";

    var hist = getHistory(data);
    var trading = hist.filter(function (d) { return d.type === "trading"; });
    var latest = trading[trading.length - 1];
    if (!latest) return;
    var prev = trading.length > 1 ? trading[trading.length - 2] : null;
    var prevClose = (latest.prev_close !== null && latest.prev_close !== undefined)
      ? Number(latest.prev_close)
      : (prev ? Number(prev.close) : Number(latest.close));

    var pts = Number(latest.close) - prevClose;
    var pctChg = prevClose ? (pts / prevClose) * 100 : 0;

    $("metaUpdated").textContent = "As of " + latest.date + " · " + trading.length + " sessions archived";
    $("heroClose").textContent = fmtNum(latest.close, 2);

    var deltaEl = $("heroDelta");
    deltaEl.textContent = fmtSignedPts(pts) + " (" + fmtSignedPct(pctChg) + ")";
    deltaEl.className = "tm-delta mono " + (pctChg >= 0 ? "is-gain" : "is-loss");
    $("heroDateLine").textContent = (latest.weekday || "") + ", " + latest.date + " · Prior Close " + fmtNum(prevClose, 2);

    // Sigma Normalcy Strip
    var sig = (data.analytics && data.analytics.sigma) || {};
    if (sig.std_1y_pct) {
      var z = Number(sig.today_sigma || 0);
      var badge = $("sigmaBadge");
      badge.textContent = (z >= 0 ? "+" : "") + z.toFixed(2) + "σ · " + (sig.normalcy_label || "Routine");
      badge.className = "tm-sigma-badge mono " + (Math.abs(z) >= 2 ? "is-outlier" : (Math.abs(z) >= 1 ? "is-notable" : ""));
      $("sigmaText").textContent = "Typical 1Y daily band: ±" + sig.std_1y_pct.toFixed(2) + "% (1σ). Today's move sits " + (Math.abs(z) < 1 ? "inside routine daily noise." : (Math.abs(z) < 2 ? "outside a quiet day, yet within normal swings." : "in rare statistical outlier territory."));
    }

    // 52W Range
    var roll = (data.analytics && data.analytics.rolling) || {};
    var hiObj = roll["52w_high"] || {};
    var loObj = roll["52w_low"] || {};
    var hi = hiObj.value, lo = loObj.value;
    var posPct = 50;
    if (hi && lo && hi > lo) {
      $("val52Low").textContent = fmtNum(lo, 0);
      $("val52High").textContent = fmtNum(hi, 0);
      if (loObj.date) $("date52Low").textContent = "(" + fmtDateShort(loObj.date) + ")";
      if (hiObj.date) $("date52High").textContent = "(" + fmtDateShort(hiObj.date) + ")";
      posPct = Math.max(0, Math.min(100, ((latest.close - lo) / (hi - lo)) * 100));
      $("range52Fill").style.width = posPct.toFixed(1) + "%";
      $("range52Dot").style.left = posPct.toFixed(1) + "%";
      $("val52Dist").textContent =
        "At " + posPct.toFixed(0) + "% of 52W range · " +
        fmtSignedPct(roll.distance_from_52w_high_pct) + " from high · " +
        fmtSignedPct(roll.distance_from_52w_low_pct) + " above low";
    }

    // 2-Axis Market Temperament
    var r5 = (data.analytics && data.analytics.card_row_5) || {};
    var regPanel = $("regimePanel");
    var reg = String(r5.regime || "elevated").toLowerCase();
    regPanel.classList.remove("is-calm", "is-high");
    if (reg === "calm") regPanel.classList.add("is-calm");
    else if (reg.indexOf("high") !== -1) regPanel.classList.add("is-high");

    $("regimeBadge").textContent = (r5.regime_2axis || reg.replace(/_/g, " "));
    $("regimeLabel").textContent = r5.regime_label || "Normal Market Regime";
    $("regimeCopy").textContent = r5.regime_copy || "";

    var ratio = Number(r5.swing_ratio || 1.0);
    var ptrPct = Math.max(4, Math.min(96, (ratio / 2.0) * 100));
    if ($("regimePointer")) $("regimePointer").style.left = ptrPct.toFixed(1) + "%";

    $("statAvgSwing").textContent = fmtNum(r5.avg_daily_swing_pts, 0) + " pts (" + fmtNum(r5.avg_daily_swing_pct, 2) + "%)";
    $("statNormSwing").textContent = fmtNum(r5.norm_1y_swing_pts, 0) + " pts";
    $("statDrawdown").textContent = r5.intra_period_drawdown ? fmtSignedPct(r5.intra_period_drawdown.pct) : "—";

    if (r5.india_vix && r5.india_vix.close) {
      $("vixStatCell").hidden = false;
      $("statVix").textContent = fmtNum(r5.india_vix.close, 1) + " vs " + fmtNum(r5.realized_vol_30d_ann, 1) + "%";
    }

    // Plain-English 1-Line Synthesis Strip
    var regName = r5.regime_2axis || "Active Phase";
    var synth = idxName + " sits at " + posPct.toFixed(0) + "% of its 52-week range in a " + regName.toLowerCase() +
      " phase; 30-day intraday swings are " + fmtNum(r5.swing_ratio, 2) + "× the 1-year norm, and today's " +
      fmtSignedPct(pctChg) + " session registers as " + (sig.normalcy_label || "routine movement").toLowerCase() + ".";
    $("synthesisText").textContent = synth;
  }

  function renderSectors(data) {
    var secs = (data.analytics && data.analytics.sectors) || [];
    var panel = $("sectorPanel");
    if (!panel || !secs.length) return;
    panel.hidden = false;
    $("sectorGrid").innerHTML = secs.map(function (s) {
      var isGain = Number(s.pct_change) >= 0;
      return '<div class="tm-sec-card"><strong>' + s.name + '</strong><span class="tm-sec-pct mono ' + (isGain ? "is-gain" : "is-loss") + '">' + fmtSignedPct(s.pct_change) + '</span></div>';
    }).join("");
  }

  function buildSparkSvg(vals, isGain) {
    if (!vals || vals.length < 2) return "";
    var minV = Math.min.apply(null, vals);
    var maxV = Math.max.apply(null, vals);
    var span = (maxV - minV) || 1;
    var W = 120, H = 28, pad = 3;
    var pts = vals.map(function (v, idx) {
      var x = pad + (idx / (vals.length - 1)) * (W - pad * 2);
      var y = pad + ((maxV - v) / span) * (H - pad * 2);
      return x.toFixed(1) + "," + y.toFixed(1);
    });
    var stroke = isGain ? "var(--gain)" : "var(--loss)";
    return '<svg viewBox="0 0 ' + W + ' ' + H + '" preserveAspectRatio="none"><polyline fill="none" stroke="' + stroke + '" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" points="' + pts.join(" ") + '"/></svg>';
  }

  function renderReturns(data) {
    var r2 = (data.analytics && data.analytics.card_row_2) || {};
    var order = [
      { k: "1w", lbl: "1 Week" },
      { k: "2w", lbl: "2 Weeks" },
      { k: "1m", lbl: "1 Month" },
      { k: "3m", lbl: "3 Months" },
      { k: "6m", lbl: "6 Months" },
      { k: "1y", lbl: "1 Year" },
      { k: "3y", lbl: "3Y CAGR" },
      { k: "ytd", lbl: "YTD" }
    ];
    $("returnsGrid").innerHTML = order.map(function (it) {
      var obj = r2[it.k];
      if (!obj) return "";
      var isGain = obj.pct >= 0;
      var mainVal = retMode === "lakh"
        ? "₹" + fmtNum(100000 * (1 + obj.pct / 100), 0)
        : fmtSignedPct(obj.pct);
      var subVal = retMode === "lakh"
        ? fmtSignedPct(obj.pct)
        : fmtSignedPts(obj.points) + " pts";
      var anchorLbl = obj.base_date ? ("vs " + fmtDateShort(obj.base_date)) : "";
      var ddText = (obj.max_drawdown_pct !== null && obj.max_drawdown_pct !== undefined)
        ? ("Worst dip: " + fmtSignedPct(obj.max_drawdown_pct))
        : "";
      return (
        '<div class="tm-ret-col">' +
          '<div class="tm-ret-card ' + (isGain ? "is-gain" : "is-loss") + '" title="Anchored to ' + (obj.base_date || '') + ' close (' + fmtNum(obj.base_close, 2) + ')">' +
            '<span class="tm-ret-lbl">' + it.lbl + '</span>' +
            '<span class="tm-ret-val mono">' + mainVal + '</span>' +
            '<span class="tm-ret-sub mono">' + subVal + '</span>' +
            '<span class="tm-ret-sub">' + anchorLbl + '</span>' +
          '</div>' +
          '<div class="tm-ret-spark-box">' +
            buildSparkSvg(obj.sparkline, isGain) +
            '<span class="tm-ret-dd mono">' + ddText + '</span>' +
            (obj.pe_shift ? ('<span class="tm-ret-pe mono" title="P/E moved from ' + obj.pe_shift.base_pe + 'x to ' + obj.pe_shift.current_pe + 'x">P/E ' + (obj.pe_shift.pe_chg_pct >= 0 ? "+" : "") + obj.pe_shift.pe_chg_pct + '% · EPS ' + (obj.pe_shift.eps_chg_pct >= 0 ? "+" : "") + obj.pe_shift.eps_chg_pct + '%</span>') : '') +
          '</div>' +
        '</div>'
      );
    }).join("");
    $("returnsFootnote").textContent = retMode === "lakh"
      ? "Hypothetical value of ₹1,00,000 in the price index (excludes dividends & taxes). Sub-cards show the path and deepest temporary dip inside each period."
      : "Calendar-aligned price index change (excludes dividends). Sub-cards show the actual path and deepest temporary dip inside each period.";
  }

  function computeLocalWeeks(days) {
    var groups = [];
    var curKey = null, cur = [];
    days.forEach(function (d, idx) {
      var parts = d.date.split("-");
      var dt = new Date(Date.UTC(parseInt(parts[0], 10), parseInt(parts[1], 10) - 1, parseInt(parts[2], 10)));
      var dayNum = (dt.getUTCDay() + 6) % 7;
      var mon = new Date(dt.getTime() - dayNum * 86400000);
      var key = mon.toISOString().slice(0, 10);
      if (curKey !== key) {
        if (cur.length) groups.push(cur);
        cur = [];
        curKey = key;
      }
      cur.push({ d: d, idx: idx });
    });
    if (cur.length) groups.push(cur);

    return groups.map(function (g, wi) {
      var tr = g.filter(function (x) { return x.d.type === "trading"; });
      var wkPct = 0;
      if (tr.length) {
        var baseV = tr[0].d.prev_close || tr[0].d.open || tr[0].d.close;
        var lastV = tr[tr.length - 1].d.close;
        wkPct = baseV ? ((lastV - baseV) / baseV) * 100 : 0;
      }
      return {
        num: wi + 1,
        startIdx: g[0].idx,
        endIdx: g[g.length - 1].idx,
        label: fmtDateShort(g[0].d.date) + "–" + fmtDateShort(g[g.length - 1].d.date),
        pct: wkPct
      };
    });
  }

  function renderWaterfall(data) {
    var hist = getHistory(data);
    if (!hist.length) return;
    if (wfEndIdx === null || wfEndIdx >= hist.length) wfEndIdx = hist.length - 1;
    var startIdx = Math.max(0, wfEndIdx - wfSpan + 1);
    var days = hist.slice(startIdx, wfEndIdx + 1);

    // Update scroller slider bounds
    var slider = $("panRange");
    var maxOffset = Math.max(0, hist.length - wfSpan);
    if (slider) {
      slider.min = 0;
      slider.max = maxOffset;
      slider.value = Math.min(maxOffset, startIdx);
    }

    $("chartWindowKicker").textContent = wfSpan + "-DAY WATERFALL CALENDAR · " + fmtDateShort(days[0].date) + " – " + fmtDateShort(days[days.length - 1].date);

    var trDays = days.filter(function (d) { return d.type === "trading"; });
    if (!trDays.length) return;

    // Exact anchor close from the trading day prior to trDays[0] in hist
    var firstHistIdx = hist.indexOf(trDays[0]);
    var priorTr = null;
    for (var p = firstHistIdx - 1; p >= 0; p--) {
      if (hist[p].type === "trading") { priorTr = hist[p]; break; }
    }
    var baseClose = priorTr ? Number(priorTr.close) : Number(trDays[0].prev_close || trDays[0].close);
    var baseDate = priorTr ? priorTr.date : trDays[0].date;
    var lastClose = Number(trDays[trDays.length - 1].close);
    var netPts = lastClose - baseClose;
    var netPct = baseClose ? (netPts / baseClose) * 100 : 0;

    var hiD = trDays[0], loD = trDays[0];
    trDays.forEach(function (d) {
      if (d.close > hiD.close) hiD = d;
      if (d.close < loD.close) loD = d;
    });

    $("chartSummaryBar").innerHTML =
      '<span>Window High: <strong>' + fmtNum(hiD.close, 2) + '</strong> (' + fmtDateShort(hiD.date) + ')</span>' +
      '<span>Window Low: <strong>' + fmtNum(loD.close, 2) + '</strong> (' + fmtDateShort(loD.date) + ')</span>' +
      '<span>Net ' + wfSpan + 'D Move: <strong>' + fmtSignedPts(netPts) + ' (' + fmtSignedPct(netPct) + ')</strong> <small>vs ' + fmtDateShort(baseDate) + ' close</small></span>';

    // Compact single-row scrollable weekly pills
    var weeks = computeLocalWeeks(days);
    $("weeklySummaryPills").innerHTML = weeks.map(function (wObj) {
      var cls = wObj.pct > 0.01 ? "is-gain" : (wObj.pct < -0.01 ? "is-loss" : "");
      return '<span class="tm-wk-pill ' + cls + '">W' + wObj.num + ' (' + wObj.label + '): ' + fmtSignedPct(wObj.pct) + '</span>';
    }).join("");

    var svg = $("waterfallSvg");
    var is90 = wfSpan >= 90;
    var W = 1140, H = is90 ? 372 : 350;
    var m = { t: 28, r: 16, b: is90 ? 50 : 36, l: 64 };
    var pw = W - m.l - m.r;
    var ph = H - m.t - m.b;

    var showSma20 = $("chkSma20").checked;
    var showSma50 = $("chkSma50").checked;
    var showSma200 = $("chkSma200").checked;

    var vals = [];
    trDays.forEach(function (d) {
      vals.push(d.bar_base, d.bar_top, d.close);
      if (showSma20 && d.sma_20) vals.push(d.sma_20);
      if (showSma50 && d.sma_50) vals.push(d.sma_50);
      if (showSma200 && d.sma_200) vals.push(d.sma_200);
    });
    var minV = Math.min.apply(null, vals);
    var maxV = Math.max.apply(null, vals);
    var pad = (maxV - minV) * 0.12 || 100;
    minV -= pad; maxV += pad;

    function yPos(v) { return m.t + ((maxV - v) / (maxV - minV)) * ph; }
    var colW = pw / days.length;
    var barW = Math.max(is90 ? 5 : 10, colW * 0.62);

    var parts = [];
    // Grid lines & Y-axis
    for (var g = 0; g <= 4; g++) {
      var gv = minV + ((maxV - minV) * g) / 4;
      var gy = yPos(gv);
      parts.push('<line x1="' + m.l + '" y1="' + gy.toFixed(1) + '" x2="' + (W - m.r) + '" y2="' + gy.toFixed(1) + '" stroke="var(--border)" stroke-width="1"/>');
      parts.push('<text x="' + (m.l - 8) + '" y="' + (gy + 4).toFixed(1) + '" text-anchor="end" fill="var(--muted)" font-family="var(--mono)" font-size="12.5">' + fmtNum(gv, 0) + '</text>');
    }

    // Clean weekend-only bands (Sat-Sun) + mid-week NSE holiday diamond pins on bottom axis
    var macroMap = {};
    (data.macro_events || []).forEach(function (ev) { macroMap[ev.date] = ev; });

    var tickStep = is90 ? 5 : 3;
    var tickCount = 0;
    days.forEach(function (d, i) {
      var x0 = m.l + i * colW;
      var cx = x0 + colW / 2;
      if (d.type === "weekend") {
        parts.push('<rect x="' + x0.toFixed(1) + '" y="' + m.t + '" width="' + colW.toFixed(1) + '" height="' + ph + '" fill="var(--wknd-band)"/>');
      } else if (d.type === "nse_holiday") {
        // Diamond pin on bottom axis (no cluttering full vertical band!)
        var hy = m.t + ph;
        parts.push('<polygon class="wf-holiday" data-idx="' + i + '" points="' + cx.toFixed(1) + ',' + (hy - 6) + ' ' + (cx + 5).toFixed(1) + ',' + hy + ' ' + cx.toFixed(1) + ',' + (hy + 6) + ' ' + (cx - 5).toFixed(1) + ',' + hy + '" fill="var(--amber)" style="cursor:pointer"/>');
      }

      if (macroMap[d.date]) {
        parts.push('<line x1="' + cx.toFixed(1) + '" y1="' + (m.t - 6) + '" x2="' + cx.toFixed(1) + '" y2="' + (m.t + ph) + '" stroke="#0284C7" stroke-width="1" stroke-dasharray="2 3" opacity="0.65"/>');
        parts.push('<circle class="wf-macro" data-date="' + d.date + '" cx="' + cx.toFixed(1) + '" cy="' + (m.t - 10) + '" r="5" fill="#0284C7" style="cursor:pointer"/>');
      }

      // 2-row staggered X-axis in 90D mode so dates never overlap
      if (i % tickStep === 0 || i === days.length - 1) {
        var rowY = is90 ? ((tickCount % 2 === 0) ? (m.t + ph + 16) : (m.t + ph + 32)) : (H - 12);
        parts.push('<text x="' + cx.toFixed(1) + '" y="' + rowY + '" text-anchor="middle" fill="var(--muted)" font-family="var(--mono)" font-size="12">' + fmtDateShort(d.date) + '</text>');
        tickCount++;
      }
    });

    // Close-to-close bridges across non-trading gaps inside viewport
    var lastTrIdx = null, lastTrClose = null;
    days.forEach(function (d, i) {
      if (d.type === "trading") {
        if (lastTrIdx !== null && i - lastTrIdx > 1) {
          var x1 = m.l + lastTrIdx * colW + colW / 2;
          var x2 = m.l + i * colW + colW / 2;
          var by = yPos(lastTrClose);
          parts.push('<line x1="' + x1.toFixed(1) + '" y1="' + by.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + by.toFixed(1) + '" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="4 3"/>');
        }
        lastTrIdx = i;
        lastTrClose = d.close;
      }
    });

    function drawSma(field, color) {
      var pts = [];
      days.forEach(function (d, i) {
        if (d.type === "trading" && d[field]) {
          pts.push((m.l + i * colW + colW / 2).toFixed(1) + "," + yPos(d[field]).toFixed(1));
        }
      });
      if (pts.length > 1) {
        parts.push('<polyline fill="none" stroke="' + color + '" stroke-width="1.8" points="' + pts.join(" ") + '"/>');
      }
    }
    if (showSma20) drawSma("sma_20", "#0284C7");
    if (showSma50) drawSma("sma_50", "#D97706");
    if (showSma200) drawSma("sma_200", "#7C3AED");

    days.forEach(function (d, i) {
      if (d.type !== "trading") return;
      var cx = m.l + i * colW + colW / 2;
      var yTop = yPos(Math.max(d.bar_base, d.bar_top));
      var yBot = yPos(Math.min(d.bar_base, d.bar_top));
      var bh = Math.max(3, yBot - yTop);
      var fill = d.direction === "gain" ? "var(--gain)" : (d.direction === "loss" ? "var(--loss)" : "var(--muted)");
      parts.push('<rect class="wf-bar" data-idx="' + i + '" x="' + (cx - barW / 2).toFixed(1) + '" y="' + yTop.toFixed(1) + '" width="' + barW.toFixed(1) + '" height="' + bh.toFixed(1) + '" rx="2" fill="' + fill + '" style="cursor:pointer"/>');
    });

    svg.setAttribute("viewBox", "0 0 " + W + " " + H);
    svg.innerHTML = parts.join("");

    // Synchronized Underwater / Drawdown Chart Panel (separate % axis beneath waterfall!)
    var ddWrap = $("drawdownWrap");
    var showDd = $("chkDrawdown") && $("chkDrawdown").checked;
    ddWrap.hidden = !showDd;
    if (showDd) {
      var ddSvg = $("drawdownSvg");
      var dH = 95, dm = { t: 8, r: 16, b: 14, l: 64 };
      var dph = dH - dm.t - dm.b;
      var peak = null, minDd = 0, ddPts = [];
      days.forEach(function (d, i) {
        if (d.type !== "trading") return;
        if (peak === null || d.close > peak) peak = d.close;
        var dd = peak ? ((d.close - peak) / peak) * 100 : 0;
        if (dd < minDd) minDd = dd;
        ddPts.push({ x: m.l + i * colW + colW / 2, dd: dd });
      });
      var ddFloor = Math.min(-2, Math.floor(minDd - 0.5));
      function ddY(v) { return dm.t + (Math.abs(v) / Math.abs(ddFloor)) * dph; }
      var dParts = [];
      [0, ddFloor / 2, ddFloor].forEach(function (gv) {
        var gy = ddY(gv);
        dParts.push('<line x1="' + dm.l + '" y1="' + gy.toFixed(1) + '" x2="' + (W - dm.r) + '" y2="' + gy.toFixed(1) + '" stroke="var(--border)" stroke-width="1"/>');
        dParts.push('<text x="' + (dm.l - 8) + '" y="' + (gy + 3.5).toFixed(1) + '" text-anchor="end" fill="var(--muted)" font-family="var(--mono)" font-size="12">' + gv.toFixed(1) + '%</text>');
      });
      if (ddPts.length > 1) {
        var lineStr = ddPts.map(function (p) { return p.x.toFixed(1) + "," + ddY(p.dd).toFixed(1); }).join(" ");
        var areaStr = ddPts[0].x.toFixed(1) + "," + dm.t + " " + lineStr + " " + ddPts[ddPts.length - 1].x.toFixed(1) + "," + dm.t;
        dParts.push('<polygon points="' + areaStr + '" fill="var(--loss-soft)"/>');
        dParts.push('<polyline fill="none" stroke="var(--loss)" stroke-width="1.8" points="' + lineStr + '"/>');
      }
      $("ddMinBadge").textContent = "Max Underwater Depth in View: " + fmtSignedPct(minDd);
      ddSvg.setAttribute("viewBox", "0 0 " + W + " " + dH);
      ddSvg.innerHTML = dParts.join("");
    }

    // Tooltips for bars, mid-week holidays, and macro event pins
    var tip = $("chartTooltip");
    var wrap = $("waterfallWrap");
    function moveTip(e) {
      var rect = wrap.getBoundingClientRect();
      var left = e.clientX - rect.left + 14;
      if (left + 215 > rect.width) left = e.clientX - rect.left - 215;
      tip.style.left = Math.max(8, left) + "px";
      tip.style.top = Math.max(8, e.clientY - rect.top - 22) + "px";
    }
    svg.querySelectorAll(".wf-bar").forEach(function (bar) {
      bar.addEventListener("mouseenter", function () {
        var d = days[parseInt(bar.getAttribute("data-idx"), 10)];
        if (!d) return;
        tip.innerHTML =
          '<div class="mono" style="font-weight:700;margin-bottom:4px">' + (d.weekday_short || "") + ', ' + d.date + '</div>' +
          '<div>Close: <strong class="mono">' + fmtNum(d.close, 2) + '</strong></div>' +
          '<div>Change: <strong class="mono">' + fmtSignedPct(d.pct_change) + '</strong></div>' +
          '<div>Range: <span class="mono">' + fmtNum(d.low, 0) + ' – ' + fmtNum(d.high, 0) + '</span></div>' +
          '<div>RSI-14: <span class="mono">' + fmtNum(d.rsi_14, 1) + '</span> · SMA200: <span>' + (d.above_sma_200 ? 'Above' : 'Below') + '</span></div>';
        tip.hidden = false;
      });
      bar.addEventListener("mousemove", moveTip);
      bar.addEventListener("mouseleave", function () { tip.hidden = true; });
    });
    svg.querySelectorAll(".wf-holiday").forEach(function (el) {
      el.addEventListener("mouseenter", function () {
        var d = days[parseInt(el.getAttribute("data-idx"), 10)];
        tip.innerHTML = '<div class="mono" style="font-weight:700">NSE Market Holiday</div><div>' + d.date + ' · ' + (d.holiday_name || 'Exchange Closed') + '</div>';
        tip.hidden = false;
      });
      el.addEventListener("mousemove", moveTip);
      el.addEventListener("mouseleave", function () { tip.hidden = true; });
    });
    svg.querySelectorAll(".wf-macro").forEach(function (el) {
      el.addEventListener("mouseenter", function () {
        var ev = macroMap[el.getAttribute("data-date")];
        if (!ev) return;
        tip.innerHTML = '<div class="mono" style="font-weight:700">' + ev.tag + ' · ' + ev.date + '</div><div><strong>' + ev.title + '</strong></div><div>' + ev.note + '</div>';
        tip.hidden = false;
      });
      el.addEventListener("mousemove", moveTip);
      el.addEventListener("mouseleave", function () { tip.hidden = true; });
    });
  }

  function renderMonthlyHeatmap(data) {
    var mr = (data.analytics && data.analytics.rolling && data.analytics.rolling.monthly_returns) || {};
    var keys = Object.keys(mr).sort();
    var upCnt = 0, dnCnt = 0, best = -Infinity, worst = Infinity;
    $("monthlyHeatmap").innerHTML = keys.map(function (ym) {
      var v = Number(mr[ym].pct || 0);
      if (v >= 0) upCnt++; else dnCnt++;
      if (v > best) best = v;
      if (v < worst) worst = v;
      var alpha = Math.min(0.42, Math.max(0.08, Math.abs(v) / 14));
      var bg = v >= 0 ? ("rgba(15, 118, 110, " + alpha.toFixed(2) + ")") : ("rgba(194, 65, 12, " + alpha.toFixed(2) + ")");
      var clr = v >= 0 ? "var(--gain)" : "var(--loss)";
      return '<div class="tm-hm-cell" style="background:' + bg + '"><span class="tm-hm-month">' + fmtMonth(ym) + '</span><span class="tm-hm-val mono" style="color:' + clr + '">' + fmtSignedPct(v) + '</span></div>';
    }).join("");
    if (keys.length && $("monthlySummaryStrip")) {
      $("monthlySummaryStrip").textContent = upCnt + " Gain Months · " + dnCnt + " Loss Months  |  Best: " + fmtSignedPct(best) + "  |  Worst: " + fmtSignedPct(worst);
    }
  }

  function renderWeekdayMatrix(data) {
    var compB = (data.analytics && data.analytics.component_b && data.analytics.component_b[wdMode]) || {};
    var order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"];
    $("weekdayMatrix").innerHTML = order.map(function (day) {
      var s = compB[day];
      if (!s) return "";
      var winRate = s.total_sessions ? Math.round((s.positive_sessions / s.total_sessions) * 100) : 0;
      var isGain = s.avg_pct_change >= 0;
      return '<div class="tm-wd-row" title="' + s.positive_sessions + ' gain / ' + s.negative_sessions + ' loss out of ' + s.total_sessions + ' sessions"><span class="tm-wd-name">' + day.slice(0, 3) + '</span><div class="tm-wd-bar-track"><div class="tm-wd-bar-fill" style="width:' + winRate + '%"></div></div><span class="tm-wd-rate mono">' + winRate + '% win</span><span class="tm-wd-avg mono ' + (isGain ? "is-gain" : "is-loss") + '">' + fmtSignedPct(s.avg_pct_change) + '</span></div>';
    }).join("");
  }

  function renderBottomCards(data) {
    var r4 = (data.analytics && data.analytics.card_row_4) || {};
    var r5 = (data.analytics && data.analytics.card_row_5) || {};
    var latest = getLatestTrading(data) || {};

    $("streaksGrid").innerHTML =
      '<div class="tm-kv-item"><span>Longest Green Streak</span><strong class="mono">' + (r4.longest_green_streak ? r4.longest_green_streak.sessions + ' sessions' : '—') + '</strong><small>' + (r4.longest_green_streak ? fmtDateShort(r4.longest_green_streak.start_date) + ' – ' + fmtDateShort(r4.longest_green_streak.end_date) : '') + '</small></div>' +
      '<div class="tm-kv-item"><span>Longest Red Streak</span><strong class="mono">' + (r4.longest_red_streak ? r4.longest_red_streak.sessions + ' sessions' : '—') + '</strong><small>' + (r4.longest_red_streak ? fmtDateShort(r4.longest_red_streak.start_date) + ' – ' + fmtDateShort(r4.longest_red_streak.end_date) : '') + '</small></div>' +
      '<div class="tm-kv-item"><span>Post-Weekend Avg Gap</span><strong class="mono">' + fmtSignedPct(r4.post_weekend_avg_pct) + '</strong><small>Fri Close → Mon Close</small></div>' +
      '<div class="tm-kv-item"><span>Days Above 30D Avg</span><strong class="mono">' + fmtNum(r4.pct_days_above_30d_avg, 1) + '%</strong><small>Post-Holiday Avg: ' + fmtSignedPct(r4.post_holiday_avg_pct) + '</small></div>';
    $("gapDefNote").textContent = r4.gap_definition ? ("Gap Basis: " + r4.gap_definition) : "";

    var rsi = Number(latest.rsi_14);
    var sma200 = Number(latest.sma_200);
    var dist200 = (latest.close && sma200) ? fmtSignedPct(((latest.close - sma200) / sma200) * 100) : "—";

    $("techGrid").innerHTML =
      '<div class="tm-kv-item"><span>RSI (14-Day Momentum)</span><strong class="mono">' + fmtNum(latest.rsi_14, 1) + '</strong><small>Reference lines: 30 and 70</small></div>' +
      '<div class="tm-kv-item"><span>200-Day Trend Line</span><strong class="mono">' + dist200 + ' vs SMA200</strong><small>' + (latest.above_sma_200 ? "Above" : "Below") + ' ' + fmtNum(sma200, 0) + '</small></div>' +
      '<div class="tm-kv-item"><span>30D Swing Breakdown</span><strong class="mono">' + (r5.high_vol_days || 0) + ' Wide / ' + (r5.calm_days || 0) + ' Quiet</strong><small>Relative to 1Y normal swing</small></div>' +
      '<div class="tm-kv-item"><span>Swing Ratio vs 1Y</span><strong class="mono">' + fmtNum(r5.swing_ratio, 2) + '×</strong><small>1.00× = 1-year average swing</small></div>';
    renderDispersion(data);
  }

  function renderDispersion(data) {
    var grid = $("dispersionGrid");
    if (!grid) return;
    var dispMap = (data.analytics && data.analytics.session_dispersion) || {};
    var dObj = dispMap[dispWin];
    var b = dObj && dObj.buckets ? dObj.buckets : { quiet: 0, normal: 0, active: 0, tail: 0 };
    var tot = (b.quiet + b.normal + b.active + b.tail) || 1;
    var items = [
      { k: "quiet", lbl: "< 0.5% Move", sub: "Quiet" },
      { k: "normal", lbl: "0.5–1.0%", sub: "Normal" },
      { k: "active", lbl: "1.0–2.0%", sub: "Active" },
      { k: "tail", lbl: "> 2.0% Move", sub: "Tail" }
    ];
    grid.innerHTML = items.map(function (it) {
      var cnt = b[it.k] || 0;
      var share = Math.round((cnt / tot) * 100);
      return '<div class="tm-disp-cell"><span>' + it.lbl + '</span><strong class="mono">' + cnt + 'd</strong><small class="mono">' + share + '% · ' + it.sub + '</small></div>';
    }).join("");
  }



  function renderHero3mChart(data) {
    var pts = (data.analytics && data.analytics.hero_sparkline_3m) || [];
    if (pts.length < 5) {
      var tr = getHistory(data).filter(function (d) { return d.type === "trading"; }).slice(-63);
      pts = tr.map(function (d) { return [d.date, d.close]; });
    }
    if (pts.length < 5 || !$("hero3mBox")) return;
    $("hero3mBox").hidden = false;
    var vals = pts.map(function (p) { return Number(p[1]); });
    var minV = Math.min.apply(null, vals), maxV = Math.max.apply(null, vals);
    var span = (maxV - minV) || 1;
    var W = 360, H = 66, pad = 4;
    var coords = vals.map(function (v, idx) {
      var x = pad + (idx / (vals.length - 1)) * (W - pad * 2);
      var y = pad + ((maxV - v) / span) * (H - pad * 2);
      return x.toFixed(1) + "," + y.toFixed(1);
    });
    var firstV = vals[0], lastV = vals[vals.length - 1];
    var pct = firstV ? ((lastV - firstV) / firstV) * 100 : 0;
    var isUp = pct >= 0;
    var stroke = isUp ? "var(--gain)" : "var(--loss)";
    var fill = isUp ? "var(--gain-soft)" : "var(--loss-soft)";
    var area = pad + "," + (H - pad) + " " + coords.join(" ") + " " + (W - pad) + "," + (H - pad);
    $("hero3mSvg").innerHTML =
      '<polygon points="' + area + '" fill="' + fill + '"/>' +
      '<polyline fill="none" stroke="' + stroke + '" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" points="' + coords.join(" ") + '"/>';
    $("hero3mDelta").textContent = fmtDateShort(pts[0][0]) + " → " + fmtDateShort(pts[pts.length - 1][0]) + " (" + fmtSignedPct(pct) + ")";
    $("hero3mDelta").style.color = stroke;
  }

  function renderValuation(data) {
    var v = data.analytics && data.analytics.valuation;
    if (!v || !v.available || !$("valuationPanel")) return;
    $("valuationPanel").hidden = false;
    $("valKicker").textContent = "VALUATION CONTEXT · CONSOLIDATED BASELINE (" + v.baseline_start.slice(0, 4) + "–" + v.as_of.slice(0, 4) + " · AS OF " + v.as_of + ")";
    $("valZoneBadge").textContent = v.zone + " (" + ord(v.pe.percentile) + " pct)";
    $("valGrid").innerHTML =
      '<div class="tm-val-card"><span>Trailing P/E (Consolidated)</span><strong class="mono">' + fmtNum(v.pe.current, 2) + '×</strong><small>Post-2021 Median: ' + fmtNum(v.pe.median, 2) + '× · ' + ord(v.pe.percentile) + ' pct</small></div>' +
      '<div class="tm-val-card"><span>Price-to-Book (P/B)</span><strong class="mono">' + fmtNum(v.pb.current, 2) + '×</strong><small>Post-2021 Median: ' + fmtNum(v.pb.median, 2) + '×' + (v.pb.percentile !== null ? (' · ' + ord(v.pb.percentile) + ' pct') : '') + '</small></div>' +
      '<div class="tm-val-card"><span>Dividend Yield</span><strong class="mono">' + fmtNum(v.div_yield.current, 2) + '%</strong><small>Post-2021 Median: ' + fmtNum(v.div_yield.median, 2) + '%' + (v.div_yield.percentile !== null ? (' · ' + ord(v.div_yield.percentile) + ' pct') : '') + '</small></div>';
    document.querySelectorAll(".tm-val-zones .vz").forEach(function (el) {
      el.classList.toggle("is-active", el.getAttribute("data-vz") === v.zone);
    });
  }

  function renderVolConeAndRisk(data) {
    var lh = data.long_history;
    if (!lh || !lh.available || !$("volRiskSection")) return;
    var cone = lh.vol_cone || [];
    var ra = lh.risk_adjusted || {};
    if (!cone.length && !(ra.horizons && Object.keys(ra.horizons).length)) return;
    $("volRiskSection").hidden = false;

    if (cone.length && $("volConeTbody")) {
      $("volConeTbody").innerHTML = cone.map(function (c) {
        return '<tr><td class="tm-td-lbl">' + c.window + '</td><td><strong>' + c.current.toFixed(1) + '%</strong></td><td>' + c.min.toFixed(1) + '%</td><td>' + c.median.toFixed(1) + '%</td><td>' + c.max.toFixed(1) + '%</td><td>' + c.percentile + 'th</td></tr>';
      }).join("");
    }
    if (ra.horizons && $("riskAdjTbody")) {
      var keys = ["1y", "3y", "5y"].filter(function (k) { return ra.horizons[k]; });
      $("riskAdjTbody").innerHTML = keys.map(function (k) {
        var h = ra.horizons[k];
        return '<tr><td class="tm-td-lbl">' + h.years + 'Y</td><td class="' + (h.cagr_pct >= 0 ? "is-gain" : "is-loss") + '">' + fmtSignedPct(h.cagr_pct) + '</td><td>' + h.vol_ann_pct.toFixed(1) + '%</td><td>' + fmtNum(h.sharpe, 2) + '</td><td>' + fmtNum(h.sortino, 2) + '</td><td class="is-loss">' + fmtSignedPct(h.max_dd_pct) + '</td></tr>';
      }).join("");
      if (ra.best_month && ra.worst_month && $("monthExtremesStrip")) {
        $("monthExtremesStrip").textContent = "Full History Monthly Extremes — Best: " + fmtSignedPct(ra.best_month.pct) + " (" + fmtMonth(ra.best_month.month) + ")  |  Worst: " + fmtSignedPct(ra.worst_month.pct) + " (" + fmtMonth(ra.worst_month.month) + ")";
      }
    }
  }

  function exportHistoryCsv() {
    if (!payload) return;
    var hist = getHistory(payload).filter(function (d) { return d.type === "trading"; });
    var lines = ["date,open,high,low,close,prev_close,pct_change,sma_20,sma_50,sma_200,rsi_14"];
    hist.forEach(function (d) {
      lines.push([d.date, d.open, d.high, d.low, d.close, d.prev_close, d.pct_change, d.sma_20, d.sma_50, d.sma_200, d.rsi_14].map(function (v) { return v === null || v === undefined ? "" : v; }).join(","));
    });
    var blob = new Blob([lines.join("\n")], { type: "text/csv;charset=utf-8;" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = ((payload.meta && payload.meta.index_id) || "nifty50") + "-history-" + ((payload.meta && payload.meta.window_end) || "latest") + ".csv";
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  }

  function checkStaleData(data) {
    var endStr = data.meta && data.meta.window_end;
    if (!endStr || !$("staleAlert")) return;
    var parts = endStr.split("-");
    var endDt = new Date(Date.UTC(parseInt(parts[0], 10), parseInt(parts[1], 10) - 1, parseInt(parts[2], 10)));
    var diffDays = Math.floor((Date.now() - endDt.getTime()) / 86400000);
    if (diffDays > 4) {
      $("staleAlert").textContent = "Data freshness notice: Latest archived closing level is " + endStr + " (" + diffDays + " days ago). Check the daily GitHub Action if this is unexpected.";
      $("staleAlert").hidden = false;
    }
  }

  function renderMissingBest(lh) {
    var mb = lh.missing_best_days || {};
    var obj = mb[mbWin] || mb["10y"] || mb["15y"];
    if (!obj || !$("missingBestGrid")) return;
    var items = [
      { lbl: "Stayed Invested (" + obj.years + "Y)", d: obj.stayed_invested, prim: true },
      { lbl: "Missed 5 Best Days", d: obj.missed_5, prim: false },
      { lbl: "Missed 10 Best Days", d: obj.missed_10, prim: false },
      { lbl: "Missed 20 Best Days", d: obj.missed_20, prim: false }
    ];
    $("missingBestGrid").innerHTML = items.map(function (it) {
      return '<div class="tm-mb-card ' + (it.prim ? "is-primary" : "") + '"><span>' + it.lbl + '</span><strong class="mono">' + fmtSignedPct(it.d.cagr_pct) + ' p.a.</strong><small class="mono">₹1L → ₹' + fmtNum(it.d.lakh_value, 0) + '</small></div>';
    }).join("");
    if ($("missingBestClusterNote")) {
      $("missingBestClusterNote").textContent = "Clustering observation (" + obj.start_date.slice(0, 4) + "–" + obj.end_date.slice(0, 4) + "): " + obj.best_near_worst_count + " of the 10 best single days occurred within 14 calendar days of the 10 worst days.";
    }
  }

  function renderLongHistory(data) {
    var lh = data.long_history;
    if (!lh || !lh.available) return;

    // 10Y+ Volatility Percentile in Temperament card
    if (lh.percentiles && lh.percentiles.vol_20d_percentile !== null && $("volPctileCell")) {
      $("volPctileCell").hidden = false;
      $("statVolPctile").textContent = ord(lh.percentiles.vol_20d_percentile) + " pct (±" + fmtNum(lh.percentiles.expected_1sigma_monthly_pct, 1) + "% 1σ/mo)";
    }

    // Rolling Returns & SIP XIRR
    var rr = lh.rolling_returns || {};
    var rrKeys = ["1y", "3y", "5y", "10y"].filter(function (k) { return rr[k]; });
    if (rrKeys.length && $("rollingSection")) {
      $("rollingSection").hidden = false;
      $("lhKicker").textContent = "LONG-HISTORY DISTRIBUTION (" + lh.meta.start_date.slice(0, 4) + "–" + lh.meta.end_date.slice(0, 4) + " · " + lh.meta.years_covered + " YRS)";
      var rows = [];
      rrKeys.forEach(function (k) {
        var r = rr[k];
        var ls = r.lumpsum;
        rows.push(
          '<tr><td class="tm-td-lbl">' + r.years + ' Year</td><td>Lump-sum</td>' +
          '<td class="' + (ls.min >= 0 ? "is-gain" : "is-loss") + '">' + fmtSignedPct(ls.min) + '</td>' +
          '<td>' + fmtSignedPct(ls.p25) + '</td><td class="is-gain"><strong>' + fmtSignedPct(ls.median) + '</strong></td>' +
          '<td>' + fmtSignedPct(ls.p75) + '</td><td class="is-gain">' + fmtSignedPct(ls.max) + '</td>' +
          '<td>' + ls.pct_positive.toFixed(0) + '%</td></tr>'
        );
        if (r.sip) {
          var sp = r.sip;
          rows.push(
            '<tr><td class="tm-td-lbl"></td><td>Monthly SIP</td>' +
            '<td class="' + (sp.min >= 0 ? "is-gain" : "is-loss") + '">' + fmtSignedPct(sp.min) + '</td>' +
            '<td>' + fmtSignedPct(sp.p25) + '</td><td class="is-gain"><strong>' + fmtSignedPct(sp.median) + '</strong></td>' +
            '<td>' + fmtSignedPct(sp.p75) + '</td><td class="is-gain">' + fmtSignedPct(sp.max) + '</td>' +
            '<td>' + sp.pct_positive.toFixed(0) + '%</td></tr>'
          );
        }
      });
      $("rollingTbody").innerHTML = rows.join("");
    }

    // ATH & Intra-Year Drawdown Tracker
    var dt = lh.drawdown_tracker;
    if (dt && $("drawdownTrackerSection")) {
      $("drawdownTrackerSection").hidden = false;
      $("athStrip").innerHTML =
        '<div class="tm-ath-box"><span>All-Time High</span><strong class="mono">' + fmtNum(dt.ath_value, 2) + '</strong><small>' + dt.ath_date + '</small></div>' +
        '<div class="tm-ath-box"><span>Current Drawdown</span><strong class="mono">' + fmtSignedPct(dt.current_dd_pct) + '</strong><small>Below ATH</small></div>' +
        '<div class="tm-ath-box"><span>Days Since Peak</span><strong class="mono">' + dt.days_since_ath + ' days</strong><small>Calendar days</small></div>' +
        '<div class="tm-ath-box"><span>Tail Days (±3%)</span><strong class="mono">' + (lh.tail_risk ? lh.tail_risk.days_beyond_3pct + 'd (' + lh.tail_risk.pct_beyond_3pct + '%)' : '—') + '</strong><small>Since ' + lh.meta.start_date.slice(0, 4) + '</small></div>';

      $("intraYearGrid").innerHTML = (dt.intra_year || []).map(function (y) {
        var rCls = y.return_pct >= 0 ? "is-gain" : "is-loss";
        return '<div class="tm-iy-col"><span class="tm-iy-yr">' + y.year + '</span><span class="tm-iy-dd">' + y.max_dd_pct.toFixed(1) + '%</span><span class="tm-iy-ret ' + rCls + '">' + (y.return_pct >= 0 ? "+" : "") + y.return_pct.toFixed(1) + '%</span></div>';
      }).join("");

      $("topDdTbody").innerHTML = (dt.top_drawdowns || []).map(function (ep) {
        return '<tr><td class="is-loss">' + fmtSignedPct(ep.depth_pct) + '</td><td>' + ep.peak_date + '</td><td>' + ep.trough_date + '</td><td>' + ep.recovery_date + '</td><td>' + ep.days_to_trough + 'd</td><td>' + (ep.days_to_recover !== null ? ep.days_to_recover + 'd' : 'Ongoing') + '</td></tr>';
      }).join("");
    }

    // Missing Best Days + Conditional History
    var ch = lh.conditional_history;
    if ((lh.missing_best_days && Object.keys(lh.missing_best_days).length) || (ch && ch.available)) {
      $("implicationsRow").hidden = false;
      renderMissingBest(lh);
      if (ch && ch.available) {
        $("condStateDesc").textContent = "Current State: " + ch.state_label + ". Historical subsequent annualized return ranges after comparable states:";
        var hOrder = [{ k: "1y", lbl: "1 Year" }, { k: "3y", lbl: "3 Years" }, { k: "5y", lbl: "5 Years" }];
        $("condTbody").innerHTML = hOrder.map(function (h) {
          var o = ch.horizons && ch.horizons[h.k];
          if (!o || o.suppressed) {
            return '<tr><td class="tm-td-lbl">' + h.lbl + '</td><td colspan="6" style="color:var(--muted)">Suppressed — fewer than 3 independent historical periods</td></tr>';
          }
          return '<tr><td class="tm-td-lbl">' + h.lbl + '</td><td class="' + (o.min >= 0 ? "is-gain" : "is-loss") + '">' + fmtSignedPct(o.min) + '</td><td>' + fmtSignedPct(o.p25) + '</td><td class="is-gain"><strong>' + fmtSignedPct(o.median) + '</strong></td><td>' + fmtSignedPct(o.p75) + '</td><td class="is-gain">' + fmtSignedPct(o.max) + '</td><td>~' + o.effective_periods + '</td></tr>';
        }).join("");
      }
    }
  }

  // -------------------------------------------------------------------------
  // Live-Number Insight Drawer (AI_NARRATIVE_EXEMPLARS.md editorial doctrine)
  // -------------------------------------------------------------------------
  function buildDrawerContent(topic, data) {
    var name = (data.meta && data.meta.display_name) || "NIFTY 50";
    var latest = getLatestTrading(data) || {};
    var sig = (data.analytics && data.analytics.sigma) || {};
    var r5 = (data.analytics && data.analytics.card_row_5) || {};
    var r2 = (data.analytics && data.analytics.card_row_2) || {};
    var r4 = (data.analytics && data.analytics.card_row_4) || {};
    var roll = (data.analytics && data.analytics.rolling) || {};
    var disp1y = (data.analytics && data.analytics.session_dispersion && data.analytics.session_dispersion["1y"]) || {};
    var secs = (data.analytics && data.analytics.sectors) || [];

    var boundaryHtml =
      '<div class="tm-drawer-boundary"><strong>Where personal context matters:</strong> An index reading can clarify market behaviour, but it cannot know your household cash flow, goal horizon, liquidity needs, or tax position. Treat these numbers as historical orientation rather than an action trigger.</div>';

    var GUIDE_SLUGS = {
      closing:          { href: "https://guides.fundyourfreedom.in/daily-standard-deviation-sigma/", label: "Read the full guide: Daily Standard Deviation & Sigma →" },
      temperament:      { href: "https://guides.fundyourfreedom.in/direction-vs-width-market-temperament/", label: "Read the full guide: Direction vs Width →" },
      valuation:        { href: "https://guides.fundyourfreedom.in/nifty-pe-march-2021-shift/", label: "Read the full guide: The March 2021 NIFTY P/E Shift →" },
      sectors:          { href: "https://guides.fundyourfreedom.in/flat-index-active-market/", label: "Read the full guide: Why a Flat Index Is Rarely a Flat Market →" },
      returns:          { href: "https://guides.fundyourfreedom.in/bogle-return-decomposition/", label: "Read the full guide: Bogle's Return Decomposition →" },
      rolling:          { href: "https://guides.fundyourfreedom.in/rolling-returns-and-sip-xirr/", label: "Read the full guide: Rolling Distributions & SIP XIRR →" },
      drawdown:         { href: "https://guides.fundyourfreedom.in/underwater-curves-intra-year-drawdowns/", label: "Read the full guide: Underwater Curves & Intra-Year Dips →" },
      drawdown_tracker: { href: "https://guides.fundyourfreedom.in/underwater-curves-intra-year-drawdowns/", label: "Read the full guide: Underwater Curves & Intra-Year Dips →" },
      conditional:      { href: "https://guides.fundyourfreedom.in/reading-historical-ranges/", label: "Read the full guide: Reading Conditional Historical Ranges →" },
      vol_cone:         { href: "https://guides.fundyourfreedom.in/implied-vs-realised-volatility-india-vix/", label: "Read the full guide: Implied vs Realised Volatility →" },
      risk_adj:         { href: "https://guides.fundyourfreedom.in/absolute-cagr-xirr/", label: "Read the full guide: How to Read a Return →" },
      sma20:            { href: "https://guides.fundyourfreedom.in/waterfall-calendar-bridges-moving-averages/", label: "Read the full guide: Waterfall Calendar & Moving Averages →" },
      sma50:            { href: "https://guides.fundyourfreedom.in/waterfall-calendar-bridges-moving-averages/", label: "Read the full guide: Waterfall Calendar & Moving Averages →" },
      sma200:           { href: "https://guides.fundyourfreedom.in/waterfall-calendar-bridges-moving-averages/", label: "Read the full guide: Waterfall Calendar & Moving Averages →" },
      monthly:          { href: "https://guides.fundyourfreedom.in/rolling-returns-and-sip-xirr/", label: "Read the full guide: Rolling Distributions & SIP XIRR →" },
      weekday:          { href: "https://guides.fundyourfreedom.in/rsi-tail-days-streaks-weekdays/", label: "Read the full guide: RSI, Tail Days & Weekday Patterns →" },
      streaks:          { href: "https://guides.fundyourfreedom.in/rsi-tail-days-streaks-weekdays/", label: "Read the full guide: RSI, Tail Days & Weekday Patterns →" },
      dispersion:       { href: "https://guides.fundyourfreedom.in/rsi-tail-days-streaks-weekdays/", label: "Read the full guide: RSI, Tail Days & Weekday Patterns →" },
      methodology:      { href: "/methodology/", label: "Open full Methodology & Data Trust page →" }
    };

    function compose(kicker, title, metrics, recognition, objection, mechanism, question) {
      var mHtml = metrics && metrics.length
        ? '<div class="tm-drawer-metrics">' + metrics.map(function (x) {
            return '<div class="tm-dm-box"><span>' + x[0] + '</span><strong class="mono">' + x[1] + '</strong></div>';
          }).join("") + '</div>'
        : "";
      var g = GUIDE_SLUGS[topic];
      var guideHtml = g ? '<a class="tm-drawer-guide-link" href="' + g.href + '">' + g.label + '</a>' : "";
      return {
        kicker: kicker,
        title: title,
        html: mHtml +
          '<div class="tm-drawer-section"><h4>What you are looking at</h4><p>' + recognition + '</p></div>' +
          '<div class="tm-drawer-section"><h4>Why the headline can mislead</h4><p>' + objection + '</p></div>' +
          '<div class="tm-drawer-section"><h4>How the mechanism works</h4><p>' + mechanism + '</p></div>' +
          '<div class="tm-drawer-question">' + question + '</div>' +
          guideHtml +
          boundaryHtml
      };
    }



    if (topic === "valuation") {
      var val = (data.analytics && data.analytics.valuation) || {};
      return compose(
        "3-PILLAR VALUATION CONTEXT",
        "Reading P/E, P/B & Dividend Yield Together",
        [
          ["Trailing P/E", val.pe ? (fmtNum(val.pe.current, 2) + "× (" + ord(val.pe.percentile) + " pct)") : "—"],
          ["Post-2021 Median P/E", val.pe ? (fmtNum(val.pe.median, 2) + "×") : "—"],
          ["Price-to-Book (P/B)", val.pb ? (fmtNum(val.pb.current, 2) + "×") : "—"],
          ["Dividend Yield", val.div_yield ? (fmtNum(val.div_yield.current, 2) + "%") : "—"]
        ],
        "NIFTY 50 currently sits in the " + (val.zone || "current") + " zone against its post-March 2021 consolidated earnings baseline. Showing P/E, P/B, and Dividend Yield side by side prevents any single temporarily distorted metric from dominating the picture.",
        "Comparing today's NIFTY P/E against a 15-year average that blends pre-March 2021 standalone earnings with post-March 2021 consolidated earnings can make current multiples look artificially low. Likewise, during earnings collapses (such as UK FTSE 100 in 2020), trailing P/E spikes right near market bottoms.",
        "Valuation percentiles describe where today's multiple sits relative to its own apples-to-apples history — Compressed (<25th), Near Median (25–60th), Above Median (60–85th), or Historically Stretched (>85th) — without turning a multiple into a buy or sell signal.",
        "When you see a headline P/E chart anywhere, do you check whether its earnings basis is apples-to-apples and whether P/B and dividend yield tell a consistent story?"
      );
    }

    if (topic === "vol_cone" || topic === "risk_adj") {
      return compose(
        topic === "vol_cone" ? "REALISED VOLATILITY CONE" : "RISK-ADJUSTED & TAIL SUMMARY",
        topic === "vol_cone" ? "Comparing Today's Volatility Across Time Horizons" : "Return Per Unit of Volatility (Sharpe & Sortino)",
        [
          ["Risk-Free Proxy", "6.5% p.a. (T-Bill)"],
          ["History Depth", (data.long_history && data.long_history.meta) ? (data.long_history.meta.years_covered + " years") : "—"]
        ],
        topic === "vol_cone"
          ? "Short-term 1-month volatility swings widely from quiet spells to sudden storms, whereas 12-month realized volatility clusters in a much tighter band. The volatility cone shows where each horizon sits against its own full historical range."
          : "Sharpe compares excess return (above a 6.5% risk-free proxy) against total volatility, while Sortino penalizes only downside volatility. Together with Max Drawdown, they show how much turbulence accompanied historical returns.",
        "A single high or low short-term ratio rarely persists unchanged; one strong or weak quarter can swing a 1-year Sharpe ratio dramatically.",
        "Reading volatility across multiple horizons and pairing returns with downside risk keeps expectations grounded in the actual trade-off between compounding and discomfort.",
        "Does your portfolio horizon match the multi-year window over which risk-adjusted equity behaviour becomes steadier?"
      );
    }

    if (topic === "methodology") {
      var lhM = (data.long_history && data.long_history.meta) || {};
      return compose(
        "METHODOLOGY & DATA TRUST",
        "How Every Metric Is Computed & Sourced",
        [
          ["Data As Of", (data.meta && data.meta.window_end) || "—"],
          ["Long Archive Span", lhM.start_date ? (lhM.start_date + " – " + lhM.end_date) : "Daily snapshots"],
          ["Schema Version", (data.meta && data.meta.schema_version) || "2.5"],
          ["Audit Trail", "Daily Git JSON Snapshots"]
        ],
        "All numbers on this terminal are pre-computed daily after market close in Python from archived closing levels — zero live third-party browser scraping. Short-term analytics use daily snapshots; long-horizon rolling returns, drawdowns, and percentiles merge the 2007–present archive.",
        "Price-index returns exclude dividends (unlike Total Return Index / TRI), which understates long-term equity compounding by roughly 1–1.5% annually. Overlapping rolling windows are not independent observations, so conditional history explicitly reports effective independent periods.",
        "Every calculation follows transparent rules: Trailing 1M/3M/6M/1Y anchor to calendar lookbacks (aligning 1M with the 30D waterfall); YTD anchors to the prior year-end close; Volatility uses 20D/60D annualized standard deviation; SIP XIRR models equal monthly instalments on the first trading day of each month.",
        "Transparency builds trust: if any daily job misses a weekday, a stale-data banner surfaces automatically at the top of the page."
      );
    }

    if (topic === "rolling" || topic === "drawdown_tracker" || topic === "conditional") {
      return compose(
        "LONG-HISTORY IMPLICATIONS",
        topic === "rolling" ? "Why Rolling Distributions Beat Point-to-Point Returns" : (topic === "drawdown_tracker" ? "Normalising Intra-Year Declines" : "Reading Conditional Historical Ranges"),
        [
          ["History Depth", (data.long_history && data.long_history.meta) ? (data.long_history.meta.years_covered + " years") : "—"],
          ["ATH Drawdown", (data.long_history && data.long_history.drawdown_tracker) ? fmtSignedPct(data.long_history.drawdown_tracker.current_dd_pct) : "—"]
        ],
        "Point-to-point returns depend heavily on the single start date you happen to pick. Looking across thousands of rolling 1-, 3-, 5-, and 10-year windows — and across every calendar year's largest temporary dip — shows the true range of historical outcomes.",
        "Even a strong 10-year historical median does not eliminate the possibility of a negative 1-year or 3-year stretch, and a favourable historical range after a comparable regime is never a promise of what happens next.",
        "Use these panels to calibrate expectations rather than predict direction: notice how dispersion narrows as holding periods lengthen, how temporary intra-year dips occur in almost every calendar year, and how conditional ranges always display min, quartiles, median, max, and independent sample counts.",
        "Does your investment horizon match the timeframe over which historical equity return ranges have been steadier, or are you expecting short-term certainty from a long-term asset?"
      );
    }

    if (topic === "closing") {
      return compose(
        "CLOSING LEVEL & SIGMA NORMALCY",
        "Reading Today's Close Against Routine Noise",
        [
          ["Closing Level", fmtNum(latest.close, 2)],
          ["Today's Sigma Score", (sig.today_sigma >= 0 ? "+" : "") + fmtNum(sig.today_sigma, 2) + "σ"],
          ["1Y Daily 1σ Band", "±" + fmtNum(sig.std_1y_pct, 2) + "%"],
          ["Distance from 52W High", fmtSignedPct(roll.distance_from_52w_high_pct)]
        ],
        "Checking the closing number at the end of a workday often creates an instant urge to assign a story to it. Today " + name + " closed at " + fmtNum(latest.close, 2) + " (" + fmtSignedPct(latest.pct_change) + "), which registers as " + fmtNum(sig.today_sigma, 2) + "σ — " + (sig.normalcy_label || "routine movement").toLowerCase() + " against the past year's typical ±" + fmtNum(sig.std_1y_pct, 2) + "% daily band.",
        "A single closing level near a 52-week high can feel either comforting or alarming, even when nothing structurally unusual occurred in the session. Conversely, a quiet-looking 15-point move can hide wide intraday swings.",
        "Standard deviation measures how widely daily returns normally scatter around zero. Roughly two-thirds of ordinary trading sessions fall inside ±1σ. Moves beyond ±2σ are genuine statistical outliers; everything inside ±1σ is usually the market breathing.",
        "Before reacting to today's closing headline, ask: did the market actually break outside its routine ±" + fmtNum(sig.std_1y_pct, 2) + "% daily band, or am I reacting to ordinary background motion?"
      );
    }

    if (topic === "temperament") {
      var vixLine = (r5.india_vix && r5.india_vix.close)
        ? (" India VIX currently reads " + fmtNum(r5.india_vix.close, 1) + " against 30-day realized volatility of " + fmtNum(r5.realized_vol_30d_ann, 1) + "%.")
        : "";
      return compose(
        "2-AXIS MARKET TEMPERAMENT",
        (r5.regime_2axis || "Market Regime") + " Explained",
        [
          ["2-Axis State", r5.regime_2axis || "—"],
          ["30D Avg Swing", fmtNum(r5.avg_daily_swing_pts, 0) + " pts (" + fmtNum(r5.avg_daily_swing_pct, 2) + "%)"],
          ["1Y Normal Swing", fmtNum(r5.norm_1y_swing_pts, 0) + " pts"],
          ["Deepest Dip in 30D", r5.intra_period_drawdown ? fmtSignedPct(r5.intra_period_drawdown.pct) : "—"]
        ],
        "Volatility alone only tells half a story. Crossing direction with intraday width places " + name + " in a " + (r5.regime_2axis || "current").toLowerCase() + " phase: swings averaged " + fmtNum(r5.avg_daily_swing_pts, 0) + " points versus a 1-year norm of " + fmtNum(r5.norm_1y_swing_pts, 0) + " points, while the deepest temporary dip inside this 30-day window was " + (r5.intra_period_drawdown ? fmtSignedPct(r5.intra_period_drawdown.pct) : "—") + "." + vixLine,
        "It is easy to assume that 'elevated swings' automatically means a falling market, or that a rising month had no discomfort. Intraday swing measures width (High minus Low), never direction — so a rising market can still feel bumpy day to day.",
        "Separating trend from choppiness clarifies the trade-off every equity participant faces: calmer climbs feel easier to hold, while wider swings test temperament even when the broader direction remains positive. Neither state promises what the next month will bring.",
        "If an index can climb over a month while still handing out a " + (r5.intra_period_drawdown ? fmtSignedPct(r5.intra_period_drawdown.pct) : "temporary") + " mid-month dip, how much routine turbulence is your own plan built to absorb without being abandoned?"
      );
    }

    if (topic === "sectors") {
      var topS = secs[0], botS = secs[secs.length - 1];
      return compose(
        "UNDER THE HOOD · SECTOR PULSE",
        "Why a Flat Index Is Rarely a Flat Market",
        [
          ["Strongest Sector", topS ? (topS.name + " (" + fmtSignedPct(topS.pct_change) + ")") : "—"],
          ["Weakest Sector", botS ? (botS.name + " (" + fmtSignedPct(botS.pct_change) + ")") : "—"]
        ],
        "When " + name + " closes nearly unchanged (" + fmtSignedPct(latest.pct_change) + "), it is tempting to conclude that nothing happened. Underneath the headline, leadership rotated: " + (topS ? topS.name + " led at " + fmtSignedPct(topS.pct_change) : "leading sectors rose") + " while " + (botS ? botS.name + " trailed at " + fmtSignedPct(botS.pct_change) : "lagging sectors pulled back") + ".",
        "Treating a single headline index as one uniform asset hides how often gains in one pocket of the economy offset pressure in another.",
        "Market-cap weighted indices blend banks, technology, energy, consumer staples, and industrials into one weighted average. Internal rotation is a normal feature of diversified equity markets and explains why broad funds often behave more smoothly than single sectors.",
        "When you check the market, are you noticing the single headline number — or how diversification quietly cancels out opposing moves underneath?"
      );
    }

    if (topic === "returns") {
      var m1 = r2["1m"] || {}, y1 = r2["1y"] || {};
      return compose(
        "MULTI-PERIOD PERSPECTIVE",
        "Why Path Matters as Much as Point-to-Point Return",
        [
          ["1M Return (Worst Dip)", fmtSignedPct(m1.pct) + " (" + fmtSignedPct(m1.max_drawdown_pct) + ")"],
          ["1Y Return (Worst Dip)", fmtSignedPct(y1.pct) + " (" + fmtSignedPct(y1.max_drawdown_pct) + ")"]
        ],
        "Trailing returns compare today's close against calendar anchors (" + (m1.base_date ? "1M vs " + m1.base_date : "exact dates") + "). The sparkline box beneath each return card reveals what the headline percentage conceals: the actual journey and the deepest dip experienced along the way.",
        "Two investments can both show the exact same 1-year return while delivering completely different emotional experiences — one via a steady slope, the other through a sharp drawdown and recovery.",
        "Pairing point-to-point return with intra-period worst dip replaces a flat outcome with a realistic trade-off: equity returns are rarely earned in straight lines, and the temporary dip is the admission price of staying invested across the window.",
        "Looking at the 1-year worst dip (" + fmtSignedPct(y1.max_drawdown_pct) + "), would your household's near-term obligations survive a similar temporary drop without forcing an untimely exit?"
      );
    }

    if (topic === "drawdown") {
      return compose(
        "UNDERWATER CURVE (DRAWDOWN %)",
        "Reading Temporary Pullbacks From Rolling Peaks",
        [
          ["Current Dist. from 52W High", fmtSignedPct(roll.distance_from_52w_high_pct)],
          ["30D Deepest Dip", r5.intra_period_drawdown ? fmtSignedPct(r5.intra_period_drawdown.pct) : "—"]
        ],
        "The underwater panel below the waterfall resets to 0% whenever the index makes a fresh high inside the visible window, and shades downward in red whenever the index trades below that rolling peak.",
        "Many investors read a negative drawdown figure as a permanent loss or a sign that something is broken, even when the broader trend is still positive.",
        "Drawdown measures temporary distance from the most recent high-water mark, not whether you made or lost money overall. Even strong bull years spend most calendar days slightly below their peak — highs are brief milestones, while pullbacks are the normal terrain between them.",
        "Does seeing drawdowns mapped separately from price change how you distinguish a routine pullback from a structural change?"
      );
    }

    if (topic === "sma20" || topic === "sma50" || topic === "sma200") {
      var mapSma = {
        sma20: { lbl: "20-Day Moving Average (SMA 20)", val: latest.sma_20, note: "Tracks roughly one trading month of closing prices — reacts quickly to short-term swings and frequently crosses price during choppy ranges." },
        sma50: { lbl: "50-Day Moving Average (SMA 50)", val: latest.sma_50, note: "Tracks roughly one trading quarter — smooths out weekly noise to show medium-term momentum." },
        sma200: { lbl: "200-Day Moving Average (SMA 200)", val: latest.sma_200, note: "Averages nearly a full trading year of closes. Because each new day changes only 1/200th of the average, it moves very slowly and naturally appears almost flat inside a 30-day viewport — switch to 90D or scroll back to see its slope." }
      }[topic];
      var distSma = (latest.close && mapSma.val) ? fmtSignedPct(((latest.close - mapSma.val) / mapSma.val) * 100) : "—";
      return compose(
        "TREND REFERENCE LINE",
        mapSma.lbl,
        [
          [mapSma.lbl.split(" ")[0] + " Value", fmtNum(mapSma.val, 2)],
          ["Index Distance", distSma]
        ],
        name + " (" + fmtNum(latest.close, 2) + ") currently sits " + distSma + " relative to its " + mapSma.lbl + " (" + fmtNum(mapSma.val, 2) + "). " + mapSma.note,
        "Moving averages are often treated as magic walls where markets must bounce or reverse. In reality, they are simply backward-looking arithmetic averages of past closing prices.",
        "Their real value is perspective, not prediction: they show whether today's price is stretched far above or compressed far below its own recent baseline, without claiming where it must go next.",
        "When price sits " + distSma + " from this baseline, are you using the line as a calm reference point — or expecting it to forecast tomorrow?"
      );
    }

    if (topic === "monthly" || topic === "weekday" || topic === "streaks") {
      return compose(
        "CALENDAR & SESSION PATTERNS",
        topic === "monthly" ? "How Equity Returns Cluster Across Months" : (topic === "weekday" ? "Weekday Win-Rate Matrix — Context vs Timing" : "Streaks & Post-Break Gaps"),
        [
          ["Longest Green Streak (30D)", r4.longest_green_streak ? (r4.longest_green_streak.sessions + " sessions") : "—"],
          ["Longest Red Streak (30D)", r4.longest_red_streak ? (r4.longest_red_streak.sessions + " sessions") : "—"],
          ["Post-Weekend Avg Gap", fmtSignedPct(r4.post_weekend_avg_pct)],
          ["Days Above 30D Avg", fmtNum(r4.pct_days_above_30d_avg, 1) + "%"]
        ],
        "Equity returns almost never arrive evenly. A few strong months often carry most of a year's progress, while multi-day green or red streaks and weekend gaps test patience in between.",
        "Human brains are wired to spot patterns — seeing Wednesday win more often than Friday, or three red days in a row, can tempt someone into trying to time specific weekdays or chase streaks.",
        "Calendar heatmaps and session matrices are best used to build emotional realism: they show that uneven months, alternating streaks, and modest weekend gaps (measured Friday close to Monday close on NAV basis) are permanent features of equity markets, not signals to outsmart the calendar.",
        "If annual returns tend to arrive in unpredictable bursts rather than smooth monthly instalments, what happens to an investor who steps out during the quiet or uncomfortable months?"
      );
    }

    // Default / dispersion (RSI, 200D trend, Swing Ratio, Daily Move Buckets)
    var b1y = (disp1y && disp1y.buckets) || { quiet: 0, normal: 0, active: 0, tail: 0 };
    var sma200v = Number(latest.sma_200);
    var dist200s = (latest.close && sma200v) ? fmtSignedPct(((latest.close - sma200v) / sma200v) * 100) : "—";
    return compose(
      "TREND, DISPERSION & SWING CONTEXT",
      "Making Sense of RSI, 200-Day Trend, Swing Ratio & Move Buckets",
      [
        ["RSI (14-Day)", fmtNum(latest.rsi_14, 1)],
        ["vs 200-Day Trend", dist200s],
        ["Swing Ratio vs 1Y", fmtNum(r5.swing_ratio, 2) + "×"],
        ["1Y Tail Days (>2%)", (b1y.tail || 0) + " sessions"]
      ],
      "Four compact gauges summarize the market's internal posture: 14-day RSI sits at " + fmtNum(latest.rsi_14, 1) + " (measuring recent 14-day upside vs downside speed), price sits " + dist200s + " from its 200-day average, recent daily swings run at " + fmtNum(r5.swing_ratio, 2) + "× the 1-year norm, and over the past year " + (b1y.quiet || 0) + " sessions moved under 0.5% while only " + (b1y.tail || 0) + " moved beyond 2%.",
      "Technical terms like 'overbought RSI (>70)' or 'tail day' often sound like urgent warnings to exit or enter immediately. Yet strong trends can stay above RSI 70 for weeks, and quiet weeks can end abruptly.",
      "Reading these four numbers together shifts the focus from forecasting to proportion: RSI tracks short-term speed, SMA 200 tracks long-term baseline, Swing Ratio compares today's choppiness to the past year, and Move Buckets prove that most trading days are quiet while rare >2% days create most of the headlines.",
      "Knowing that only " + (b1y.tail || 0) + " sessions in an entire year crossed ±2%, does today's market posture call for a change in your long-term plan — or simply awareness of the current pace?"
    );
  }

  // Boxes whose pop-up text lives in deep-insights.js use the same drawer markup as every other box.
  function buildExtraContent(x) {
    var mHtml = x.metrics && x.metrics.length
      ? '<div class="tm-drawer-metrics">' + x.metrics.map(function (m) { return '<div class="tm-dm-box"><span>' + m[0] + '</span><strong class="mono">' + m[1] + '</strong></div>'; }).join("") + '</div>' : "";
    var gl = x.guide ? '<a class="tm-drawer-guide-link" href="' + x.guide.href + '">' + x.guide.label + '</a>' : "";
    return {
      kicker: x.kicker, title: x.title,
      html: mHtml +
        '<div class="tm-drawer-section"><h4>What you are looking at</h4><p>' + x.what + '</p></div>' +
        '<div class="tm-drawer-section"><h4>Why the headline can mislead</h4><p>' + x.mislead + '</p></div>' +
        '<div class="tm-drawer-section"><h4>How the mechanism works</h4><p>' + x.mechanism + '</p></div>' +
        '<div class="tm-drawer-question">' + x.question + '</div>' + gl +
        '<div class="tm-drawer-boundary"><strong>Where personal context matters:</strong> An index reading can clarify market behaviour, but it cannot know your household cash flow, goal horizon, liquidity needs, or tax position. Treat these numbers as historical orientation rather than an action trigger.</div>'
    };
  }

  function openDrawer(topic) {
    if (!payload) return;
    var extra = window.FYF_TM_EXTRA && window.FYF_TM_EXTRA[topic];
    var content = extra ? buildExtraContent(extra) : buildDrawerContent(topic, payload);
    $("drawerKicker").textContent = content.kicker;
    $("drawerTitle").textContent = content.title;
    $("drawerBody").innerHTML = content.html;
    $("drawerBackdrop").hidden = false;
    $("insightDrawer").classList.add("is-open");
    $("insightDrawer").setAttribute("aria-hidden", "false");
  }

  function closeDrawer() {
    $("drawerBackdrop").hidden = true;
    $("insightDrawer").classList.remove("is-open");
    $("insightDrawer").setAttribute("aria-hidden", "true");
  }

  // Event wiring
  var themeBtn = $("btnThemeToggle");
  function setTheme(t) {
    document.documentElement.setAttribute("data-theme", t);
    themeBtn.textContent = t === "dark" ? "☀ Light" : "☾ Dark";
    try { localStorage.setItem("fyf_markets_theme", t); } catch (e) {}
  }
  try {
    var savedT = localStorage.getItem("fyf_markets_theme");
    if (savedT === "light" || savedT === "dark") setTheme(savedT);
  } catch (e) {}
  themeBtn.addEventListener("click", function () {
    setTheme(document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark");
  });

  if ($("btnExportCsv")) $("btnExportCsv").addEventListener("click", exportHistoryCsv);
  // The PDF buttons (data-pdf="market" / "weekly") are handled by public/fyf-ui/fyf-auth.js; the shared sign-in checks the visitor first.
  $("btnDrawerClose").addEventListener("click", closeDrawer);
  $("drawerBackdrop").addEventListener("click", closeDrawer);
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeDrawer(); });

  // A closed side panel cannot take focus; an open one takes it and hands it back on closing (every opener is covered).
  var drawer = $("insightDrawer"), opener = null;
  new MutationObserver(function () {
    var open = drawer.classList.contains("is-open");
    if (open === !drawer.inert) return;
    if (open) { opener = document.activeElement; drawer.inert = false; $("btnDrawerClose").focus(); }
    else { drawer.inert = true; if (opener && opener.focus) opener.focus(); }
  }).observe(drawer, { attributes: true, attributeFilter: ["class"] });

  // Wide tables built by the panels must be reachable by keyboard: a box that scrolls sideways takes focus.
  var scrollTimer;
  function focusableScrollers() {
    document.querySelectorAll("table").forEach(function (t) {
      for (var el = t.parentElement; el && el !== document.body; el = el.parentElement) {
        var ox = getComputedStyle(el).overflowX;
        if (ox !== "auto" && ox !== "scroll") continue;
        if (el.scrollWidth > el.clientWidth + 1 && !el.hasAttribute("tabindex")) {
          el.tabIndex = 0;
          if (!el.hasAttribute("role")) { el.setAttribute("role", "region"); el.setAttribute("aria-label", "Table, scrolls sideways"); }
        }
        return;
      }
    });
  }
  function laterScrollers() { clearTimeout(scrollTimer); scrollTimer = setTimeout(focusableScrollers, 300); }
  new MutationObserver(laterScrollers).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ["hidden", "open"] });
  window.addEventListener("resize", laterScrollers);
  laterScrollers();

  document.querySelectorAll("[data-drawer]").forEach(function (card) {
    card.addEventListener("click", function (e) {
      if (e.target.closest("[data-stop-drawer]")) return;
      openDrawer(card.getAttribute("data-drawer"));
    });
  });

  document.querySelectorAll("[data-drawer-btn]").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.stopPropagation();
      e.preventDefault();  // a cue inside a <summary> must not also toggle the panel
      openDrawer(btn.getAttribute("data-drawer-btn"));
    });
  });

  document.querySelectorAll("[data-ret-mode]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      retMode = btn.getAttribute("data-ret-mode");
      document.querySelectorAll("[data-ret-mode]").forEach(function (b) { b.classList.toggle("is-active", b === btn); });
      if (payload) renderReturns(payload);
    });
  });

  document.querySelectorAll("[data-wd-mode]").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.stopPropagation();
      wdMode = btn.getAttribute("data-wd-mode");
      document.querySelectorAll("[data-wd-mode]").forEach(function (b) { b.classList.toggle("is-active", b === btn); });
      if (payload) renderWeekdayMatrix(payload);
    });
  });

  document.querySelectorAll("[data-mb-win]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      mbWin = btn.getAttribute("data-mb-win");
      document.querySelectorAll("[data-mb-win]").forEach(function (b) { b.classList.toggle("is-active", b === btn); });
      if (payload && payload.long_history) renderMissingBest(payload.long_history);
    });
  });

  document.querySelectorAll("[data-disp-win]").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.stopPropagation();
      dispWin = btn.getAttribute("data-disp-win");
      document.querySelectorAll("[data-disp-win]").forEach(function (b) { b.classList.toggle("is-active", b === btn); });
      if (payload) renderDispersion(payload);
    });
  });

  document.querySelectorAll("[data-wf-win]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      wfSpan = parseInt(btn.getAttribute("data-wf-win"), 10) || 30;
      document.querySelectorAll("[data-wf-win]").forEach(function (b) { b.classList.toggle("is-active", b === btn); });
      if (payload) renderWaterfall(payload);
    });
  });

  ["chkSma20", "chkSma50", "chkSma200", "chkDrawdown"].forEach(function (id) {
    if ($(id)) $(id).addEventListener("change", function () { if (payload) renderWaterfall(payload); });
  });

  // Continuous Timeline Scroller
  $("panRange").addEventListener("input", function () {
    if (!payload) return;
    var startIdx = parseInt(this.value, 10) || 0;
    var hist = getHistory(payload);
    wfEndIdx = Math.min(hist.length - 1, startIdx + wfSpan - 1);
    renderWaterfall(payload);
  });
  $("btnPanOlder").addEventListener("click", function () {
    if (!payload) return;
    var step = wfSpan === 90 ? 21 : 10;
    wfEndIdx = Math.max(wfSpan - 1, (wfEndIdx || 0) - step);
    renderWaterfall(payload);
  });
  $("btnPanNewer").addEventListener("click", function () {
    if (!payload) return;
    var hist = getHistory(payload);
    var step = wfSpan === 90 ? 21 : 10;
    wfEndIdx = Math.min(hist.length - 1, (wfEndIdx || 0) + step);
    renderWaterfall(payload);
  });
  $("btnPanLatest").addEventListener("click", function () {
    if (!payload) return;
    var hist = getHistory(payload);
    wfEndIdx = hist.length - 1;
    renderWaterfall(payload);
  });

  fetch(DATA_URL)
    .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
    .then(function (data) {
      payload = data;
      wfEndIdx = getHistory(data).length - 1;
      renderHero(data);
      renderSectors(data);
      renderReturns(data);
      renderWaterfall(data);
      renderMonthlyHeatmap(data);
      renderWeekdayMatrix(data);
      renderBottomCards(data);
      checkStaleData(data);
      renderHero3mChart(data);
      renderValuation(data);
      renderLongHistory(data);
      renderVolConeAndRisk(data);
    })
    .catch(function (err) {
      var al = $("tmAlert");
      al.textContent = "Unable to load market chart-data.json (" + err.message + ").";
      al.hidden = false;
    });
})();
