(function () {
  "use strict";

  var DATA_URL = "./chart-data.json?v=" + Math.floor(Date.now() / 300000);
  var payload = null;
  var retMode = "pct";
  var wdMode = "1y";
  var wfWin = "30d";
  var dispWin = "30d";

  function $(id) { return document.getElementById(id); }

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

  function renderHero(data) {
    var trading = (data.days || []).filter(function (d) { return d.type === "trading"; });
    var latest = trading[trading.length - 1];
    if (!latest) return;
    var prev = trading.length > 1 ? trading[trading.length - 2] : null;
    var prevClose = (latest.prev_close !== null && latest.prev_close !== undefined)
      ? Number(latest.prev_close)
      : (prev ? Number(prev.close) : Number(latest.close));

    var pts = Number(latest.close) - prevClose;
    var pctChg = (latest.pct_change !== null && latest.pct_change !== undefined && Math.abs(pts) > 0.001)
      ? Number(latest.pct_change)
      : (prevClose ? (pts / prevClose) * 100 : 0);

    $("metaUpdated").textContent = "As of " + latest.date + (data.meta && data.meta.trading_days_in_window ? " · " + data.meta.trading_days_in_window + " sessions" : "");
    $("heroClose").textContent = fmtNum(latest.close, 2);

    var deltaEl = $("heroDelta");
    deltaEl.textContent = fmtSignedPts(pts) + " (" + fmtSignedPct(pctChg) + ")";
    deltaEl.className = "tm-delta mono " + (pctChg >= 0 ? "is-gain" : "is-loss");
    $("heroDateLine").textContent = latest.weekday + ", " + latest.date + " · Prior Close " + fmtNum(prevClose, 2);

    var roll = (data.analytics && data.analytics.rolling) || {};
    var hiObj = roll["52w_high"] || {};
    var loObj = roll["52w_low"] || {};
    var hi = hiObj.value;
    var lo = loObj.value;
    if (hi && lo && hi > lo) {
      $("val52Low").textContent = fmtNum(lo, 0);
      $("val52High").textContent = fmtNum(hi, 0);
      if (loObj.date) $("date52Low").textContent = "(" + fmtDateShort(loObj.date) + ")";
      if (hiObj.date) $("date52High").textContent = "(" + fmtDateShort(hiObj.date) + ")";
      var posPct = Math.max(0, Math.min(100, ((latest.close - lo) / (hi - lo)) * 100));
      $("range52Fill").style.width = posPct.toFixed(1) + "%";
      $("range52Dot").style.left = posPct.toFixed(1) + "%";
      $("val52Dist").textContent =
        "At " + posPct.toFixed(0) + "% of 52W range · " +
        fmtSignedPct(roll.distance_from_52w_high_pct) + " from high · " +
        fmtSignedPct(roll.distance_from_52w_low_pct) + " above low";
    }

    var r5 = (data.analytics && data.analytics.card_row_5) || {};
    var regPanel = $("regimePanel");
    var reg = String(r5.regime || "elevated").toLowerCase();
    regPanel.classList.remove("is-calm", "is-high");
    if (reg === "calm") regPanel.classList.add("is-calm");
    else if (reg.indexOf("high") !== -1) regPanel.classList.add("is-high");

    $("regimeBadge").textContent = reg.replace(/_/g, " ");
    $("regimeLabel").textContent = r5.regime_label || "Normal Market Regime";
    $("regimeCopy").textContent = r5.regime_copy || "";

    var ratio = Number(r5.swing_ratio || 1.0);
    var ptrPct = Math.max(4, Math.min(96, (ratio / 2.0) * 100));
    if ($("regimePointer")) $("regimePointer").style.left = ptrPct.toFixed(1) + "%";

    $("statAvgSwing").textContent = fmtNum(r5.avg_daily_swing_pts, 0) + " pts (" + fmtNum(r5.avg_daily_swing_pct, 2) + "%)";
    $("statNormSwing").textContent = fmtNum(r5.norm_1y_swing_pts, 0) + " pts";
    $("statDrawdown").textContent = r5.intra_period_drawdown ? fmtSignedPct(r5.intra_period_drawdown.pct) : "—";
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
      return (
        '<div class="tm-ret-card ' + (isGain ? "is-gain" : "is-loss") + '">' +
          '<span class="tm-ret-lbl">' + it.lbl + '</span>' +
          '<span class="tm-ret-val mono">' + mainVal + '</span>' +
          '<span class="tm-ret-sub mono">' + subVal + '</span>' +
        '</div>'
      );
    }).join("");
    $("returnsFootnote").textContent = retMode === "lakh"
      ? "Hypothetical value of ₹1,00,000 invested in the NIFTY 50 price index (excludes dividends and taxes)."
      : "NIFTY 50 price index change across trailing periods (excludes dividends).";
  }

  function renderWaterfall(data) {
    var winObj = (data.windows && data.windows[wfWin]) || null;
    var days = winObj ? (winObj.days || []) : (data.days || []);
    var bridges = winObj ? (winObj.bridges || []) : (data.bridges || []);
    var compA = (winObj && winObj.component_a) || (data.analytics && data.analytics.component_a) || {};
    if ($("chartWindowKicker")) {
      $("chartWindowKicker").textContent = (wfWin === "90d" ? "90-DAY" : "30-DAY") + " WATERFALL CALENDAR";
    }
    if (!days.length) return;

    if (compA.window_high && compA.window_low && compA.net_change) {
      $("chartSummaryBar").innerHTML =
        '<span>Window High: <strong>' + fmtNum(compA.window_high.value, 2) + '</strong> (' + fmtDateShort(compA.window_high.date) + ')</span>' +
        '<span>Window Low: <strong>' + fmtNum(compA.window_low.value, 2) + '</strong> (' + fmtDateShort(compA.window_low.date) + ')</span>' +
        '<span>Net Window Move: <strong>' + fmtSignedPts(compA.net_change.points) + ' (' + fmtSignedPct(compA.net_change.pct) + ')</strong></span>';
    }

    var weeks = [];
    var preWeeks = (winObj && winObj.weekly_summary) || null;
    for (var s = 0; s < days.length; s += 7) {
      var slice = days.slice(s, s + 7);
      var wIdxCalc = Math.floor(s / 7);
      var wkPct = 0;
      if (preWeeks && preWeeks[wIdxCalc] !== undefined) {
        wkPct = Number(preWeeks[wIdxCalc].pct_change || 0);
      } else {
        var tr = slice.filter(function (x) { return x.type === "trading"; });
        if (tr.length >= 2) {
          var firstBase = tr[0].prev_close || tr[0].open || tr[0].close;
          var lastClose = tr[tr.length - 1].close;
          wkPct = firstBase ? ((lastClose - firstBase) / firstBase) * 100 : 0;
        } else if (tr.length === 1) {
          wkPct = Number(tr[0].pct_change || 0);
        }
      }
      weeks.push({ startIdx: s, endIdx: s + slice.length - 1, label: fmtDateShort(slice[0].date) + "–" + fmtDateShort(slice[slice.length - 1].date), pct: wkPct });
    }
    $("weeklySummaryPills").innerHTML = weeks.map(function (wObj, wIdx) {
      var cls = wObj.pct > 0.01 ? "is-gain" : (wObj.pct < -0.01 ? "is-loss" : "");
      return '<span class="tm-wk-pill ' + cls + '">W' + (wIdx + 1) + ' (' + wObj.label + '): ' + fmtSignedPct(wObj.pct) + '</span>';
    }).join("");

    var svg = $("waterfallSvg");
    var W = 1120, H = 360;
    var m = { t: 24, r: 16, b: 36, l: 64 };
    var pw = W - m.l - m.r;
    var ph = H - m.t - m.b;

    var showSma20 = $("chkSma20").checked;
    var showSma50 = $("chkSma50").checked;
    var showSma200 = $("chkSma200").checked;

    var vals = [];
    days.forEach(function (d) {
      if (d.type === "trading") {
        vals.push(d.bar_base, d.bar_top, d.close);
        if (showSma20 && d.sma_20) vals.push(d.sma_20);
        if (showSma50 && d.sma_50) vals.push(d.sma_50);
        if (showSma200 && d.sma_200) vals.push(d.sma_200);
      }
    });
    var minV = Math.min.apply(null, vals);
    var maxV = Math.max.apply(null, vals);
    var pad = (maxV - minV) * 0.12 || 100;
    minV -= pad; maxV += pad;

    function yPos(v) { return m.t + ((maxV - v) / (maxV - minV)) * ph; }
    var colW = pw / days.length;
    var barW = Math.max(8, colW * 0.58);
    var dateToIdx = {};
    days.forEach(function (d, i) { dateToIdx[d.date] = i; });

    var parts = [];
    weeks.forEach(function (wObj, wIdx) {
      if (wIdx % 2 === 1) {
        var bx = m.l + wObj.startIdx * colW;
        var bw = (wObj.endIdx - wObj.startIdx + 1) * colW;
        parts.push('<rect x="' + bx.toFixed(1) + '" y="' + m.t + '" width="' + bw.toFixed(1) + '" height="' + ph + '" fill="var(--week-band)"/>');
      }
    });

    for (var g = 0; g <= 4; g++) {
      var gv = minV + ((maxV - minV) * g) / 4;
      var gy = yPos(gv);
      parts.push('<line x1="' + m.l + '" y1="' + gy.toFixed(1) + '" x2="' + (W - m.r) + '" y2="' + gy.toFixed(1) + '" stroke="var(--border)" stroke-width="1"/>');
      parts.push('<text x="' + (m.l - 8) + '" y="' + (gy + 4).toFixed(1) + '" text-anchor="end" fill="var(--muted)" font-family="var(--mono)" font-size="11">' + fmtNum(gv, 0) + '</text>');
    }

    days.forEach(function (d, i) {
      var x0 = m.l + i * colW;
      if (d.type !== "trading") {
        parts.push('<rect x="' + x0.toFixed(1) + '" y="' + m.t + '" width="' + colW.toFixed(1) + '" height="' + ph + '" fill="var(--off-day)"/>');
      }
      if (i % 3 === 0 || i === days.length - 1) {
        parts.push('<text x="' + (x0 + colW / 2).toFixed(1) + '" y="' + (H - 12) + '" text-anchor="middle" fill="var(--muted)" font-family="var(--mono)" font-size="10.5">' + fmtDateShort(d.date) + '</text>');
      }
    });

    bridges.forEach(function (b) {
      var sIdx = dateToIdx[b.start_date];
      var eIdx = dateToIdx[b.end_date];
      if (sIdx === undefined || eIdx === undefined) return;
      var x1 = m.l + Math.max(0, sIdx - 1) * colW + colW / 2;
      var x2 = m.l + Math.min(days.length - 1, eIdx + 1) * colW + colW / 2;
      var by = yPos(b.bridge_y);
      parts.push('<line x1="' + x1.toFixed(1) + '" y1="' + by.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + by.toFixed(1) + '" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="4 3"/>');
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
      parts.push(
        '<rect class="wf-bar" data-idx="' + i + '" x="' + (cx - barW / 2).toFixed(1) + '" y="' + yTop.toFixed(1) + '" width="' + barW.toFixed(1) + '" height="' + bh.toFixed(1) + '" rx="2.5" fill="' + fill + '" style="cursor:pointer"/>'
      );
    });

    var showDd = $("chkDrawdown") && $("chkDrawdown").checked;
    if (showDd) {
      var ddSeries = (winObj && winObj.drawdown_series) || null;
      var peakVal = null;
      var ddPts = [];
      days.forEach(function (d, i) {
        if (d.type !== "trading" || d.close === null || d.close === undefined) return;
        var ddPct;
        if (ddSeries && ddSeries[i] && ddSeries[i].drawdown_pct !== null && ddSeries[i].drawdown_pct !== undefined) {
          ddPct = Number(ddSeries[i].drawdown_pct);
        } else {
          var cVal = Number(d.close);
          if (peakVal === null || cVal > peakVal) peakVal = cVal;
          ddPct = peakVal ? ((cVal - peakVal) / peakVal) * 100 : 0;
        }
        var clamped = Math.max(-12, Math.min(0, ddPct));
        var ddy = m.t + 10 + (Math.abs(clamped) / 12) * (ph * 0.42);
        ddPts.push((m.l + i * colW + colW / 2).toFixed(1) + "," + ddy.toFixed(1));
      });
      if (ddPts.length > 1) {
        parts.push('<polyline fill="none" stroke="#E11D48" stroke-width="2" stroke-dasharray="5 3" points="' + ddPts.join(" ") + '"/>');
      }
    }
    svg.setAttribute("viewBox", "0 0 " + W + " " + H);
    svg.innerHTML = parts.join("");

    var tip = $("chartTooltip");
    var wrap = $("waterfallWrap");
    svg.querySelectorAll(".wf-bar").forEach(function (bar) {
      bar.addEventListener("mouseenter", function () {
        var d = days[parseInt(bar.getAttribute("data-idx"), 10)];
        if (!d) return;
        tip.innerHTML =
          '<div class="mono" style="font-weight:700;margin-bottom:4px">' + d.weekday_short + ', ' + d.date + '</div>' +
          '<div>Close: <strong class="mono">' + fmtNum(d.close, 2) + '</strong></div>' +
          '<div>Change: <strong class="mono">' + fmtSignedPct(d.pct_change) + '</strong></div>' +
          '<div>Range: <span class="mono">' + fmtNum(d.low, 0) + ' – ' + fmtNum(d.high, 0) + '</span></div>' +
          '<div>RSI-14: <span class="mono">' + fmtNum(d.rsi_14, 1) + '</span> · SMA200: <span>' + (d.above_sma_200 ? 'Above' : 'Below') + '</span></div>';
        tip.hidden = false;
      });
      bar.addEventListener("mousemove", function (e) {
        var rect = wrap.getBoundingClientRect();
        var left = e.clientX - rect.left + 14;
        if (left + 210 > rect.width) left = e.clientX - rect.left - 210;
        tip.style.left = Math.max(8, left) + "px";
        tip.style.top = Math.max(8, e.clientY - rect.top - 20) + "px";
      });
      bar.addEventListener("mouseleave", function () { tip.hidden = true; });
    });
  }

  function renderMonthlyHeatmap(data) {
    var mr = (data.analytics && data.analytics.rolling && data.analytics.rolling.monthly_returns) || {};
    var keys = Object.keys(mr).sort();
    var upCnt = 0, dnCnt = 0, best = -Infinity, worst = Infinity;
    $("monthlyHeatmap").innerHTML = keys.map(function (ym) {
      var obj = mr[ym];
      var v = Number(obj.pct || 0);
      if (v >= 0) upCnt++; else dnCnt++;
      if (v > best) best = v;
      if (v < worst) worst = v;
      var alpha = Math.min(0.42, Math.max(0.08, Math.abs(v) / 14));
      var bg = v >= 0 ? ("rgba(15, 118, 110, " + alpha.toFixed(2) + ")") : ("rgba(194, 65, 12, " + alpha.toFixed(2) + ")");
      var clr = v >= 0 ? "var(--gain)" : "var(--loss)";
      return (
        '<div class="tm-hm-cell" style="background:' + bg + '">' +
          '<span class="tm-hm-month">' + fmtMonth(ym) + '</span>' +
          '<span class="tm-hm-val mono" style="color:' + clr + '">' + fmtSignedPct(v) + '</span>' +
        '</div>'
      );
    }).join("");
    if (keys.length && $("monthlySummaryStrip")) {
      $("monthlySummaryStrip").textContent =
        upCnt + " Gain Months · " + dnCnt + " Loss Months  |  Best: " + fmtSignedPct(best) + "  |  Worst: " + fmtSignedPct(worst);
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
      return (
        '<div class="tm-wd-row" title="' + s.positive_sessions + ' gain / ' + s.negative_sessions + ' loss out of ' + s.total_sessions + ' sessions">' +
          '<span class="tm-wd-name">' + day.slice(0, 3) + '</span>' +
          '<div class="tm-wd-bar-track"><div class="tm-wd-bar-fill" style="width:' + winRate + '%"></div></div>' +
          '<span class="tm-wd-rate mono">' + winRate + '% win</span>' +
          '<span class="tm-wd-avg mono ' + (isGain ? "is-gain" : "is-loss") + '">' + fmtSignedPct(s.avg_pct_change) + '</span>' +
        '</div>'
      );
    }).join("");
  }

  function renderBottomCards(data) {
    var r4 = (data.analytics && data.analytics.card_row_4) || {};
    var r5 = (data.analytics && data.analytics.card_row_5) || {};
    var trading = (data.days || []).filter(function (d) { return d.type === "trading"; });
    var latest = trading[trading.length - 1] || {};

    $("streaksGrid").innerHTML =
      '<div class="tm-kv-item"><span>Longest Green Streak</span><strong class="mono">' + (r4.longest_green_streak ? r4.longest_green_streak.sessions + ' sessions' : '—') + '</strong><small>' + (r4.longest_green_streak ? fmtDateShort(r4.longest_green_streak.start_date) + ' – ' + fmtDateShort(r4.longest_green_streak.end_date) : '') + '</small></div>' +
      '<div class="tm-kv-item"><span>Longest Red Streak</span><strong class="mono">' + (r4.longest_red_streak ? r4.longest_red_streak.sessions + ' sessions' : '—') + '</strong><small>' + (r4.longest_red_streak ? fmtDateShort(r4.longest_red_streak.start_date) + ' – ' + fmtDateShort(r4.longest_red_streak.end_date) : '') + '</small></div>' +
      '<div class="tm-kv-item"><span>Post-Weekend Avg Gap</span><strong class="mono">' + fmtSignedPct(r4.post_weekend_avg_pct) + '</strong><small>Fri Close → Mon Close</small></div>' +
      '<div class="tm-kv-item"><span>Days Above 30D Avg</span><strong class="mono">' + fmtNum(r4.pct_days_above_30d_avg, 1) + '%</strong><small>Post-Holiday Avg: ' + fmtSignedPct(r4.post_holiday_avg_pct) + '</small></div>';
    $("gapDefNote").textContent = r4.gap_definition ? ("Gap Basis: " + r4.gap_definition) : "";

    var rsi = Number(latest.rsi_14);
    var rsiZone = isNaN(rsi) ? "" : (rsi >= 70 ? "Overbought zone (≥70)" : (rsi <= 30 ? "Oversold zone (≤30)" : "Neutral zone (30–70)"));
    var sma200 = Number(latest.sma_200);
    var dist200 = (latest.close && sma200) ? fmtSignedPct(((latest.close - sma200) / sma200) * 100) : "—";

    $("techGrid").innerHTML =
      '<div class="tm-kv-item"><span>RSI (14-Day Momentum)</span><strong class="mono">' + fmtNum(latest.rsi_14, 1) + '</strong><small>' + rsiZone + '</small></div>' +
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
    var b = dObj && dObj.buckets ? dObj.buckets : null;
    if (!b) {
      var pool = dispWin === "1y"
        ? (data.days || []).filter(function (x) { return x.type === "trading"; })
        : (data.days || []).filter(function (x) { return x.type === "trading"; }).slice(-22);
      b = { quiet: 0, normal: 0, active: 0, tail: 0 };
      pool.forEach(function (x) {
        var mVal = Math.abs(Number(x.pct_change || 0));
        if (mVal < 0.5) b.quiet++;
        else if (mVal < 1.0) b.normal++;
        else if (mVal <= 2.0) b.active++;
        else b.tail++;
      });
    }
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

  document.querySelectorAll("[data-ret-mode]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      retMode = btn.getAttribute("data-ret-mode");
      document.querySelectorAll("[data-ret-mode]").forEach(function (b) { b.classList.toggle("is-active", b === btn); });
      if (payload) renderReturns(payload);
    });
  });
  document.querySelectorAll("[data-wd-mode]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      wdMode = btn.getAttribute("data-wd-mode");
      document.querySelectorAll("[data-wd-mode]").forEach(function (b) { b.classList.toggle("is-active", b === btn); });
      if (payload) renderWeekdayMatrix(payload);
    });
  });
  ["chkSma20", "chkSma50", "chkSma200", "chkDrawdown"].forEach(function (id) {
    if ($(id)) $(id).addEventListener("change", function () { if (payload) renderWaterfall(payload); });
  });
  document.querySelectorAll("[data-wf-win]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      wfWin = btn.getAttribute("data-wf-win");
      document.querySelectorAll("[data-wf-win]").forEach(function (b) { b.classList.toggle("is-active", b === btn); });
      if (payload) renderWaterfall(payload);
    });
  });
  document.querySelectorAll("[data-disp-win]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      dispWin = btn.getAttribute("data-disp-win");
      document.querySelectorAll("[data-disp-win]").forEach(function (b) { b.classList.toggle("is-active", b === btn); });
      if (payload) renderDispersion(payload);
    });
  });

  fetch(DATA_URL)
    .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
    .then(function (data) {
      payload = data;
      renderHero(data);
      renderReturns(data);
      renderWaterfall(data);
      renderMonthlyHeatmap(data);
      renderWeekdayMatrix(data);
      renderBottomCards(data);
    })
    .catch(function (err) {
      var al = $("tmAlert");
      al.textContent = "Unable to load NIFTY 50 chart-data.json (" + err.message + ").";
      al.hidden = false;
    });
})();
